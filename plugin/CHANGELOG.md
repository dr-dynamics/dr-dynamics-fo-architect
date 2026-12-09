# Changelog

## 2.0.0 — 2026-12-09

- **Live reference lookups.** The plugin now bundles a remote MCP server, `fo-reference` (`https://mcp.drdynamics.co.uk/mcp`), with read-only lookups in the public F&O Data Reference: `search_objects`, `get_table`, `get_entity`, `get_enum`, `find_entities_for_table`. It covers standard Microsoft objects only, at the version each result states (currently 10.0.49).
- `architect` and `sql`: new "Live reference lookups" section. Look up tables, fields, data entities and enum values before naming them and cite the reference page; "not found" means not in the standard reference (may be custom, ISV or misspelt; closest names offered); null keys mean "not in the reference data", never "no keys". Without the tools, names stay marked Unverified.
- `sql`: look up table fields before writing a query and take enum integers from `get_enum`; say so where a value has no integer.
- `architect`: description now also covers checking F&O objects (is a table, field, entity or enum value standard; which entity loads a table; its keys and fields), so those questions load the skill. A field missing from a table that is found is reported as not found, with the closest field names from that table.
- `sql`: system fields (RECID, DATAAREAID, CREATEDDATETIME and similar) may be missing from the reference field list; their absence is reported as unconfirmed, with a probe query.
- `review`: no change.
- ChatGPT ZIP: includes `.mcp.json`, referenced from `.codex-plugin/plugin.json` as `mcpServers`.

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
