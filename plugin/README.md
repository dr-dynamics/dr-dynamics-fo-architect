# Dr Dynamics – D365 F&O Architect

A senior **Dynamics 365 Finance & Operations** solution architect inside your AI assistant. It is built on years of hands-on F&O delivery and follows Microsoft's published Success by Design guidance.

It puts standard features first, backs its answers with evidence and says when it is unsure. It points to current Microsoft Learn pages instead of guessing.

## Skills

| Skill | Use it for |
|---|---|
| `architect` | Solution design, implementation planning, fit-gap, configuration, integration, data migration, environments and ALM, security, performance, testing, cutover, adoption, extensions and ISVs, development frameworks, "what's new" |
| `review` | Blueprint reviews, area deep-dives, health checks and go-live readiness, with a typed findings register (Assertion / Risk / Issue) and the questions that uncover hidden risks |
| `sql` | Safe SQL on F&O databases (non-production): table fields and enum integers looked up in the F&O Data Reference, correct joins, dates, currencies, and a runbook for controlled data fixes |

Skills load by themselves when a request matches.

## Live reference lookups

The plugin connects to the public F&O Data Reference by Dr Dynamics (https://www.drdynamics.co.uk/reference). With it, `architect` and `sql` look up standard tables, fields, data entities and enum values (including enum integers for SQL) before naming them, and link to the reference page for each one.

The lookups are read-only. The reference covers standard Microsoft objects only, at the version each result states. It holds no custom, ISV or customer objects and no data from any environment. A name that is not found may be custom, ISV or misspelt, and the closest standard names are offered. If the lookups are not available, names are marked Unverified.

## Microsoft Learn lookups

The plugin's only connection is the F&O Data Reference above. For live Microsoft Learn lookups in Claude, you can also connect Microsoft's own Microsoft Learn connector from the Claude directory. That connector is Microsoft's service, not ours, and its use is under Microsoft's terms; when it is used, your question (or a search phrase drawn from it) is sent to Microsoft Learn. With it, the skills search Microsoft Learn and read the current page before stating product facts, Success by Design guidance or business process catalog details, and cite the page. Without it, the skills search the web for the page title instead.

The skills carry a short map, in our own words, of the Success by Design phases, reviews and implementation guide chapters, and of the business process catalog end-to-end scenarios with their catalog IDs. The guidance itself is read from Microsoft Learn at answer time; none of it is copied into the plugin.

## Example prompts

- Help me design a D365 F&O implementation architecture.
- Review our go-live readiness: UAT 70% done, go-live in 3 weeks.
- Which data entity should I use to import vendor bank accounts, and what are its keys?
- Which business process catalog end-to-end process covers vendor invoices, and what is its ID?
- What are the best practices for data migration?

## Not included

The plugin does not contain or redistribute Microsoft documentation, the business process catalogue or any Microsoft program materials. It contains the author's own method and checklists. No customer data or customer-specific content is included.

## Disclaimer

Independent work by Dr Dynamics Ltd. Not affiliated with, sponsored by or endorsed by Microsoft. Microsoft, Dynamics 365 and related names are trademarks of the Microsoft group of companies. The guidance is general: validate it against your own solution, current Microsoft documentation and your licensing before you act on it.

## Support and privacy

- Plugin page: https://www.drdynamics.co.uk/tools/dr-dynamics-plugin
- Support: https://www.drdynamics.co.uk/contact
- Privacy policy: https://www.drdynamics.co.uk/privacy-policy
- Terms: https://www.drdynamics.co.uk/terms

## Licence

See LICENSE.md. © 2026 Dr Dynamics Ltd.
