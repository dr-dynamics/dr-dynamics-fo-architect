# Notes for certification: Dr Dynamics F&O Architect 2.2.1

Paste this text into **Notes for certification** in Partner Center (Review and publish).

## Summary

Dr Dynamics F&O Architect is a declarative agent for Microsoft 365 Copilot Chat. It is aimed at people who implement or run Microsoft Dynamics 365 finance and operations apps. It has three skills (architect, review, sql) and one action: a remote MCP server at the publisher's own domain. The server gives eight read-only lookups in the public Dr Dynamics F&O Reference, which covers standard Microsoft objects at version 10.0.49. Every tool declares `readOnlyHint: true` and `destructiveHint: false`. Nothing is written anywhere.

## What you need

- **No sign-in, no test account and no credentials.** The action uses no authentication.
- **No Microsoft 365 Copilot licence.** We tested the agent on an account without a Copilot licence (Copilot shows it as "M365 Copilot (Basic)"). Any tenant where users have Microsoft 365 Copilot Chat works, licensed or not.
- **No Dynamics 365 environment.** The agent never connects to one and needs no customer data.
- **Environment validity:** the MCP server is public and stays online for as long as the offer is listed, so these notes stay valid for health checks.

## Open the agent from Agents

In Copilot Chat, open the sidebar, select **Agents**, then **Dr Dynamics F&O Architect**, and enter each prompt in that chat, or select a conversation starter. Prompts typed in the main Copilot chat go to Copilot itself, not to the agent. On the unlicensed test account, typing @ showed no agent picker, so please open the agent from Agents.

## First use: one consent prompt

The first time the agent calls the action, Copilot asks once: "I'll connect to Dr Dynamics F&O Architect to help with this and future requests. You can manage access anytime in Settings." Select **Allow**. Later calls don't ask again.

## Prompts and expected responses for every function

We ran every prompt below in Microsoft 365 Copilot Chat on the web, with the sideloaded package and the developer debug panel on (`-developer on`). Each entry names the functions the debug panel listed under Executed actions, all of which returned 200 OK. Answers vary in wording from run to run. The facts listed should stay the same.

Every expected response states the reference version (10.0.49). It also cites the Dr Dynamics F&O Reference page, either as a link to the page for the object or as a citation that opens that page.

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

**Prompt (a conversation starter):** How do I open all purchase orders in D365 F&O?

**Expected response:**
- Numbered steps: Procurement and sourcing > Purchase orders > All purchase orders.
- Alternative path: Accounts payable > Purchase orders > All purchase orders.
- Form PurchTable, menu item PurchTableListPage.
- A note that security roles, configuration keys and customisations can change what a user sees.

It states version 10.0.49 and links the PurchTable form reference page.

find_navigation was also seen in the debug panel for the search_objects prompt above.

### 7. where_is_field

**Prompt (a conversation starter):** Where do I set the terms of payment for a vendor in D365 F&O?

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

## Skills (no function call needed)

- **Review:** "Run a solution blueprint review on our F&O design. What do you need from me?" It asks for the blueprint, fit-gap and project details, and explains the findings register. The response header shows "Using skills from review".
- **SQL:** "Write a SQL query to reconcile the accounts payable subledger to the general ledger in a sandbox database." It returns a read-only query for a sandbox copy. It names the standard tables it uses (VendTrans, GeneralJournalEntry, GeneralJournalAccountEntry and others) as checked in the reference at 10.0.49 and cites them, and it lists the reconciliation's limits. The header shows "Using skills from sql".

## Limits and behaviour to expect

- The reference covers standard Microsoft objects only. A name that is not found is reported as not in the standard reference (it may be custom, ISV or misspelt), and the closest standard names are offered. The agent does not invent object names.
- Menu paths are the standard path at the stated version. Answers say that features, configuration keys, security roles, personalisation and customisations can change what a user sees.
- Every tool call is a read-only lookup; the server answers in under half a second (measured 0.29-0.40 s for get_table). Most of the response time is Copilot's own reasoning.
- SQL help is for non-production copies only. The agent does not propose SQL that changes data in production.
- Microsoft Learn is used through web search limited to learn.microsoft.com, for product facts that change over time.
- The disclaimer shown under the chat reads: "Independent work by Dr Dynamics Ltd. Not affiliated with or endorsed by Microsoft. Guidance is general; validate it against your own solution and current Microsoft documentation."
