---
tags: [orra-erp, ui-ux, business-process, consolidated-report]
aliases: [Consolidated Report, Business Process and UI-UX Refactoring Report, Gap Analysis]
Up: [[00 Start Here]]
---

# ORRA-ERP — Consolidated Construction Management Business Process, System Gap Analysis, and UI/UX Refactoring Report

Prepared: November 30, 2026 | Intended audience: ORRA Management, System Analysts, UI/UX Designers, Developers, and Quality Assurance Team

> [!summary] What this note is
> A full consolidation of three construction-management benchmark studies (Procore, Autodesk Construction, monday.com) against the existing [[16 Platform Benchmarking (Procore, Monday, Payroll)|Platform Benchmarking]], [[17 UI-UX Design Plan]], [[18 UI-UX Sample Images]], and [[19 Design Revision Visual Templates]] notes, plus the actual EasyConstruct/Orra-ERP documentation. It supersedes those four notes as the single reference for business-process direction and UI/UX direction — read **this note first**, then drop into 16–19 only for the supporting detail they still hold (raw benchmarking tables, raw reference screenshots, the four illustrative WP7-style mockups). See §19 (added below, after the original report) for why the UI/UX direction still needs more work even after this consolidation, and what a genuinely new interface — not a refactor — would need to look like.

---

# 1. Executive Summary

## 1.1 Purpose of the report

This report consolidates three construction-management benchmark studies and the existing EasyConstruct and Orra-ERP documentation to establish a unified direction for the development of Orra-ERP.

The objective is to determine:

1. What an actual construction-management business process looks like.
2. How construction-management workflows should operate from project initiation through project completion.
3. Which functionalities EasyConstruct already provides.
4. Which existing functionalities need to be refactored to match ORRA's actual operations.
5. Which missing functionalities need to be implemented.
6. How the redesigned interface can accommodate employees with different levels of computer literacy.

The intended result is not a direct copy of Procore, Autodesk, or monday.com.

It is a construction operations and information management platform that follows ORRA's actual procedures.

## 1.2 The consolidated product direction

**PROCORE** — Construction workflow foundation. How construction projects, technical records, site activities, approvals, and handover should operate.

**AUTODESK CONSTRUCTION** — Connected information management. How documents, revisions, drawings, project records, and decisions remain connected.

**MONDAY.COM** — User interaction and visual simplicity. How users understand their responsibilities, see progress, navigate work, and complete actions.

**ORRA-ERP** — Actual business processes + secure information + accessible interaction.

The roles of these references are deliberately different.

| Reference     | Primary purpose                                                                      |
| ------------- | ------------------------------------------------------------------------------------ |
| Procore       | Primary construction-management workflow benchmark                                   |
| Autodesk      | Supporting reference for project information, document control and connected records |
| monday.com    | Primary reference for interaction design, navigation and visual management           |
| EasyConstruct | Existing technical foundation and thesis-system processes                            |
| Orra-ERP Wiki | Client requirements and the actual target business model                             |

There is an additional distinction worth preserving: [[17 UI-UX Design Plan]] proposes design influence weights of 40% monday.com, 35% Autodesk, and 25% Procore, with Fieldwire as an additional mobile reference. These are visual-design priorities, not rankings of business-process authority.

## 1.3 The most important system direction

Orra-ERP must become a connected project environment.

Instead of having users navigate independently through Projects, Documents, RFI/RFA, Schedule, Workflows, and Reports, each project should serve as the central location for its operational information.

The two most important perspectives are:

- **Projects:** What is happening across the company's construction engagements?
- **My Work:** What do I need to accomplish, review, approve, or respond to?

Both should use the same underlying records.

---

# 2. Understanding ORRA's Actual Business Environment

## 2.1 What is ORRA's role in construction management?

ORRA operates as a Construction Manager coordinating information and activities between the different parties involved in a project.

The Orra-ERP Wiki provides the San Pablo project as an example.

| Organization | Responsibility       |
| ------------ | --------------------- |
| ORRA         | Construction Manager |
| HOJ          | Client / Owner       |
| WTA          | Designer             |
| CMEC         | Contractor            |

This relationship is important because ORRA is not necessarily the designer, contractor, or client.

ORRA coordinates these parties, manages the information required by the engagement, monitors project activities, and handles the communication and records necessary for project administration.

## 2.2 The three main operational areas

The entire system should be structured around three business areas.

**A. Company Administration** — company-level information: employee information and 201 files, employment documents, employee status, consultant records, professional license monitoring, administrative forms, account creation and offboarding.

**B. Project Operations** — project-level information: project registration, client and stakeholder information, project contracts and important dates, NOA/NTP/COC, project schedules and progress, project documents, RFI/RFA correspondence, project reporting and history.

**C. Financial and Workforce Operations** — finance and personnel information: attendance, payroll preparation and review, budget information, financial records, purchase requests and purchase orders where confirmed, procurement and delivery records.

These areas should communicate with one another without making one department responsible for another department's work.

## 2.3 The actual problems Orra-ERP needs to solve

| Existing problem                                                       | Required system solution                            |
| ------------------------------------------------------------------------ | ---------------------------------------------------- |
| Documents are stored in different places.                              | Centralized and searchable Document Vault           |
| Employees need to ask colleagues where files are stored.               | Search-first information retrieval                  |
| Employee documents are incomplete or outdated.                         | Employee 201 file monitoring                        |
| Project records are difficult to organize.                             | Project Registry                                    |
| Ongoing and completed projects are difficult to distinguish.           | Project status and history views                    |
| Responsibilities are not clearly separated.                            | Revised roles and permissions                       |
| Too much information is displayed simultaneously.                      | Role-centered interfaces and progressive disclosure |
| Employees have different computer-literacy levels.                     | Guided, task-first interactions                     |
| External parties need project information but not company-wide access. | Restricted project-based sharing                    |

The main product objective should therefore be:

**Make company and project information easy to find, easy to understand, easy to maintain, and secure enough for actual company operations.**

---

# 3. Actual Construction-Management Business Process

This section uses Procore as the primary workflow benchmark and Autodesk as supporting information. The workflow below is a practical construction-management lifecycle synthesized from those references and aligned with EasyConstruct's existing lifecycle — not a claim that every construction contract uses precisely the same steps.

