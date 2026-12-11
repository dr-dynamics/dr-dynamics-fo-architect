# Review areas

Checklists by review type. Each line is something to confirm; a "no" or "unknown" becomes a Risk or an Issue. Written from practitioner experience. For Microsoft's own guidance follow the links at the end.

## Solution blueprint review (starts in Discover, completed through Initiate; can be repeated at any phase)

- **Scope and processes**: scope defined by end-to-end process; each process mapped to standard, configuration, extension, ISV or out of scope; differentiating processes identified.
- **Organisation model**: legal entities, operating units, intercompany flows and shared data decided and documented.
- **Requirements**: written as business outcomes with priorities and owners; traceable to processes and test cases.
- **Gaps**: every extension justified against standard; ISVs assessed for fit, roadmap and update cadence.
- **Integrations**: inventory complete with pattern, volume, frequency, error handling and owner per interface.
- **Data**: migration scope, history strategy, data quality ownership and reconciliation approach agreed.
- **Security**: role design approach, SoD rules and licence impact understood.
- **Reporting**: operational, analytical, financial and regulatory reporting each have a tool and an owner.
- **Non-functional**: volumes, peaks, performance targets, availability, data residency and retention documented.
- **Environments and ALM**: environment plan, source control, build and release process, service update policy.
- **Testing**: strategy with levels, entry/exit criteria and a regression approach.
- **Cutover and go-live**: approach and rough timeline known; production request lead time planned.
- **Support**: post go-live support model and owner named.
- **Governance**: steering, design authority, decision log, risk log, change control.
- **People**: sponsor engaged; key users named and given time; change and training plan exists.

## Data migration review

- Entity list with sequence and dependencies; standard data entities used where possible.
- Data quality ownership in the business; cleansing started; rules agreed.
- Number of mock migrations planned; timings measured; volumes production-like.
- Reconciliation per entity (counts, totals, samples) and finance balances to legacy trial balance.
- Opening balances, open AR/AP, open orders, stock and fixed assets approach.
- Environment for migration separate from UAT.
- Sign-off process per entity; rollback point in cutover.

## Integration review

- Pattern per interface fits volume and latency (no bulk loads over synchronous OData).
- Authentication, throttling and service accounts designed.
- Idempotency, retry, dead-letter and replay designed and tested.
- Central monitoring and alerting with a named owner.
- Integration testing with real volumes before UAT; mock endpoints available.
- Master-data ownership per shared record; Dual-write justified where used.

## Security review

- Roles built from standard roles, duties and privileges; custom roles justified.
- SoD rules defined; conflicts resolved or formally accepted.
- Real roles used in UAT.
- Licence requirements per role known and budgeted.
- Joiner/mover/leaver and periodic access review processes owned.
- Audit and logging approach proportionate.

## Performance review

- Critical processes listed with volumes and targets.
- Performance test planned in a production-like environment.
- Batch design: groups, priorities, schedule, dependencies, window.
- Extensions on high-volume tables reviewed for set-based logic and indexes.
- Reporting load kept off the transactional database where heavy.

## Test review

- Test levels defined with entry/exit criteria.
- End-to-end process tests including integrations, reports and documents.
- Key users write and run UAT; test data looks like production.
- Defect severity definitions and triage cadence; go-live criteria for open defects.
- Regression suite for service updates, ideally automated.

## Cutover and go-live readiness review

- Cutover plan at hour level, rehearsed, with timings from mocks.
- Go/no-go criteria and checkpoints; rollback criteria and decision owner.
- UAT signed off; open defects within agreed limits.
- Data migration signed off by the business.
- Integrations, batch jobs, alerts and print/document outputs configured for production.
- Users trained, access granted with real roles, communications sent.
- Hypercare team, support model and escalation paths ready from day one.
- First month-end close planned and supported.
- Production environment requested in time.

## Post go-live health check

- Hypercare exit criteria met; open issues triaged with owners.
- Batch and integration failures monitored daily.
- Month-end close time and reconciliation issues tracked.
- Workarounds and manual journals inventoried.
- Service update policy and regression ownership in place.
- Adoption measured (usage, support tickets, process KPIs).

## Microsoft guidance to cite

- Implementation guidance (Success by Design): "What is the Dynamics 365 implementation guide?"
- Success by Design phases and reviews: "Introduction to Success by Design"
- Prepare to go live: "Prepare to go live"
- Go-live checklist: "Use the go-live checklist to make sure your solution is ready for go-live"
- Prepare for go-live (finance and operations): "Prepare for go-live"
- Business process catalogue: "Introduction to the business process catalog for Dynamics 365 apps and services"
- End-to-end scenarios with catalog IDs: "What are the end-to-end scenarios and business processes in Dynamics 365?"
- Chapter by chapter, and each end-to-end scenario's pages: the architect skill's map, `../architect/references/microsoft-sources.md`.
