# Where to check current facts

Search Microsoft Learn for the page title; cite the link you find. With the Microsoft Learn tools, use `microsoft_docs_search` for the title and `microsoft_docs_fetch` for the page; without them, search the web for the title.

For Success by Design chapters and the business process catalog end-to-end scenarios (with their catalog IDs), see the section "Map: Success by Design and the business process catalog" at the end of this file.

Start here when an answer depends on current product behaviour, release content or Microsoft's published guidance. Cite the page you used. Microsoft pages change; if a title has moved, search for the topic and cite the current page.

## Implementation guidance (Success by Design)

- Dynamics 365 implementation guidance (overview): "What is the Dynamics 365 implementation guide?"
- Success by Design: "Introduction to Success by Design"
- Dynamics 365 guidance hub: "What is Dynamics 365 guidance?"
- Prepare to go live: "Prepare to go live"
- Go-live checklist: "Use the go-live checklist to make sure your solution is ready for go-live"

## Business process catalogue

- About the business process catalogue (and where to download it): "Introduction to the business process catalog for Dynamics 365 apps and services"
- Build process-focused solutions: "Build quality with optimized and standardized business processes"

## Finance and operations product documentation

- Finance and operations documentation home: "Finance and operations application documentation"
- Prepare for go-live (finance and operations): "Prepare for go-live"
- Finance documentation: "Microsoft Dynamics 365 Finance documentation"
- Supply Chain Management documentation: "Microsoft Dynamics 365 Supply Chain Management documentation"

## Platform, integration and data

- Integration overview: "Integration between finance and operations apps and third-party services"
- Data entities and data packages: "Data management overview"
- Optimize data migration: "Optimize data migration for finance and operations apps"
- Data management (implementation guide): "Manage data in finance and operations apps"
- Copy a sandbox database to production: "Golden configuration promotion"
- Upgrade from AX 2012 (cutover): "Upgrade from AX 2012 - Go live (Cutover)"
- Business Events: "Business events overview"
- Dual-write overview: "Dual-write overview"
- Electronic Reporting: "Electronic reporting (ER) overview"
- Batch processing: "Batch processing overview"
- Role-based security: "Role-based security"
- Extensibility home: "Extensibility home page"
- Chain of Command (method wrapping): "Class extension - Method wrapping and Chain of Command"
- Regression Suite Automation Tool (check its deprecation status): "Regression suite automation tool (RSAT)"
- Compare regression testing tools (implementation guide): "Options for regression testing"

## Releases, roadmap and service updates

- Microsoft roadmap (AI at Work roadmap; Dynamics 365 items publish here since September 2026), on the Microsoft 365 site: "Microsoft Copilot Roadmap"
- Announcement of the move to continuous roadmap publishing, on the Microsoft Dynamics 365 Blog: "Moving beyond release waves with the AI at Work roadmap"
- Release plans (archive, for features dated before June 2026): "Release plans for Dynamics 365 and Power Platform"
- Release and update schedule: "Dynamics 365 and Power Platform release schedules"
- One Version service updates: "One Version service updates overview"
- Removed or deprecated features (finance and operations): "Removed or deprecated features in previous releases"

## Training

- Implement finance and operations apps (learning path): "Implement finance and operations apps"

## Object names (tables, data entities, enums)

- The Dr Dynamics F&O Data Reference (standard tables, data entities and enums): use its lookup tools, when available.

## Map: Success by Design and the business process catalog

Navigation only. This section holds Microsoft Learn page titles, catalog IDs and our own search keywords. It holds no Microsoft text: read the page itself for the content.

Titles read from the live Microsoft Learn table of contents of the Dynamics 365 guidance hub on 11 December 2026. Microsoft renames and moves pages; if a title is not found, search for the keywords and cite the page you land on.

### How to use this map

- **If the Microsoft Learn tools are available** (`microsoft_docs_search`, `microsoft_docs_fetch`): search with `microsoft_docs_search` for the page title (add "Dynamics 365" and the keywords if the first search misses), then fetch the page with `microsoft_docs_fetch` before stating any product or methodology fact. Cite the page you used, with its link.
- **Otherwise**: search the web for the page title plus "Microsoft Learn", read the page if you can, and cite it. If you cannot browse, give the title so the user can find it, and mark the fact as not checked.
- Quote catalog IDs as the live page shows them, not from memory or from this section alone. If the page and this section differ, the page wins: say so.

### Success by Design