## 3.1 End-to-end construction lifecycle

1. **Project Initiation and Award** — Project registration, client identification, proposal, award, contract and initial records.
2. **Design Coordination** — Drawings, design submissions, technical reviews, drawing revisions and clarifications.
3. **Pre-Construction and Readiness** — Budget, schedule, applicable materials, approvals, site readiness and Notice to Proceed.
4. **Construction Execution** — Site activities, daily reporting, workforce, deliveries, issues, progress and evidence.
5. **Technical Coordination and Change Control** — RFIs, RFAs, responses, design changes, corrective actions and change orders.
6. **Project Monitoring and Reporting** — Milestones, schedules, open actions, risks, workload and management reporting.
7. **Closeout and Handover** — Final inspection, completion certificate, final drawings, outstanding deficiencies and handover.
8. **Completed and Archived** — Preserve the completed project's records and historical information.

## 3.2 Stage 1 — Project Initiation and Award

**Purpose:** Establish the identity, contractual information, stakeholders, and management responsibility of the project.

Typical activities: receive project opportunity or request; prepare and submit a proposal; process the proposal and required approvals; receive Notice of Award (NOA); record the contract; assign the Project Manager; establish project participants; register the project and its supporting files.

**Expected records:**

| Record            | Description                                         |
| ----------------- | ---------------------------------------------------- |
| PRP               | Project Proposal                                    |
| NOA               | Notice of Award                                     |
| CTR               | Contract                                            |
| Project Profile   | Project details and classification                  |
| Project Directory | Client, designer, contractor and assigned personnel |

For ORRA, the Project Registry must record the project ID, official project name, client/owner, project type, location, contract amount where authorized, NOA date, contract date, NTP date, start date, completion date, PM and status.

## 3.3 Stage 2 — Design Coordination

**Purpose:** Ensure project plans and technical information are available, coordinated, reviewed and properly documented.

Typical activities: receive drawings and design submissions; organize drawings by discipline; assign appropriate technical reviewers; review plans and identify inconsistencies; raise RFIs for unclear details; record review comments; track design revisions; identify approved/current drawings.

**Expected records:**

| Record          | Description                                |
| --------------- | -------------------------------------------- |
| BLP             | Blueprint / Plan Set                       |
| TRN             | Transmittal                                |
| RFI             | Request for Information                    |
| RFA             | Request for Approval                       |
| Design Revision | Updated plans and drawing revisions        |
| Review Record   | Technical decision and supporting comments |

Autodesk's contribution is particularly important here: drawings must not simply be uploaded as files. Their identities, revisions, statuses, relationships and issuance history must be controlled. A new upload must not automatically become the authoritative construction drawing.

## 3.4 Stage 3 — Pre-Construction and Readiness

**Purpose:** Ensure the project is appropriately prepared before construction execution begins.

Typical areas to coordinate: contract and NTP; approved drawings and applicable technical requirements; schedule and milestones; budget and authorized financial information; applicable material approvals; site readiness; assigned project personnel.

The system should provide a readiness checklist, but not require every possible condition for every project. For example, ORRA may provide project management services without directly maintaining site workers or managing procurement. Therefore, the system must distinguish between mandatory, conditional and not-applicable requirements.

## 3.5 Stage 4 — Construction Execution

**Purpose:** Monitor the actual work being performed and maintain evidence of project conditions.

| Activity                        | Information captured                      |
| -------------------------------- | -------------------------------------------- |
| Daily site reporting            | Work performed and project conditions     |
| Manpower monitoring             | Contractor or team workforce              |
| Material delivery               | Delivery information and inspection       |
| Equipment monitoring            | Equipment used on site                    |
| Site observations               | Problems, delays and constraints          |
| Quality and safety observations | Issues and supporting evidence            |
| Progress updates                | Completed activities and milestone status |
| Task assignment                 | Responsible person and due date           |

This is where Procore's Daily Logs, Tasks, Issues and field-oriented workflows become useful. Autodesk contributes the field-to-office information model: a site observation should reach the responsible office personnel without requiring the information to be entered multiple times.

**Important distinction:** Attendance and Daily Logs are not the same. Attendance determines who reported to work and when. A Daily Log records what actually happened at the construction site.

## 3.6 Stage 5 — Technical Coordination and Change Management

Construction work rarely proceeds without clarifications, revisions or potential changes. An unclear drawing may generate an RFI. A proposed alternative material may generate an RFA. An answer may require a revised drawing, task, schedule adjustment or change order. The system must maintain these relationships.

**Example: Construction clarification workflow**

1. Site / Engineering identifies a problem (incorrect dimension or unclear structural detail).
2. Engineer creates an RFI (description, drawing reference, location, evidence).
3. PM reviews and issues the request (recipient and response deadline).
4. Architect / Consultant / Client responds (response and supporting documents registered).
5. PM verifies the response (checks whether it requires another action).

Possible outcomes: close the request; create a new task; request a drawing revision; raise an issue; initiate change-order evaluation; update the schedule.

The central principle is that receiving an answer does not automatically mean that the issue is resolved. The original request, response, resulting decisions and follow-up actions must remain traceable.

## 3.7 Stage 6 — Project Monitoring and Reporting

The PM and management must be able to understand the current project condition: compare planned and actual milestones; identify overdue activities; monitor unresolved RFIs and RFAs; review outstanding approvals; review schedule changes; check issues and corrective actions; monitor project financial information within authorized scope; review workload and assignments; prepare daily, weekly and monthly project reports where required by ORRA.

The dashboard should answer three questions:

1. What is happening?
2. What requires attention?
3. What should happen next?

Do not show progress as a single unexplained percentage. Project lifecycle progress, project health and task status should be separate concepts.

## 3.8 Stage 7 — Closeout and Handover

**Purpose:** Verify that the required work and documentation have reached the appropriate completion point.

Typical requirements: final inspection; Certificate of Completion; final drawings and as-built documentation, where applicable; outstanding deficiency disposition; applicable warranties and manuals; final approval records; client handover; final document index; historical record preservation.

A project must not simply be marked completed because the progress indicator reaches 100%. The required handover evidence and outstanding matters must be checked.

