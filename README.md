# Dr Dynamics – D365 F&O Architect

A plugin that turns your AI assistant into a senior **Dynamics 365 Finance & Operations** solution architect. It is built on years of hands-on F&O delivery and aligned with Microsoft's published Success by Design guidance.

It is standard first, evidence-led and honest about uncertainty. It links to current Microsoft Learn pages instead of guessing.

## What it does

| Skill | Use it for |
|---|---|
| `architect` | Solution design, implementation planning, fit-gap, configuration, integration, data migration, environments and ALM, security, performance, testing, cutover, adoption, extensions and ISVs, development frameworks, "what's new" |
| `review` | Blueprint reviews, area deep-dives, health checks and go-live readiness, with a typed findings register (Assertion / Risk / Issue) and the questions that uncover hidden risks |
| `sql` | Safe SQL on F&O databases (non-production): table fields and enum integers looked up in the Dr Dynamics F&O Reference, correct joins, dates, currencies, and a runbook for controlled data fixes |

### Live lookups in the Dr Dynamics F&O Reference

The plugin includes a connection to the public [Dr Dynamics F&O Reference](https://www.drdynamics.co.uk/reference) (`fo-reference`, `https://mcp.drdynamics.co.uk/mcp`). With it, `architect` and `sql` can look up standard tables, fields, data entities and enum values (including enum integers for SQL) before naming them, and link to the reference page for each one. All three skills also say where a page or field is in the client (`find_navigation`, `where_is_field`, `get_form`): numbered click steps from the primary menu path, other menus that open the same page in one line, "Open a record" when the path goes through a list page, and the tab and group for fields, with the note that this is the standard path at the stated version and that features, configuration keys, security roles, personalisation and customisations can change what you see. When the lookups return nothing, the skills say so instead of inventing a path.

The reference covers standard Microsoft objects only, at the version each result states (currently 10.0.49). It has no custom, ISV or customer objects and no data from any environment, and the lookups are read-only. A name that is not found may be custom, ISV or misspelt; the closest standard names are offered. If the connection is not available, names are marked Unverified, as before.

### Live sources

The plugin uses one server of its own, in both Claude and ChatGPT:

| Source | Whose | What it is used for |
|---|---|---|
| `fo-reference` (`https://mcp.drdynamics.co.uk/mcp`) | Ours (Dr Dynamics) | Standard tables, fields, data entities and enums, and where forms and fields are in the client, in the [Dr Dynamics F&O Reference](https://www.drdynamics.co.uk/reference) |

For Microsoft Learn (Success by Design, the implementation guide, the business process catalog end-to-end scenarios, product documentation), the skills carry a short map, in our own words, of the Success by Design chapters and the business process catalog end-to-end scenarios (page titles and catalog IDs only); the content itself is read live. When an answer depends on current product facts and the model can browse, the skills check current Microsoft Learn first and say that the answer came from there.

The skills name no tools other than the plugin's own (2.1.x named Microsoft Learn tools; 2.2.0 went back to the 2.0.0 wording).

Skills load by themselves when a request matches. To call one directly: `/dr-dynamics:architect`, `/dr-dynamics:review`, `/dr-dynamics:sql`.

## Example prompts

- Help me design a D365 F&O implementation architecture.
- What's new in D365 F&O and what's coming?
- Where in Success by Design does the solution blueprint review happen, and what does it cover?
- Which BPC end-to-end process covers vendor invoices, and what is its ID?
- Where do I set the terms of payment on a vendor?
- How do I open all purchase orders?
- What are the best practices for data migration?
- How should I design integrations between D365 and external systems?
- Give me guidance on change management and adoption.
- Provide testing strategy guidance.

## Install

**ChatGPT and Claude:** search for "Dr Dynamics" in the plugin directory once the listing is live.

**Claude Code (from this repository):**

```
/plugin marketplace add dr-dynamics/dr-dynamics-fo-architect
/plugin install dr-dynamics@dr-dynamics
```

**Upgrading from 1.0.0:** 1.1.0 renamed the plugin from `dr-dynamics-fo-architect` to `dr-dynamics`. An existing 1.0.0 install stops loading and reports `Plugin dr-dynamics-fo-architect not found in marketplace dr-dynamics`. Updating is not enough, because the old name no longer exists in the marketplace: remove it, then install the new name.

```
/plugin marketplace update dr-dynamics
/plugin uninstall dr-dynamics-fo-architect@dr-dynamics
/plugin install dr-dynamics@dr-dynamics
```

The same steps work from a terminal as `claude plugin marketplace update dr-dynamics`, `claude plugin uninstall ... -y` and `claude plugin install ...`. The old skill names `fo-architect`, `fo-solution-review` and `fo-sql` are replaced by `architect`, `review` and `sql`.

## What is not included

This plugin does not contain or redistribute Microsoft documentation, the business process catalogue, or any Microsoft program materials. It contains the author's own method and checklists, and it links to Microsoft Learn for Microsoft's guidance. No customer data or customer-specific content is included.

## Disclaimer

Independent work by Dr Dynamics Ltd. Not affiliated with, sponsored by or endorsed by Microsoft. Microsoft, Dynamics 365 and related names are trademarks of the Microsoft group of companies. The guidance is general. Validate it against your own solution, current Microsoft documentation and your licensing before you act on it.

## Need more?

For independent blueprint reviews, go-live readiness assessments and delivery support: https://www.drdynamics.co.uk

## Licence

See [LICENSE.md](LICENSE.md). © 2026 Dr Dynamics Ltd.
