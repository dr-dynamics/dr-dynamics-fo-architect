#!/usr/bin/env python3
"""Check the plugin and build the ChatGPT ZIP.

Layout:
  plugin/                 the plugin itself (text, JSON and images only).
                          The Claude directory is pointed at this folder.
  plugin/.mcp.json        the bundled remote MCP servers, https only, each on
                          its own host (MCP_HOSTS). Only fo-reference (ours,
                          the Dr Dynamics F&O Reference): the Claude directory does
                          not accept third-party servers automatically, so
                          Microsoft Learn is left to Microsoft's own connector.
                          Written to the ChatGPT ZIP in the OpenAI form
                          (streamable-http, auth none, no $schema), limited
                          to OPENAI_MCP_SERVERS (OpenAI verifies the domain of
                          every MCP server in a plugin). Referenced from
                          .codex-plugin/plugin.json as mcpServers.
  openai/listing.json     OpenAI listing metadata, merged into plugin.json
                          as interface, and everything else under com.openai
                          (review test cases, commerce) as extensions.com.openai,
                          for the ChatGPT ZIP only.
  LICENSE.md              single source; copied into plugin/ by this script.
                          plugin/README.md is its own short file (no setup
                          steps); the full install guide is the root README.md.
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
import subprocess
import sys
import urllib.request
import zipfile
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugin"
MANIFEST = PLUGIN / ".claude-plugin" / "plugin.json"
LISTING = ROOT / "openai" / "listing.json"
# Address-like tokens (see check_new_addresses): the version live in the Claude
# directory, and extra tokens allowed on top of it.
LIVE_TAG = "v2.0.0"
ALLOWED_ADDRESSES = ROOT / "build" / "allowed-addresses.txt"
# Any token with a dot followed by a letter, slashes and ../ paths included.
# Deliberately broad: the directory scanner read "learn-map.md" (.md is Moldova)
# as a new web address and refused v2.1.1, then refused v2.1.2 for the relative
# path "../architect/references/microsoft-sources.md", which the older,
# name.tld-only pattern had cut down to a token already present.
ADDRESS_TOKEN = re.compile(r"[^\s|()`*\"']*[A-Za-z0-9]\.[A-Za-z][^\s|()`*\"',;:]*")
MCP = PLUGIN / ".mcp.json"
MCP_HOST = "mcp.drdynamics.co.uk"
# Allowed servers in plugin/.mcp.json and the host each must use. fo-reference
# only: the Claude directory refused v2.1.0, which added Microsoft's Learn
# server, as "MCP servers that can't be accepted automatically". Users who want
# live Learn lookups connect Microsoft's own Learn connector; the skills use the
# Learn tools when present and otherwise search the web for the page title.
MCP_HOSTS = {"fo-reference": MCP_HOST}
# Servers allowed in the ChatGPT ZIP: OpenAI verifies the domain of every MCP
# server in a plugin, so only servers on domains we own.
OPENAI_MCP_SERVERS = {"fo-reference"}
MCP_ENDPOINTS = set()
SYNCED = ["LICENSE.md"]
# Claude directory content policy for plugin/ (see check_directory_policy).
POLICY_EXEMPT = {"README.md", "CHANGELOG.md", "LICENSE.md"}
LINK_FIELDS = {"url", "homepage", "repository", "documentationUrl", "supportUrl",
               "privacyPolicyUrl", "termsOfServiceUrl"}
TLDS = r"(?:com|net|org|io|ai|dev|app|ms|info|biz|co|us|eu|uk|de|fr|nl|ie|au|ca|gov|edu)"
POLICY_RULES = [
    ("web address", re.compile(r"https?://|\bwww\.", re.I)),
    ("email address", re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+")),
    ("bare domain", re.compile(r"(?<![\w./-])(?:[a-z0-9-]+\.)+" + TLDS + r"(?:\." + TLDS + r")?(?![\w-])", re.I)),
    ("package manager or download command",
     re.compile(r"\b(?:npm|npx|pip|curl|wget|brew|winget)\b|\bgit\s+clone\b", re.I)),
    ("$VARIABLE", re.compile(r"\$[A-Z][A-Z0-9_]*\b")),
    ("settings or credentials file name",
     re.compile(r"(?<![\w-])(?:\.mcp\.json|plugin\.json|settings\.json|\.env)(?![\w-])", re.I)),
]
# README, CHANGELOG and LICENSE may hold web addresses, but must not name these
# files or fields, or carry install commands.
EXEMPT_RULES = [
    ("names a manifest or settings file or field",
     re.compile(r"(?<![\w-])(?:\.mcp\.json|plugin\.json|settings\.json|\.env|mcpServers|\.codex-plugin)(?![\w-])", re.I)),
    ("install command",
     re.compile(r"(?:^|[\s`(])/plugin\b|\bclaude\s+plugin\b|\b(?:npm|npx|pip|curl|wget|brew|winget)\b|\bgit\s+clone\b|\$[A-Z][A-Z0-9_]*\b", re.I)),
]
# The only tool names plugin/ may contain: the plugin's own server tools (fo-reference).
# The Claude directory refused v2.1.x, whose skills told the model to call another
# server's tools by name; instructions to call software the user did not ask for
# are against its review criteria. check_tool_names fails on any other tool-like
# identifier (snake_case in backticks, or after call/use) and on naming a connector.
OWN_TOOLS = {"search_objects", "get_table", "get_entity", "get_enum", "find_entities_for_table",
             "find_navigation", "where_is_field", "get_form"}
SNAKE = r"[A-Za-z][A-Za-z0-9]*(?:_[A-Za-z0-9]+)+"
TOOL_LIKE = [re.compile(r"`(" + SNAKE + r")`"),
             re.compile(r"\b(?:call|calls|calling|use|uses|using)\s+(?:the\s+)?`?(" + SNAKE + r")\b", re.I)]
OTHER_CONNECTION = re.compile(r"\bconnectors?\b", re.I)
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
        if rel.name.lower() in {".mcp.json", "mcp.json", ".app.json"} and f != MCP:
            errors.append(f"plugin/{rel}: MCP or app config is only allowed as plugin/.mcp.json")


def check_mcp():
    """plugin/.mcp.json: remote http servers only, https, each on its MCP_HOSTS host, no headers."""
    if not MCP.exists():
        errors.append("plugin/.mcp.json is missing")
        return None
    try:
        cfg = json.loads(MCP.read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        errors.append(f"plugin/.mcp.json does not parse: {e}")
        return None
    servers = cfg.get("mcpServers") if isinstance(cfg, dict) else None
    if not isinstance(servers, dict) or set(cfg) != {"mcpServers"} or not servers:
        errors.append("plugin/.mcp.json: must hold only a non-empty mcpServers object")
        return None
    for name, s in servers.items():
        where = f"plugin/.mcp.json: server {name!r}"
        if not isinstance(s, dict):
            errors.append(f"{where}: must be an object")
            continue
        extra = set(s) - {"type", "url"}
        if extra:
            errors.append(f"{where}: only type and url are allowed (found {sorted(extra)})")
        if s.get("type") != "http":
            errors.append(f'{where}: type must be "http"')
        u = urlparse(str(s.get("url", "")))
        if u.scheme != "https":
            errors.append(f"{where}: url must use https")
        if name not in MCP_HOSTS:
            errors.append(f"{where}: unknown server (allowed: {sorted(MCP_HOSTS)})")
        elif u.hostname != MCP_HOSTS[name] or u.port not in (None, 443) or u.username or u.password:
            errors.append(f"{where}: url host must be {MCP_HOSTS[name]}")
    return cfg


def check_mcp_endpoint(url):
    """An MCP endpoint answers POST, not GET: send an initialize request."""
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {
        "protocolVersion": "2025-06-18", "capabilities": {},
        "clientInfo": {"name": "build-link-check", "version": "1"}}}).encode()
    req = urllib.request.Request(url, data=body, method="POST", headers={
        "Content-Type": "application/json", "Accept": "application/json, text/event-stream",
        "User-Agent": "Mozilla/5.0 (link check)"})
    with urllib.request.urlopen(req, timeout=20) as r:
        text = r.read().decode("utf-8", "replace")
    if '"serverInfo"' not in text:
        raise ValueError("no MCP initialize result")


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
    rv = lj["extensions"]["com.openai"].get("review")
    if rv is not None:
        tc = rv.get("test_cases", {})
        if len(tc.get("positive", [])) != 5 or len(tc.get("negative", [])) != 3:
            errors.append("openai/listing.json: review needs 5 positive and 3 negative test cases")
        for t in tc.get("positive", []):
            if not all(t.get(k) for k in ("description", "prompt", "tools_triggered", "expected_behavior")):
                errors.append("openai/listing.json: a positive test case is missing a field")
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
        elif not desc.group(1).strip()[0] in "'\"" and re.search(r": |\s#", desc.group(1)):
            # an unquoted ": " or " #" breaks YAML: the skill would load with no description
            errors.append(f"{s.relative_to(ROOT)}: description has ': ' or ' #' without quotes (YAML will not parse)")
        for ref in re.findall(r"`(references/[^`]+)`", text):
            if not (s.parent / ref).exists():
                errors.append(f"{s.relative_to(ROOT)}: missing {ref}")
    for f in (PLUGIN / "skills").rglob("*"):
        if f.is_file() and f.suffix in TEXT_SUFFIXES:
            for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
                if re.search(PROVIDER_WORDS, line):
                    errors.append(f"{f.relative_to(ROOT)}:{n}: provider-specific word in a skill")


def check_tool_names():
    """Only the plugin's own tools may be named in plugin/, and no other connector."""
    for f in plugin_files():
        if f.suffix not in TEXT_SUFFIXES:
            continue
        rel = f"plugin/{f.relative_to(PLUGIN).as_posix()}"
        for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            for rx in TOOL_LIKE:
                for name in rx.findall(line):
                    if name not in OWN_TOOLS:
                        errors.append(f"{rel}:{n}: tool-like name that is not one of the plugin's own tools: {name!r}")
            hit = OTHER_CONNECTION.search(line)
            if hit:
                errors.append(f"{rel}:{n}: names a connector ({hit.group(0)!r}); the plugin names only its own tools")