---

# 4. How the Actual ORRA Business Process Fits This Workflow

## 4.1 Project lifecycle for Orra-ERP

The EasyConstruct lifecycle contains two delivery types.

**Construction project** — Documented progress: 0–10% → 10–25% → 25–30% → 30–95% → 95–99% → 100%.

**Design-only project** — For plans-only engagements, not every construction-phase requirement applies.

The existing system calculates project progress using lifecycle gate checks and, during construction, completed tasks and live milestones. It is not intended to be manually typed into the project record.

## 4.2 Actual client procedure: Project Registration to Completion

1. Authorized user registers the project.
2. Client issues Notice of Award (NOA).
3. Contract is recorded and linked to the project.
4. Client issues Notice to Proceed (NTP).
5. ORRA records the project start date.
6. Project Manager monitors project records, progress and milestones.
7. Certificate of Completion (COC) is received and uploaded.
8. Authorized personnel verify completion.
9. Project is retained as a completed historical record and subsequently archived under the approved process.

ORRA-specific requirement: the day following the NTP date is treated as the project start date under the stated procedure.

The system must store the actual client-issued NOA, contract, NTP and COC. It must not fabricate or falsely authorize these documents.

## 4.3 Actual purchasing process

1. Purchase Request (PR) created.
2. PM endorses the request.
3. Finance reviews and approves.
4. Purchase Order (PO) is issued.
5. Delivery Receipt (DR) is recorded.
6. Delivered materials are inspected where required.
7. Payment is processed through the authorized Finance procedure.

Budget Change Requests (BCR) and Change Orders (CO) are related but distinct workflows. These purchasing functions already have corresponding foundations in EasyConstruct.

## 4.4 Actual attendance and payroll process

**Attendance → Verification → Payroll → Approval**

1. Employee clocks in through the appropriate office or site process.
2. Attendance is captured and checked.
3. HR verifies attendance.
4. HR prepares a payroll batch.
5. Finance reviews the batch.
6. Finance approves or returns it for revision.
7. Approved payroll updates relevant labor financial information.

EasyConstruct already documents geofenced site attendance, live-photo evidence, outside-geofence flags, alerts and offline synchronization. Outside-geofence attendance is flagged for verification rather than simply blocked.

One important correction to the older thesis scope: the documented payroll engine now computes employee SSS, PhilHealth and Pag-IBIG shares using configured schedules. However, it is not a certified end-to-end payroll and remittance system; several payroll functions such as 13th-month computation and remittance are outside its scope.

Payroll should also be separated from operational project completion. A project's completion must not automatically depend on payroll approval unless ORRA explicitly adopts that business rule.

---

# 5. Existing EasyConstruct Functionality

The most important architectural principle is to avoid rebuilding things that already work. EasyConstruct is the technical starting point, but it is not the definitive specification for ORRA's client product.

## 5.1 Existing functionality assessment

| Existing capability     | Documented condition                                   | Recommended action                                |
| ------------------------- | ---------------------------------------------------------- | ------------------------------------------------------ |
| Project Registry        | Existing foundation                                    | Retain and improve                                |
| Project Details         | Existing foundation                                    | Refactor                                          |
| Project Lifecycle       | Backend-enforced phases and progress                   | Retain and make conditional where appropriate     |
| Lifecycle Gates         | Existing gate engine                                   | Refactor business conditions                      |
| Workflows and Approvals | Existing workflow engine                               | Retain and reuse                                  |
| RFI/RFA                 | Existing correspondence process                        | Refactor and strengthen                           |
| Documents and Files     | Existing document repository                           | Retain and enhance                                |
| Employee 201 Files      | Existing HR capabilities                               | Refactor around ORRA requirements                 |
| Attendance              | Existing attendance and geofencing                     | Retain                                            |
| Payroll                 | Existing payroll computation and review                | Retain, with clearly bounded scope                |
| Finance                 | Budget, expenses, purchasing and approval capabilities | Refactor to confirmed client scope                |
| Notifications           | Existing notification infrastructure                   | Improve presentation                              |
| Decision Support        | Existing rule-based validation and impact signals      | Retain as advisory                                |
| Role Permissions        | Existing role system                                   | Refactor to final approved organization structure |

Sources: EasyConstruct Wiki and Procore-to-EasyConstruct refinement guide.

## 5.2 Existing approval engine

| Workflow                   | Current documented approval sequence |
| ----------------------------- | ----------------------------------------- |
| Design Proposal Approval   | Architect → Consultant → PM          |
| Budget Change Request      | Engineer → Finance → PM → Admin      |
| Change Order Request       | PM → Engineer → Finance → Admin      |
| Project Closeout           | Engineer → Finance → PM → Admin      |
| Design Turnover            | Architect → Consultant → PM → Admin  |
| Subcontractor Onboarding   | HR → PM → Admin                      |
| Public Works Compliance    | Architect → PM → Finance → Admin     |
| Document Compliance Review | Consultant → Architect → Admin       |

The system supports ordered stages, decisions, comments, attachments, timestamps, approval queues, bulk approval and stalled-stage signals.

**Recommendation:** Reuse this infrastructure instead of creating another approval system for submittals, construction documents or other validated workflows.

---

# 6. What Must Be Refactored

## 6.1 Project lifecycle and lifecycle gates

The existing lifecycle has useful technical protection. The problem is that some conditions are universally mandatory even when they might not apply to ORRA's specific engagement.

| Phase            | Existing gate                                 | Recommended change                                                          |
| ------------------ | ------------------------------------------------ | -------------------------------------------------------------------------------- |
| Proposal         | Architect must be assigned                    | Conditional on project scope                                                |
| Proposal         | Consultant must be assigned                   | Conditional on project scope                                                |
| Design           | Assigned engineer required                    | Conditional on design discipline and engagement                             |
| Pre-Construction | Materials and specifications must be approved | Apply when required                                                         |
| Pre-Construction | Budget must be approved                       | Apply according to ORRA's financial responsibility                          |
| Pre-Construction | Site crew must be staffed                     | Not universal                                                               |
| Pre-Construction | Site coordinates must exist                   | Only for engagements requiring site operations                              |
| Construction     | All tasks completed                           | Allow approved carry-forward of non-critical work                           |
| Construction     | All milestones closed                         | Preserve meaningful milestone controls                                      |
| Construction     | No open issues                                | Allow documented disposition of suitable non-critical items                 |
| Closeout         | Payroll approved                              | Remove as a universal project-completion condition                          |
| Closeout         | No unsettled procurement                      | Separate financial settlement from operational completion where appropriate |
| Closeout         | No open RFI/RFA                               | Allow authorized disposition or carry-forward when applicable               |

