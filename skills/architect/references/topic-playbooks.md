# Topic playbooks

One section per area. Each gives the decisions that matter, the red flags to probe, and the questions to ask the team. These are a practitioner's checklists, not Microsoft text; for Microsoft's own guidance follow the links in `microsoft-sources.md`.

Contents: 1 Implementation architecture · 2 Environments and ALM · 3 Integration · 4 Data migration · 5 Security and compliance · 6 Performance · 7 Testing · 8 Cutover and go-live · 9 Post go-live and support · 10 Change management and adoption · 11 Finance design · 12 Extensions and ISVs · 13 Reporting and analytics

---

## 1. Implementation architecture and solution design

**Key decisions**
- Scope by end-to-end process (record to report, order to cash, source to pay, and so on), not by module. Use Microsoft's business process catalogue as the baseline and mark each process: standard / configure / extend / ISV / out of scope.
- Legal-entity model and what is shared (global address book, shared products, centralised payments, intercompany).
- Rollout strategy: big bang vs phased by country, entity or process; template-and-rollout for multi-country.
- Where each master-data domain is mastered and how it flows.
- What is in F&O, what stays in satellite systems, and the integration pattern between them.
- Non-functional requirements written down early: volumes, peak windows, response times, availability, data residency, retention.

**Red flags**
- Requirements written as "as-is system screens" rather than business outcomes.
- Fit-gap done by module owners in isolation; nobody owns the end-to-end flow.
- Many gaps solved by extension before standard alternatives were tested in a sandbox.
- No solution blueprint document, or one that is never updated after design.
- Volumes and peak loads unknown at design sign-off.

**Ask the team**
- Which processes are differentiating (worth extending) and which are commodity (adopt standard)?
- Who signs off the blueprint, and when is it re-reviewed?
- What is the single biggest volume or timing constraint in the business?
- Which decisions are still open, who owns each, and by when?

---

## 2. Environments and ALM

**Key decisions**
- Environment plan per phase: development, build, test/UAT, training, data migration, pre-production (performance and go-live rehearsal), production. Who owns each and how fresh its data must be.
- Source control and branching (Azure DevOps or GitHub), build pipeline, deployable packages, and release cadence.
- How Microsoft service updates are taken: which environments get them first, regression scope, and who approves.
- Configuration management: golden configuration environment vs data packages vs a mix; how configuration moves between environments.

**Red flags**
- Developers sharing one environment, or code moved by copying files.
- No automated build; packages built on a developer machine.
- UAT on an environment that is also used for data migration trials.
- Production configuration done by hand with no record.
- Service updates paused repeatedly with no regression plan.

**Ask the team**
- How does a change get from a developer to production, step by step, and who approves each step?
- How long does a database refresh take, and who can request one?
- Which environment is the master for configuration?
- What is the plan for the next service update, and what is the regression scope?

---

## 3. Integration

**Key decisions**
- An integration inventory: each interface with direction, trigger, frequency, volume, latency need, error handling and owner.
- Pattern per interface:
  - **Synchronous OData**: low volume, user-driven, near-real-time reads or writes.
  - **Custom service**: an operation that needs business logic or a specific contract.
  - **Recurring data jobs / DMF packages**: batch, high volume, file-based or scheduled.
  - **Business Events**: F&O tells the outside world something happened (push, event-driven).
  - **Dual-write**: near-real-time sync with Dataverse when the customer engagement apps or Power Platform need F&O master data (cross-product; check capacity and mapping limits).
  - **Middleware** (Logic Apps, Service Bus, Event Grid, or an iPaaS): routing, transformation, retry, monitoring.
- Authentication (Microsoft Entra app registrations), throttling and priority-based throttling settings.
- Monitoring and alerting: who sees a failed message, and how it is replayed.

**Red flags**
- OData used for bulk loads or high-volume nightly sync.
- Point-to-point integrations each with their own error handling and no central monitoring.
- No idempotency: a retried message creates a duplicate document.
- Integration testing left to UAT; no test harness or mock endpoints.
- Dual-write chosen "because it is real time" without checking whether real time is needed.

**Ask the team**
- For each interface: what happens to the business if it is down for four hours?
- How are failed messages detected, corrected and replayed, and by whom?
- What are the peak volumes per hour, and have they been tested?
- Which system is master for each shared record?

---

## 4. Data migration

**Key decisions**
- **Upgrade or migrate.** From Dynamics AX 2012 R2/R3 the supported route is a data upgrade with Microsoft's upgrade toolkit, run in a sandbox, unless the business has chosen a fresh start. AX 2009 has its own data migration tool. Any other source is a migration through the Data Management Framework. Decide this first: it changes tooling, rehearsals and cutover. On the upgrade route, run the first data upgrade in a cloud-hosted or VHD development environment (Unified Developer Experience environments are not supported for upgrades), then in a sandbox.
- **Scope**: which entities and which history (open items and balances only, summary history as journals, or full history), and where history will be reported from if it is not migrated.
- **Ownership**: the business owns data quality and sign-off per entity; the project owns tools and loads.
- **Tooling**: Data Management Framework with standard data entities and data packages; sequencing and dependencies between entities; cleansing and mapping in a staging layer outside F&O. Some standard entities are built for OData rather than bulk loads: test them at volume, and build an optimised entity only when one cannot meet the window.
- **Where the final load runs.** Microsoft's documented go-live route is to load and validate the data in a sandbox, then copy that database to production. Loading straight into production is the alternative. The choice drives the cutover plan, the rehearsals and where sign-off happens.
- **Rehearsals**: number and timing of mock migrations, with timings measured for the cutover plan.
- **Reconciliation**: counts, control totals and samples per entity; finance balances to the legacy trial balance; agreed before the first mock.
- **Personal and financial data in extracts and staging**: who can access it, where it is stored, and when it is deleted.

