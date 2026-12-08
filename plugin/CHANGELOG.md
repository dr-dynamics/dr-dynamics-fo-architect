# Changelog

## 1.2.1 — 2026-12-08

- Directory listing links in plugin.json: homepage (plugin page), documentation, support, privacy policy and terms of service.

## 1.2.0 — 2026-12-08

- Repository restructured for the Claude directory: the plugin now lives in `plugin/` (text, JSON and images only); OpenAI listing metadata moved to `openai/listing.json` and merged into the ChatGPT ZIP at build time. No change to the skills.

## 1.1.3 — 2026-12-08

- OpenAI listing metadata in plugin.json (`extensions.com.openai.interface`): subtitle, long description, category, website, support, privacy and terms URLs, icon, default prompts.

## 1.1.2 — 2026-12-08

- Display name shortened to "Dr Dynamics F&O Architect" (OpenAI limit: 30 characters).

## 1.1.1 — 2026-12-08

- Answers start with the content, not by naming the skill in use.
- No country assumptions for law, tax, data protection, holidays or localisation: use the user's country, ask, or state the assumption.
- AX 2012 upgrade route: first data upgrade in a cloud-hosted or VHD development environment (not UDE).

## 1.1.0 — 2026-12-08

- **Breaking:** plugin renamed to `dr-dynamics`; skills renamed to `architect`, `review`, `sql` (commands `/dr-dynamics:architect` etc.). A 1.0.0 install stops loading under its old name and must be uninstalled before the new name is installed; see Upgrading from 1.0.0 in README.md.
- `architect`: answers end with a short Sources list of Microsoft Learn pages; check Learn before marking a fact Unverified; flag approach-changing questions up front.
- Data migration playbook: upgrade vs migration decision, sandbox-to-production database copy for the final load, performance levers, personal data in staging.
- Cutover playbook: where the final load runs.

## 1.0.0 — 2026-12-08

- Internal test build, replacing the "Dr Dynamics – D365 F&O Architect" custom GPT.
- Skills: `fo-architect`, `fo-solution-review`, `fo-sql`.
- One package for the Claude and ChatGPT plugin directories.
