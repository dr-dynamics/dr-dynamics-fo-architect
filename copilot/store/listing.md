# Partner Center listing: Dr Dynamics F&O Architect 2.2.1

Offer type: Microsoft 365 and Copilot > Apps and agents for Microsoft 365 and Copilot.
Package: `dist/dr-dynamics-2.2.1-copilot.zip`. The app id is in `copilot/app-id.txt`; never change it.

The short and long descriptions below are the app manifest's `description.short` and `description.full`, word for word. The Store requires the manifest and the listing to match, and `build/build.py` stops if they drift. To change either one, edit `copilot/agent.json` (`shortDescription`, `longDescription`) and this file together.

## Offer name

Dr Dynamics F&O Architect

(25 characters. Partner Center allows 50 and recommends 30; the manifest short name allows 30. It must be the same as the manifest name, the agent name and the plugin's display name, which it is.)

## Developer name

Dr Dynamics Ltd

(It must be the same in the manifest and in Partner Center.)

## Short description (summary)

Dynamics 365 F&O architecture, reviews, safe SQL and standard object lookups

(76 characters. The manifest allows 80, and Partner Center allows 100 with 70 recommended. The manifest limit applies because the two must match.)

## Long description

Paste it as plain text. It is 330 words and 2,072 characters; the Store limits are 500 words (Must fix) and 4,000 characters.

```text
Dr Dynamics F&O Architect is an agent for Microsoft 365 Copilot Chat. It helps solution architects, consultants and finance and operations teams who implement or run Microsoft Dynamics 365 finance and operations apps.

What it does
- Design and plan: architecture, fit-gap, configuration, integration, data migration, environments and ALM, security, performance, testing, cutover, change management and adoption.
- Review: solution blueprint reviews, health checks and go-live readiness, with a findings register that types each finding as an assertion, risk or issue.
- Query: example SQL for non-production databases (a sandbox or tier-2 copy, a development environment or an exported database), covering company and partition joins, date and currency handling, and a runbook for controlled data fixes.
- Look up: read-only lookups in the public Dr Dynamics F&O Reference for standard tables, fields, data entities, enum values, forms and menu paths. Each answer states the reference version it used, for example 10.0.49, and links the reference page.

What it does not do
- It covers standard Microsoft objects only. Custom, partner and ISV objects are not in the reference, and names that are not found are flagged as unverified.
- It is read-only. It does not connect to your Dynamics 365 environment, does not read or change your business data and does not run SQL for you.
- The reference holds no customer data, and the agent needs none to work.
- Guidance is general. Validate it against your own solution and current Microsoft documentation.

Requirements
Works with Microsoft 365 Copilot Chat in the Microsoft 365 Copilot app, Microsoft Teams and Outlook. No sign-in, no separate account and no Microsoft 365 Copilot licence are needed. Your administrator may need to make the agent available in your organisation, and the first lookup asks you once to allow the connection.

How to open it
In Copilot Chat (on the web, in the Windows app, in Teams or in the Outlook Copilot pane), open the Copilot sidebar, select Agents, then Dr Dynamics F&O Architect, and ask your question in that chat. A conversation starter works too. Copilot doesn't pass questions typed in the main Copilot chat to the agent on its own. Those questions get Copilot's general answer, without the agent's checks or citations. Typing @ to pick an agent isn't available on every account, so open the agent from Agents.

Support
Use the support link on this listing to ask a question or to report a problem with an answer.

Independent work by Dr Dynamics Ltd. Not affiliated with or endorsed by Microsoft.
```

## Categories

Partner Center allows 1 to 3. The general certification policy says at most 2, so choose 2:

1. **Financial management**: the audience is finance and operations teams, and the subject is a finance ERP.
2. **Reference**: most answers are lookups of standard objects, with a cited reference page.

If the form offers **AI Apps and Agents > Agents**, use it in place of Reference.

Industries: leave them blank. The agent is not industry-specific.

## Search keywords (up to 3)

1. Finance and Operations
2. solution architecture
3. data entities

(No competitor names, and none repeat the offer name or a category.)

## Links

| Field | URL |
|---|---|
| Website | https://www.drdynamics.co.uk/tools/dr-dynamics-plugin |
| Support | https://www.drdynamics.co.uk/contact |
| Privacy policy | https://www.drdynamics.co.uk/privacy-policy |
| Terms of use | https://www.drdynamics.co.uk/terms |

These match the app manifest, which the Store requires. Before submitting, check that every page opens without a sign-in. The privacy policy must name this agent and the lookup service, say what the service records and how long it keeps it, and give contact details. The Store also wants the privacy policy and the terms on separate pages.

## Pricing and licensing

- **Pricing:** free. No in-app purchases. In Partner Center, answer "No" to additional purchases and "No" to Microsoft Entra ID / single sign-on.
- **Licensing note:** works with Microsoft 365 Copilot Chat, and no Microsoft 365 Copilot licence is required. What we tested: on 19 December 2026 the agent was sideloaded into our own tenant and run on an account without a Copilot licence, which Copilot shows as "M365 Copilot (Basic)". All six conversation starters and prompts for all eight lookups worked. The debug panel showed every lookup returning 200 OK, and each answer cited the reference page and version 10.0.49. We ran three conversation starters each in Copilot Chat on the web, in Copilot in Teams on the web and in the Copilot pane in Outlook on the web; all three clients passed.
- **How to open it:** in Copilot Chat (on the web, in the Windows app, in Teams or in the Outlook Copilot pane), open the Copilot sidebar, select **Agents**, then **Dr Dynamics F&O Architect**, and ask the question in that chat. A conversation starter works too. Copilot doesn't pass questions typed in the main Copilot chat to the agent on its own. Those questions get Copilot's general answer, without the agent's checks or citations. In our tests on accounts without a Copilot licence, typing @ didn't show an agent picker, so don't rely on @mention.

## Screenshots

Five screenshots, 1366x768 PNG, each under 1 MB, in `copilot/store/screenshots/`. Each comes from a fresh chat with the installed agent. They are cropped to the chat area: no user name, no browser frame, no emoji, no client data. The Store requires a caption for each:

| File | Caption |
|---|---|
| `01-field-location.png` | Ask where a field is set and get the menu path, the form, table and field, and the reference page and version. |
| `02-data-entity-keys.png` | Choose the data entity for an import and see its keys, checked against the reference. |
| `03-menu-path.png` | Ask for the standard menu path to a list page, with a citation to the reference. |
| `04-reconciliation-sql.png` | Read-only reconciliation SQL for a sandbox, built on standard tables checked in the reference. |
| `05-blueprint-review.png` | A blueprint review that checks the standard objects in your design and cites them. |

## Release notes: version 2.2.1

First release in the Microsoft 365 Agent Store.

- Design and plan, review and query help for Microsoft Dynamics 365 finance and operations apps, from the same skills as the Dr Dynamics plugin 2.2.1.
- Read-only lookups in the Dr Dynamics F&O Reference for standard tables, fields, data entities, enum values, forms and menu paths, with numbered click steps for where a page or field is in the client.
- Every lookup answer states the reference version and links the reference page.
- SQL help is for non-production copies only. Read-only queries against production run only through a query tool the customer has sanctioned.
