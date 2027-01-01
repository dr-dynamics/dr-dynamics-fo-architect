# Changelog

## 2.3.0 — 2027-01-01

- **New name.** The assistant is now called Dr Dynamics F&O Assistant (before: Dr Dynamics F&O Architect). The plugin name `dr-dynamics` and the skills `architect`, `review` and `sql` keep their names, so an installed plugin updates as usual.
- **Error messages.** The plugin's server now also explains error messages of the standard application (F&O Troubleshooter by Dr Dynamics), with four more tools: find an error message, get its causes, checks and solution, see which messages a standard class, table or form can raise, and send feedback. The first three only read. The feedback tool sends a text only after the user has seen it and agreed.
- New descriptions and example prompts, first for the people who use the system every day, then for consultants, administrators and developers.
- `architect`: answers about error messages, fields, forms and menu paths no longer carry labels such as Standard. Answers about design, reviews, development and SQL keep them, and a name or path that could not be checked is still marked Unverified.
- `sql`: the guide now states the signs of vendor and customer transactions. They are the same as in the general ledger, so a reconciliation takes the subledger amount minus the ledger amount, never the sum.
- `sql`: one sentence about the restricted query tool mode reworded. No change to behaviour.

## 2.2.1 — 2026-12-18

- Navigation, SQL improvements and rename as in 2.2.0; the Success by Design / process catalog map is held back for now.

## 2.2.0 — 2026-12-15

- **Navigation tools.** The Dr Dynamics F&O Reference now also says where things are in the client, with three more lookups: find the menu path to a page or menu item, find where a table field is shown (form, tab and group), and get a form's outline. `architect`, `review` and `sql` give numbered click steps from the primary menu path, mention other menus that open the same page in one line, add "Open a record" when the path goes through a list page, give the tab and group for fields, and always add the note that the path is standard at the stated version and that features, configuration keys, security roles, personalisation and customisations can change what you see. When the lookups return nothing, the skills say so and do not invent a path.
- **Microsoft Learn guidance back to the 2.0.0 style.** The skills no longer name tools or connections other than the plugin's own. When the answer depends on current product facts and the model can browse, it checks current Microsoft Learn first and says that the answer came from there.
- **SQL skill.** A T-SQL traps section (no aggregate over a subquery, NOT EXISTS instead of NOT IN, totals inflated by one-to-many joins, GROUP BY repeating the SELECT expression). A restricted query tool mode for tools with limits: no comments, one statement per query, no variables, temp tables or GO, dates as text, no NULLs in the output, several queries in one file each runnable on its own. Production stated plainly: no direct SQL access; read-only SELECT through a sanctioned in-application tool or on a copy; never DML against production. Join notes for attachments (company from the reference company field, table ids resolved per environment from the SQL dictionary) and other shared tables. Names are verified with the reference lookups before any SQL is written; objects not found may be ISV, partner or custom, and the skill asks for the user's own schema export instead of guessing.
- **Rename.** The F&O Data Reference is now called the Dr Dynamics F&O Reference, in the skills, readme, changelog and listings.

## 2.1.3 — 2026-12-14

