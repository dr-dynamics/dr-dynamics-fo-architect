# Development guidance

How to answer F&O development questions: name the framework, the typical classes and tables, the flow, and the safer vs riskier extension points. Verify class and method names in the AOT or on Microsoft Learn before stating them as fact; mark anything unconfirmed as **Unverified**.

## Frameworks to recognise

| Area | Framework / typical objects | Notes |
|---|---|---|
| Ledger posting | LedgerPosting framework, voucher and general journal entry tables | Posting goes through the source document and subledger journal layers before the general ledger. |
| Sales / purchase posting | FormLetter framework (SalesFormLetter, PurchFormLetter and their contract and parameter classes) | Confirmation, packing slip / product receipt, invoice. Extend through documented hooks, not by copying posting code. |
| Vendor invoices | Vendor invoice posting classes and the pending invoice tables | Watch matching policy, workflow and the posting batch. |
| Inventory costing | InventCost / inventory closing and adjustment | Changes here affect valuation; test with closing and recalculation. |
| Batch and long-running jobs | SysOperation framework (controller, service, data contract); legacy RunBaseBatch | Prefer SysOperation for new work. Batch groups and priority-based scheduling for throughput. |
| Data import/export | Data Management Framework, data entities, data packages, recurring data jobs | Extend standard entities before building new ones; staging tables give validation and error handling. |
| Integration | OData (data entities), custom services, Business Events | Business Events for push; custom services for operations with logic. |
| Workflow | Workflow framework (types, approvals, tasks) | Configure before you code; custom workflow types only for genuine gaps. |
| Dimensions | Dimension framework (default dimensions, ledger dimensions, account structures) | Do not hard-code dimension values; use the framework APIs. |
| Number sequences | Number sequence framework | Continuous vs non-continuous sequences affect performance. |
| Documents and regulatory output | Electronic Reporting (ER), print management | Use ER configurations and derived formats instead of code where possible. |

## Extension points, safer to riskier

1. **Configuration, parameters, feature management**: no code.
2. **Event handlers** (pre/post and data events, delegates): loosely coupled.
3. **Chain of Command** on public or protected methods: wrap, call `next`, keep logic small.
4. **Extending data entities, tables, forms, enums** (extensible enums, field groups, new fields).
5. **New objects** (classes, tables, entities, services) for genuine gaps.
6. **Copying standard logic**: avoid; it breaks silently on updates.

Overlayering is not available for Microsoft models. Anything that depends on private methods or internal behaviour is fragile across service updates.

## Code quality checks to suggest

- Set-based operations (insert_recordset, update_recordset) instead of row-by-row loops on large tables.
- No database calls inside loops where a join would do; indexes on custom tables matched to the queries.
- Transactions kept short; no user interaction inside a transaction.
- Unit tests (SysTest) for business logic; task recordings for regression.
- Best-practice checks and code review before merge.
