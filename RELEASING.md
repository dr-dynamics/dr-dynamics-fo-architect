# Releasing

One set of skills, one version number, three targets: the Claude directory, the ChatGPT directory and Microsoft 365 Copilot.

## Repository layout

| Path | What it is | Shipped to |
|---|---|---|
| `plugin/` | The plugin: manifest, icon, skills, readme, licence, changelog. Text, JSON and images only. | Claude directory (submitted as the `plugin` subfolder), the ChatGPT ZIP, and the skills in the Copilot ZIP |
| `openai/listing.json` | OpenAI listing metadata (name, subtitle, long description, URLs, icon, at most 3 starter prompts of 128 characters, 5 positive and 3 negative test cases) | Merged into `plugin.json` inside the ChatGPT ZIP only |
| `.claude-plugin/marketplace.json` | Marketplace for `/plugin marketplace add` | Claude Code installs from GitHub |
| `README.md` | Full guide, including install steps. Not copied into `plugin/`: `plugin/README.md` is a short description of its own, with no install steps | GitHub |
| `LICENSE.md` | Single source; the build copies it into `plugin/` | Both |
| `copilot/` | Microsoft 365 Copilot declarative agent source: `agent.json` (name, descriptions, disclaimer, conversation starters, MCP action, WebSearch limited to Microsoft Learn), `instructions.md`, `app-id.txt` (the app id: never change it; the store and client tenants identify the agent by it), `color.png` and `outline.png` (`build/make_icon.py --copilot`). `copilot/store/`: the Agent Store submission pack (`listing.md`, `test-notes.md`, `admin-install.md`, `screenshots/`) | The Copilot ZIP only; `store/` goes to Partner Center and client admins, never into a ZIP |
| `build/` | Build script, icon generator and `package.json` (local dev tools: Agents Toolkit CLI) | Never shipped |

## Change and release

1. Edit the skills in `plugin/skills/*/SKILL.md` and their `references/`. Keep the wording provider-neutral inside skills ("the model", "you"); the build blocks provider names there.
2. Bump `version` in `plugin/.claude-plugin/plugin.json` and add a matching entry at the top of `plugin/CHANGELOG.md`.
3. Build and check:
   ```
   claude plugin validate plugin --strict
   python3 build/build.py --banned <private terms list> --check-links --validate-schemas
   ```
   The build stops on a blocked term, a broken link, a refused manifest field, a non-text file in `plugin/`, a version mismatch, or a Claude directory content-policy hit (see below). For the Copilot target it also stops on a Microsoft limit (name 100, description 1,000, instructions 8,000 characters, 3 to 12 conversation starters, up to 8 skills, skill instructions under 20,000 characters, folder depth 3, 350 skill files), an Agent Store text rule (no web addresses or bare domains, emojis, hidden characters or instructional phrases, such as "when the user says", in the names, descriptions, instructions, starters or plugin descriptions; only the long description may hold web addresses, for the get started and help links; no "free" or "app" in the short descriptions, except in "finance and operations apps"; long description at most 500 words; the short description not repeated in the long one; the long description in `copilot/store/listing.md` must equal the manifest's, byte for byte), wrong icon sizes, or a schema error (`--validate-schemas` needs the `jsonschema` package and checks against Microsoft's published schemas). `--target chatgpt` or `--target copilot` builds one ZIP only.
   Optional, for the Copilot ZIP: `cd build && npm install && npx atk validate --package-file ../dist/dr-dynamics-X.Y.Z-copilot.zip`. This sends the ZIP to Microsoft's validation service.
4. Commit, tag `vX.Y.Z` and push to GitHub.
5. **Claude directory** (claude.ai/directory/manage): the directory compares `plugin/` with the version that is live there and refuses a new web address, host name or file name. The build does the same against `LIVE_TAG` in `build/build.py`: move that tag when a new version is live. Then the plugin tracks `main`, subfolder `plugin`. New commits are picked up and scanned; publish the new version from the plugin's page, or turn on auto-publish.
6. **ChatGPT directory** (platform.openai.com/plugins): upload `dist/dr-dynamics-X.Y.Z-chatgpt.zip` as a new version.
7. **Microsoft 365 Copilot**: `dist/dr-dynamics-X.Y.Z-copilot.zip` is the app package (app manifest, declarative agent, MCP plugin manifest with dynamic tool discovery, two icons, the skills). Where it goes:
   - **Own tenant (testing)**: sideload with `npx atk install --file-path ../dist/dr-dynamics-X.Y.Z-copilot.zip` from `build/` after `npx atk auth login m365`. Needs custom app upload enabled for the account and Copilot access in the tenant.
   - **Client tenant**: give the ZIP to the client's admin to upload to their organisation catalog (Microsoft 365 admin center, Agents, or Teams admin center, Manage apps).
   - **Microsoft 365 Agent Store**: submit the same ZIP through Partner Center (Marketplace offers > Microsoft 365 and Copilot > Apps and agents for Microsoft 365 and Copilot), with the listing, captions and screenshots in `copilot/store/listing.md` and the notes for certification in `copilot/store/test-notes.md`. Keep the app id; bump `version` for every change once the offer is live. The manifest has no `name.full`: it is optional, and Microsoft wants it to differ from `name.short`. The short and long descriptions live in `copilot/agent.json` (`shortDescription`, `longDescription`) and must be copied into `listing.md` when they change. The blocked-terms scan also covers `copilot/store/`.

## Content rules

- No Microsoft text: link to Microsoft Learn instead of copying it.
- No customer names, people, internal tools or customer-specific facts.
- Standard / extension / ISV / unverified labelling stays in answers about design, reviews, development and SQL. Answers about error messages, fields, forms and menu paths have no such labels, except unverified for a name or path that could not be checked. The rule is in `copilot/instructions.md` and in the architect skill; change both together.
- Claude directory policy, enforced by the build for everything in `plugin/`: no web addresses or bare domains, email addresses, install or download commands (package manager names, `git clone`), `$UPPERCASE` variables, or names of settings and credentials files. Exceptions: web addresses may appear in `plugin/README.md`, `plugin/CHANGELOG.md`, `plugin/LICENSE.md` and the link fields of the plugin manifest and MCP config; those three files must still not name the manifest or MCP config files or fields, or carry install commands. Skills cite Microsoft Learn pages by exact title and the model finds the link at answer time.