- The review and SQL skills now refer to the Success by Design and business process catalog map in words (the map in the architect skill's Microsoft sources reference) instead of by path; no change to behaviour.

## 2.1.2 — 2026-12-11

- The Success by Design and business process catalog map now sits inside the architect skill's Microsoft sources reference as its own section, instead of a separate file; no change to its content or to how the skills use it.

## 2.1.1 — 2026-12-11

- Microsoft Learn server removed from the plugin; its only connection is again the Dr Dynamics F&O Reference.

## 2.1.0 — 2026-12-11

- **Microsoft Learn.** The plugin also connected to Microsoft's public Microsoft Learn documentation server (removed again in 2.1.1). The skills read the current Learn page before stating product or methodology facts, and cite it.
- **Map of Success by Design and the business process catalog** (in the architect skill, our own words, titles and IDs only): the five Success by Design phases and three review types, each implementation guide chapter with its Learn page title and search keywords, and the catalog's end-to-end scenarios with their catalog IDs and Learn page titles. No Microsoft text is included; the content comes live from Learn.
- `architect`: new section on Success by Design and the business process catalog. Methodology questions go to the matching Success by Design page; scope, fit-gap and process questions go to the matching end-to-end scenario page, quoting the catalog ID shown there.
- `review` and `sql`: use the same map; reviews name the end-to-end scenario and catalog ID for scope findings.
- Lifecycle phases renamed to match current Microsoft Learn: Discover, Initiate, Implement, Prepare, Operate. The solution blueprint review starts in Discover.
- ChatGPT package: unchanged connections (Dr Dynamics F&O Reference only).

## 2.0.0 — 2026-12-10

- **Live reference lookups.** The plugin now connects to a remote, read-only lookup service for the public Dr Dynamics F&O Reference, with five lookups: search objects, get a table, get a data entity, get an enum, and find the data entities for a table. It covers standard Microsoft objects only, at the version each result states (currently 10.0.49).
- `architect` and `sql`: new "Live reference lookups" section. Look up tables, fields, data entities and enum values before naming them and cite the reference page; "not found" means not in the standard reference (may be custom, ISV or misspelt; closest names offered); null keys mean "not in the reference data", never "no keys". Without the lookups, names stay marked Unverified.
- `sql`: look up table fields before writing a query and take enum integers from the enum lookup; say so where a value has no integer.
- `architect`: description now also covers checking F&O objects (is a table, field, entity or enum value standard; which entity loads a table; its keys and fields), so those questions load the skill. A field missing from a table that is found is reported as not found, with the closest field names from that table.
- `sql`: system fields (RECID, DATAAREAID, CREATEDDATETIME and similar) may be missing from the reference field list; their absence is reported as unconfirmed, with a probe query.
- Skills and references no longer contain web addresses. Microsoft Learn sources are listed by their exact page titles; the model searches Microsoft Learn for the title and cites the link it finds.
- The plugin readme is now a short description of the plugin, its skills, the lookups and the support and privacy pages. Setup instructions live in the repository readme only.
- `review`: references list Microsoft Learn pages by title; no change to the review method.
- ChatGPT package: includes the lookup connection.

## 1.2.1 — 2026-12-08

- Directory listing links in the plugin manifest: plugin page, documentation, support, privacy policy and terms of service.

## 1.2.0 — 2026-12-08

- Repository restructured for the Claude directory: the plugin now lives in its own folder (text, JSON and images only); OpenAI listing metadata moved to a separate file and merged into the ChatGPT package at build time. No change to the skills.

## 1.1.3 — 2026-12-08

- OpenAI listing metadata in the plugin manifest: subtitle, long description, category, website, support, privacy and terms links, icon, default prompts.

## 1.1.2 — 2026-12-08

- Display name shortened to "Dr Dynamics F&O Architect" (OpenAI limit: 30 characters).

## 1.1.1 — 2026-12-08

- Answers start with the content, not by naming the skill in use.
- No country assumptions for law, tax, data protection, holidays or localisation: use the user's country, ask, or state the assumption.
- AX 2012 upgrade route: first data upgrade in a cloud-hosted or VHD development environment (not UDE).

## 1.1.0 — 2026-12-08

- **Breaking:** plugin renamed to `dr-dynamics`; skills renamed to `architect`, `review`, `sql`. A 1.0.0 install stops loading under its old name and must be removed before the new name is added; the repository readme explains how.
- `architect`: answers end with a short Sources list of Microsoft Learn pages; check Learn before marking a fact Unverified; flag approach-changing questions up front.
- Data migration playbook: upgrade vs migration decision, sandbox-to-production database copy for the final load, performance levers, personal data in staging.
- Cutover playbook: where the final load runs.

## 1.0.0 — 2026-12-08

- Internal test build, replacing the "Dr Dynamics – D365 F&O Architect" custom GPT.
- Skills: `fo-architect`, `fo-solution-review`, `fo-sql`.
- One package for the Claude and ChatGPT plugin directories.
