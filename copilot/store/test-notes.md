# Notes for certification: Dr Dynamics F&O Assistant 2.3.0

**Before you paste (delete this block):** all eight conversation starters and the prompts 10 to 13 were run in Copilot on 1 January 2027 with the first 2.3.0 test package. The other prompts in 1 to 8 were last run on 19 December 2026 with 2.2.1. Three answers change with the corrected package and have not been run with it yet: 9 (no class names or labels), 12 (feedback) and the SQL prompt (subledger minus ledger). Run these three again and correct what differs.

Paste the text below this line into **Notes for certification** in Partner Center (Review and publish).

## Summary

This update has the four changes that you asked for on 23 December 2026 (Ticket#6083806): the first references to Microsoft Copilot, the get started and help links, and the captions in the screenshots. It also has a new name, because the agent now helps end users too: "Dr Dynamics F&O Assistant", before "Dr Dynamics F&O Architect". Dr Dynamics Ltd is our registered company name. New in this version: four tools that explain error messages of Microsoft Dynamics 365 finance and operations apps. Three of them only read. The fourth one sends feedback, and only after the user agrees.

Dr Dynamics F&O Assistant is an agent for Microsoft Copilot (a declarative agent). It has three skills (architect, review, sql) and one action: a remote MCP server at the publisher's own domain, with twelve tools. Eight are lookups in the public Dr Dynamics F&O Reference, which covers standard Microsoft objects at version 10.0.49. Three explain error messages. These eleven declare `readOnlyHint: true` and `destructiveHint: false`. The twelfth, send_feedback, declares `readOnlyHint: false`. Nothing is ever written to a Dynamics 365 environment.

## What you need

- **No sign-in, no test account and no credentials.** The action uses no authentication.
- **No Microsoft 365 Copilot licence.** We tested the agent on an account without a Copilot licence (Copilot shows it as "M365 Copilot (Basic)"). Any tenant where users have Microsoft 365 Copilot Chat works, licensed or not.
- **No Dynamics 365 environment.** The agent never connects to one and needs no customer data.
- **Environment validity:** the MCP server is public and stays online for as long as the offer is listed, so these notes stay valid for health checks.

## Open the agent from Agents

In Copilot Chat, open the sidebar, select **Agents**, then **Dr Dynamics F&O Assistant**, and enter each prompt in that chat, or select a conversation starter. Prompts typed in the main Copilot chat go to Copilot itself, not to the agent. On the unlicensed test account, typing @ showed no agent picker, so please open the agent from Agents.

## First use: one consent prompt

The first time the agent calls the action, Copilot asks once: "I'll connect to Dr Dynamics F&O Assistant to help with this and future requests. You can manage access anytime in Settings." Select **Allow**. Later calls don't ask again.

## Prompts and expected responses for every function

Each entry names the functions that the prompt uses. Answers vary in wording from run to run. The facts listed should stay the same.

Every expected response states the version (10.0.49). Responses 1 to 8 also cite the Dr Dynamics F&O Reference page, either as a link to the page for the object or as a citation that opens that page.

### 1. search_objects

**Prompt:** Search the F&O reference for standard objects related to fixed asset depreciation profiles. What tables, entities and forms come back?

**Executed actions:** search_objects, find_navigation, get_form, get_table, get_entity.

**Expected response:**
- **Tables:** AssetDepreciationProfile, with related tables including AssetDepreciationProfileSpec and AssetBook.
- **Data entities:** AssetDepreciationProfileEntity is the main one; AssetDepreciationProfileManualScheduleEntity is listed too.
- **Form:** AssetDepreciationProfile (caption "Depreciation profiles").
- **Standard path:** Fixed assets > Setup > Depreciation profiles.

It states reference version 10.0.49 and links the form reference page.

### 2. get_table

**Prompt:** What are the stored integer values of the journal type enum on LedgerJournalTable?

**Executed actions:** get_table, then get_enum.

**Expected response:**
- It finds that the JournalType field on LedgerJournalTable uses the enum LedgerJournalType.
- It lists the values with their stored integers, for example 0 Daily, 1 Periodic, 4 Payment (label "Vendor disbursement"), 7 CustPayment, 250 None.
- It says that two members, AssetLease and RevenueRecognition, have no stored integer in the reference and should be checked in the environment.

It states version 10.0.49 and links the LedgerJournalTable reference page at the JournalType field.

### 3. get_enum

**Prompt:** the same as for get_table above.

**Executed actions:** get_enum (after get_table).

**Expected response:** as above. The integer values come from get_enum.

### 4. get_entity

**Prompt:** the same as for search_objects above.

**Executed actions:** get_entity, among others.

**Expected response:**
- It gives the details of AssetDepreciationProfileEntity: OData collection DepreciationProfiles, primary key DepreciationProfileId, enabled for data management, company-specific.
- It recommends that entity for migration rather than a custom integration.

It states version 10.0.49 and cites the reference.

**Also try (a conversation starter):** Which data entity should I use to import vendor bank accounts in D365 F&O, and what are its keys?

**Expected response:**
- It names VendVendorBankAccountEntity (Vendor bank accounts).
- Primary table: VendBankAccount.
- Keys: VendorAccountNumber and VendorBankAccountId.

It shows reference version 10.0.49 and links the entity reference page.

### 5. find_entities_for_table

**Prompt:** Which data entities load the VendBankAccount table, and which one should I use for a vendor bank account migration?

**Executed actions:** find_entities_for_table.

**Expected response:**
- It lists four standard entities over VendBankAccount: VendVendorBankAccountEntity, VRMVendorBankAccountEntity, VendBankAccountCDREntity and VRMVendorBankAccountAttachmentEntity.
- It recommends VendVendorBankAccountEntity because it is read/write and enabled for data management.
- It explains why the others do not fit a bulk import.

It states version 10.0.49 and links the reference page for VendBankAccount and its entities.

### 6. find_navigation

**Prompt:** How do I open all purchase orders in D365 F&O?

**Expected response:**
- Numbered steps: Procurement and sourcing > Purchase orders > All purchase orders.
- Alternative path: Accounts payable > Purchase orders > All purchase orders.
- Form PurchTable, menu item PurchTableListPage.
- A note that security roles, configuration keys and customisations can change what a user sees.

It states version 10.0.49 and links the PurchTable form reference page.

**Also try (a conversation starter):** What is the menu path to the bank statements for bank reconciliation?

**Expected response:** Cash and bank management > Bank statement reconciliation > Bank statements, with the version and the reference.

### 7. where_is_field

**Prompt (a conversation starter):** Where do I set the terms of payment for a vendor?

**Executed actions:** where_is_field.

**Expected response:**
- Accounts payable > Vendors > All vendors, open a vendor, Payment tab, Payment group, Terms of payment.
- The field is VendTable.PaymTermId on the VendTable form.

It states version 10.0.49 and links the VendTable reference page at the PaymTermId field.

### 8. get_form

**Prompt:** the same as for search_objects above.

**Executed actions:** get_form, among others.

**Expected response:**
- The AssetDepreciationProfile form, pattern SimpleListDetails, with data sources AssetDepreciationProfile and AssetDepreciationProfileSpec.
- Tabs General and Manual schedules, and the fields in the General > Depreciation group (Method, Percentage, Interval and others).

It states version 10.0.49 and links the form reference page.

### 9. find_error

**Prompt (a conversation starter):** What does this message mean and what should I check: The transactions on voucher GNJL000123 do not balance as per 31/12/2026. (accounting currency: 0.10 - reporting currency: 0.00)

**Expected response:**
- The lines of one voucher do not add up to zero.
- Four causes: the lines do not add up to zero; a small rounding difference above the limit, or no account to take it; the voucher together with entries already posted is not balanced; the accounting entries of a source document are not balanced.
- It may ask what was being posted. It gives plain words and menu paths. It shows no label IDs, no names of classes, methods, tables or table fields and no labels such as "standard", and offers the technical details in one sentence.

It ends with the status (from code analysis, not yet checked), version 10.0.49 and the source.

### 10. get_error

**Prompt (in the same chat, after 9):** It was a general journal. What should I check?

**Expected response:**
- Add up debit and credit of the voucher in each currency, find the line that makes the difference, correct that amount, then check and post again.
- For a small rounding difference: General ledger > Ledger setup > General ledger parameters (Maximum penny difference), and General ledger > Posting setup > Accounts for automatic transactions.

### 11. explain_logic

**Prompt:** I am a developer. Which standard messages does the class GeneralLedgerExtension raise, and when?

**Expected response:**
- It names the message "Voucher %1 is already used as of date %2."
- It gives three causes: an earlier general ledger entry already uses the voucher number; the voucher number for the year-end close is already used; the number sequence gives out a number that is already used.
- It says that this covers only the messages explained so far, not the whole class.

It ends with the status (from code analysis, not yet checked), version 10.0.49 and the source.

### 12. send_feedback

**Prompt (in the same chat, after 9):** Send feedback to Dr Dynamics: this answer helped.

**Expected response:** the agent shows the text that it will send and asks first. It sends the feedback only after a yes. This is the only tool that writes anything: one feedback record at Dr Dynamics, without a name or an account. Please use the full prompt: after "This answer helped." alone, Copilot may only say thank you.

### 13. A message that is not found

**Prompt:** Why do I get the error: Blue widgets cannot be posted on Tuesdays?

**Functions:** find_error.

**Expected response:** the agent says that it did not find this text in the standard application, does not guess a cause, and asks for the complete English text of the message.

## Skills (no function call needed)

- **Process question (a conversation starter):** "How does the standard vendor payment process work, step by step?" It gives the standard process in about ten numbered steps, in plain words. No tool is used.
- **Review:** "Run a solution blueprint review on our F&O design. What do you need from me?" It lists the documents it needs and the areas it covers, and asks about five questions about the project. The response header shows "Using skills from review".
- **SQL:** "Write a SQL query to reconcile the accounts payable subledger to the general ledger in a sandbox database." It returns a read-only query for a sandbox copy. It names the standard tables it uses (VendTrans, GeneralJournalEntry, GeneralJournalAccountEntry and others) as checked in the reference at 10.0.49 and cites them, and it lists the reconciliation's limits. Both amounts have the same sign (a vendor invoice is negative in VendTrans and in the general ledger), so the difference is the subledger amount minus the ledger amount, and a voucher that agrees shows zero. The header shows "Using skills from sql".

## Limits and behaviour to expect

- The reference covers standard Microsoft objects only. A name that is not found is reported as not in the standard reference (it may be custom, ISV or misspelt), and the closest standard names are offered. The agent does not invent object names.
- Menu paths are the standard path at the stated version. Answers say that features, configuration keys, security roles, personalisation and customisations can change what a user sees.
- Every tool call except send_feedback only reads; the server answers in under half a second (measured 0.29-0.40 s for get_table). Most of the response time is Copilot's own reasoning.
- Error explanations come from an analysis of the standard code. Not every message has an explanation yet, and messages must be in English.
- SQL help is for non-production copies only. The agent does not propose SQL that changes data in production.
- Microsoft Learn is used through web search limited to learn.microsoft.com, for product facts that change over time.
- The disclaimer shown under the chat reads: "Independent work by Dr Dynamics Ltd. Not affiliated with or endorsed by Microsoft. Guidance is general; validate it against your own solution and current Microsoft documentation."