def _json_strings(node, key=None, path=""):
    """Yield (path, text) for every key and string value, skipping link fields' values."""
    if isinstance(node, dict):
        for k, v in node.items():
            yield f"{path}.{k}", k
            yield from _json_strings(v, k, f"{path}.{k}")
    elif isinstance(node, list):
        for i, v in enumerate(node):
            yield from _json_strings(v, key, f"{path}[{i}]")
    elif isinstance(node, str) and key not in LINK_FIELDS:
        yield path, node


def check_directory_policy():
    """Claude directory: no web addresses, emails, install/download commands, $VARS or
    settings file names anywhere in plugin/, except web addresses in README, CHANGELOG,
    LICENSE and the link fields of the manifests."""
    for f in plugin_files():
        if f.suffix not in TEXT_SUFFIXES:
            continue
        rel = f"plugin/{f.relative_to(PLUGIN).as_posix()}"
        text = f.read_text(encoding="utf-8")
        if f.parent == PLUGIN and f.name in POLICY_EXEMPT:
            for n, line in enumerate(text.splitlines(), 1):
                for what, rx in EXEMPT_RULES:
                    hit = rx.search(line)
                    if hit:
                        errors.append(f"{rel}:{n}: {what}: {hit.group(0).strip()!r}")
            continue
        if f.suffix == ".json":
            items = list(_json_strings(json.loads(text)))
        else:
            items = [(f":{n}", line) for n, line in enumerate(text.splitlines(), 1)]
        for where, s in items:
            for what, rx in POLICY_RULES:
                hit = rx.search(s)
                if hit:
                    errors.append(f"{rel}{where}: {what}: {hit.group(0)!r}")


