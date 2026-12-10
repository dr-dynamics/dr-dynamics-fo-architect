# Releasing

One set of skills, one version number, two directories.

## Repository layout

| Path | What it is | Shipped to |
|---|---|---|
| `plugin/` | The plugin: manifest, icon, skills, readme, licence, changelog. Text, JSON and images only. | Claude directory (submitted as the `plugin` subfolder) and the ChatGPT ZIP |
| `openai/listing.json` | OpenAI listing metadata (subtitle, URLs, icon, prompts) | Merged into `plugin.json` inside the ChatGPT ZIP only |
| `.claude-plugin/marketplace.json` | Marketplace for `/plugin marketplace add` | Claude Code installs from GitHub |
| `README.md` | Full guide, including install steps. Not copied into `plugin/`: `plugin/README.md` is a short description of its own, with no install steps | GitHub |
| `LICENSE.md` | Single source; the build copies it into `plugin/` | Both |
| `build/` | Build script and icon generator | Never shipped |

## Change and release

1. Edit the skills in `plugin/skills/*/SKILL.md` and their `references/`. Keep the wording provider-neutral inside skills ("the model", "you"); the build blocks provider names there.
2. Bump `version` in `plugin/.claude-plugin/plugin.json` and add a matching entry at the top of `plugin/CHANGELOG.md`.
3. Build and check:
   ```
   claude plugin validate plugin --strict
   python3 build/build.py --banned <private terms list> --check-links
   ```
   The build stops on a blocked term, a broken link, a refused manifest field, a non-text file in `plugin/`, a version mismatch, or a Claude directory content-policy hit (see below).
4. Commit, tag `vX.Y.Z` and push to GitHub.
5. **Claude directory** (claude.ai/directory/manage): the plugin tracks `main`, subfolder `plugin`. New commits are picked up and scanned; publish the new version from the plugin's page, or turn on auto-publish.
6. **ChatGPT directory** (platform.openai.com/plugins): upload `dist/dr-dynamics-X.Y.Z-chatgpt.zip` as a new version.

## Content rules

- No Microsoft text: link to Microsoft Learn instead of copying it.
- No customer names, people, internal tools or customer-specific facts.
- Standard / extension / ISV / unverified labelling stays in every answer structure.
- Claude directory policy, enforced by the build for everything in `plugin/`: no web addresses or bare domains, email addresses, install or download commands (package manager names, `git clone`), `$UPPERCASE` variables, or names of settings and credentials files. Exceptions: web addresses may appear in `plugin/README.md`, `plugin/CHANGELOG.md`, `plugin/LICENSE.md` and the link fields of the plugin manifest and MCP config; those three files must still not name the manifest or MCP config files or fields, or carry install commands. Skills cite Microsoft Learn pages by exact title and the model finds the link at answer time.
