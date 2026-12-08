# Changelog

## 1.1.0 — 2026-12-08

- **Breaking:** plugin renamed to `dr-dynamics`; skills renamed to `architect`, `review`, `sql` (commands `/dr-dynamics:architect` etc.). A 1.0.0 install stops loading under its old name and must be uninstalled before the new name is installed; see Upgrading from 1.0.0 in README.md.
- `architect`: answers end with a short Sources list of Microsoft Learn pages; check Learn before marking a fact Unverified; flag approach-changing questions up front.
- Data migration playbook: upgrade vs migration decision, sandbox-to-production database copy for the final load, performance levers, personal data in staging.
- Cutover playbook: where the final load runs.

## 1.0.0 — 2026-12-08

- Internal test build, replacing the "Dr Dynamics – D365 F&O Architect" custom GPT.
- Skills: `fo-architect`, `fo-solution-review`, `fo-sql`.
- One package for the Claude and ChatGPT plugin directories.