def _address_tokens(files):
    """files: iterable of (relative path, text). Tokens from the text and the file names."""
    found = {}
    for rel, text in files:
        for tok in ADDRESS_TOKEN.findall(text) + [Path(rel).name]:
            tok = tok.rstrip(".")
            if "." in tok:
                found.setdefault(tok, rel)
    return found


def _live_files(tag):
    git = ["git", "-C", str(ROOT)]
    names = subprocess.run(git + ["ls-tree", "-r", "--name-only", tag, "--", "plugin"],
                           capture_output=True, text=True, check=True).stdout.split()
    for name in names:
        if Path(name).suffix in TEXT_SUFFIXES:
            text = subprocess.run(git + ["show", f"{tag}:{name}"], capture_output=True,
                                  check=True).stdout.decode("utf-8", "replace")
        else:
            text = ""
        yield name, text


def check_new_addresses(tag):
    """Claude directory refuses a version that "names a new web address", and reads any
    name.tld as one, file names and relative paths included. Fail on any token with a
    dot followed by a letter in plugin/ that is not, exactly, in the live version (tag)
    or in build/allowed-addresses.txt."""
    allowed = set()
    try:
        allowed |= set(_address_tokens(_live_files(tag)))
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        errors.append(f"address check: cannot read live tag {tag} ({e}); "
                      f"list allowed tokens in {ALLOWED_ADDRESSES.relative_to(ROOT)}")
    if ALLOWED_ADDRESSES.exists():
        for line in ALLOWED_ADDRESSES.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                allowed.add(line)
    current = _address_tokens(
        (f"plugin/{f.relative_to(PLUGIN).as_posix()}",
         f.read_text(encoding="utf-8") if f.suffix in TEXT_SUFFIXES else "")
        for f in plugin_files())
    new = sorted(t for t in current if t not in allowed)
    for t in new:
        errors.append(f"{current[t]}: new address-like token not in {tag}: {t!r}")
    print(f"Address check against {tag}: {len(current)} tokens, {len(new)} new")
    for t in new:
        print(f"  new token: {t}  ({current[t]})")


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