These follow the explicit refactoring recommendations in [[17 UI-UX Design Plan]].

### Recommended gate architecture

Every requirement should support: Required / Conditional / Not applicable / Completed / Waived or overridden by an authorized person, with reason and audit history.

(Preserve) Backend lifecycle enforcement, audited overrides and system-calculated progress.
(Refactor) Universal business assumptions and unrelated blocking conditions.

## 6.2 RFI/RFA workflow

The existing EasyConstruct implementation already supports engineer or PM drafting, PM-controlled sending, architect/consultant responses, optional client response through a one-time link, multiple recipients, due dates, printable correspondence, transmittal records, historical tracking.

The refactoring should introduce a clear **Ball in Court** display:

| Information          | Why it is needed                              |
| ----------------------- | ---------------------------------------------- |
| Request reference    | Identify the correspondence                   |
| Current status       | Show where the process stands                 |
| Current action owner | Identify who must act next                    |
| Response deadline    | Identify due or overdue work                  |
| Related drawing      | Retain technical context                      |
| Evidence             | Provide supporting information                |
| Response history     | Preserve decisions                            |
| Related impact       | Connect resulting tasks, changes or revisions |

The documented EasyConstruct defaults are three days for an RFI and four days for an RFA. These defaults should remain configurable and be confirmed with ORRA.

## 6.3 Document Vault

The existing repository already has document records, associated files, integrity checks, storage and download auditing. What needs refactoring is the user experience and the level of control surrounding the documents.

The new Document Vault should support: document categories; project association; unique document references; revision history; confidentiality; access requests; search and filtering; preview and direct opening; download logs; related documents and correspondence; transmittals; legal hold and authorized retention operations.

**Key rule: one original document should be referenced by the workflows that need it, rather than uploaded repeatedly.**

## 6.4 Dashboard and navigation

The current interface should move away from presenting the system primarily as a collection of module pages and numerical KPI cards. Instead, prioritize: Project Registry; Project Overview; My Work; action-oriented dashboard widgets; search-first navigation; contextual project records; role-specific information.

This directly addresses the problems identified in [[17 UI-UX Design Plan]]: excessive numerical KPI cards, administrative-looking project tables and document screens that require users to understand the underlying storage structure.

---

# 7. What Needs to Be Implemented

| Feature                         | Implementation requirement                                                  | Priority    |
| ---------------------------------- | -------------------------------------------------------------------------------- | ------------- |
| Project Overview command center | Connected project status, actions, RFIs, approvals, milestones and activity | Critical    |
| Unified My Work                 | Consolidated personal responsibilities                                      | Critical    |
| Improved Project Registry       | Searchable portfolio, filters and project state                             | Critical    |
| Enhanced Document Vault         | Revisions, relationships, classifications and retrieval                     | Critical    |
| Google Drive integration        | Controlled document storage and file indexing                               | Critical    |
| Employee 201 file monitoring    | Missing/expiring document indicators and alerts                             | High        |
| Mother Library                  | Reusable architectural/engineering resources                                | High        |
| Drawing Register                | Discipline, sheet references, revisions and current/issued status           | High        |
| Schedule/Gantt                  | Baseline, dependencies, actual dates and forecasts                          | High        |
| Issue/Punch List                | Assignment, evidence, corrective actions and verification                   | High        |
| Submittal management            | Technical submissions and formal dispositions                               | Conditional |
| Daily Logs                      | Actual site records, manpower, weather, equipment and activities            | Conditional |
| Meeting records                 | Minutes, decisions and action items                                         | Conditional |
| Change event management         | Potential change and impact tracking before formal CO                       | Conditional |
| Improved portfolio reports      | Project health and workload visibility                                      | Later       |
| AI-assisted document retrieval  | Grounded search and summaries                                               | Later       |

## 7.1 Submittal Management

Submittals need their own technical identity and lifecycle: submittal number, project, submittal type, drawing/specification reference, revision, submitting organization, assigned technical reviewers, due date, review comments, formal disposition, redistribution and revision history.

Possible outcomes: Approved / Approved as Noted / Revise and Resubmit / Rejected.

The dedicated module should only be introduced if ORRA confirms that it formally manages this process.

## 7.2 Schedule and Gantt

| Field              | Purpose                        |
| -------------------- | --------------------------------- |
| Activity           | Work to be performed           |
| Responsible person | Accountable employee           |
| Planned start      | Original target date           |
| Planned finish     | Original completion date       |
| Actual start       | Actual beginning               |
| Actual finish      | Actual completion              |
| Dependency         | Predecessor/successor activity |
| Baseline           | Approved schedule reference    |
| Current forecast   | Expected completion position   |
| Status             | Current work condition         |

Schedule performance must remain separate from lifecycle progress. A schedule delay does not automatically mean the project must move to another lifecycle stage.

## 7.3 Daily Logs

Daily Logs should contain: work performed; manpower; deliveries; equipment; site conditions; delays; problems encountered; supporting photos. Especially useful if ORRA's responsibilities include actual site reporting.

## 7.4 Issue and Punch List Management

A construction issue should be a structured record: issue reference, project, location, description, category, priority, responsible organization, assigned personnel, due date, evidence, corrective action, verification, closure history.

Completion of a task should not automatically erase an issue. Where verification is required, the issue needs an authorized closure record.

---

# 8. Recommended Role and Permission Refactoring

Roles should reflect ORRA's actual organization. The Orra-ERP Wiki currently contains an eleven-role proposed matrix across twenty modules. However, there is an important discrepancy: the client-driven change log records an Admin/HR merger, while the proposed permission matrix still shows Admin Manager and HR separately. DCO is also not yet confirmed as a distinct employee position. These matters need one client-approved role matrix before final authorization rules are implemented.