**Performance levers to test in mocks** (standard; confirm on the "optimize data migration" Learn page)
- Run imports in batch mode, in a dedicated data migration batch group with most capacity assigned.
- Import threshold record count and Import task count per entity (Data management → Framework parameters → Entity settings → Configure entity execution parameters). Entities with a custom import sequence only support one task.
- Set-based processing where the entity supports it (for example, the general journal entity for opening balances).
- Change tracking off on migrated entities during loads; business validations and business logic on import only where the data is not yet proven clean.
- Clean staging tables between runs; update statistics in sandboxes before large loads.
- Dual-write maps, alerts, workflows and integrations that would fire on load are paused.

**Red flags**
- Only one trial migration planned, or none with production-like volumes.
- Data cleansing not started at design.
- No reconciliation rules agreed before the first mock.
- Custom migration code where a standard entity would do.
- Migration and UAT competing for the same environment.
- An AX 2012 source treated as a migration (or a fresh start treated as an upgrade) without an explicit decision.
- The final load planned in production with no timed rehearsal, and the sandbox-to-production copy never considered.

**Ask the team**
- Are we upgrading or migrating, and who decided?
- Who in the business signs off each migrated entity?
- How long did the last mock take end to end, and does it fit the cutover window?
- Will the final load run in a sandbox and be copied to production, or run in production?
- How will opening balances, open AR/AP, open orders and stock be reconciled?
- What is the rollback point if migration fails during cutover?

**Microsoft guidance**
- Optimize data migration: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/sysadmin/optimize-data-migration
- Data management in the implementation guide: https://learn.microsoft.com/dynamics365/guidance/implementation-guide/data-management-product-specific-fo
- Copy a sandbox database to production (golden configuration promotion): https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/database/dbmovement-scenario-goldenconfig
- Importing vouchers with the general journal entity: https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/data-entities/tips-tricks-import-general-journal-entity
- Upgrade from AX 2012 (cutover): https://learn.microsoft.com/dynamics365/fin-ops-core/dev-itpro/migration-upgrade/2012-upgrade-cutover

---

## 5. Security and compliance

**Key decisions**
- Role design from standard roles, duties and privileges; custom roles only where standard does not fit.
- Segregation of duties rules defined and enforced, and conflicts resolved before go-live.
- Data security (extensible data security policies, record-level restrictions) only where truly required.
- Licence impact of role design (each role maps to a licence requirement).
- Audit: database logging used sparingly, change tracking on sensitive setup, user access reviews.

**Red flags**
- Everyone tested as System administrator; role testing left to the last week.
- Copies of standard roles edited instead of extending with duties.
- Licence cost discovered after roles are built.
- No owner for user access reviews after go-live.

**Ask the team**
- Have the real roles been used in UAT?
- Which SoD conflicts exist today, and who accepted each one?
- What is the joiner/mover/leaver process for F&O access?

---

## 6. Performance

**Key decisions**
- Performance-critical processes listed with volumes and target times (posting, MRP, invoicing, integrations, batch windows).
- Batch architecture: batch groups, priority-based scheduling, overnight window, dependencies.
- A performance test in a production-like environment before go-live, for the critical processes.
- Telemetry and monitoring (Lifecycle Services / Power Platform admin tools, application insights where set up).

**Red flags**
- No performance test, or tests run with a few hundred records.
- Custom code with queries inside loops or no indexes on custom tables.
- Batch jobs all at midnight in one group.
- Heavy reporting run directly against the transactional database.

**Ask the team**
- What are the three processes that would stop the business if they ran twice as slowly?
- What is the batch window, and what runs in it?
- Which extensions touch high-volume tables, and were they reviewed for performance?

---

## 7. Testing

**Key decisions**
- Test strategy with levels: unit, functional (process), end-to-end, integration, regression, performance, security/role, UAT, and mock cutover / go-live rehearsal.
- Test cases traced to business processes and requirements; entry and exit criteria per level.
- Regression approach for service updates and later releases, ideally automated. Check the current status of Microsoft's own tooling before recommending it (the Regression Suite Automation Tool is marked for deprecation), and compare third-party tools built on task recordings.
- Defect management: severity definitions, triage cadence, and who decides go/no-go on open defects.

**Red flags**
- UAT is the first time end-to-end processes are run.
- Test data that does not look like production.
- No regression suite, so every service update is a manual scramble.
- Testing done by consultants only; key users not involved until UAT.