Microsoft's implementation method for Dynamics 365, published in the implementation guide on the guidance hub. Start page title: "Introduction to Success by Design". Overview of the guide: "Introduction to the implementation guide".

#### Phases (our summary)

| Phase | In one line | Learn page title |
|---|---|---|
| Discover | Shape the business case, scope and high-level solution approach, and pick the implementation strategy. | Discover phase |
| Initiate | Turn the approach into a design and a plan: workstreams, processes in scope, environments, governance. | Initiate phase |
| Implement | Build, extend, integrate and test against the agreed design, closing the risks the blueprint found. | Implement phase |
| Prepare | Get the solution, the data, the people and production ready, and decide go or no-go. | Prepare phase |
| Operate | Run, support and keep improving the live solution through service updates. | Operate phase |

#### Reviews (our summary)

| Review | In one line |
|---|---|
| Solution Blueprint Review | An early, whole-solution check of the design, plan and approach to find architectural risks before they are costly. Current Learn starts it in Discover and carries it into Initiate. |
| Implementation reviews | Deeper follow-up reviews of specific design areas and practices (such as data, security, integration, ALM, testing) that the blueprint flagged, held while the build can still change. |
| Go-live readiness review | A final check, before cutover, that the solution, data, people and production are ready to go live. |

Learn also describes the blueprint moving from a point-in-time review to one that is kept current through the project; check the page before you describe how a review runs today. For the workshop versions run with FastTrack, search: "Solution blueprint workshops", "Implementation workshops", "Go-live readiness workshops".

#### Implementation guide chapters

Search keywords are ours.

**Discover**

| Chapter | Learn page title | Search keywords |
|---|---|---|
| Implement cloud solutions | Implement cloud solutions with Dynamics 365 | cloud mindset, SaaS, evergreen, customise vs extend, on-premises migration |
| Drive app value | Overview (in "Drive app value"); search "Drive app value" | digital transformation, value map, phases and increments, minimum viable product |
| Implementation strategy | Implementation strategy overview | methodology, deployment and release strategy, adoption, change management |

**Initiate**

| Chapter | Learn page title | Search keywords |
|---|---|---|
| Solution architecture design pillars | Introduction to solution architecture | vision, processes, people, data, technology, methodology, design document |
| Functional and technical design | Create a functional and technical design document | FDD, TDD, design document, solution design |
| Process-focused solution | Implement based on business processes | business processes, fit-to-standard, fit-gap, requirements, process maturity |
| Fit-to-standard and fit-gap | Do fit-to-standard and fit-gap analysis | fit-to-standard, fit-gap, gaps, standard first |
| Environment strategy | Environment strategy overview | tenant, environments, global deployment, sandbox, production |
| Project governance | Introduction to project governance | goals, project organisation, approach, project plan, steering |
| Manage change | Change management overview | organisational change, readiness, expectations, transition, handover |
| Organisation structure | Define the organizational structure of the business | legal entities, organisation model, departments |

**Implement**

| Chapter | Learn page title | Search keywords |
|---|---|---|
| Application lifecycle management | Application lifecycle management overview | ALM, source control, branching, build, deployment, workshop |
| Performance | Performance overview | performance design, performance testing, workshop, issues |
| Extend your solution | Extend your solution - overview | extensions, extensibility, ISV, customisation, finance and operations |
| Integration | Integrate with other solutions - overview | integration platform, design, patterns, challenges |
| Testing strategy | Testing strategy overview | test types, test plan, UAT, regression testing |

**Prepare**

| Chapter | Learn page title | Search keywords |
|---|---|---|
| Prepare to go live | Prepare for go-live | go-live readiness, production readiness, cutover, go-live checklist |
| Cutover | Cutover strategy | cutover plan, rehearsal, go/no-go, rollback |
| Go-live checklist | Go-live checklist | readiness criteria, sign-off |
| Training strategy | Introduction to the training strategy | training plan, audience, schedule, delivery |

**Operate**

| Chapter | Learn page title | Search keywords |
|---|---|---|
| Service the solution | Service the solution - Overview | service health, service updates, environment maintenance |
| Transition to support | Transition to support - Overview | support scope, support model, support organisation, hypercare |
| Manage data | Overview of data management | data architecture, configuration data, data migration, finance and operations |

**Cross-phase chapters (guidance hub, outside the phase list)**