## 8.1 Recommended roles

| Role                     | Primary responsibility                                        |
| --------------------------- | ------------------------------------------------------------- |
| Owner                    | Company-wide oversight and management visibility              |
| Admin / HR               | Company administration, personnel records and HR              |
| IT Designer              | System administration, accounts and security                  |
| Project Manager          | Project operations, coordination and monitoring               |
| Architect                | Architectural drawings, designs and revisions                 |
| Engineer                 | Assigned engineering and technical responsibilities           |
| Consultant               | External technical review and assigned project information    |
| Site Personnel           | Field-related work, attendance and reporting                  |
| Finance                  | Financial records, budgets and authorized financial decisions |
| Document Control Officer | Document registration and transmittals, if separately staffed |

## 8.2 Role-specific dashboard direction

| Role           | Dashboard should prioritize                                                                    |
| ---------------- | ------------------------------------------------------------------------------------------------ |
| Owner          | Project portfolio, progress, schedules, critical exceptions and authorized financial summaries |
| Admin / HR     | Employee records, 201 files, missing documents and account administration                      |
| IT Designer    | Accounts, permissions, configuration and security monitoring                                   |
| PM             | Assigned projects, deadlines, milestones, RFIs, approvals and reports                          |
| Architect      | Designs, drawings, revision requests and technical assignments                                 |
| Engineer       | Assigned technical tasks, issues, RFIs and progress reports                                    |
| Consultant     | Assigned TOR, plans and requests                                                               |
| Site Personnel | Assigned tasks, attendance and field updates                                                   |
| Finance        | Payroll, budgets, purchase requests, POs and financial approvals                               |
| DCO            | Transmittals, document registration and correspondence logging, if assigned                    |

A user's dashboard must not expose information merely because they work in the same company. For example, a consultant may need access to specific plans and a TOR but not the full project contract, payroll or employee files.

## 8.3 Permission rules

1. Viewing a record does not imply permission to edit it.
2. Editing a record does not imply permission to approve it.
3. A user must not approve their own request.
4. External users should only access explicitly assigned information.
5. Restricted files require stronger authentication.
6. Every important document view, download and modification should have an audit record.
7. Account deactivation must not delete historical records.

The ORRA permission proposal also separates manage, approve, create, view, own-record, project-scoped and individually granted file permissions.

> [!warning] Cross-check against real findings
> The WP7 implementation session's closeout report (2026-11-30) flagged two live permission gaps that directly test rules 4 and 5 above: Engineer accounts can currently open `/documents` by URL and see Contract and Notice of Award rows with an Upload button showing; Site Personnel's Field Documentation view lists every document the API returns, NOA/Contract/NTP/COC included. These are real, not hypothetical — see §19.3 below.

---

# 9. UI/UX Refactoring: Bridging the Digital-Literacy Gap

This is a fundamental requirement rather than a decorative improvement. Orra-ERP must be usable by people who are comfortable with complex software as well as personnel who only use computers for basic daily activities. The solution should not be two separate applications — one comprehensive system with different levels of interface complexity depending on the user's responsibilities.

## 9.1 What to learn from each platform

**monday.com — Interaction simplicity.** Clear dashboards, understandable status indicators, visual scheduling, board/list views and task-first navigation.

**Autodesk — Information organization.** Contextual project workspaces, controlled document registers, revision history and connected records.

**Procore — Construction workflow structure.** Dedicated construction records, RFI/RFA tracking, issues, technical reviews, project history and accountable actions.

**Fieldwire — Field accessibility.** Mobile-friendly tasks, simple updates, photo capture and site-oriented interactions.

## 9.2 Six principles for bridging digital literacy

**Principle 1 — Role-centered dashboards.** A Site Personnel user should not see a Finance dashboard. A Finance employee should not need to navigate through technical drawing records to find a payroll approval.

**Principle 2 — Task-first interaction.** Instead of `Projects → Project ID → Correspondence → RFI → Pending Requests`, the system should provide **My Work → Requests Waiting on Me → Open Request**. The original module still exists; the user just has a more natural way of reaching it.

**Principle 3 — Progressive disclosure.** Only display the most important information initially — basic fields for creating an RFI up front, advanced metadata behind an "open when needed" disclosure.

**Principle 4 — Search-first retrieval.** A search bar that works across authorized records (project name, ID, contract, employee, document number, correspondence reference) so the user never needs to understand the folder architecture.

**Principle 5 — Consistent interaction.** The same conventions throughout: create, view, edit, upload, submit, approve, return, archive should each behave the same way everywhere they appear.

**Principle 6 — Visual status indicators.** Consistent status labels and colors accompanied by text (On Track / At Risk / Delayed / In Review / Waiting on You), always naming the expected action and who is responsible.

These principles directly reflect the UI/UX design direction in [[17 UI-UX Design Plan]].

---

# 10. Recommended UI Architecture

## 10.1 Main navigation

**My Workspace** — Dashboard · My Work · Notifications
**Projects** — Registry · Ongoing · Completed · History
**Documents** — Project Vault · Mother Library · Company Files
**People** — Employees · 201 Files · Consultants
**Operations** — RFI/RFA · Correspondence · Requests
**Finance** — Payroll · Budgets · Financial Records
**Reports** — Project and Management Reports
**Administration** — Roles · Permissions · Workflow · Security

This follows the proposed navigation model in [[17 UI-UX Design Plan]]. (See §19.1 below for why this nav shape — sidebar + pages — is itself part of what needs to change for a genuinely new UI.)

## 10.2 Four priority screens

### A. Owner Dashboard
Management-level oversight: active/upcoming/completed projects, status and progress, schedule overview, critical exceptions, authorized budget summaries, management reports. Avoid filling the dashboard with small KPI cards that do not lead to meaningful actions.

### B. Admin / HR Dashboard
Centralized administration: employee records, missing 201-file documents, expiring employee certificates, consultant records, account creation requests, administrative forms, notifications.

### C. Project Manager Workspace
One operational center for project coordination: My Actions, My Projects, pending RFIs/RFAs, pending approvals, upcoming milestones, overdue activities, recent project activity, team workload.

