#!/usr/bin/env python3
"""Check and package the plugin for the Claude and ChatGPT plugin directories.

One source, one package: the Claude directory reads the GitHub repository,
and the OpenAI portal accepts the same ZIP (it converts .claude-plugin/plugin.json).

Usage (from the repository root):
    python3 build/build.py --banned <path to private terms list> [--check-links]

The terms list is kept OUTSIDE this repository (it names what must never appear).
One term per line; lines starting with # are ignored. Matching is whole-word,
case-insensitive.
"""
import argparse
import hashlib
import json
import re
import sys
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PACKAGED = [".claude-plugin/plugin.json", ".claude-plugin/icon.png", "README.md", "LICENSE.md", "CHANGELOG.md", "skills"]
PROVIDER_WORDS = r"\b(Claude|Anthropic|ChatGPT|OpenAI|Codex|Cowork)\b"
TEXT_SUFFIXES = {".md", ".json", ".txt", ".yaml", ".yml"}

errors, warnings = [], []


def packaged_files():
    for item in PACKAGED:
        p = ROOT / item
        if p.is_dir():
            yield from sorted(f for f in p.rglob("*") if f.is_file())
        elif p.exists():
            yield p
        else:
            errors.append(f"missing: {item}")


def check_manifest():
    try:
        m = json.loads((ROOT / ".claude-plugin/plugin.json").read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        errors.append(f"plugin.json does not parse: {e}")
        return None
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", m.get("name", "")):
        errors.append("plugin.json: name must be kebab-case")
    if not re.fullmatch(r"\d+\.\d+\.\d+", m.get("version", "")):
        errors.append("plugin.json: version must be x.y.z")
    if not m.get("description"):
        errors.append("plugin.json: description is empty")
    mp = ROOT / ".claude-plugin/marketplace.json"
    if mp.exists():
        try:
            mj = json.loads(mp.read_text(encoding="utf-8"))
            names = [p.get("name") for p in mj.get("plugins", [])]
            if m.get("name") not in names:
                errors.append("marketplace.json does not list the plugin name")
        except Exception as e:  # noqa: BLE001
            errors.append(f"marketplace.json does not parse: {e}")
    log = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8")
    first = re.search(r"^## (\d+\.\d+\.\d+)", log, re.M)
    if not first or first.group(1) != m.get("version"):
        errors.append("CHANGELOG.md: top entry must match plugin.json version")
    return m


def check_skills():
    skills = sorted((ROOT / "skills").glob("*/SKILL.md"))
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
        if not desc or not desc.group(1).strip():
            errors.append(f"{s.relative_to(ROOT)}: description missing")
        elif len(desc.group(1)) > 1024:
            errors.append(f"{s.relative_to(ROOT)}: description over 1024 characters")
        for ref in re.findall(r"`(references/[^`]+)`", text):
            if not (s.parent / ref).exists():
                errors.append(f"{s.relative_to(ROOT)}: missing {ref}")
    for f in (ROOT / "skills").rglob("*"):
        if f.is_file() and f.suffix in TEXT_SUFFIXES:
            for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
                if re.search(PROVIDER_WORDS, line):
                    errors.append(f"{f.relative_to(ROOT)}:{n}: provider-specific word in a skill (keep skills neutral)")


def check_banned(path):
    terms = [t.strip() for t in Path(path).read_text(encoding="utf-8").splitlines()
             if t.strip() and not t.strip().startswith("#")]
    rx = re.compile(r"(?<![A-Za-z0-9])(" + "|".join(re.escape(t) for t in terms) + r")(?![A-Za-z0-9])", re.I)
    files = list(packaged_files()) + [ROOT / ".claude-plugin/marketplace.json"]
    for f in files:
        if f.exists() and f.suffix in TEXT_SUFFIXES:
            for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
                hit = rx.search(line)
                if hit:
                    errors.append(f"{f.relative_to(ROOT)}:{n}: blocked term found (term #{[t.lower() for t in terms].index(hit.group(1).lower()) + 1} in the private list)")
    return len(terms)


def check_links():
    urls = set()
    for f in packaged_files():
        if f.suffix in TEXT_SUFFIXES:
            urls.update(re.findall(r"https://[^\s)`>\]\"']+", f.read_text(encoding="utf-8")))
    for u in sorted(urls):
        u = u.rstrip(".,;")
        if "github.com/dr-dynamics" in u:
            continue  # the repository itself may still be private
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (link check)"})
            with urllib.request.urlopen(req, timeout=20) as r:
                status, final = r.status, r.geturl()
            note = "" if final.rstrip("/") == u.rstrip("/") else f" -> {final}"
            print(f"  {status} {u}{note}")
            if status >= 400:
                errors.append(f"broken link: {u}")
        except Exception as e:  # noqa: BLE001
            errors.append(f"broken link: {u} ({e})")
            print(f"  ERR {u} ({e})")


def package(m):
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    out = dist / f"{m['name']}-{m['version']}.zip"
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in packaged_files():
            z.write(f, Path(m["name"]) / f.relative_to(ROOT))
    sha = hashlib.sha256(out.read_bytes()).hexdigest()
    return out, sha


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--banned", help="private list of terms that must never appear")
    ap.add_argument("--check-links", action="store_true")
    a = ap.parse_args()

    m = check_manifest()
    check_skills()
    if a.banned:
        n = check_banned(a.banned)
        print(f"Blocked-terms scan: {n} terms checked")
    else:
        errors.append("no --banned list given: the release is not checked for client or personal names")
    if a.check_links:
        print("Link check:")
        check_links()

    for w in warnings:
        print("WARNING:", w)
    if errors:
        for e in errors:
            print("ERROR:", e)
        print(f"\nFAILED with {len(errors)} error(s). Nothing packaged.")
        sys.exit(1)
    out, sha = package(m)
    print(f"\nOK  {out.relative_to(ROOT)}\nsha256 {sha}")


if __name__ == "__main__":
    main()
