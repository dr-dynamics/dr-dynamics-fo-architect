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
- **Shared tables** have no `DATAAREAID` (for example the global address book, released vs shared products, the general ledger entry tables, the dimension framework tables, the document reference table). Join them on `RECID` references and `PARTITION`, and take the company from the field that holds it, never from a `DATAAREAID` join.
- **Document attachments (DocuRef)** have no `DATAAREAID`. The company of the record the attachment belongs to is `REFCOMPANYID`; `ACTUALCOMPANYID` is the company whose document type was used; normally the company the user was in when attaching, which can differ from `REFCOMPANYID`. Join to the parent record on `REFCOMPANYID` (to the parent's `DATAAREAID`), `REFRECID` (to its `RECID`), `REFTABLEID` and `PARTITION`. If the parent table is shared (no `DATAAREAID`), join on `REFRECID`, `REFTABLEID` and `PARTITION` only; `REFCOMPANYID` then holds the shared company value, not the user's company.
- **Table ids differ per environment.** Never hard-code a `REFTABLEID` (or any table id) value. Resolve it in the same query from the `SQLDICTIONARY` system table: the row with `FIELDID = 0` and `NAME` equal to the table name (upper case) holds the table's id in `TABLEID`. `SQLDICTIONARY` is a system table, so it is not in the reference lookups.
- **RecId references**: a field such as `PARTY`, `DEFAULTDIMENSION` or `LEDGERDIMENSION` holds the `RECID` of the target row. An unset reference is `0`, not NULL.
- **Table inheritance**: some hierarchies are stored in one table with an `INSTANCERELATIONTYPE` column that holds the table id of the concrete type (for example the party hierarchy). Filter on it when you need one subtype.
- **Date-effective tables** have `VALIDFROM` and `VALIDTO`. Filter for the record valid on the date you need, or you will get history rows as duplicates.

## 3. T-SQL traps

- **No aggregate over a subquery.** `SUM(CASE WHEN EXISTS (...) THEN 1 ELSE 0 END)` and similar fail with error 130 (an aggregate cannot contain a subquery). Pre-aggregate the inner part in a derived table (one row per key, with its count or flag), LEFT JOIN that derived table on the key, and aggregate the joined column.
- **NOT IN with NULLs.** `NOT IN (subquery)` returns no rows at all if the subquery returns one NULL. Use `NOT EXISTS` with a correlated subquery instead.
- **One-to-many joins inflate totals.** Joining a header to its lines (or a line to its transactions) repeats the header's amounts once per line, so COUNT and SUM come out too high. Aggregate each side to the join key before joining, or use `COUNT(DISTINCT key)` for counts. Never fix inflated sums with `SUM(DISTINCT ...)`: equal amounts collapse.
- **GROUP BY must repeat the SELECT expression.** When the SELECT list groups by a converted value (for example a date converted to text or to a month), the GROUP BY must use the same `CONVERT` expression, with the same type, length and style, or the query fails or groups at the wrong level.

## 4. Dates, times and empty values

- An empty date is stored as `1900-01-01`, not NULL. Filter with `> '1900-01-01'` to find set dates.
- Date-time fields are stored in **UTC**. The user interface shows them in the user's time zone, so a transaction near midnight can appear on a different day. Convert before comparing with what users see.
- An empty string is `''`, not NULL. F&O columns are generally not nullable.

## 5. Amounts, quantities and currencies

- Never add amounts in different currencies. Group by currency, or use the accounting-currency or reporting-currency amount fields where the table has them.
- General ledger account entries carry the amount in transaction, accounting and reporting currency; pick one deliberately and say which.
- Sign conventions: in the general ledger (AccountingCurrencyAmount) a debit is positive and a credit is negative. VendTrans and CustTrans follow the same rule: a vendor invoice is negative, a vendor payment is positive, a customer invoice is positive, a customer payment is negative. So in a reconciliation the difference is the subledger amount minus the ledger amount, never the sum. Inventory transactions: issues have negative quantities. State the convention you used.
- Quantities may be in different units of measure; check the unit before summing.

## 6. Ledger and dimensions

- A ledger account with dimensions is a `RECID` reference to the dimension combination table; its display value holds the readable "main account-dimension-…" string.
- Default dimensions on masters and documents are a `RECID` reference to a dimension set; the set items hold one row per dimension value.
- Reconcile a subledger to the ledger through the voucher and the subledger link fields, not by matching amounts alone.

## 7. Query hygiene

- Read-only, one purpose per query, `TOP n` while exploring.
- Filter on indexed fields (company, dates, account) on large tables; avoid functions on the filtered column.
- Do not run heavy queries on a database that users are working on.
- Keep the query and its result together as evidence of what was found.

## 8. Data changes (non-production or supported routes only)

- Production data in the cloud service is changed through the application, data entities and DMF, deployed X++ code, or Microsoft support, not by direct SQL.
- On a copy, follow the runbook in `SKILL.md`: pre-flight count → before image → one idempotent statement that stamps `MODIFIEDBY` with a change reference and adds 1 to `RECVERSION` → verify count → keep evidence and a rollback statement.
- Never update `RECID`, `DATAAREAID` or `PARTITION`.
- Posted financial data (vouchers, ledger entries, settled transactions) is not corrected by SQL. Correct it with a new transaction in the application.
