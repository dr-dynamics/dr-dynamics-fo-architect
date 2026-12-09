#!/usr/bin/env python3
"""Check the plugin and build the ChatGPT ZIP.

Layout:
  plugin/                 the plugin itself (text, JSON and images only).
                          The Claude directory is pointed at this folder.
  openai/listing.json     OpenAI listing metadata, merged into plugin.json
                          as extensions.com.openai for the ChatGPT ZIP only.
  README.md, LICENSE.md   single source; copied into plugin/ by this script.
  build/                  this script and the icon generator (never shipped).

Usage (from the repository root):
    python3 build/build.py --banned <private terms list> [--check-links]

The terms list is kept OUTSIDE this repository. One term per line; lines
starting with # are ignored. Matching is whole-word, case-insensitive.
"""
import argparse
import hashlib
import json
import re
import shutil
import sys
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugin"
MANIFEST = PLUGIN / ".claude-plugin" / "plugin.json"
LISTING = ROOT / "openai" / "listing.json"
SYNCED = ["README.md", "LICENSE.md"]
PROVIDER_WORDS = r"\b(Claude|Anthropic|ChatGPT|OpenAI|Codex|Cowork)\b"
TEXT_SUFFIXES = {".md", ".json", ".txt", ".yaml", ".yml"}
ALLOWED_SUFFIXES = TEXT_SUFFIXES | {".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico"}
CLAUDE_KEYS = {"name", "displayName", "version", "description", "author", "homepage",
               "repository", "license", "keywords", "icon", "categories", "tags",
               "contributors", "_comment", "$comment",
               "privacyPolicyUrl", "supportUrl", "termsOfServiceUrl", "documentationUrl"}

errors = []


def plugin_files():
    return sorted(f for f in PLUGIN.rglob("*") if f.is_file())


def sync_shared():
    for name in SYNCED:
        src, dst = ROOT / name, PLUGIN / name
        if not dst.exists() or src.read_bytes() != dst.read_bytes():
            shutil.copyfile(src, dst)
            print(f"synced {name} -> plugin/{name}")


def check_plugin_folder():
    for f in plugin_files():
        rel = f.relative_to(PLUGIN)
        if f.suffix.lower() not in ALLOWED_SUFFIXES:
            errors.append(f"plugin/{rel}: only text, JSON and images may live in plugin/")
        elif f.suffix in TEXT_SUFFIXES and f.read_text(encoding="utf-8").startswith("#!"):
            errors.append(f"plugin/{rel}: starts with #!")
        if rel.name.lower() in {"claude.md", "claude.local.md", "agents.md"}:
            errors.append(f"plugin/{rel}: not allowed in the plugin folder")