**Ask the team**
- Which end-to-end processes have been run start to finish, including integrations and reports?
- What are the exit criteria for UAT, and who signs them?
- How many open defects of each severity are acceptable at go-live?
- How will regression be run for the first service update after go-live?

---

## 8. Cutover and go-live

**Key decisions**
- Cutover plan at hour level: tasks, owners, durations (from mock runs), dependencies, go/no-go checkpoints and the rollback decision point.
- Legacy freeze, final data extracts, open-item migration, and business continuity during the blackout.
- Where the final data load runs: in a sandbox copied to production, or directly in production. Rehearse the one you choose, with timings.
- Go-live readiness review against a checklist (Microsoft publishes one; see links) covering solution, data, integrations, security, performance, support and people.
- Production environment request timing and lead time.

**Red flags**
- Cutover plan not rehearsed end to end.
- No rollback criteria, or rollback criteria nobody will apply.
- Go-live date fixed before UAT exit criteria are met.
- Support team and hypercare not ready on day one.

**Ask the team**
- How long did the last rehearsal take, and what failed?
- What exactly triggers a rollback, and who makes the call?
- Who is on call in the first week, for each area, and how are issues raised?

---

## 9. Post go-live and support

**Key decisions**
- Hypercare duration, exit criteria and handover to business-as-usual support.
- Support model: first line (key users), second line (internal or partner), third line (Microsoft, ISVs); who raises Microsoft support tickets.
- Ongoing update policy, regression ownership and release calendar.
- Monitoring of batch jobs, integrations, and month-end.

**Red flags**
- Hypercare ends on a date, not on criteria.
- No owner for service updates after the project team leaves.
- First month-end close not rehearsed or not supported.

**Ask the team**
- What are the hypercare exit criteria?
- Who owns the system after the project closes, and do they have the skills and budget?
- Who watches failed batch jobs and integration errors every morning?

---

## 10. Change management and adoption

**Key decisions**
- Sponsor and change network: an engaged executive sponsor, business process owners and a key-user network with time freed up for the project.
- Impact assessment per role: what changes in each person's daily work.
- Training approach by role: train-the-trainer with key users, task guides and job aids, training environment with realistic data, timing close to go-live.
- Communication plan: why the change, what changes, when, and where to get help.
- Adoption measures after go-live: usage, workarounds, open support tickets, process KPIs.

**Red flags**
- Change management treated as "training in the last two weeks".
- Key users not released from their day jobs.
- Processes redesigned but job roles, approvals and policies not updated to match.
- No measure of adoption after go-live.

**Ask the team**
- Which roles change the most, and have they seen the new process?
- How much time per week do key users really spend on the project?
- How will you know in three months whether people use the system as designed?

---

## 11. Finance design

**Key decisions**
- Chart of accounts (shared or per entity), main account categories, financial dimensions and account structures; advanced rules; default dimensions and how they flow from masters to transactions.
- Posting profiles for customers, vendors, inventory, projects and fixed assets; the subledger-to-ledger reconciliation approach.
- Intercompany and centralised processing (payments, purchasing, invoicing) and the elimination approach for consolidation.
- Tax setup and localisation per country; electronic invoicing and reporting obligations.
- Bank and cash: bank statement import and reconciliation, payment formats, cash flow forecasting.
- Period close: checklist, owners, and which batch jobs must run before close.

**Red flags**
- Dimensions designed for reporting needs that would be better served by the reporting layer.
- Too many dimensions on every account structure, with no clear owner.
- Manual journals as the plan for recurring corrections.
- Localisation requirements discovered in UAT.

**Ask the team**
- Which reports does finance need on day one, and from which dimensions?
- How will each subledger be reconciled to the ledger at month-end?
- Which countries have electronic invoicing or reporting deadlines in the next two years?

---

## 12. Extensions and ISVs

**Key decisions**
- Every extension justified against standard and configuration, with a business owner.
- Extension model only (no overlayering): Chain of Command, event handlers, extension classes, extensible enums and data entities.
- ISV selection: product fit, roadmap, update cadence aligned with Microsoft's service updates, support model and licensing.
- Code review and performance review for extensions on high-volume processes.

**Red flags**
- Extensions copying large blocks of standard code.
- ISVs that lag behind Microsoft service updates.
- No one owns an ISV relationship after go-live.

**Ask the team**
- For each extension: what would happen if we used standard instead?
- How quickly does each ISV certify against a new service update?
- Who reviews extension code for upgrade safety and performance?

---

## 13. Reporting and analytics

**Key decisions**
- Operational reports in F&O (standard reports, workspaces, Electronic Reporting for regulatory and document output) vs analytical reporting in Power BI on exported data (Synapse Link / Fabric, data lake).
- Financial reporting tool and the row/column/tree design.
- Data ownership and refresh cadence for analytics.

**Red flags**
- Dozens of custom SSRS reports copied from the legacy system.
- Analytics built directly on the transactional database.
- Regulatory output built as code instead of Electronic Reporting configurations.

**Ask the team**
- Which reports are truly needed on day one?
- Who owns the analytics data platform and its refresh?