### D. Project Details
Complete context for an individual project. Suggested tabs: Overview, Activities, Schedule, Documents, Correspondence, Team, History.

These four screens should establish the visual and interaction patterns before the remaining modules are redesigned.

---

# 11. UI Concept References From the Three PDFs

The following are references to the actual conceptual UI pages contained in the three supplied benchmark reports. The screens are ORRA-oriented concepts, not claims of being screenshots of the live software. **See §19.2 below for an honest assessment of how much actual design information these three PDFs contain** — it matters for what to trust from this section.

## 11.1 Procore-inspired concepts

The Procore refinement report's Appendix A (pages 10–11) organizes a unified project overview, correspondence, technical reviews, drawings, schedule, issues, daily reports and My Actions. Most important design elements: project health; open RFIs and RFAs; current action owners; pending approvals; drawing and document updates; upcoming milestones; issues and recent activity.

## 11.2 Autodesk-inspired concepts

The Autodesk report's pages 9–18 describe project overview, My Work, document detail, RFI, submittal, issue and closeout screen concepts: centralized document records with metadata, revisions and controlled access; RFI detail with request, response, attachments and responsible reviewer; submittal technical reviews and formal dispositions; issue management with evidence, ownership, resolution and closure.

## 11.3 monday.com-inspired concepts

The monday.com PDF's pages 6–9 provide ORRA-specific versions of the Project Registry, Project Overview, Schedule/Gantt and Document Vault.

**Design interpretation: use monday.com's clarity and navigation, not its generic board model as the system's database.**

---

# 12. Document Management and Google Drive Integration

Document management is one of the highest-priority requirements for ORRA. The EasyConstruct implementation uses a database-backed document record and object storage (Filebase S3-compatible production storage, file metadata, SHA-256 integrity checks and download auditing). However, ORRA prefers Google Drive as its document repository.

## 12.1 Recommended architecture

**ORRA-ERP Interface** (Search · Upload · Open · Share Request · Audit) → **Orra-ERP API and Permission Layer** (Authentication · Authorization · File references · Integrity · Confidentiality) → **Google Drive Repository** (Project folders · HR/Payroll · Legal · Company Administration)

Drive serves as the main file store and Orra-ERP serves as the access and information-management gatekeeper. The database maintains file references and metadata.

## 12.2 Document categories

| Category                | Examples                                |
| --------------------------- | ------------------------------------------ |
| Proposal and Award      | PRP, NOA, Contract                      |
| Design                  | Blueprints, plan sets, turnover         |
| Construction            | RFI, RFA, daily reports and delivery    |
| Procurement and Finance | PR, PO, BCR, payment records            |
| Closeout                | FIR, COC                                |
| Human Resources         | 201 files, employment documents         |
| Company Administration  | Company-level forms and legal documents |

The Orra-ERP documentation provides a 24-type document register and confidentiality approach.

## 12.3 Confidentiality

| Classification | Description                                                                            |
| ----------------- | ------------------------------------------------------------------------------------------ |
| Internal       | Company users with authorized access                                                   |
| Confidential   | Specifically authorized users                                                          |
| Restricted     | Highly sensitive documents, including contracts and payroll under the current proposal |

Stronger authentication for Restricted files, restricted access grants, audit logging, and additional controls for purge and legal hold. These classification details and retention rules still require final client confirmation.

## 12.4 Mother Library

A separate company-wide resource of reusable architectural and engineering references (door, window, stair, cabinet, gutter, wall, ceiling details). Workflow: authorized technical user uploads an approved master resource → system classifies it by discipline/category → architect searches the library → architect copies the resource to a project → project-specific modifications are made → modified file is stored in the relevant project directory → the master file remains unchanged. This prevents reusable company resources from being accidentally modified or lost.

---

# 13. Information Architecture and System Relationships

The implementation must use connected underlying records. monday.com-style visual boards should not become the actual system data model.

## 13.1 Core entities

| Entity             | Related information                            |
| --------------------- | --------------------------------------------------- |
| Project            | Client, contract, PM, lifecycle and milestones |
| Project Membership | Users, organizations and scoped permissions    |
| Activity           | Tasks, assignees, dates and progress           |
| Milestone          | Planned and actual dates                       |
| Document           | File, metadata and revision                    |
| Correspondence     | RFI, RFA and responses                         |
| Submittal          | Technical submissions and reviews              |
| Issue              | Deficiency, evidence and corrective action     |
| Workflow           | Approvals and decisions                        |
| Meeting            | Minutes and action items                       |
| Audit Event        | Actor, action, date/time and target record     |

## 13.2 Example of interconnected records

A project should have a single identity, connecting: project overview, schedule, documents, RFIs, RFAs, submittals (where used), issues, financial records (as authorized), project members, meeting decisions, historical changes. An RFI should connect to a drawing and, when applicable, an issue or change record. A document should connect to the project and relevant approval or correspondence record. A change request should be traceable to its originating issue, RFI or instruction. This is the connected-record approach emphasized by the Autodesk report.

---

# 14. Automation and AI Decision-Support Boundaries

## 14.1 Safe automation

| Trigger                        | Appropriate system response                      |
| ---------------------------------- | ---------------------------------------------------- |
| Task approaching deadline      | Notify assignee                                  |
| Task overdue                   | Display overdue status and notify PM             |
| RFI deadline approaching       | Notify responsible recipient                     |
| Document uploaded              | Create review/registration action where required |
| Approved workflow              | Update related status and notify parties         |
| Project approaching completion | Start closeout checklist                         |
| Employee document expiring     | Notify authorized HR/Admin                       |
| Project archived               | Restrict ordinary modifications                  |

## 14.2 What automation must never do

Approve technical drawings without an authorized reviewer; automatically issue a construction document because it was uploaded; change project lifecycle status because an AI recommendation indicates readiness; close an RFI merely because a response was received; approve a purchase order without the authorized Finance process; delete employee or project history when an account is deactivated.

## 14.3 AI's role

The existing EasyConstruct decision-support features are documented as rule-based and deterministic — recommendations, validation, summaries and impact signals rather than replacing human judgment. Recommended future uses: natural-language document search; activity summaries; missing-metadata detection; overdue-action highlighting; impact explanation; approval-bottleneck summaries; management report drafting. AI outputs must explain which records support their recommendations. Formal authorization remains with the appropriate ORRA personnel.

