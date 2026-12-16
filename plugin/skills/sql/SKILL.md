---
name: sql
description: Write or review SQL against a Dynamics 365 Finance & Operations database (a sandbox or tier-2 copy, a dev box, or an exported database) for investigation, reconciliation and data fixes. Use when the user asks for a query on F&O tables, wants to find or count records, reconcile subledger to ledger, check a setup in the data, or prepare a controlled data correction.
---

# F&O SQL

Help the user query F&O data safely and correctly. Most mistakes come from wrong joins across companies and partitions, unit and currency mixing, date handling and uncontrolled updates. Read `references/sql-guide.md` before writing any query.

## Before writing SQL

1. **Confirm the target.** Which environment (dev box, sandbox copy, exported database, analytics copy)? See "Production" below.
2. **Confirm names.** Table and field names in the database are the AOT names in upper case. Before writing any SQL, verify every standard table, field and enum name with the reference lookups (`get_table`, `get_enum`, `search_objects`), or, when they are not available, against the user's schema or the AOT. If a name is not confirmed, say so and give a short probe query first (for example `SELECT TOP 1 *` on the table).
3. **Objects not in the reference.** A table, field or enum that the lookups do not find may be an ISV, partner or custom object (an extension), not a typo. Say so, do not guess its columns or values, and ask the user for their own schema export (the table's column list from their database, or the object from their AOT) before writing the query. Microsoft documentation does not cover these objects.

## Production

- Microsoft gives no direct SQL access to the production database of the cloud service.
- Read-only SELECT is fine through a query tool that runs inside the application and that the customer has sanctioned, or on a copy: a sandbox refreshed from production, a Synapse Link or Fabric copy, or a BYOD export database. Say which one the query is written for; column names and types can differ on analytics copies.
- Never suggest INSERT, UPDATE, DELETE or MERGE against production, by any route. Data fixes there go through supported routes (the application, data entities and DMF, X++ deployed as part of a package, or Microsoft support).

## Live reference lookups

When the Dr Dynamics F&O Reference tools are available (`search_objects`, `get_table`, `get_entity`, `get_enum`, `find_entities_for_table`):

- Look up every table, field, data entity and enum value before you name it in an answer. Cite the page URL the tool returns, and state the version the result shows.
- **Before writing a query**, call `get_table` for each table you use and take field names from the result. For every enum in a WHERE clause, CASE or join, call `get_enum` and use the integer values it returns. Where an enum value has no integer in the result, say so, and give a probe query to find it (for example `SELECT DISTINCT` on the column in a sandbox) instead of guessing the number.
- **Not found** means the name is not in the standard reference at that version. Say it may be custom, ISV or misspelt, and offer the closest names the tool returns. For a field that is missing from a table the tool does find, say "not found" in those words and offer the closest field names from that table's field list (similar spelling or meaning), with the table's page URL.
- System fields (`RECID`, `RECVERSION`, `DATAAREAID`, `PARTITION`, and `CREATEDDATETIME`, `CREATEDBY`, `MODIFIEDDATETIME`, `MODIFIEDBY` where the table turns them on) are often missing from the field list. A missing system field does not prove the column is absent: say it is unconfirmed and give a probe query.
- Keys returned as null mean "not in the reference data". They never mean the table has no keys. Say the keys could not be confirmed and check them in the AOT or the database before relying on them for joins.

When the tools are not available, follow step 2 above: mark the names **Unverified**, say how to check them, and start with a probe query.

## Product behaviour and process context

The F&O Reference gives names, not behaviour. When a query depends on how a feature works (posting, settlement, a status flow) and you can browse, check current Microsoft Learn first and say that the answer came from there. Cite the page you used. For a reconciliation or investigation framed by a business process, name the business process catalog end-to-end scenario it belongs to (for example Record to report, or Source to pay) using the map in the architect skill's Microsoft sources reference, and the ID shown on its Learn page.

## Where the data is in the client

When the user wants to check a result in the application, or asks where a field is shown, call `where_is_field` (or `find_navigation` for a page) and give numbered click steps from the primary path: the menu path, "Open a record" when it goes through a list page, then the tab and group for the field. Mention other menus in one line ("Also under: …"). Add the note "Standard path at the stated version; features, configuration keys, security roles, personalisation and customisations can change what you see." Never invent a path when the tools return nothing; say so and offer the closest names they return.

## Writing queries

- Read-only by default. One clear purpose per query.
- Follow the rules in `references/sql-guide.md`: joins on company and partition, empty-date and unset-reference conventions, UTC date-times, never summing across currencies, enums as integers with their labels explained.
- When the user wants several queries, give them in one script, each one runnable on its own, with a short comment block above each saying what it returns.
- Check every query against the T-SQL traps in `references/sql-guide.md` (aggregates over subqueries, NOT IN with NULLs, one-to-many joins inflating totals, GROUP BY expressions).

## Restricted query tool mode

Switch this mode on when the user says their query tool has limits (for example a query tool inside the application, or a reporting tool that runs one statement at a time). For the rest of the conversation:

- **No comments** in the SQL, neither line nor block comments. Explain each query in the answer text instead, numbered in the same order as the queries.
- **One statement per query.** No DECLARE or variables, no temp tables or table variables, no GO, no USE. Put parameters as literals in the WHERE clause and say which literals to change. Use derived tables (or a CTE, if the tool accepts one) instead of temp tables.
- **Dates as text.** Convert every date and date-time column in the SELECT list to text, for example `CONVERT(varchar(10), TRANSDATE, 23)` for a date and `CONVERT(varchar(19), CREATEDDATETIME, 120)` for a date-time, and say that date-times are UTC.
- **No NULLs in the output.** Wrap every column that can be NULL (outer-joined columns, aggregates over no rows, subquery results) in ISNULL or COALESCE with a neutral value (`0` or `''`).
- **Several queries, one file.** Deliver them together in one file, separated by a blank line, each runnable on its own (no query depends on another having run).
- Say at the end what you changed because of the tool's limits.

## Data fixes (DML)

Only on non-production copies, or as a script for a supported route. Always provide a runbook:
1. **Pre-flight**: count the rows that will change, with the exact WHERE clause.
2. **Before image**: select and save the rows (keys and the columns that will change).
3. **Change**: one statement, idempotent WHERE (re-running changes nothing), stamp the modified-by field with a change or ticket reference, and increase the record version.
4. **Verify**: count again and compare with the pre-flight; check the business result in the application (give the click steps to the page, as above).
5. **Evidence and rollback**: keep the before image and a rollback statement.

## Answering

Explain what each query returns and how to read the result. When a query is an investigation, say how to bucket the results by cause. When it should become a recurring monitor, say what would change (parameters, thresholds, scheduling).