| Chapter | Learn page title | Search keywords |
|---|---|---|
| Security | Security strategy | security controls, finance and operations security, day one priorities |
| Reporting and analytics | Overview (in "Business intelligence, reporting, and analytics"); search "Reporting and analytics strategy" | reporting strategy, data estate, analytics |
| Administration | Administrative process overview | administration, operations |

Each chapter usually also has a "Checklist" and a "Case study" page: search "<chapter> checklist".

### Business process catalog

Microsoft's catalog of business processes for Dynamics 365, organised from end-to-end scenarios down to individual processes. The full catalog is a Microsoft download, updated at least four times a year; this plugin does not ship it. Below end-to-end level, look processes up live on Learn.

- About the catalog: "Introduction to the business process catalog"
- The list of scenarios: "What are the end-to-end scenarios and business processes in Dynamics 365?"
- What changed in the latest version: "What's new or changed in the business process catalog"

#### End-to-end scenarios

Catalog IDs as Learn lists them (read 11 December 2026). For each, search the introduction, overview or areas page by its title.

| ID | End-to-end scenario | Introduction page title | Overview page title | Areas page title |
|---|---|---|---|---|
| 10 | Acquire to dispose | Dynamics 365 acquire to dispose business process areas | Overview of the Acquire to dispose end-to-end business process | Overview of the Acquire to dispose business process areas |
| 20 | Case to resolution | Help organizations manage case to resolution processes | Overview of case to resolution end-to-end business process flow | Overview of case to resolution business process areas |
| 30 | Concept to market | Introduction to concept to market end-to-end business process | Concept to market end-to-end business process flow overview | Overview of the Concept to market areas |
| 40 | Design to retire | Introduction to the design to retire end-to-end business process | Overview of the design to retire end-to-end business process flow | Overview of the Design to retire process areas |
| 50 | Forecast to plan | Introduction to the forecast to plan business processes | Overview of forecast to plan end-to-end business process flow | Overview of the Forecast to plan business process areas |
| 55 | Hire to retire | Introduction to the hire to retire end-to-end business process | Overview of the hire to retire end-to-end business process flow | Overview of Hire to retire business process areas |
| 60 | Inventory to deliver | Introduction to inventory to deliver business process | Overview of inventory to deliver end-to-end business process | Overview of the Inventory to deliver business process areas |
| 65 | Order to cash | Manage orders in the order to cash end-to-end business process | Order to cash end-to-end business process flow overview | Overview of the Order to cash end-to-end business process |
| 70 | Plan to produce | Introduction to the plan to produce end-to-end business process | Overview of the Plan to produce end-to-end business process | Overview of the Plan to produce business process areas |
| 75 | Source to pay | Help organizations manage the procure to pay business processes | Source to pay end-to-end overview | Overview of the Source to pay business process areas |
| 80 | Project to profit | Help organizations manage their project to profit processes | Project to profit end-to-end business process flow overview | Overview of the Project to profit business process areas |
| 85 | Prospect to quote | Introduction to the prospect to quote end-to-end business process | Prospect to quote end-to-end business process flow overview | Overview of the Prospect to quote business process areas |
| 90 | Record to report | Introduction to the record to report end-to-end business process | Overview of the record to report end-to-end business process | Overview of the Record to report business process areas |
| 93 | Rent to return | (none yet) | (none yet) | Overview of the Rent to return process areas |
| 95 | Service to deliver | Introduction to the service to deliver end-to-end scenario | Overview of the service to deliver end-to-end business process | Overview of the Service to deliver business process areas |
| 99 | Administer to operate | Introduction to the administer to operate process | Administer to operate end-to-end overview | Overview of the Administer to operate business process areas |

If a title above misses, search "<scenario> introduction", "<scenario> overview" or "<scenario> areas" with "Dynamics 365".

#### Which scenario a topic usually sits in (our pointers, confirm on Learn)

- Vendors, purchasing, vendor invoices, accounts payable, payments to suppliers: Source to pay.
- Customers, sales orders, customer invoices, accounts receivable, credit and collections: Order to cash.
- General ledger, budgets, financial close, consolidation, financial reporting: Record to report.
- Fixed assets and asset maintenance: Acquire to dispose.
- Warehouse, inventory levels, inbound and outbound goods: Inventory to deliver.
- Demand forecasting and master planning: Forecast to plan.
- Production and manufacturing: Plan to produce.
- Products and product lifecycle: Design to retire.
- Projects, project accounting and billing: Project to profit.
- Workers, HR, time and attendance: Hire to retire.
- System administration, security, data, support, business continuity: Administer to operate.
