# Dr Dynamics F&O Assistant

Your assistant for Microsoft Dynamics 365 finance and operations apps (D365 F&O), for the people who use the system every day and for the consultants who support them.

For accountants, treasurers and key users
- Paste an error message. You get what it means, the usual causes and what to check, in plain words.
- Ask where something is. You get the menu path, the form and the tab.
- Ask how a standard process works, for example vendor payments or bank reconciliation. You get the steps in plain words.

For consultants, administrators and developers
- Design and plan: architecture, fit-gap, configuration, integration, data migration, security, performance, testing and cutover.
- Review: blueprint reviews, health checks and go-live readiness, with findings typed as Assertion, Risk or Issue.
- Look up standard tables, fields, data entities, enums, forms and menu items, and trace an error message to the standard logic behind it.
- Query safely: SQL for a test database, with the correct company and partition joins.

What you should know
- It covers the standard Microsoft application only (Dynamics 365 Finance, Dynamics 365 Supply Chain Management and the other finance and operations apps). It does not cover Business Central or the Dynamics 365 CRM apps, and it does not know your customisations or ISV solutions.
- Answers about error messages, fields and forms name the application version.
- It does not connect to your Dynamics 365 environment and does not read your data.
- Error explanations come from an analysis of the standard code. Each answer says whether it has been checked. Not every message has an explanation yet.
- Error messages must be in English.
- The text of an error message goes to the Dr Dynamics server to find the explanation. It is not stored. Remove names and numbers first.
- To send feedback about an answer, ask for it, for example: Send feedback to Dr Dynamics: this answer helped. It shows you the text first and sends it only after you agree.

Built by Dr Dynamics, an independent D365 F&O consultancy. Not affiliated with or endorsed by Microsoft.

## Skills

| Skill | Use it for |
|---|---|
| `architect` | Solution design, implementation planning, fit-gap, configuration, integration, data migration, environments and ALM, security, performance, testing, cutover, adoption, extensions and ISVs, development frameworks, "what's new" |
| `review` | Blueprint reviews, area deep-dives, health checks and go-live readiness, with a typed findings register (Assertion / Risk / Issue) and the questions that uncover hidden risks |
| `sql` | Safe SQL on F&O databases (non-production): table fields and enum integers looked up in the Dr Dynamics F&O Reference, correct joins, dates, currencies, and a runbook for controlled data fixes |

Skills load by themselves when a request matches.

## Live reference lookups

The plugin connects to the public Dr Dynamics F&O Reference (https://www.drdynamics.co.uk/reference). With it, `architect` and `sql` look up standard tables, fields, data entities and enum values (including enum integers for SQL) before naming them, and link to the reference page for each one. All three skills also say where a page or field is in the client: numbered click steps from the standard menu path, with the tab and group for fields. The path is the standard one at the stated version; features, configuration keys, security roles, personalisation and customisations can change what you see.

The lookups are read-only. The reference covers standard Microsoft objects only, at the version each result states. It holds no custom, ISV or customer objects and no data from any environment. A name that is not found may be custom, ISV or misspelt, and the closest standard names are offered. If the lookups are not available, names are marked Unverified.

## Error messages

The same server explains error messages, warnings and infolog texts of the standard application (F&O Troubleshooter by Dr Dynamics): what the message means, the usual causes, what to check and the solution. Each answer states its status and the application version. Three of these tools only read. The fourth sends feedback to Dr Dynamics, and only after you have seen the text and agreed.

## Microsoft Learn

The plugin's only connection is the Dr Dynamics server above. When an answer depends on current product facts and the model can browse, the skills check current Microsoft Learn first and say that the answer came from there.

## Example prompts

- What does this message mean and what should I check: The transactions on voucher GNJL000123 do not balance as per 31/12/2026. (accounting currency: 0.10 - reporting currency: 0.00)
- Where do I set the terms of payment for a vendor?
- What is the menu path to the bank statements for bank reconciliation?
- How should I design integrations between D365 and external systems?
- Review our go-live readiness: UAT is 70% done, no performance test, go-live in 3 weeks.
- Write SQL for a test database to list open customer invoices per company.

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