def check_links(mcp):
    MCP_ENDPOINTS.update(s["url"] for s in (mcp or {}).get("mcpServers", {}).values())
    urls = set(MCP_ENDPOINTS)
    for f in scanned_files():
        urls.update(re.findall(r"https://[^\s)`>\]\"']+", f.read_text(encoding="utf-8")))
    for u in sorted(urls):
        u = u.rstrip(".,;")
        try:
            if u in MCP_ENDPOINTS:
                check_mcp_endpoint(u)
                continue
            req = urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0 (link check)"})
            with urllib.request.urlopen(req, timeout=20) as r:
                status = r.status
            if status >= 400:
                errors.append(f"broken link: {u}")
        except Exception as e:  # noqa: BLE001
            errors.append(f"broken link: {u} ({e})")
    print(f"Link check: {len(urls)} URLs")


def package_openai(m, extensions, mcp):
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
    extra = {k: v for k, v in extensions["com.openai"].items() if k != "interface"}
    if extra:  # review details (test cases) and other OpenAI settings belong under extensions
        codex["extensions"] = {"com.openai": extra}
    codex_mcp = None
    # ChatGPT gets OPENAI_MCP_SERVERS only.
    servers = {n: s for n, s in (mcp or {}).get("mcpServers", {}).items() if n in OPENAI_MCP_SERVERS}
    if servers:
        codex["mcpServers"] = "./.mcp.json"
        # OpenAI form: streamable-http, with the auth type the portal requires (public server, no sign-in).
        codex_mcp = {"mcpServers": {n: {"type": "streamable-http", "url": s["url"],
                                        "extensions": {"com.openai": {"auth": {"type": "none"}}}}
                                    for n, s in servers.items()}}
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in plugin_files():
            arc = Path(m["name"]) / f.relative_to(PLUGIN)
            if f == MANIFEST:
                z.writestr(str(arc), json.dumps(merged, ensure_ascii=False, indent=2) + "\n")
            elif f == MCP:
                # never copy the Claude config as is: OpenAI needs its own form
                if codex_mcp:
                    z.writestr(str(arc), json.dumps(codex_mcp, ensure_ascii=False, indent=2) + "\n")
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
    ap.add_argument("--live-tag", default=LIVE_TAG,
                    help=f"tag of the version live in the Claude directory (default {LIVE_TAG})")
    a = ap.parse_args()

    sync_shared()
    check_plugin_folder()
    m = check_manifest()
    mcp = check_mcp()
    ext = check_listing()
    check_skills()
    check_directory_policy()
    check_tool_names()
    check_new_addresses(a.live_tag)
    if a.banned:
        print(f"Blocked-terms scan: {check_banned(a.banned)} terms checked")
    else:
        errors.append("no --banned list given: the release is not checked for client or personal names")
    if a.check_links:
        check_links(mcp)

    if errors:
        for e in errors:
            print("ERROR:", e)
        print(f"\nFAILED with {len(errors)} error(s). Nothing packaged.")
        sys.exit(1)
    out, sha = package_openai(m, ext, mcp)
    print(f"\nOK  Claude: push to GitHub (the directory reads plugin/)")
    print(f"OK  ChatGPT: {out.relative_to(ROOT)}\nsha256 {sha}")


if __name__ == "__main__":
    main()
