# Releasing

One source, one version, one package for both directories.

## Change and release

1. Edit the skills (`skills/*/SKILL.md` and their `references/`). Keep the wording provider-neutral inside `skills/` ("the model", "you"); the build blocks provider names there.
2. Bump `version` in `.claude-plugin/plugin.json` and add a matching entry at the top of `CHANGELOG.md`.
3. Build and check:
   ```
   claude plugin validate .
   python3 build/build.py --banned <private terms list> --check-links
   ```
   The build stops if a blocked term, a broken link or a version mismatch is found. Nothing is packaged until it passes.
4. Commit, tag `vX.Y.Z` and push to GitHub.
5. **Claude directory**: at claude.ai/directory/manage, submit the new version from the GitHub repository (or turn on auto-publish after the first approval).
6. **ChatGPT directory**: at platform.openai.com/plugins, upload `dist/dr-dynamics-fo-architect-X.Y.Z.zip` as a new version of the skills-only plugin.

Both directories review each version. Approval times differ, so the two listings can be a few days apart.

## Content rules

- No Microsoft text: link to Microsoft Learn instead of copying it.
- No customer names, people, internal tools or customer-specific facts.
- Standard / extension / ISV / unverified labelling stays in every answer structure.
