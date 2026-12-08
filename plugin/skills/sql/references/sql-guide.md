# F&O SQL guide

General conventions of the Dynamics 365 Finance & Operations database, for investigation on non-production copies. Verify table and field names in the user's own schema before relying on them.

## 1. Names and system columns

- Database tables use the AOT table name in upper case (for example the AOT table `CustTable` is `dbo.CUSTTABLE`). Fields are the AOT field names in upper case.
- System columns you will meet on most tables:
  - `RECID`: unique row id within the table; the target of most foreign keys.
  - `DATAAREAID`: company code, on company-specific tables only.
  - `PARTITION`: data partition; include it in joins.
  - `RECVERSION`: optimistic-concurrency counter; increase it on any update.
  - `CREATEDDATETIME`, `CREATEDBY`, `MODIFIEDDATETIME`, `MODIFIEDBY`: present only when the table has these properties switched on.
- Enums are stored as integers. Always say which integer means which label, and verify the values (they are not always 0, 1, 2 in order, and extensions add values).
- Some fields that look like one value are arrays in the AOT and appear as separate columns with a suffix (for example `FIELD`, `FIELD2_`, `FIELD3_`).

## 2. Joins

- **Company-specific to company-specific**: join on the business key **and** `DATAAREAID` **and** `PARTITION`. Missing the company join is the most common cause of duplicated rows.
- **Shared tables** have no `DATAAREAID` (for example the global address book, released vs shared products, the general ledger entry tables, the dimension framework tables). Join them on `RECID` references and `PARTITION`.
- **RecId references**: a field such as `PARTY`, `DEFAULTDIMENSION` or `LEDGERDIMENSION` holds the `RECID` of the target row. An unset reference is `0`, not NULL.
- **Table inheritance**: some hierarchies are stored in one table with an `INSTANCERELATIONTYPE` column that holds the table id of the concrete type (for example the party hierarchy). Filter on it when you need one subtype.
- **Date-effective tables** have `VALIDFROM` and `VALIDTO`. Filter for the record valid on the date you need, or you will get history rows as duplicates.

## 3. Dates, times and empty values

- An empty date is stored as `1900-01-01`, not NULL. Filter with `> '1900-01-01'` to find set dates.
- Date-time fields are stored in **UTC**. The user interface shows them in the user's time zone, so a transaction near midnight can appear on a different day. Convert before comparing with what users see.
- An empty string is `''`, not NULL. F&O columns are generally not nullable.

## 4. Amounts, quantities and currencies

- Never add amounts in different currencies. Group by currency, or use the accounting-currency or reporting-currency amount fields where the table has them.
- General ledger account entries carry the amount in transaction, accounting and reporting currency; pick one deliberately and say which.
- Sign conventions differ by table (debit positive / credit negative in the ledger; quantities negative for issues in inventory transactions). State the convention you used.
- Quantities may be in different units of measure; check the unit before summing.

## 5. Ledger and dimensions

- A ledger account with dimensions is a `RECID` reference to the dimension combination table; its display value holds the readable "main account-dimension-…" string.
- Default dimensions on masters and documents are a `RECID` reference to a dimension set; the set items hold one row per dimension value.
- Reconcile a subledger to the ledger through the voucher and the subledger link fields, not by matching amounts alone.

## 6. Query hygiene

- Read-only, one purpose per query, `TOP n` while exploring.
- Filter on indexed fields (company, dates, account) on large tables; avoid functions on the filtered column.
- Do not run heavy queries on a database that users are working on.
- Keep the query and its result together as evidence of what was found.

## 7. Data changes (non-production or supported routes only)

- Production data in the cloud service is changed through the application, data entities and DMF, deployed X++ code, or Microsoft support, not by direct SQL.
- On a copy, follow the runbook in `SKILL.md`: pre-flight count → before image → one idempotent statement that stamps `MODIFIEDBY` with a change reference and adds 1 to `RECVERSION` → verify count → keep evidence and a rollback statement.
- Never update `RECID`, `DATAAREAID` or `PARTITION`.
- Posted financial data (vouchers, ledger entries, settled transactions) is not corrected by SQL. Correct it with a new transaction in the application.
