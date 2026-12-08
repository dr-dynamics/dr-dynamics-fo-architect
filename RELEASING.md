# Releasing

One set of skills, one version number, two directories.

## Repository layout

| Path | What it is | Shipped to |
|---|---|---|
| `plugin/` | The plugin: manifest, icon, skills, readme, licence, changelog. Text, JSON and images only. | Claude directory (submitted as the `plugin` subfolder) and the ChatGPT ZIP |
| `openai/listing.json` | OpenAI listing metadata (subtitle, URLs, icon, prompts) | Merged into `plugin.json` inside the ChatGPT ZIP only |
| `.claude-plugin/marketplace.json` | Marketplace for `/plugin marketplace add` | Claude Code installs from GitHub |
| `README.md`, `LICENSE.md` | Single source; the build copies them into `plugin/` | Both |
| `build/` | Build script and icon generator | Never shipped |

## Change and release

1. Edit the skills in `plugin/skills/*/SKILL.md` and their `references/`. Keep the wording provider-neutral inside skills ("the model", "you"); the build blocks provider names there.
2. Bump `version` in `plugin/.claude-plugin/plugin.json` and add a matching entry at the top of `plugin/CHANGELOG.md`.
3. Build and check:
   ```
   claude plugin validate plugin
   python3 build/build.py --banned <private terms list> --check-links
   ```
   The build stops on a blocked term, a broken link, a refused manifest field, a non-text file in `plugin/` or a version mismatch.
4. Commit, tag `vX.Y.Z` and push to GitHub.
5. **Claude directory** (claude.ai/directory/manage): the plugin tracks `main`, subfolder `plugin`. New commits are picked up and scanned; publish the new version from the plugin's page, or turn on auto-publish.
6. **ChatGPT directory** (platform.openai.com/plugins): upload `dist/dr-dynamics-X.Y.Z-chatgpt.zip` as a new version.

## Content rules

- No Microsoft text: link to Microsoft Learn instead of copying it.
- No customer names, people, internal tools or customer-specific facts.
- Standard / extension / ISV / unverified labelling stays in every answer structure.
