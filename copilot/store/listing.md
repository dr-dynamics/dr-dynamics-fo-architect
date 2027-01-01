# Partner Center listing: Dr Dynamics F&O Assistant 2.3.0

Offer type: Microsoft 365 and Copilot > Apps and agents for Microsoft 365 and Copilot.
Package: `dist/dr-dynamics-2.3.0-copilot.zip`. The app id is in `copilot/app-id.txt`; never change it.

The short and long descriptions below are the app manifest's `description.short` and `description.full`, word for word. The Store requires the manifest and the listing to match, and `build/build.py` stops if they drift. To change either one, edit `copilot/agent.json` (`shortDescription`, `longDescription`) and this file together.

## Offer name

Dr Dynamics F&O Assistant

(25 characters. Partner Center allows 50 and recommends 30; the manifest short name allows 30. It must be the same as the manifest name, the agent name and the plugin's display name, which it is.)

## Developer name

Dr Dynamics Ltd

(It must be the same in the manifest and in Partner Center.)

## Short description (summary)

Your assistant for Microsoft Dynamics 365 finance and operations apps

(69 characters. The manifest allows 80, and Partner Center allows 100 with 70 recommended. The manifest limit applies because the two must match.)

## Long description

Paste it as plain text, without bold marks: Microsoft approved the listing of December 2026 as plain text. It is 451 words and 2,715 characters; the Store limits are 500 words (Must fix) and 4,000 characters.

```text
Dr Dynamics F&O Assistant is an agent for Microsoft Copilot. It helps the people who work with Microsoft Dynamics 365 finance and operations apps every day, and the consultants who support them: what an error message means, where a field or a form is, and how a standard process works.

For accountants, treasurers and key users
- Paste an error message. You get what it means, the usual causes and what to check, in plain words.
- Ask where something is. You get the menu path, the form and the tab.
- Ask how a standard process works, for example vendor payments or bank reconciliation. You get the steps in plain words.

For consultants, administrators and developers
- Look up standard tables, fields, data entities, enums, forms and menu items.
- Trace an error message to the standard logic behind it.
- Get help with solution design, reviews and queries for a test database.

Try asking
- What does this message mean: The transactions on voucher GNJL000123 do not balance as per 31/12/2026. (accounting currency: 0.10 - reporting currency: 0.00)
- Where do I set the terms of payment for a vendor?

What you should know
- It covers the standard Microsoft application only (Dynamics 365 Finance, Dynamics 365 Supply Chain Management and the other finance and operations apps). It does not cover Business Central or the Dynamics 365 CRM apps, and it does not know your customisations or ISV solutions.
- Answers about error messages, fields and forms name the application version.
- It does not connect to your Dynamics 365 environment and does not read your data.
- Error explanations come from an analysis of the standard code. Each answer says whether it has been checked. Not every message has an explanation yet.
- Error messages must be in English.
- The text of an error message goes to the Dr Dynamics server to find the explanation. It is not stored. Remove names and numbers first.
- To send feedback about an answer, ask for it, for example: Send feedback to Dr Dynamics: this answer helped. It shows you the text first and sends it only after you agree.

Requirements
It works in the Microsoft 365 Copilot app, Microsoft Teams and Outlook. No sign-in, no separate account and no Microsoft 365 Copilot licence are needed. Your administrator may need to allow the agent, and the first lookup asks you once to allow the connection. To open it, select Agents in Copilot, then Dr Dynamics F&O Assistant.

Get started: https://www.drdynamics.co.uk/tools/dr-dynamics-plugin
Help and contact: https://www.drdynamics.co.uk/contact

Independent work by Dr Dynamics Ltd. Not affiliated with or endorsed by Microsoft. Guidance is general. Check it against your own solution and current Microsoft documentation.
```

## Categories

Partner Center allows 1 to 3. The general certification policy says at most 2, so choose 2:

1. **Financial management**: the audience is finance and operations teams, and the subject is a finance ERP.
2. **Reference**: most answers are lookups of standard objects, with a cited reference page.

If the form offers **AI Apps and Agents > Agents**, use it in place of Reference.

Industries: leave them blank. The agent is not industry-specific.

## Search keywords (up to 3)

1. Finance and Operations
2. error messages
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
- **Licensing note:** works with Microsoft 365 Copilot Chat, and no Microsoft 365 Copilot licence is required. What we tested: on 19 December 2026 version 2.2.1, under its old name and with its six starters and eight lookups, was sideloaded into our own tenant and run on an account without a Copilot licence, which Copilot shows as "M365 Copilot (Basic)". All six conversation starters and prompts for all eight lookups worked. The debug panel showed every lookup returning 200 OK, and each answer cited the reference page and version 10.0.49. We ran three conversation starters each in Copilot Chat on the web, in Copilot in Teams on the web and in the Copilot pane in Outlook on the web; all three clients passed. On 1 January 2027 version 2.3.0 was tested in Copilot Chat on the web with all eight conversation starters and the error, feedback and "not found" prompts. Teams and Outlook were not tested again.
- **How to open it:** in Copilot Chat (on the web, in the Windows app, in Teams or in the Outlook Copilot pane), open the Copilot sidebar, select **Agents**, then **Dr Dynamics F&O Assistant**, and ask the question in that chat. A conversation starter works too. Copilot doesn't pass questions typed in the main Copilot chat to the agent on its own. Those questions get Copilot's general answer, without the agent's checks or citations. In our tests on accounts without a Copilot licence, typing @ didn't show an agent picker, so don't rely on @mention.

## Screenshots

Five screenshots, 1366x768 PNG, each under 1 MB, in `copilot/store/screenshots/`. Each comes from a fresh chat with the installed agent. They are cropped to the chat area: no user name, no browser frame, no client data. The captions are also inside the pictures, in a shorter form. The Store requires a caption for each:

| File | Caption |
|---|---|
| `01-error-message.png` | Explain an error message: what it means in plain words, then what to check, step by step, with the menu paths. |
| `02-field-location.png` | Find where a field is set: the menu path, the tab and the field, with a link to the source. |
| `03-data-entity-keys.png` | Check the keys of a data entity: the entity, its staging table and its key fields for an import. |
| `04-reconciliation-sql.png` | Write read-only SQL for a test database: reconciliation queries on standard tables, with links to the tables in the reference. |
| `05-blueprint-review.png` | Review a solution design: which documents it needs and what it checks in each one. |

## Release notes: version 2.3.0

- New name: Dr Dynamics F&O Assistant (before: Dr Dynamics F&O Architect).
- New: explains error messages of Microsoft Dynamics 365 finance and operations apps: what a message means, the usual causes, what to check and the solution. Each answer gives its status and the application version.
- New: you can send feedback about an answer. The agent shows the text first and sends it only after you agree.
- New description and conversation starters, first for accountants, treasurers and key users, then for consultants, administrators and developers.
- Get started and help links in the description.