---

# 15. Implementation Roadmap

**Phase 0 — Business process and technical verification.** Verify current database records and relationships; inspect existing routes/APIs; confirm permissions; inspect workflow behavior; validate the actual document repository; verify current frontend functionality; identify tests covering lifecycle/approval operations; resolve conflicting client role definitions. Deliverable: a verified retain/refactor/implement specification.

**Phase 1 — Project Management Foundation (highest priority).** Project Registry, Project Profile, Project Overview, Owner Dashboard, Admin/HR Dashboard, PM Workspace, My Work, Project Activity and History, RFI/RFA accountability.

**Phase 2 — Document Management.** Document Vault, document categories, project file organization, revision control, document access requests, Google Drive integration, Employee 201 files, consultant document management, Mother Library.

**Phase 3 — Construction Coordination.** Drawing Register, RFI/RFA improvements, submittal management (if confirmed), Schedule and Gantt, baselines, dependencies, Issues and Punch Lists.

**Phase 4 — Field and Coordination Operations.** Daily Logs, mobile field reporting, meeting minutes/action items, delivery and inspection updates, construction evidence management.

**Phase 5 — Reporting and Automation.** Management dashboards, workload visibility, schedule exception reporting, project health summaries, deadline notifications, approval bottleneck reporting, operational performance reports.

**Phase 6 — Assisted Intelligence.** Document retrieval assistance, activity summaries, completeness checks, workflow bottleneck insights, schedule and document risk indicators.

---

# 16. Open Decisions That Need ORRA Confirmation

| Topic               | Question that must be resolved                                                                  |
| ----------------------- | ----------------------------------------------------------------------------------------------------- |
| Lifecycle           | Which gates are mandatory and which are conditional?                                            |
| Role structure      | Is Admin officially merged with HR? Is DCO a separate employee?                                 |
| RFI/RFA             | Are all proposed correspondence and approval stages actually used?                              |
| Submittals          | Does ORRA formally manage shop drawings, material samples and technical submittals?             |
| Daily Logs          | Is ORRA responsible for daily site reporting?                                                   |
| Schedule            | Does ORRA require complete Gantt/dependency management or milestone monitoring?                 |
| External access     | Do clients, designers and contractors require Orra-ERP accounts or controlled document sharing? |
| Finance             | Which procurement, purchasing and financial records are actually handled by ORRA?               |
| Google Drive        | Is Drive the confirmed main repository, and what account/Workspace structure is available?      |
| Confidentiality     | Which files are Internal, Confidential and Restricted?                                          |
| Document Controller | Who actually performs document registration and transmittals?                                   |
| Closeout            | Which deficiencies may be carried forward with authorization?                                   |

The [[08 Open Questions]] note records 27 questions still awaiting answers as of November 28, 2026. These decisions should not be silently converted into hard-coded business rules.

---

# 17. Acceptance Criteria

**Business-process acceptance:** project registration reflects ORRA's actual procedures; NOA/contract/NTP/COC accessible through Project Details; lifecycle remains backend-enforced; inapplicable lifecycle checks do not unnecessarily block advancement; RFI/RFA identifies its current responsible party; document revisions and approval states are traceable; project completion is separated from payroll/financial settlement; external stakeholders have restricted project access; employee historical records remain retained.

**UI/UX acceptance:** Owner, Admin/HR, PM and other roles have relevant dashboards; My Work consolidates a user's actions; a PM can navigate all project areas without losing project context; documents can be found through familiar search terms; forms are understandable to less experienced users; the interface uses progressive disclosure; status and next action are easily identifiable; site users can complete common tasks on mobile devices; advanced functionality remains available to experienced users.

**User testing:**

| User           | Test scenario                                             |
| ---------------- | ------------------------------------------------------------- |
| Owner          | Check project status and management summaries             |
| Admin/HR       | Find an employee and identify missing documents           |
| PM             | Open a project and identify pending actions               |
| Engineer       | Create an RFI with supporting evidence                    |
| Architect      | Locate and update a drawing revision                      |
| Consultant     | Open assigned project information and submit a response   |
| Site Personnel | Update an assigned task and submit a field report         |
| Finance        | Review an authorized payroll or budget record             |
| IT Designer    | Deactivate a user while preserving historical information |

Measure: task completion rate; time to complete tasks; frequency of mistakes; navigation efficiency; dependence on administrative assistance; user confidence; consistency between modules.

---

# 18. Final Recommendation

**EasyConstruct is the foundation. Orra-ERP is the actual client product.**

The objective is not to make EasyConstruct more complicated by adding every feature found in Procore or Autodesk. The objective is to retain its useful technical infrastructure and make it operate according to ORRA's actual business environment.

**(RETAIN) Existing technical foundations** — Project lifecycle, progress calculation, approval engine, RFI/RFA foundation, document storage, notifications, permissions, attendance, payroll and advisory decision support.

**(REFACTOR) Client-specific business behavior** — Lifecycle gates, roles, project permissions, RFI/RFA responsibility, document management, dashboards and navigation.

**(IMPLEMENT) Missing operational capabilities** — Project command center, My Work, enhanced Document Vault, Google Drive integration, drawing registers, advanced schedule controls, issues and validated construction workflows.

**(DEFER / VALIDATE) Features that may exceed ORRA's current needs** — Advanced BIM, takeoff, predictive financial analytics, dedicated DCO staffing, submittals, daily logs and extensive external portals.

## The final system should achieve five things

1. **Construction-management functionality** — support the real operational relationship between projects, documents, decisions, activities, responsibilities and completion.
2. **Centralized information** — a dependable location to access company information, project information, documents, employee records and historical records.
3. **Operational accountability** — every important task, request, approval and document has a responsible party, status, supporting evidence and history.
4. **Accessible interaction** — users should not need advanced computer knowledge to perform their daily responsibilities.
5. **Controlled decision-making** — automation and AI assist personnel, but formal technical, financial, contractual and administrative decisions remain with authorized people.

**Orra-ERP should make construction operations easier to understand, not make construction operations less rigorous.**

