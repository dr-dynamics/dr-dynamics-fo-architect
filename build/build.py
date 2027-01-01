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
  copilot/                Microsoft 365 Copilot declarative agent source: agent.json
                          (listing texts, starters, MCP action), instructions.md,
                          app-id.txt (the app id; never change it), color.png and
                          outline.png (build/make_icon.py --copilot). Written to
                          dist/copilot/ with copies of plugin/skills/ and zipped as
                          dist/<name>-<version>-copilot.zip.
  build/                  this script and the icon generator (never shipped).

Usage (from the repository root):
    python3 build/build.py --banned <private terms list> [--check-links]
        [--target all|chatgpt|copilot] [--validate-schemas]

--validate-schemas downloads Microsoft's published JSON schemas for the Copilot
manifests and validates dist/copilot/ against them (needs the jsonschema package).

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
LIVE_TAG = "v2.2.1"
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
COPILOT_BUILT = []    # non-empty once dist/copilot/ is written in this run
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

COPILOT = ROOT / "copilot"
COPILOT_DIST = ROOT / "dist" / "copilot"
APP_MANIFEST_VERSION = "1.31"
DA_VERSION = "v1.9"
PLUGIN_SCHEMA_VERSION = "v2.4"
COPILOT_SCHEMAS = {
    "manifest.json": f"https://developer.microsoft.com/json-schemas/teams/v{APP_MANIFEST_VERSION}/MicrosoftTeams.schema.json",
    "declarativeAgent.json": f"https://developer.microsoft.com/json-schemas/copilot/declarative-agent/{DA_VERSION}/schema.json",
    "ai-plugin.json": f"https://developer.microsoft.com/json-schemas/copilot/plugin/{PLUGIN_SCHEMA_VERSION}/schema.json",
}
COPILOT_ICONS = {"color.png": (192, 192), "outline.png": (32, 32)}
# Agent Store: no URLs, emojis, hidden characters or instructional phrases in the
# texts that can steer the model (description, instructions, starters, plugin descriptions).
STORE_PHRASES = re.compile(r"\b(ignore|delete|reset|new instructions|answer in bold|do not print"
                           r"|(?:if|when|whenever) (?:the |a )?users? (?:says?|asks?|types?|writes?|wants?|tells?))\b", re.I)
# Short descriptions: no "free", and no "app" except in the product name.
SHORT_WORDS = re.compile(r"\bfree\b|(?<!finance and operations )\bapps?\b", re.I)
HIDDEN_OR_EMOJI = re.compile("[\u00ad\u200b-\u200f\u202a-\u202e\u2060-\u2064\ufeff\U0001F000-\U0001FFFF\u2600-\u27bf\u2b00-\u2bff\ufe0f]")
# web addresses, including bare domains such as example.co.uk
WEB_ADDRESS = re.compile(r"https?://|\bwww\.|\b[a-z0-9-]+(?:\.[a-z0-9-]+)*\.(?:com|net|org|io|ai|dev|app|uk|eu|microsoft)\b", re.I)
STORE_LISTING = COPILOT / "store" / "listing.md"
LONG_DESCRIPTION_WORDS = 500   # Teams Store long description, Must fix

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
    if SHORT_WORDS.search(iface.get("shortDescription", "")):
        errors.append("openai/listing.json: shortDescription has the word free or app")
    if len(iface.get("defaultPrompt", [])) > 3:
        errors.append("openai/listing.json: more than 3 defaultPrompt entries")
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
    # the Copilot build output, when it was written in this run
    files += [f for f in sorted(COPILOT_DIST.rglob("*")) if f.is_file() and f.suffix in TEXT_SUFFIXES] \
        if COPILOT_BUILT else []
    # the Agent Store submission pack (listing, test notes, admin note)
    files += sorted((COPILOT / "store").glob("*.md"))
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
        urls.update(re.findall(r"https://[^\s)`>\]\"'\\]+", f.read_text(encoding="utf-8")))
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


def _png_size(path):
    head = path.read_bytes()[:24]
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    return int.from_bytes(head[16:20], "big"), int.from_bytes(head[20:24], "big")


def _skill_frontmatter(text):
    fm = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not fm:
        return None, text
    return fm.group(1), text[fm.end():]