def check_manifest():
    try:
        m = json.loads(MANIFEST.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        errors.append(f"plugin.json does not parse: {e}")
        return None
    extra = set(m) - CLAUDE_KEYS
    if extra:
        errors.append(f"plugin.json: fields the Claude directory refuses: {sorted(extra)} (OpenAI fields go in openai/listing.json)")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", m.get("name", "")):
        errors.append("plugin.json: name must be kebab-case")
    if not re.fullmatch(r"\d+\.\d+\.\d+", m.get("version", "")):
        errors.append("plugin.json: version must be x.y.z")
    mk = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
    entry = [p for p in mk.get("plugins", []) if p.get("name") == m.get("name")]
    if not entry or entry[0].get("source") != "./plugin":
        errors.append("marketplace.json must list the plugin with source ./plugin")
    log = (PLUGIN / "CHANGELOG.md").read_text(encoding="utf-8")
    first = re.search(r"^## (\d+\.\d+\.\d+)", log, re.M)
    if not first or first.group(1) != m.get("version"):
        errors.append("plugin/CHANGELOG.md: top entry must match plugin.json version")
    return m


def check_listing():
    try:
        lj = json.loads(LISTING.read_text(encoding="utf-8"))
        iface = lj["extensions"]["com.openai"]["interface"]
    except Exception as e:  # noqa: BLE001
        errors.append(f"openai/listing.json: {e}")
        return None
    for k, n in (("displayName", 30), ("shortDescription", 30), ("longDescription", 4000), ("developerName", 80)):
        if len(iface.get(k, "")) > n:
            errors.append(f"openai/listing.json: {k} over {n} characters")
    for k in ("composerIcon", "logo"):
        if not (PLUGIN / iface.get(k, "")).exists():
            errors.append(f"openai/listing.json: {k} file not found in plugin/")
    if any(len(p) > 128 for p in iface.get("defaultPrompt", [])):
        errors.append("openai/listing.json: a defaultPrompt is over 128 characters")
    return lj["extensions"]


def check_skills():
    skills = sorted((PLUGIN / "skills").glob("*/SKILL.md"))
    if not skills:
        errors.append("no skills found")
    for s in skills:
        text = s.read_text(encoding="utf-8")
        fm = re.match(r"^---\n(.*?)\n---\n", text, re.S)
        if not fm:
            errors.append(f"{s.relative_to(ROOT)}: missing frontmatter")
            continue
        name = re.search(r"^name:\s*(.+)$", fm.group(1), re.M)
        desc = re.search(r"^description:\s*(.+)$", fm.group(1), re.M)
        if not name or name.group(1).strip() != s.parent.name:
            errors.append(f"{s.relative_to(ROOT)}: frontmatter name must equal folder name")
        if not desc or not desc.group(1).strip() or len(desc.group(1)) > 1024:
            errors.append(f"{s.relative_to(ROOT)}: description missing or over 1024 characters")
        for ref in re.findall(r"`(references/[^`]+)`", text):
            if not (s.parent / ref).exists():
                errors.append(f"{s.relative_to(ROOT)}: missing {ref}")
    for f in (PLUGIN / "skills").rglob("*"):
        if f.is_file() and f.suffix in TEXT_SUFFIXES:
            for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
                if re.search(PROVIDER_WORDS, line):
                    errors.append(f"{f.relative_to(ROOT)}:{n}: provider-specific word in a skill")


def scanned_files():
    files = [f for f in plugin_files() if f.suffix in TEXT_SUFFIXES]
    files += [LISTING, ROOT / ".claude-plugin" / "marketplace.json"]
    files += [f for f in ROOT.glob("*.md")]
    return files


def check_banned(path):
    terms = [t.strip() for t in Path(path).read_text(encoding="utf-8").splitlines()
             if t.strip() and not t.strip().startswith("#")]
    rx = re.compile(r"(?<![A-Za-z0-9])(" + "|".join(re.escape(t) for t in terms) + r")(?![A-Za-z0-9])", re.I)
    lowered = [t.lower() for t in terms]
    for f in scanned_files():
        for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            hit = rx.search(line)
            if hit:
                errors.append(f"{f.relative_to(ROOT)}:{n}: blocked term found (term #{lowered.index(hit.group(1).lower()) + 1} in the private list)")
    return len(terms)


def check_links():
    urls = set()
    for f in scanned_files():
        urls.update(re.findall(r"https://[^\s)`>\]\"']+", f.read_text(encoding="utf-8")))
    for u in sorted(urls):
        u = u.rstrip(".,;")
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (link check)"})
            with urllib.request.urlopen(req, timeout=20) as r:
                status = r.status
            if status >= 400:
                errors.append(f"broken link: {u}")
        except Exception as e:  # noqa: BLE001
            errors.append(f"broken link: {u} ({e})")
    print(f"Link check: {len(urls)} URLs")


def package_openai(m, extensions):
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    out = dist / f"{m['name']}-{m['version']}-chatgpt.zip"
    merged = dict(m)
    merged["extensions"] = extensions
    iface = extensions["com.openai"]["interface"]
    codex = {"name": m["name"], "version": m["version"], "description": m["description"],
             "author": m.get("author", {}), "homepage": m.get("homepage", ""),
             "repository": m.get("repository", ""), "license": m.get("license", ""),
             "keywords": m.get("keywords", []), "skills": "./skills/", "interface": iface}
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in plugin_files():
            arc = Path(m["name"]) / f.relative_to(PLUGIN)
            if f == MANIFEST:
                z.writestr(str(arc), json.dumps(merged, ensure_ascii=False, indent=2) + "\n")
            else:
                z.write(f, arc)
        # OpenAI's own manifest, so the portal uses our listing fields instead of generated defaults
        z.writestr(str(Path(m["name"]) / ".codex-plugin" / "plugin.json"),
                   json.dumps(codex, ensure_ascii=False, indent=2) + "\n")
    return out, hashlib.sha256(out.read_bytes()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--banned", help="private list of terms that must never appear")
    ap.add_argument("--check-links", action="store_true")
    a = ap.parse_args()

    sync_shared()
    check_plugin_folder()
    m = check_manifest()
    ext = check_listing()
    check_skills()
    if a.banned:
        print(f"Blocked-terms scan: {check_banned(a.banned)} terms checked")
    else:
        errors.append("no --banned list given: the release is not checked for client or personal names")
    if a.check_links:
        check_links()

    if errors:
        for e in errors:
            print("ERROR:", e)
        print(f"\nFAILED with {len(errors)} error(s). Nothing packaged.")
        sys.exit(1)
    out, sha = package_openai(m, ext)
    print(f"\nOK  Claude: push to GitHub (the directory reads plugin/)")
    print(f"OK  ChatGPT: {out.relative_to(ROOT)}\nsha256 {sha}")


if __name__ == "__main__":
    main()