---

## Reference materials

**A. Existing business and technical foundation** — EasyConstruct Wiki; Project Lifecycle; Lifecycle Gates; Workflows and Approvals; RFI and RFA.

**B. ORRA client business requirements** — Orra-ERP Wiki; [[17 UI-UX Design Plan]]; [[18 UI-UX Sample Images]]; [[19 Design Revision Visual Templates]]; [[20 Live Task Board]]; this note (21).

**C. Supplied construction-management reports** — Procore-to-EasyConstruct Construction Process Refinement Guide with UI Visuals; Autodesk Construction Management Analysis for Orra-ERP; ORRA-ERP monday.com-Inspired Construction Project Management Benchmark.

The report distinguishes documented system capabilities and client requirements from benchmark-derived recommendations. All proposed changes involving business authority, external access and conditional workflows remain subject to ORRA's final approval.

---

# 19. Addendum — Why This Still Isn't a New UI, and What Would Actually Make It One

*Added 30 Nov 2026, after checking the three source PDFs page-by-page and the WP7 implementation session's actual closeout report.*

## 19.1 The core problem, stated plainly

Every UI proposal produced so far for Orra-ERP — the WP7 session's real, shipped-to-browser screens; the illustrative mockups in [[19 Design Revision Visual Templates]]; and the "concept UI" pages in the Procore and monday.com benchmark PDFs cited in §11 above — uses the **identical page skeleton**: a dark, fixed left sidebar listing module names, a breadcrumb/title header, and a content area filled with white rounded-corner cards and tables. Only the accent color and the specific fields inside the cards change between "Procore-inspired" and "monday.com-inspired." That is a reskin, not a different interface, and it is the direct, structural reason the work keeps reading as a refactor no matter how many sessions touch it: the thing that would make an interface feel "new" — the navigation model itself, how a user moves from a list to a record to an action — was never actually varied.

Concretely, from the WP7 closeout report (`claude/orra-wp7-12-closeout-2026-11-30.md`, 2026-11-30): what shipped was a recent-activity card, a milestones timeline panel, a "who has the ball" line, relabeled Finance/HR fields, a project picker for Site users, and ten responsive-overflow fixes — additions and corrections *inside* the existing sidebar-and-cards shell. The report itself says so: "Contrast token decision still open," dark mode not done, several modules "not redesigned." Nothing there changes the shell.

## 19.2 The three benchmark PDFs don't actually give three different design languages

Checked directly, page by page:

- **The Procore PDF** (pages 10–11) shows a dense, card-grid dashboard — plausible and well-organized, but it is exactly the sidebar-plus-cards shell, just busier.
- **The monday.com PDF** (pages 6–9) shows the *same* sidebar-plus-cards shell, just emptier and with thinner KPI tiles. It does not use monday.com's actual, distinguishing interaction pattern at all — no boards, no grouped rows, no inline status-pill editing, no multiple-views-of-one-dataset. Its own design note admits as much: "Design interpretation: use monday.com's clarity and navigation, not its generic board model as the system's database" — which in practice means the one thing that makes monday.com's UI different from everyone else's was deliberately left out.
- **The Autodesk PDF** (pages 9–18) is the most serious problem: its "Concept UI map" pages are **empty wireframe shells** — a sidebar and a page title over a blank content area, with no actual layout, fields, or interaction drawn in at all (pages 9 and 10 confirmed directly; the content area literally has nothing in it beyond a one-word placeholder label like "dashboard" or "rfi"). Section 11.2 of this report cites specific design elements from this PDF's pages 9–18, but the pages themselves don't contain them. That citation is describing intent, not an actual reference.

So of the three cited visual references, one is a generic admin-dashboard reskin, one deliberately excludes the one pattern that would make it monday.com-like, and one is blank. None of them is a usable source of a genuinely different interaction model — which is exactly why building from them keeps producing the same shell.

## 19.3 What's real and should actually ground a new design

Two things in this wiki are real, not synthetic-PDF concepts, and should carry more weight than §11 above:

1. **The actual reference screenshots in [[18 UI-UX Sample Images]]** — real monday.com, Fieldwire, Autodesk Construction Cloud and Procore screenshots the user captured directly. monday.com's real screenshots show grouped status-colored rows with inline multi-view switching (table/Kanban) — the actual pattern the PDF above talked around rather than showing.
2. **The WP7 closeout's real findings**, which are operational truths about the current system, not design opinion: Engineer accounts can reach `/documents` by URL and see Contract/NOA rows with an Upload control; Site Personnel's Field Documentation view returns every document type including NOA/Contract/NTP/COC. Any new navigation model has to close these, not just look different while leaving them open.

## 19.4 A structurally different direction, not a reskin

If the goal is "literally new," the one thing that must change is the navigation primitive itself — not which icons are in the sidebar, not which color is "on." Two candidate directions, both grounded in what's actually real above rather than in §11's PDFs:

**Direction 1 — Board-as-home, not sidebar-as-home.** A project's Overview is not a dashboard of cards; it is one scrollable, grouped board — the real monday.com pattern — with group headers being the lifecycle stages already defined in [[14 System Flowchart]] (Registration → NOA → Contract → NTP → Monitoring → COC → Archive), and each row an actual record (an RFI, a milestone, a document, a task) with an inline, editable status pill and a quick action, switchable between a grouped-table view and a Kanban view of the same underlying records — the same one-data-source-multiple-views principle already named in [[17 UI-UX Design Plan]] §9.5.6, but actually built as the primary navigation instead of a supporting panel inside a sidebar app.

**Direction 2 — Record-centric, not module-centric.** There is no sidebar module list at all. The entry point is My Work (a flat, priority-sorted queue of exactly what's waiting on you, Fieldwire-style) and a single search bar (Principle 4, §9.2). Opening any record — a project, an RFI, a document — always opens the same kind of detail panel regardless of which list it came from, with related records (the connected-record model in §13) surfaced as links inside that one panel rather than as separate pages to navigate to.

Either direction is a genuine departure from every shell produced so far. Picking between them — and deciding how far to carry it against the real security gaps in §8.3 and §19.3 — is a decision for ORRA and the design/dev team, not something to default on without discussion.