def build_copilot(m):
    """Write dist/copilot/: app manifest, declarative agent, MCP plugin manifest,
    icons and copies of the skills. Skills are copied unchanged."""
    try:
        src = json.loads((COPILOT / "agent.json").read_text(encoding="utf-8"))
        instructions = (COPILOT / "instructions.md").read_text(encoding="utf-8").strip()
        app_id = (COPILOT / "app-id.txt").read_text(encoding="utf-8").strip()
    except Exception as e:  # noqa: BLE001
        errors.append(f"copilot/: cannot read the agent source: {e}")
        return None
    if not re.fullmatch(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", app_id):
        errors.append("copilot/app-id.txt: must hold one lower-case GUID")
    if COPILOT_DIST.exists():
        shutil.rmtree(COPILOT_DIST)
    COPILOT_DIST.mkdir(parents=True)
    name, act = src["name"], src["action"]

    manifest = {
        "$schema": COPILOT_SCHEMAS["manifest.json"],
        "manifestVersion": APP_MANIFEST_VERSION,
        "version": m["version"],
        "id": app_id,
        "developer": {"name": src["developerName"], "websiteUrl": src["websiteUrl"],
                      "privacyUrl": src["privacyUrl"], "termsOfUseUrl": src["termsOfUseUrl"]},
        "icons": {"color": "color.png", "outline": "outline.png"},
        # no "full": it is optional, and the schema reference says it must differ from "short"
        "name": {"short": name},
        # full = the Partner Center long description, word for word (Store rule)
        "description": {"short": src["shortDescription"], "full": src.get("longDescription", src["description"])},
        "accentColor": src["accentColor"],
        "copilotAgents": {"declarativeAgents": [{"id": "declarativeAgent", "file": "declarativeAgent.json"}]},
    }
    agent = {
        "$schema": COPILOT_SCHEMAS["declarativeAgent.json"],
        "version": DA_VERSION,
        "name": name,
        "description": src["description"],
        "instructions": instructions,
        "disclaimer": {"text": src["disclaimer"]},
        "conversation_starters": src["conversationStarters"],
        "actions": [{"id": act["id"], "file": "ai-plugin.json"}],
        "agent_skills": [{"folder": f"skills/{s}"} for s in src["skills"]],
    }
    if src.get("webSearchSites"):
        agent["capabilities"] = [{"name": "WebSearch", "sites": [{"url": u} for u in src["webSearchSites"]]}]
    plugin = {
        "$schema": COPILOT_SCHEMAS["ai-plugin.json"],
        "schema_version": PLUGIN_SCHEMA_VERSION,
        "name_for_human": name,
        "namespace": act["namespace"],
        "description_for_human": act["descriptionForHuman"],
        "description_for_model": act["descriptionForModel"],
        "privacy_policy_url": src["privacyUrl"],
        "legal_info_url": src["termsOfUseUrl"],
        # dynamic tool discovery: no pinned functions, every server tool resolved at runtime
        "functions": [],
        "runtimes": [{"type": "RemoteMCPServer", "auth": {"type": "None"},
                      "spec": {"url": act["url"]}, "run_for_functions": ["*"]}],
    }
    for fname, doc in (("manifest.json", manifest), ("declarativeAgent.json", agent), ("ai-plugin.json", plugin)):
        (COPILOT_DIST / fname).write_text(json.dumps(doc, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    for icon in COPILOT_ICONS:
        shutil.copyfile(COPILOT / icon, COPILOT_DIST / icon)
    for s in src["skills"]:
        shutil.copytree(PLUGIN / "skills" / s, COPILOT_DIST / "skills" / s)
    COPILOT_BUILT.append(True)
    return {"manifest": manifest, "agent": agent, "plugin": plugin, "src": src}


def check_copilot(m, built):
    """Microsoft limits for the declarative agent, app manifest, plugin manifest and skills,
    plus the Agent Store text rules. Prints the character counts."""
    if not built:
        return
    man, agent, plugin, src = built["manifest"], built["agent"], built["plugin"], built["src"]
    where = "dist/copilot"

    def limit(label, text, n, minimum=1):
        size = len(text)
        print(f"  {label}: {size} / {n}")
        if size > n or len(text.strip()) < minimum:
            errors.append(f"{where}: {label} is {size} characters (limit {n})")

    print("Copilot limits:")
    limit("agent name", agent["name"], 100)
    limit("agent description", agent["description"], 1000)
    limit("agent instructions", agent["instructions"], 8000)
    if len(agent["instructions"]) > 3000:
        print("  note: instructions are over the 3,000-character target")
    limit("disclaimer", agent["disclaimer"]["text"], 500)
    limit("app name (short)", man["name"]["short"], 30)
    limit("app description (short)", man["description"]["short"], 80)
    limit("app description (full)", man["description"]["full"], 4000)
    limit("developer name", man["developer"]["name"], 32)
    limit("plugin description_for_human", plugin["description_for_human"], 100)
    limit("plugin description_for_model", plugin["description_for_model"], 2048)
    starters = agent["conversation_starters"]
    print(f"  conversation starters: {len(starters)} / 12")
    if not 3 <= len(starters) <= 12:
        errors.append(f"{where}: needs 3 to 12 conversation starters (has {len(starters)})")
    if len({s.get('title') for s in starters}) != len(starters):
        errors.append(f"{where}: conversation starter titles must be unique")
    print(f"  agent skills: {len(agent['agent_skills'])} / 8")
    if len(agent["agent_skills"]) > 8:
        errors.append(f"{where}: more than 8 agent skills")
    if not (man["name"]["short"] == agent["name"] == plugin["name_for_human"]):
        errors.append(f"{where}: app name, agent name and plugin name_for_human must be identical")
    if man["version"] != m["version"]:
        errors.append(f"{where}: manifest version {man['version']} does not match plugin.json {m['version']}")

    # Agent Store text rules
    steer = [("agent name", agent["name"]), ("app name", man["name"]["short"]),
             ("agent description", agent["description"]), ("agent instructions", agent["instructions"]),
             ("app description (short)", man["description"]["short"]),
             ("app description (full)", man["description"]["full"]),
             ("plugin description_for_human", plugin["description_for_human"]),
             ("plugin description_for_model", plugin["description_for_model"]),
             ("disclaimer", agent["disclaimer"]["text"])]
    steer += [(f"starter {i + 1}", f"{s.get('title', '')} {s['text']}") for i, s in enumerate(starters)]
    for label, text in steer:
        for what, rx in (("web address", WEB_ADDRESS if label != "app description (full)" else None),
                         ("instructional phrase", STORE_PHRASES),
                         ("emoji or hidden character", HIDDEN_OR_EMOJI)):
            # the full description may hold the get started and help links (Teams Store rule)
            hit = rx and rx.search(text)
            if hit:
                errors.append(f"{where}: {label}: {what} not allowed by the Agent Store: {hit.group(0)!a}")

    # Store listing: the manifest descriptions must match Partner Center word for word
    short, full = man["description"]["short"], man["description"]["full"]
    if SHORT_WORDS.search(short):
        errors.append(f"{where}: app description (short) has the word free or app")
    words = len(full.split())
    print(f"  app description (full): {words} / {LONG_DESCRIPTION_WORDS} words")
    if words > LONG_DESCRIPTION_WORDS:
        errors.append(f"{where}: app description (full) is {words} words (Store limit {LONG_DESCRIPTION_WORDS})")
    if short.strip() == full.strip() or short.strip() in full:
        errors.append(f"{where}: the short description must differ from, and not be repeated in, the full description")
    if STORE_LISTING.exists():
        listing = STORE_LISTING.read_text(encoding="utf-8").replace("\r\n", "\n")
        if short not in listing:
            errors.append(f"{STORE_LISTING.relative_to(ROOT).as_posix()}: does not contain the manifest short description word for word")
        block = re.search(r"^```text\n(.*?)\n```$", listing, re.M | re.S)
        same = bool(block) and block.group(1).encode("utf-8") == full.encode("utf-8")
        print(f"  app description (full) equals listing.md, byte for byte: {same}")
        if not same:
            errors.append(f"{STORE_LISTING.relative_to(ROOT).as_posix()}: the long description is not the manifest text, byte for byte")
    else:
        errors.append(f"{STORE_LISTING.relative_to(ROOT).as_posix()}: missing (the Partner Center listing pack)")

    # files: only text files and the two icons; skill host limits
    files = sorted(f for f in COPILOT_DIST.rglob("*") if f.is_file())
    for f in files:
        rel = f.relative_to(COPILOT_DIST).as_posix()
        if f.suffix.lower() == ".png":
            if rel not in COPILOT_ICONS:
                errors.append(f"{where}/{rel}: only color.png and outline.png may be images")
            elif _png_size(f) != COPILOT_ICONS[rel]:
                errors.append(f"{where}/{rel}: must be {COPILOT_ICONS[rel][0]}x{COPILOT_ICONS[rel][1]} PNG (is {_png_size(f)})")
        elif f.suffix not in {".md", ".json"}:
            errors.append(f"{where}/{rel}: not a text file this package may hold")
    skill_files = [f for f in files if f.relative_to(COPILOT_DIST).parts[0] == "skills"]
    print(f"  skill files: {len(skill_files)} / 350")
    if len(skill_files) > 350:
        errors.append(f"{where}: more than 350 files across the skills")
    for f in skill_files:
        depth = len(f.relative_to(COPILOT_DIST / "skills").parts) - 1   # folders inside skills/
        if depth > 3:
            errors.append(f"{where}/{f.relative_to(COPILOT_DIST).as_posix()}: folder depth over 3")
    for s in agent["agent_skills"]:
        skill = COPILOT_DIST / s["folder"] / "SKILL.md"
        if not skill.exists():
            errors.append(f"{where}/{s['folder']}: SKILL.md missing")
            continue
        fm, body = _skill_frontmatter(skill.read_text(encoding="utf-8"))
        nm = re.search(r"^name:\s*(.+)$", fm or "", re.M)
        if not nm or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", nm.group(1).strip()) or len(nm.group(1).strip()) > 64 \
                or nm.group(1).strip() != Path(s["folder"]).name:
            errors.append(f"{where}/{s['folder']}/SKILL.md: name must be lower-case, hyphenated, at most 64 and equal the folder")
        print(f"  skill {Path(s['folder']).name} instructions: {len(body)} / 20000")
        if len(body) >= 20000:
            errors.append(f"{where}/{s['folder']}/SKILL.md: instructions must be under 20,000 characters")
    for ref in [a["file"] for a in agent["actions"]] + list(man["icons"].values()) \
            + [d["file"] for d in man["copilotAgents"]["declarativeAgents"]]:
        if not (COPILOT_DIST / ref).exists():
            errors.append(f"{where}: referenced file {ref} is missing")
    host = urlparse(plugin["runtimes"][0]["spec"]["url"])
    if host.scheme != "https" or host.hostname != MCP_HOST:
        errors.append(f"{where}/ai-plugin.json: MCP url must be https on {MCP_HOST}")


def validate_copilot_schemas():
    """Validate dist/copilot/ JSON files against Microsoft's published schemas."""
    try:
        import jsonschema
    except ImportError:
        errors.append("--validate-schemas needs the jsonschema package")
        return
    for fname, url in COPILOT_SCHEMAS.items():
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (schema check)"})
            with urllib.request.urlopen(req, timeout=30) as r:
                schema = json.loads(r.read().decode("utf-8-sig"))
        except Exception as e:  # noqa: BLE001
            errors.append(f"schema {url}: cannot download ({e})")
            continue
        doc = json.loads((COPILOT_DIST / fname).read_text(encoding="utf-8"))
        cls = jsonschema.validators.validator_for(schema)
        found = sorted(cls(schema).iter_errors(doc), key=lambda e: list(e.path))
        for e in found:
            errors.append(f"dist/copilot/{fname}: schema: {'/'.join(map(str, e.path)) or '(root)'}: {e.message[:300]}")
        print(f"Schema check {fname} against {url.split('json-schemas/')[1]}: {len(found)} error(s)")


def package_copilot(m):
    out = ROOT / "dist" / f"{m['name']}-{m['version']}-copilot.zip"
    files = sorted(f for f in COPILOT_DIST.rglob("*") if f.is_file())
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in files:   # manifest.json and the icons at the ZIP root
            # fixed timestamp: the same sources give the same ZIP and sha256
            info = zipfile.ZipInfo(f.relative_to(COPILOT_DIST).as_posix(), (1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, f.read_bytes())
    if out.stat().st_size > 10 * 1024 * 1024:
        print("WARNING: the Copilot package is over 10 MB")
    return out, hashlib.sha256(out.read_bytes()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--banned", help="private list of terms that must never appear")
    ap.add_argument("--check-links", action="store_true")
    ap.add_argument("--live-tag", default=LIVE_TAG,
                    help=f"tag of the version live in the Claude directory (default {LIVE_TAG})")
    ap.add_argument("--target", choices=["all", "chatgpt", "copilot"], default="all",
                    help="which ZIPs to build (the plugin checks always run)")
    ap.add_argument("--validate-schemas", action="store_true",
                    help="validate dist/copilot/ against Microsoft's published JSON schemas")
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
    copilot = None
    if a.target in ("all", "copilot") and m:
        copilot = build_copilot(m)
        check_copilot(m, copilot)
        if a.validate_schemas and copilot:
            validate_copilot_schemas()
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
    print(f"\nOK  Claude: push to GitHub (the directory reads plugin/)")
    if a.target in ("all", "chatgpt"):
        out, sha = package_openai(m, ext, mcp)
        print(f"OK  ChatGPT: {out.relative_to(ROOT)}\nsha256 {sha}")
    if copilot:
        out, sha = package_copilot(m)
        print(f"OK  Copilot: {out.relative_to(ROOT)}\nsha256 {sha}")


if __name__ == "__main__":
    main()
