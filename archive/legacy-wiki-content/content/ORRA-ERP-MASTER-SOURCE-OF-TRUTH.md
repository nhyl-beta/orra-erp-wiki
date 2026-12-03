# ORRA ERP --- MASTER SOURCE OF TRUTH

> **Document type:** Consolidated product, business-process, UX,
> architecture, implementation, and AI-agent reference\
> **Document status:** Authoritative working baseline; items are
> explicitly classified by evidence status\
> **Prepared:** 2 December 2026\
> **System:** Orra ERP / Orra Construction Inc.\
> **Primary repository context:**
> `https://github.com/nhyl-beta/construction-system-easyconstruct`\
> **Related product wiki:** `https://nhyl-beta.github.io/orra-erp-wiki/`

------------------------------------------------------------------------

## 0. How to use this document

This document consolidates the Orra ERP decisions, requirements, design
discussions, implementation context, workflow analysis, UI/UX direction,
and AI-agent operating rules available across the user's conversations
from the initial Orra ERP discussions through the latest sessions.

It is intended to be the **single consolidated reference** for
developers, Claude Code/Desktop, other coding agents, reviewers,
testers, and future project discussions.

It is not permission to silently change business rules or
implementation. When this document conflicts with current code, an
explicitly confirmed later decision, or a more authoritative source,
follow the conflict-resolution rules in §2 and record the discrepancy.

### 0.1 Evidence and status labels

Every requirement or proposal should be interpreted using one of these
labels:

  -----------------------------------------------------------------------
  Label                   Meaning                 How an agent must treat
                                                  it
  ----------------------- ----------------------- -----------------------
  **CONFIRMED**           Explicitly approved or  Preserve unless
                          stated as a current     superseded by a later
                          business/product        explicit decision
                          decision in the         
                          conversation history    

  **VERIFIED              Reported as implemented Inspect the current
  IMPLEMENTATION**        and/or evidenced by a   branch before relying
                          concrete repository     on it; conversation
                          checkpoint              history can become
                                                  stale

  **RECOMMENDED**         Product, workflow, UX,  Do not silently convert
                          accessibility, or       into a requirement or
                          architecture            implement without scope
                          recommendation          approval

  **PENDING               Important business rule Do not invent a rule;
  CONFIRMATION**          or product decision     surface the question
                          remains unresolved      

  **BLOCKED**             Cannot safely proceed   Do not work around by
                          until an external       fabricating data or
                          decision, dependency,   policy
                          or source is available  

  **HISTORICAL**          Earlier design,         Retain for context, not
                          previous project        as the current
                          direction, superseded   specification
                          terminology, or past    
                          implementation state    

  **DEPRECATED**          Explicitly replaced or  Do not reintroduce
                          no longer to be used    

  **NOT IN SCOPE**        Explicitly excluded     Do not build unless
                          from the agreed scope   scope is formally
                                                  changed
  -----------------------------------------------------------------------

### 0.2 Important evidence limitation

This master document is a consolidation of the conversation history and
project facts available to the assistant at the time of preparation. It
is **not represented as a fresh, exhaustive, line-by-line crawl of every
page in the live wiki or a live audit of every repository file**. The
wiki URL was not accessible through the web retrieval attempt in this
preparation session. Therefore:

-   Treat the content below as the authoritative consolidated working
    baseline for the decisions and context it records.
-   Keep original wiki pages, source interview notes, repository
    documentation, commit history, and WP7 documents as traceable source
    evidence.
-   Before implementation, verify the current repository, active branch,
    database schema, API, permissions, tests, and actual UI.
-   If an original source contains a more precise or newer approved
    rule, record the discrepancy and reconcile it; do not silently
    overwrite it.
-   Missing historical detail must be marked **PENDING CONFIRMATION**,
    not guessed.

------------------------------------------------------------------------

# PART I --- PRODUCT IDENTITY AND BUSINESS PURPOSE

## 1. Product definition

**Orra ERP** is a cloud-based construction operations and management
system intended to centralize the operational information and workflows
of Orra Construction Inc.

The system is intended to reduce reliance on disconnected paper
processes, scattered files, manual searching, and informal coordination.
It should give authorized employees a reliable place to understand:

-   Which projects are active and what is happening on them.
-   What work is assigned to each person.
-   Which tasks, documents, reviews, approvals, and issues require
    action.
-   Who currently owns the next step.
-   Which records, revisions, and evidence support a decision.
-   What is delayed, blocked, incomplete, or awaiting another person.
-   What the organization needs to know to coordinate work and make
    informed decisions.

Orra ERP should connect people, projects, tasks, technical records,
documents, workforce information, and approved operational/financial
processes.

It is not intended to replace professional construction judgment,
engineering authority, architectural review, management accountability,
or statutory responsibilities.

## 2. Business background and problem context

The business context discussed in prior sessions is associated with Orra
Construction Inc. The interview/source context referenced **Oscar R.
Ruivivar & Associates**, established in 1985, and an interview with
Mark, described as an IT/designer familiar with Orra's operations. The
organization was described as having approximately 40 years of operating
history at the time of the discussion.

The problems raised include:

1.  **Manual archived-file retrieval** --- employees spend time
    searching through stored files and records.
2.  **Paper-based worker/task scheduling** --- task assignments and
    workforce coordination rely on manual processes.
3.  **Fragmented operational information** --- project, task, document,
    and communication information can be difficult to trace as one
    connected process.
4.  **Paper-heavy workflows** --- the organization wants to move toward
    paperless operations where practical.
5.  **Coordination and accountability** --- people need clearer
    visibility into assignments, responsibilities, reviews, and next
    actions.

These statements describe the business problem context. They do not by
themselves define every detailed company policy or every workflow state.

## 3. Product objectives

### 3.1 Core objectives

-   Centralize project and operational information.
-   Improve task assignment, scheduling, tracking, and reporting.
-   Make document retrieval and revision awareness more reliable.
-   Support employee records, attendance, and the agreed basic payroll
    workflow.
-   Connect operational records to the project they belong to.
-   Make responsibility, status, and next action visible.
-   Support review, approval, and decision-making with traceable
    information.
-   Reduce duplicate data entry and avoid parallel sources of truth.
-   Improve accessibility for employees with different levels of digital
    confidence.
-   Provide AI-assisted analysis and decision support without delegating
    professional authority to AI.

### 3.2 Non-objectives and explicit limits

The scope discussed does **not** establish a full accounting, tax, or
statutory payroll platform.

Known limitations/exclusions include:

-   No advanced accounting suite.
-   No automatic tax computation or comprehensive government deductions.
-   No real-time government-system integration.
-   No real-time supplier integration.
-   No IoT-based equipment/site telemetry requirement.
-   Payroll-related scope has been described in terms of gross pay,
    tracksheets, gross labor, and gross tracker/reporting rather than
    full statutory payroll.
-   The system is a decision-support system (DSS); it must not replace
    responsible human judgment.

Do not expand these boundaries by assumption.

## 4. Guiding product principles

1.  Business process before software convenience.
2.  People and their actual responsibilities before abstract modules.
3.  Project-centered information architecture.
4.  Clear ownership and next action on every actionable record.
5.  Technical integrity and revision traceability.
6.  Separation of duties for sensitive approvals.
7.  Progressive disclosure rather than overwhelming forms.
8.  Field-friendly and mobile-capable workflows.
9.  AI as an assistant, not an authority.
10. Preserve existing functionality during refactoring.
11. Evidence-based development and testing.
12. Controlled change: distinguish a recommendation from an approved
    requirement.

------------------------------------------------------------------------

# PART II --- AUTHORITY, GOVERNANCE, AND REQUIREMENT TRACEABILITY

## 5. Source-of-truth hierarchy

Use this hierarchy to assess evidence. It is a conflict-resolution
guide, not permission to disregard a current source without review.

1.  **Explicit, current, confirmed business decisions** made by the user
    or authorized project stakeholder.
2.  **Current repository implementation** for what the application
    actually does today, including schema, API, permissions, tests, and
    UI.
3.  **Current consolidated business-process and product documentation**
    that has been reviewed and approved.
4.  **Original interview notes, process documents, and source wiki
    pages**, preserving their original context.
5.  **Historical wiki notes, old designs, old prompts, and superseded
    implementation notes.**
6.  **Industry references and product benchmarks** such as Procore,
    Autodesk Construction Cloud, and monday.com.
7.  **Assistant/agent recommendations and assumptions**, which have no
    approval authority until accepted.

A repository implementation can be evidence of current behavior without
proving that the behavior is the correct business policy. Likewise, a
proposed workflow diagram does not prove that the workflow has been
approved or implemented.

## 6. Conflict handling

When sources disagree:

1.  Stop before making a business-rule-changing implementation.
2.  State the conflicting sources and their dates/branches where known.
3.  Identify whether the conflict concerns business policy, UI
    presentation, technical implementation, or historical context.
4.  Preserve the currently working behavior unless a confirmed decision
    authorizes change.
5.  Ask for clarification if the conflict affects permissions,
    approvals, payroll, project lifecycle, financial commitments,
    document authority, or other consequential actions.
6.  Record the decision, rationale, affected modules, and implementation
    follow-up.
7.  Update this document and the relevant source documentation after
    approval.

Never resolve a conflict by selecting whichever instruction is easiest
to implement.

## 7. Traceability standard

Each significant requirement should be traceable through this chain:

`Source → Business need → Role(s) → Workflow → Data/record → UI action → Permission → API/schema → Test → Implementation status`

For each requirement, record:

-   Requirement ID.
-   Exact source or conversation decision.
-   Evidence/status label.
-   Business rationale.
-   Responsible role(s).
-   Trigger and preconditions.
-   Main workflow and exception paths.
-   Data records involved.
-   Authorization and separation-of-duty rules.
-   UI entry point and expected feedback.
-   API/schema references.
-   Acceptance criteria and tests.
-   Current implementation status.
-   Open questions and owner.

Do not label a feature "done" solely because a component or screen
exists. Verify the end-to-end business outcome.

------------------------------------------------------------------------

# PART III --- ORGANIZATION, ROLES, AND RESPONSIBILITIES

## 8. Role model

The roles discussed for the system include:

-   Owner
-   Super Admin
-   Admin (IT)
-   Finance Manager
-   HR
-   Architect
-   Engineer
-   Consultant
-   Construction/Site Personnel
-   Project Manager (PM) as an operational responsibility/role used in
    workflow and UI discussions

**Important:** The exact final role enum, hierarchy, assignment rules,
and whether PM is a standalone system role or a project responsibility
must be verified in the current repository and approved role matrix. Do
not create a new role or rename an existing role merely because it
appears in a recommendation.

### 8.1 Owner

Primary responsibility: executive oversight and organizational
accountability.

Typical information needs:

-   Overall project status and exceptions.
-   Projects requiring management attention.
-   Significant blockers, delays, or unresolved decisions.
-   High-level operational and approved financial visibility.
-   Escalations and management-level approvals, where policy assigns
    them.

The Owner was described as having an emergency Super Admin recovery path
through a recovery email link. This is a sensitive security mechanism
and must be verified against the current implementation and approved
security policy. It must not become an undocumented permanent privilege
escalation route.

### 8.2 Super Admin

Primary responsibility: highest-level system administration.

Expected concerns:

-   User and role administration.
-   System configuration.
-   Emergency account recovery, if authorized.
-   Administrative visibility and security controls.
-   Auditability of privileged actions.

Super Admin privileges must not imply automatic authority to make
professional engineering, architectural, HR, or finance decisions.

### 8.3 Admin (IT)

Primary responsibility: technical and operational system administration.

Expected concerns:

-   User/account support.
-   System configuration and troubleshooting.
-   Access and role administration within granted authority.
-   Data integrity and system health.
-   Support for employees using the system.

Do not conflate IT administration with business approval authority.

### 8.4 Finance Manager

Primary responsibility: review and decision-making for finance records
assigned to Finance.

Known workflow context includes reviewing payroll batches after HR
preparation. Finance approval/rejection and the subsequent HR Manager
checkpoint have been discussed and implemented in a prior development
checkpoint; verify current code before changing.

Finance must not be assumed to include advanced accounting, tax,
government deductions, or integrations that are outside the defined
scope.

### 8.5 HR

Primary responsibility: employee and workforce administration.

Expected areas:

-   Employee records and employment-related documents.
-   Attendance and tracksheet information.
-   Workforce/task allocation information where authorized.
-   Payroll preparation and submission for Finance review.
-   Handling the HR-side checkpoint after Finance's decision, where the
    current workflow requires it.

HR should not silently approve its own finance review step if the
process requires Finance separation of duties.

### 8.6 Architect

Primary responsibility: architectural/discipline document review and
coordination.

Typical records:

-   Drawings and revisions.
-   Technical documents and submissions.
-   Architectural review comments.
-   Related RFIs/RFAs and issues, according to project assignment and
    authority.

The system must show which drawing/revision is current and must not
imply that an unapproved or superseded drawing is authoritative.

### 8.7 Engineer

Primary responsibility: engineering and technical assessment within
assigned discipline and authority.

Typical records:

-   Technical issues and field observations.
-   Drawing review and interpretation.
-   RFIs and technical responses.
-   Corrective actions and verification evidence.
-   Technical coordination with PM, Architect, Consultant, and site
    personnel.

AI must not certify engineering work or replace an engineer's judgment.

### 8.8 Consultant

Primary responsibility: external or designated specialist
review/response for assigned records.

Consultant dashboard discussions specifically favored reuse of existing
data hooks such as `useProposals`, `useProjects`, and
`useFieldDocuments`, rather than introducing mock data or new tables to
create a superficial dashboard.

Post-completion access duration and permissions remain pending
confirmation.

### 8.9 Project Manager (PM)

Primary responsibility: project coordination, planning, accountability,
and follow-through.

Typical responsibilities:

-   Coordinate the project team.
-   Track tasks, milestones, blockers, and overdue work.
-   Ensure each actionable item has an owner and due date where
    appropriate.
-   Coordinate technical reviews and responses.
-   Monitor issues, RFIs, documents, and dependencies.
-   Escalate unresolved blockers.
-   Coordinate corrective work and closure.
-   Monitor project-level readiness and closeout conditions.

Do not infer that the PM can approve every technical, finance, HR, or
contractual decision. Authority is process-specific.

### 8.10 Construction/Site Personnel

Primary responsibility: execute assigned field work and provide reliable
field evidence.

Typical actions:

-   View assigned work and instructions.
-   Confirm task progress.
-   Submit photos and field reports.
-   Report issues or deviations.
-   Record attendance where authorized.
-   Provide evidence when corrective work is complete.
-   Receive clear instructions and warnings about document revisions.

Field workflows must be simple, readable, and usable on mobile devices.

## 9. Role and permission rules

-   Authorization must be enforced server-side, not only by hiding UI
    elements.
-   Project membership and record assignment may further restrict
    access.
-   Sensitive actions must verify both role and relevant record/project
    authority.
-   A user must not see a record merely because they can guess its URL
    or identifier.
-   Read, create, edit, submit, review, approve, reject, return, assign,
    close, and administer are distinct permissions.
-   Audit important changes and decisions.
-   Keep separation of duties where required.
-   Do not make all Admin or Super Admin accounts universal business
    approvers by convenience.
-   Dashboards and search results must respect the same permissions as
    record detail pages.

A final role-permission matrix must be grounded in the current code and
approved business policy. The role descriptions above are
responsibilities and UX guidance, not a complete access-control
specification.

------------------------------------------------------------------------

# PART IV --- PROJECT-CENTERED BUSINESS OPERATIONS

## 10. Project as the central business context

The project is the principal organizing context for construction
operations.

A project may relate to:

-   Project team and assigned employees.
-   Tasks, milestones, and schedule items.
-   Drawings, documents, and revisions.
-   RFIs and RFAs/submittals.
-   Issues, inspections, and corrective actions.
-   Daily site reports and photos.
-   Procurement requests, purchase orders, and deliveries.
-   Meetings, communications, and activity history.
-   Reports and management decisions.

Employees may work across multiple projects. Employee records are
organizational records and should not be duplicated for every project.

The UI should make the current project context obvious and preserve it
while navigating related records.

## 11. Project lifecycle

A general lifecycle is useful for organizing information, but the exact
project status transitions and required gates remain subject to
confirmation.

Recommended conceptual stages:

1.  Project setup and authorization.
2.  Team assignment and initial planning.
3.  Schedule and task planning.
4.  Design/technical documentation and review.
5.  Procurement and resource coordination.
6.  Construction execution.
7.  Field reporting, inspection, and issue resolution.
8.  Progress monitoring and change coordination.
9.  Testing, handover, and closeout.
10. Completion and post-completion records/access.

Do not introduce a new mandatory lifecycle status or gate without
approval.

### 11.1 Project completion is not automatic closure of every record

Marking a project completed must not automatically close:

-   Unresolved RFIs.
-   Outstanding technical reviews.
-   Open issues or inspections.
-   Unverified corrective actions.
-   Pending procurement or delivery matters.
-   Outstanding finance reviews.
-   Required handover documents.
-   Other explicitly required closeout items.

A closeout checklist and exception/waiver policy are recommended, but
the final requirements need confirmation.

## 12. My Work --- shared work management

**High-priority product direction.**

My Work should help each user answer:

-   What do I need to do?
-   What is overdue?
-   What is due soon?
-   What is waiting for someone else?
-   What have I completed?
-   Which project or record does each item belong to?
-   What is the next action?

Recommended views:

-   List
-   Board
-   Calendar
-   Timeline, where meaningful and supported by real dates/dependencies

Views should use the same underlying filtered, searched, and sorted work
records. They must not create separate, inconsistent task datasets.

### 12.1 Task status and business-record status are different

A task can be complete while the related RFI remains awaiting response.
A document can be approved while the corrective task remains in
progress. An issue can be awaiting verification even after field work is
marked complete.

Do not use one universal status enum for every entity.

### 12.2 Board grouping rules

A Board is a presentation of existing work, not a new workflow engine.
Column groupings must be based on the actual task status and due-date
rules.

A prior implementation checkpoint reported:

-   List/Board toggle in `apps/web/src/pages/roles/shared/my-work.tsx`.
-   `groupTasksForBoard()` helper in
    `apps/web/src/features/tasks/lib/my-work.ts`.
-   Board and List reuse the same filtered/searched/sorted rows.
-   Completed tasks are checked before overdue tasks.
-   Tasks without dates fall into Later.
-   Local `todayIso()` is used for date grouping.

This is **VERIFIED IMPLEMENTATION (historical checkpoint; recheck
current branch)**, not a guarantee the current branch still contains the
exact implementation.

------------------------------------------------------------------------

# PART V --- CONSTRUCTION AND TECHNICAL WORKFLOWS

## 13. Core workflow design rules

Every workflow should identify:

1.  Trigger/event.
2.  Initiating role.
3.  Required information/evidence.
4.  Responsible reviewer or next actor.
5.  Decision/action options.
6.  Resulting status.
7.  Next responsible person.
8.  Notifications.
9.  Audit/history event.
10. Related project records.
11. Exception and escalation paths.
12. Completion criteria.

A record should make its current state and next action visible. Avoid
ambiguous statuses such as "processing" when the user needs to know who
is expected to act.

## 14. Field issue and corrective-action workflow

The following end-to-end scenario was used to illustrate how Orra should
connect construction operations:

**Scenario:** Site Personnel notices that foundation reinforcement
appears different from the current drawing.

1.  Site Personnel opens the relevant project and reports an issue.
2.  The report includes a clear description, location, photos/evidence,
    and related drawing/document if known.
3.  The Engineer reviews the observation against the current
    authoritative drawing/revision.
4.  If clarification is needed, the Engineer creates or links an RFI.
5.  The PM coordinates the responsible reviewers and monitors the
    response.
6.  Architect/Consultant responds within their assigned authority.
7.  Engineer assesses the response and determines the appropriate
    technical action.
8.  PM coordinates and assigns corrective work.
9.  Site Personnel performs the work and submits completion evidence.
10. Engineer verifies the work.
11. PM monitors the remaining dependencies and closure.
12. The project record retains the original issue, photos, drawing
    reference, RFI, response, corrective task, evidence, verification,
    and history.

This scenario is a **RECOMMENDED connected workflow model**. Exact
statuses, approval authority, response deadlines, and whether every step
is mandatory require confirmation against actual ORRA policy.

## 15. RFI (Request for Information)

RFI is a formal mechanism for requesting clarification where
construction/design information is unclear, missing, conflicting, or
requires an authorized response.

Recommended minimum information:

-   RFI number/identifier.
-   Project.
-   Subject/title.
-   Question and context.
-   Location/discipline, if relevant.
-   Related drawing/document and revision.
-   Attachments/photos.
-   Initiator and date.
-   Assigned recipient/reviewer.
-   Due date/response target, if policy defines one.
-   Response and supporting documents.
-   Status and complete history.
-   Related issue/task/change, where applicable.

Recommended UI: a clear question-and-response detail view, visible Ball
in Court, related drawing/revision, attachments, due date, and next
action.

The exact ORRA RFI lifecycle, numbering convention, contractual
deadlines, and response authority are **PENDING CONFIRMATION** unless
verified in current source documents.

## 16. RFA / submittal / technical review

The discussions referenced RFA and submittal-style review workflows.
Terminology and exact process meaning must be verified with ORRA's own
process documentation before standardizing labels.

Recommended behavior:

-   Identify what is being submitted and why.
-   Identify project, submitter, reviewer, revision, and due date.
-   Keep submitted evidence and review comments together.
-   Distinguish approved, rejected, returned for revision, and pending
    states where these are the actual business outcomes.
-   Preserve each submission/revision and its decision history.
-   Make the next responsible person visible.
-   Do not overwrite an earlier submission or review decision.

Exact workflow and terminology remain **PENDING CONFIRMATION**.

## 17. Drawing and document management

Drawing/document management is a critical construction workflow.

Recommended document register fields:

-   Document number.
-   Title.
-   Project.
-   Document type.
-   Discipline.
-   Revision.
-   Status.
-   Preparer/owner.
-   Reviewer/approver, where applicable.
-   Review date.
-   Last updated.
-   Related records.

Recommended behaviors:

-   Preview before download where supported.
-   Clearly identify current versus superseded revisions.
-   Preserve revision history.
-   Compare revisions where technically supported.
-   Link drawings/documents to RFIs, issues, tasks, and other relevant
    records.
-   Display markups/comments in context where supported.
-   Warn field users when a selected document is superseded.
-   Avoid presenting a draft or superseded revision as the authoritative
    current drawing.
-   Maintain traceability from a field observation to the
    drawing/revision used during assessment.

Document numbering, approval states, retention, legal authority, and
revision-release rules require confirmation.

## 18. Daily site reports, photos, and field evidence

Recommended field reporting should allow authorized site personnel to
submit:

-   Project and date.
-   Work area/location.
-   Work performed.
-   Progress observations.
-   Photos and attachments.
-   Issues/blockers.
-   Relevant task or drawing links.
-   Submitted-by identity and timestamp.

Do not infer physical construction progress from task completion alone.
A task marked complete is not necessarily proof that a measurable
percentage of physical work has been completed.

The final daily report fields, approval steps, and required reporting
cadence remain subject to ORRA confirmation.

## 19. Inspections and quality-related records

Inspection/quality workflows were discussed as part of realistic
construction operations and product benchmarking. They should be
introduced only when supported by the actual business process.

Recommended record structure:

-   Inspection type and scope.
-   Project/location.
-   Responsible inspector.
-   Checklist or criteria.
-   Findings and evidence.
-   Defects/non-conformances.
-   Corrective tasks.
-   Verification and closure.

AI must not certify compliance or close an inspection on behalf of an
authorized professional.

------------------------------------------------------------------------

# PART VI --- PROCUREMENT, FINANCE, HR, AND WORKFORCE

## 20. Procurement

Procurement is a relevant construction operations area, but exact ORRA
purchasing authority and end-to-end policy need confirmation.

Recommended connected model:

`Purchase Request → Review/Approval → Purchase Order → Delivery/Receipt → Related Project/Task/Cost Record`

Potential records:

-   Purchase request (PR).
-   Purchase order (PO).
-   Supplier information.
-   Delivery/receipt.
-   Related project, task, or work package.
-   Approval history.
-   Supporting documents.

Do not assume the system has real-time supplier integration. That was
outside the stated scope.

## 21. Finance scope

Finance visibility should support the agreed operational requirements
without being presented as a full accounting system.

Known scope boundaries:

-   Gross pay.
-   Tracksheet-related data.
-   Gross labor.
-   Gross tracker/reporting.
-   Payroll review and approval workflow as implemented/being developed.

Not established as in-scope:

-   Full general ledger/accounting.
-   Tax computation.
-   Statutory deductions and comprehensive government payroll
    processing.
-   Real-time government integrations.
-   Real-time supplier integrations.

Any expansion requires explicit approval and revised scope
documentation.

## 22. Payroll review workflow

A prior implementation discussion established the following flow:

1.  HR prepares a payroll batch.
2.  The batch is submitted for Finance review.
3.  Finance Manager approves or rejects.
4.  HR Manager performs the subsequent checkpoint after Finance
    approval, according to the discussed flow.

Implementation references reported in prior sessions:

-   API endpoint: `/api/finance/payroll-review`
-   Migration: `0011_reconcile_payroll_batches.sql`
-   HR pending batch view/state.
-   Finance approve/reject actions.
-   HR Manager checkpoint after approval.

Status: **VERIFIED IMPLEMENTATION (reported checkpoint; revalidate the
current branch, migrations, API authorization, and UI before
modification).**

Critical rules:

-   Do not let HR preparation silently count as Finance approval.
-   Keep Finance decision and HR checkpoint as separate events/states.
-   Preserve decision reason and audit trail where required.
-   Prevent unauthorized approval/rejection.
-   Verify idempotency and duplicate submission behavior.
-   Do not expand the workflow into statutory payroll without an
    approved scope change.

The exact gross-pay formulas, tracksheet policy, cutoff rules,
adjustment rules, and payroll exception policy remain **PENDING
CONFIRMATION** unless documented elsewhere.

## 23. HR and employee records

Recommended HR areas include:

-   Employee profile and employment information.
-   Contracts and employee documents.
-   Attendance.
-   Tracksheets.
-   Workforce assignments where authorized.
-   Payroll preparation.
-   Relevant employee communication/history.

Leave Management was **not confirmed as part of the current backend
scope** in the prior discussions. Do not introduce leave tables,
workflows, or assumptions without approval.

Employee privacy and access restrictions must be enforced. Employees
should not gain access to other employees' confidential records merely
because they share a project.

------------------------------------------------------------------------

# PART VII --- UI/UX PRODUCT DIRECTION

## 24. Benchmarking principles

The product discussions used three reference platforms as inspiration:

-   **Procore** --- construction operations, field workflows, RFIs,
    submittals, issues, and project coordination.
-   **Autodesk Construction Cloud** --- technical document/drawing
    management, revisions, markups, and design/construction
    coordination.
-   **monday.com** --- approachable work management, boards, lists, task
    ownership, status visibility, and configurable views.

These are **design references, not sources of ORRA business policy**. Do
not copy their entire information architecture or assume ORRA has every
feature.

The recommended direction combines:

-   Procore-like operational accountability.
-   Autodesk-like document/revision discipline.
-   monday-like accessible task visualization.
-   ORRA-specific roles, scope, workflows, and business rules.

## 25. Global application layout

Recommended high-level layout:

1.  **Sidebar/navigation** --- modules and primary destinations.
2.  **Top header** --- global search, notifications, account/profile,
    and contextual controls.
3.  **Page header** --- page title, project context, short description,
    and primary action.
4.  **Main workspace** --- register, board, dashboard, document, or
    form.
5.  **Context panel/detail region** --- related information, next
    action, activity, and record metadata where useful.

Keep visual hierarchy consistent across modules.

### 25.1 Proposed navigation taxonomy

This is a recommendation, not a confirmed final menu:

-   Home
-   My Work
    -   My Tasks
    -   My Approvals
    -   My Reviews
    -   My Submissions
-   Projects
    -   Project Directory
    -   Project Overview
    -   Schedule
    -   Reports
-   Construction Operations
    -   Tasks
    -   Daily Site Reports
    -   Issues
    -   Inspections
    -   Meetings
-   Technical Documents
    -   Document Register
    -   Drawings
    -   Revisions
    -   Transmittals
    -   RFIs
    -   RFAs/Submittals
-   Procurement & Finance
    -   Purchase Requests
    -   Purchase Orders
    -   Deliveries
    -   Finance/Payroll Review
-   HR
    -   Employees
    -   Attendance
    -   Payroll Preparation
-   Reports
-   Administration

Before changing navigation, inspect the current route map, role access,
existing modules, and WP7 design decisions. Do not duplicate routes or
hide existing functionality.

## 26. Project Overview

Recommended project workspace:

-   Project identity and key metadata.
-   Project status and high-level metrics.
-   Team and responsibility.
-   Schedule/milestones.
-   Needs Attention / blockers.
-   Recent activity.
-   Related documents and technical records.
-   Project-specific tabs.

Possible tabs:

-   Overview
-   Schedule
-   Tasks
-   Documents
-   Drawings
-   RFIs/RFAs
-   Issues
-   Daily Reports
-   Procurement
-   Team
-   Reports
-   Activity

Only show tabs supported by the actual product and the current user's
permissions.

Metrics must have explicit definitions, formulas, source data, and
reporting periods.

## 27. My Work experience

My Work should be one of the primary entry points for employees.

Recommended features:

-   Clear List and Board views.
-   Search and filters.
-   Sort by due date, priority, project, or other supported fields.
-   Visible assignee and project.
-   Clear overdue/due-soon states.
-   Empty states that explain what to do next.
-   Record links and contextual details.
-   Consistent behavior across views.

Do not create decorative Board columns that imply unsupported workflow
states. Do not change business statuses simply to make the Board
visually convenient.

## 28. Approval and review screens

A review screen should answer:

-   What am I reviewing?
-   Who submitted it?
-   Which project and record does it concern?
-   What is the purpose?
-   What evidence or attachments support it?
-   What is the current revision?
-   What decision can I make?
-   What happens after my decision?
-   Who receives the next action?

Recommended actions are explicit: approve, reject, return for revision,
or request clarification---only where the actual workflow supports them.

A return/rejection should capture a reason when policy requires it. Show
the next responsible person and preserve the decision history. Never
silently mutate the submitted source record.

## 29. Ball in Court / next responsible person

**Strong recommendation.**

Actionable records should make clear who currently has responsibility
for the next step.

Display, where applicable:

-   Current responsible person/role.
-   What action is expected.
-   When it is due.
-   Whether the record is waiting, overdue, blocked, or ready.
-   Who submitted or last acted.
-   What happens next.

"Ball in Court" is a useful construction-management pattern, but final
labels and assignment semantics must match ORRA's approved workflows.

## 30. Activity timelines and audit trails

A user-facing activity timeline can show meaningful events:

-   Record created.
-   Assignment changed.
-   Status changed.
-   Submission made.
-   Comment added.
-   Review/approval decision.
-   Revision uploaded.
-   Attachment added.
-   Corrective action verified.
-   Other meaningful business events.

Keep a user-friendly activity feed distinct from a formal audit log. Do
not treat every page view or harmless UI interaction as a meaningful
business event.

Audit sensitive changes and decisions with actor, time, action, affected
record, and relevant before/after information as required by security
policy.

## 31. Notifications and inbox

Notifications should be actionable rather than merely informational
noise.

A useful notification communicates:

-   Event.
-   Related project and record.
-   Sender/actor.
-   Required action.
-   Due date or urgency, if applicable.
-   Link to the relevant record.

Recommended categories:

-   Action required.
-   Information.
-   Warning.
-   Completion.

Rules:

-   Clicking a notification should open the relevant authorized record.
-   Read/unread state is separate from workflow completion.
-   Consolidate repetitive routine events.
-   Critical alerts must not rely only on a badge count.
-   Respect record permissions.
-   Digest frequency and channels should be configurable if introduced.
-   Do not invent delivery channels or background notification services
    that are not implemented.

## 32. Global search

Recommended search coverage:

-   Projects.
-   Tasks.
-   Documents and drawings.
-   RFIs/RFAs.
-   Issues.
-   Employees/people, according to permission.
-   Record numbers and relevant text.

Search results must:

-   Respect authorization.
-   Identify record type and project.
-   Provide useful context.
-   Link to the record.
-   Avoid exposing restricted snippets or metadata.

Document retrieval is a core business problem, so search quality and
access-safe retrieval are important.

## 33. Forms and data entry

Form design recommendations:

-   Persistent labels; placeholders are never the only labels.
-   Clear purpose and project context.
-   Required versus optional fields.
-   Helpful descriptions and examples.
-   Specific validation messages.
-   Preserve drafts where supported.
-   Preview files before submission where practical.
-   Show what happens after submission.
-   Avoid overwhelming users with advanced fields.
-   Use progressive disclosure.
-   Prevent duplicate submissions.
-   Make errors recoverable and understandable.

Do not make a form shorter by omitting information required for safe
construction or financial decisions.

## 34. Responsive and field-first design

Desktop is important for management, coordination, technical review, and
administration. Mobile is especially important for attendance, field
photos, daily reports, task updates, and issue reporting.

Recommended responsive behavior:

-   Sidebar becomes a usable drawer on smaller screens.
-   Lists remain readable and support clear record opening.
-   Board cards remain scannable.
-   Forms become single-column.
-   Document preview can use a focused/full-screen mobile layout.
-   Approval screens prioritize the evidence and decision.
-   Notifications remain actionable.
-   Primary field actions are easy to reach.

A recommended site-first quick-action home may include:

-   My Tasks.
-   Attendance.
-   Progress Photo.
-   Report Issue.
-   Daily Report.
-   Assigned Work.

Only surface actions the user is authorized and expected to perform.

## 35. Offline and poor-connectivity considerations

Offline support is a **future recommendation**, not a confirmed existing
capability.

If implemented:

-   Save drafts locally where safe and technically supported.
-   Show local-save versus server-save status clearly.
-   Queue only eligible uploads/actions.
-   Retry safely.
-   Prevent duplicate submissions.
-   Surface sync errors and unresolved conflicts.
-   Do not claim an item was submitted until the server confirms it.
-   Define which records/actions can be safely performed offline.

Do not imply that the current application already supports offline
operation.

------------------------------------------------------------------------

# PART VIII --- DESIGN SYSTEM, ACCESSIBILITY, AND DIGITAL LITERACY

## 36. Visual design direction

Recommended visual language:

-   Professional, restrained enterprise interface.
-   Neutral backgrounds and clear surface hierarchy.
-   Readable, high-contrast text.
-   Consistent spacing and typography.
-   Subtle borders and restrained shadows.
-   Consistent iconography.
-   Limited, purposeful color.
-   Clear distinction between primary, secondary, and destructive
    actions.

Avoid:

-   Excessive gradients.
-   Too many competing accent colors.
-   Decorative charts without operational value.
-   Excessive card nesting.
-   Inconsistent corner radii.
-   Tiny text and dense unstructured tables.
-   Multiple primary actions competing on one screen.
-   UI changes that remove existing workflows without approval.

## 37. Status and color conventions

A possible semantic mapping:

  Meaning                     Suggested color family
  --------------------------- ------------------------
  Complete/approved           Green
  In progress                 Blue
  Pending/waiting             Amber
  Rejected/blocked/critical   Red
  Draft/inactive/neutral      Gray

This is a design recommendation. Color must never be the only indicator;
pair it with text, icons, or other accessible cues. Do not impose a
color meaning that conflicts with the current design system.

## 38. Accessibility

Recommended target: WCAG 2.2 AA, subject to formal project acceptance.

Consider:

-   Sufficient text and control contrast.
-   Keyboard access.
-   Visible focus states.
-   Correct labels and accessible names.
-   Logical heading structure.
-   Clear validation and error association.
-   Screen-reader-friendly status.
-   Zoom and reflow.
-   Touch-friendly controls.
-   No color-only meaning.
-   Predictable navigation and dialogs.

## 39. Digital literacy and generational usability

The product must work for employees with varied levels of digital
experience, including older employees who may be less comfortable with
complex software and younger employees who may be more familiar with
digital workflows. Do not stereotype individuals based on age; design
for a range of abilities, habits, and confidence levels.

Recommended practices:

-   Use plain, familiar language.
-   Label actions explicitly.
-   Pair icons with text where ambiguity is possible.
-   Keep navigation consistent.
-   Explain unfamiliar construction/system terms contextually.
-   Use clear step-by-step submission flows.
-   Show what happens next.
-   Make drafts and review states visible.
-   Provide helpful empty states and error recovery.
-   Avoid hiding essential actions behind obscure menus.
-   Use readable type and comfortable spacing.
-   Provide concise onboarding/help without forcing a long tutorial.
-   Keep advanced options available through progressive disclosure.

A possible Comfortable/Compact density preference may be considered, but
it must change presentation only, not remove functionality or alter
permissions.

------------------------------------------------------------------------

# PART IX --- AI ASSISTANCE AND DECISION SUPPORT

## 40. AI purpose

AI is intended to assist users with information retrieval, analysis,
validation, requirement generation, workflow assistance, issue
resolution suggestions, and impact awareness.

It should improve the quality and speed of human decisions---not become
the decision-maker.

## 41. Discussed AI/DSS capabilities

Potential capabilities include:

-   Proposal validation.
-   Document analysis.
-   Requirement generation.
-   Workflow automation/assistance.
-   Issue-resolution suggestions.
-   Impact awareness.
-   Search across authorized records.
-   Report generation.
-   Contextual explanations of workflow steps.
-   Summarization of project status and blockers.

These capabilities must be checked against the actual implementation and
approved scope. A capability discussed in a product concept is not proof
it has been implemented.

## 42. Grounding and trust requirements

AI responses should:

-   Use records the current user is authorized to access.
-   Cite or link underlying records where possible.
-   Distinguish facts from suggestions.
-   Identify missing or incomplete data.
-   Avoid inventing project facts, statuses, approvals, or document
    revisions.
-   Preserve source records.
-   Explain uncertainty.
-   Avoid silently changing records.
-   Require human confirmation for consequential actions.
-   Log AI-assisted actions where appropriate.
-   Respect role permissions and project boundaries.

Example: If asked why a foundation task is delayed, the assistant should
connect relevant tasks, owners, RFIs, issues, drawing revisions,
dependencies, and schedule records. It should state which records
support the conclusion and where information is missing.

## 43. AI must not replace professional authority

AI must not independently:

-   Approve or certify engineering drawings.
-   Certify engineering or architectural compliance.
-   Approve payroll or financial transactions.
-   Issue binding construction instructions.
-   Close inspections or certify quality.
-   Change contracts or contractual commitments.
-   Override authorized professional judgment.
-   Bypass required approval workflows.
-   Make a consequential record change without authorized human
    confirmation.

AI may prepare a recommendation, draft, comparison, checklist, or
summary. The authorized person remains responsible for the decision.

------------------------------------------------------------------------

# PART X --- DATA, DOMAIN MODEL, AND WORKFLOW INTEGRITY

## 44. Conceptual record relationships

The following is a conceptual relationship map, not a final database
schema:

-   A **Project** has team members, tasks, milestones, documents,
    technical records, issues, reports, procurement records, and
    activity.
-   An **Employee** may belong to the organization and be assigned to
    multiple projects.
-   A **Task** belongs to a project and may have an assignee, due date,
    dependencies, and related records.
-   A **Document** belongs to a project and may have multiple revisions.
-   A **Revision** belongs to a document and has its own review/release
    context.
-   An **RFI** belongs to a project and may reference documents,
    revisions, issues, and responses.
-   An **RFA/submittal** belongs to a project and has submission/review
    history.
-   An **Issue** may generate or relate to corrective tasks and
    technical clarification.
-   A **Corrective Task** should link back to the issue and evidence.
-   A **Purchase Request** may lead to a Purchase Order and delivery
    record.
-   **Attendance/tracksheet** records relate to employees and periods.
-   A **Payroll Batch** groups payroll-related records for review.
-   A **Workflow History/Audit Event** records meaningful transitions
    and decisions.

Do not create new database tables or duplicate domain entities simply to
support a new dashboard or UI view. Inspect existing schema and hooks
first.

## 45. Status integrity

Statuses are entity-specific. Examples discussed:

-   Project: `active`, `completed`, `rejected`, `cancelled` (verify
    exact use and entity mapping).
-   Workflow/task concepts: `upcoming`, `current`, `done`, `rejected`,
    `revision-required` (verify actual entity and implementation).

These strings are **historical implementation context**, not a universal
enum recommendation. Confirm the exact enums in schema and API.

Rules:

-   Task completion is not equivalent to project completion.
-   Task completion is not proof of physical construction progress.
-   A completed task does not automatically close an RFI.
-   A submitted document is not automatically approved.
-   A field task marked done may still await verification.
-   Project completion must not silently close unresolved related
    records.
-   Preserve status history for consequential transitions.

## 46. Data integrity and auditability

-   Use the existing domain model where possible.
-   Preserve relationships between project and related records.
-   Enforce referential integrity.
-   Avoid duplicated sources of truth.
-   Validate inputs server-side.
-   Handle concurrent updates and duplicate submissions safely.
-   Audit important decisions and status changes.
-   Protect confidential employee and finance data.
-   Avoid exposing internal records through search or AI responses.
-   Preserve original submitted evidence and revision history.

------------------------------------------------------------------------

# PART XI --- TECHNICAL ARCHITECTURE AND REPOSITORY CONTEXT

## 47. Repository and stack context

Repository discussed:

`https://github.com/nhyl-beta/construction-system-easyconstruct.git`

Local development paths previously mentioned:

``` text
D:/TestFiles/Thesis/EasyConstruct/construction-system-easyconstruct
D:\Thesis\Dev\Easy_Construct
```

The current project is referred to as Orra ERP even though the
repository name contains `construction-system-easyconstruct`.

Technology context reported in prior sessions:

-   React.
-   TypeScript.
-   TanStack.
-   Tailwind CSS.
-   shadcn/ui.
-   Refine.dev Core/headless patterns while retaining the generated UI.
-   Express.
-   TypeScript/tsx.
-   Drizzle ORM.
-   Neon/PostgreSQL through `DATABASE_URL`.
-   Vite development proxy for `/api`.
-   Frontend development port: `5173`.
-   Backend development port: `8000`.
-   Node.js version previously reported: `v24.20.0`.
-   Build command previously reported: `npm run build` →
    `tsc && refine build`.

This is **VERIFIED/REPORTED TECHNICAL CONTEXT from prior sessions**, not
a substitute for reading the current `package.json`, lockfile,
environment setup, and source code.

## 48. Architecture rules

-   Follow the existing project architecture and established patterns.
-   Do not introduce a second competing data-fetching or domain
    architecture without justification.
-   Use existing hooks/services when they already expose the required
    data.
-   Keep business rules on the server where authorization and data
    integrity require enforcement.
-   Validate all sensitive actions on the backend.
-   Keep API contracts and frontend types aligned.
-   Do not commit secrets or hardcode environment-specific credentials.
-   Ensure JWT signing and verification use the same configured secret.
-   Preserve the established JWT payload shape where current middleware
    expects it: `sub`, `email`, `name`, `role` (verify current code
    before modifying).
-   Use the existing `DATABASE_URL` configuration and migration
    conventions.
-   Keep Vite `/api` proxy behavior aligned with backend routing.
-   Avoid unnecessary dependencies.
-   Avoid unrelated refactors in feature work.
-   Do not replace real server data with mock data in production-facing
    dashboards.
-   Do not create new tables when existing entities and relationships
    already represent the business concept.

## 49. Specific implementation references

### 49.1 Payroll review

Previously reported references:

``` text
/api/finance/payroll-review
0011_reconcile_payroll_batches.sql
```

Recheck the active branch and actual file paths before use.

### 49.2 Consultant dashboard

Prior direction: reuse existing hooks such as:

``` text
useProposals
useProjects
useFieldDocuments
```

Do not invent mock dashboard data or new tables without first proving
the existing data model is insufficient.

### 49.3 My Work List/Board

Prior WP7.36 checkpoint:

``` text
apps/web/src/pages/roles/shared/my-work.tsx
apps/web/src/features/tasks/lib/my-work.ts
```

Reported additions:

-   List/Board toggle.
-   `groupTasksForBoard()`.
-   Reuse of filtered/searched/sorted rows.
-   Completed checked before overdue.
-   No-date tasks grouped into Later.
-   Local `todayIso()`.

Verify current branch before further changes.

------------------------------------------------------------------------

# PART XII --- WP7 REFACTORING AND DEVELOPMENT GOVERNANCE

## 50. Permanent project instructions

For every future Claude prompt or AI coding-agent task involving the
Orra ERP repository, the agent must first read:

1.  Root `CLAUDE.md`.
2.  `refactor-notes/wp7-progress.md`.
3.  `refactor-notes/wp7-design-decisions.md`.
4.  Any additional WP7 documents explicitly referenced by `CLAUDE.md` or
    the relevant task.

`CLAUDE.md` is the permanent project instruction source. Do not
unnecessarily duplicate, overwrite, or replace it. Follow its referenced
documents.

The WP7 progress and design-decision files are important current project
context. They must be checked before work so the agent does not repeat
completed tasks, reverse decisions, or violate refactoring constraints.

## 51. Installed Claude Desktop skills

The user's installed Claude Desktop skills were reported as:

-   Ponytail.
-   Ponytail audit.
-   Ponytail review.
-   Shadcn.
-   Vercel React Best Practices.
-   Web Design Guidelines.

Do not assume other skills such as Taste or UI/UX Pro Max are installed.
Use only the listed skills unless the user confirms the installation
list has changed.

## 52. Mandatory agent workflow

### Before coding

1.  Read `CLAUDE.md` and all relevant referenced instructions.
2.  Read the WP7 progress and design-decision documents.
3.  Confirm the active branch and working-tree state.
4.  Inspect relevant pages, components, hooks, services, routes, API
    handlers, schema, migrations, permissions, and tests.
5.  Identify the current implementation and behavior.
6.  Search for existing reusable components and domain entities.
7.  Determine whether the requested feature already exists in another
    form.
8.  Classify each requested change as confirmed, recommended, pending,
    or blocked.
9.  Identify affected roles and workflows.
10. Write a concise implementation plan for significant changes.
11. Identify regression risks and verification steps.

### During coding

-   Preserve current functionality unless a change is explicitly
    approved.
-   Reuse established patterns and components.
-   Avoid duplicated entities, tables, hooks, routes, and business
    rules.
-   Keep UI consistent with the existing design system.
-   Apply responsive and accessibility standards.
-   Enforce permissions server-side.
-   Preserve status semantics and audit behavior.
-   Do not add unrelated cleanup.
-   Do not silently reinterpret a business process.
-   Do not fabricate data to make a screen appear complete.
-   Use the installed skills only when relevant and available.

### After coding

1.  Run targeted tests.
2.  Run type checking.
3.  Run linting.
4.  Run the production build.
5.  Inspect the changed screens in the browser when possible.
6.  Test the workflow with the relevant roles.
7.  Verify permissions and unauthorized access.
8.  Verify empty, loading, error, and success states.
9.  Check responsive behavior.
10. Check regressions in connected workflows.
11. Update the WP7 progress log and relevant design decisions when
    required.
12. Report exact files changed and commands run.
13. State any verification not completed and why.
14. Do not claim success for checks that were not run.

## 53. Required agent report format

Every substantial implementation task should conclude with:

1.  **Task/package:** identifier and goal.
2.  **Business requirement:** what user/business need is addressed.
3.  **Existing implementation:** what was found before changes.
4.  **Changes made:** exact behavior and files.
5.  **UI/UX changes:** what is visibly different and where.
6.  **Business rules:** status, permissions, transitions, and
    exceptions.
7.  **Verification:** tests, typecheck, lint, build, browser/manual
    checks.
8.  **Regression review:** connected areas checked.
9.  **Documentation:** WP7 progress/design docs updated or reason not
    updated.
10. **Remaining work:** unresolved items and blockers.
11. **Final assessment:** complete, partial, blocked, or not
    implemented.

If a task changes UI, the report must explain the visible result, not
only list code changes. The user has previously reported cases where an
agent claimed completion but the expected UI change was not apparent.
Agents must therefore identify the exact route/screen and the visible
interaction to inspect.

## 54. WP7 checkpoint discipline

The latest known checkpoint in the available conversation context was
**WP7.36**. It reported the My Work List/Board toggle and grouping
behavior documented in §12.2 and §49.3.

This is a historical checkpoint, not proof that WP7.36 is still the
latest branch state on 2 December 2026. Before starting a new WP7 task:

-   Read the current progress log.
-   Confirm the latest package/checkpoint.
-   Confirm whether the branch contains the changes.
-   Inspect the current diff and commit history.
-   Continue from the actual current state, not from memory alone.

Never assume a package number, branch, commit, or task is current
without checking.

------------------------------------------------------------------------

# PART XIII --- IMPLEMENTATION PRIORITIES AND ACCEPTANCE

## 55. Recommended implementation priorities

These priorities are a planning recommendation, not a commitment to a
fixed release schedule.

### Priority 1 --- Operational foundation

-   Roles and server-side permissions.
-   Project context.
-   My Work.
-   Task ownership and due dates.
-   Status history and audit.
-   Actionable notifications.
-   Consistent shared UI patterns.

### Priority 2 --- Construction workflows

-   Project Overview.
-   Schedule and milestones.
-   RFIs and RFAs/submittals.
-   Issues and corrective actions.
-   Daily site reports.
-   Documents, drawings, and revisions.

### Priority 3 --- Workforce and finance

-   Employee records.
-   Attendance/tracksheets.
-   Payroll preparation and review.
-   Purchase requests/orders and delivery visibility, if approved.

### Priority 4 --- Reporting and decision support

-   Role dashboards.
-   Operational reporting.
-   Proposal validation.
-   Document analysis.
-   Impact awareness.
-   Contextual AI assistance.

### Priority 5 --- Advanced capabilities

-   Google Drive integration/architecture.
-   Advanced drawing comparison.
-   Offline field workflows.
-   Advanced analytics.
-   External integrations, only after scope and security approval.

## 56. Recommended delivery sequence

1.  Audit current business processes, documentation, roles, and
    implementation.
2.  Reconcile role/permission matrix.
3.  Establish shared UI patterns and project context.
4.  Improve My Work and task accountability.
5.  Improve Project Overview and project-level coordination.
6.  Complete the highest-value technical workflows.
7.  Improve document/drawing revision management.
8.  Validate HR and Finance workflows.
9.  Add reporting and AI assistance on top of reliable data.
10. Test with representative users and real scenarios.
11. Roll out incrementally and gather feedback.

Do not redesign all modules simultaneously. Complete one connected
workflow, test it with real role scenarios, then reuse the patterns.

## 57. Acceptance criteria

A feature is not complete merely because the UI renders.

Evaluate:

-   **Business correctness:** follows the approved process.
-   **Role correctness:** only authorized roles can act.
-   **Ownership:** responsible person and next action are clear.
-   **Status correctness:** state transitions are valid and traceable.
-   **Data correctness:** uses real data and preserves relationships.
-   **Feedback:** loading, success, empty, and error states are clear.
-   **Accessibility:** labels, focus, contrast, keyboard, and responsive
    behavior.
-   **Mobile usability:** field actions work on small screens where
    relevant.
-   **Auditability:** important decisions and changes are recorded.
-   **Performance:** practical response and rendering behavior.
-   **Consistency:** follows shared design patterns.
-   **Regression safety:** connected workflows still work.

## 58. Role-based scenario testing

Test complete outcomes, not only page loads.

  -----------------------------------------------------------------------
  Role                                Example scenario
  ----------------------------------- -----------------------------------
  Owner                               Identify projects requiring
                                      management attention and open the
                                      underlying records

  Super Admin                         Perform authorized user/system
                                      administration and verify
                                      privileged actions are auditable

  Admin (IT)                          Resolve an access/support issue
                                      without gaining unauthorized
                                      business approval authority

  PM                                  Identify overdue work, assign
                                      follow-up, and trace a blocker to
                                      its related technical record

  Architect                           Review the correct drawing revision
                                      and respond to an assigned
                                      technical submission

  Engineer                            Assess a field issue, link the
                                      current drawing, create/track an
                                      RFI, and verify corrective work

  Consultant                          Open assigned
                                      proposals/documents/projects using
                                      real data and the correct access
                                      boundary

  HR                                  Prepare the relevant
                                      workforce/payroll data and submit
                                      it for the correct review

  Finance Manager                     Review and approve/reject a pending
                                      batch with the correct separation
                                      of duties

  Site Personnel                      View assigned work, submit a
                                      photo/report, and understand
                                      whether it was saved or submitted
  -----------------------------------------------------------------------

Useful adoption/usability measures include:

-   Time to complete common tasks.
-   Incorrect submissions.
-   Return-for-correction rate.
-   Unassisted task completion.
-   Overdue action rate.
-   Upload failure rate.
-   Duplicate submission rate.
-   User-reported clarity and confidence.

Do not measure adoption only by login frequency.

------------------------------------------------------------------------

# PART XIV --- OPEN DECISIONS, BLOCKERS, AND SCOPE BOUNDARIES

## 59. Open decisions register

The following were identified as unresolved or not fully established in
prior discussions. They must remain visible until confirmed.

  -----------------------------------------------------------------------
  Topic                   Current status          Required action
  ----------------------- ----------------------- -----------------------
  Google Drive            **BLOCKED / PENDING     Decide storage
  integration and         CONFIRMATION**          authority, migration,
  migration/access                                access, sharing,
  architecture                                    retention, and sync
                                                  behavior

  Complete payroll rules  **PENDING               Confirm formulas,
                          CONFIRMATION**          periods, adjustments,
                                                  approvals, exceptions,
                                                  and reports

  Leave Management        **NOT CONFIRMED IN      Do not implement until
                          CURRENT BACKEND SCOPE** explicitly approved

  Final project status    **PENDING               Map lifecycle states
  transitions             CONFIRMATION**          and permitted
                                                  transitions

  Government project      **PENDING               Obtain actual process
  workflow                CONFIRMATION**          and required records

  Document retention      **PENDING               Confirm retention,
  policy                  CONFIRMATION**          archival, deletion, and
                                                  superseded-document
                                                  rules

  Separate backend DCO    **NOT ESTABLISHED**     Verify whether DCO is a
  role                                            screen responsibility,
                                                  job title, or system
                                                  role

  Consultant access after **PENDING               Confirm access
  project completion      CONFIRMATION**          duration, scope, and
                                                  revocation rules

  Project closeout        **PENDING               Confirm mandatory
  requirements            CONFIRMATION**          closeout records,
                                                  approvals, and
                                                  exceptions

  Finance beyond agreed   **NOT IN CURRENT        Require scope approval
  gross-pay/tracksheet    CONFIRMED SCOPE**       before expansion
  scope                                           

  Optional lifecycle      **RECOMMENDED ONLY**    Obtain business
  gates                                           approval before
                                                  enforcing gates

  PM as a distinct system **PENDING               Compare actual role
  role                    VERIFICATION**          enum, assignments, and
                                                  approved org chart

  RFI/RFA exact           **PENDING               Validate terminology,
  lifecycles and          CONFIRMATION**          numbering, routing,
  deadlines                                       authority, and response
                                                  rules

  Inspection/quality      **RECOMMENDED / PENDING Confirm ORRA process
  workflow                CONFIRMATION**          and authority before
                                                  implementation

  Offline support         **FUTURE                Confirm operational
                          RECOMMENDATION**        need, technical
                                                  constraints, and
                                                  conflict policy

  Notification            **PENDING               Define
  channels/digests        CONFIRMATION**          in-app/email/push
                                                  channels, urgency, and
                                                  preferences
  -----------------------------------------------------------------------

## 60. Explicit scope safeguards

Do not silently add:

-   Full accounting.
-   Tax and statutory payroll.
-   Government integration.
-   Supplier integration.
-   IoT.
-   Leave Management.
-   A new DCO role.
-   New project lifecycle gates.
-   New project closeout requirements.
-   Offline-first operation.
-   New approval authorities.
-   New RFI/RFA rules.
-   New document retention rules.

A recommendation may be valuable, but it becomes a requirement only
after approval and documentation.

------------------------------------------------------------------------

# PART XV --- DOCUMENTATION STRUCTURE AND CHANGE CONTROL

## 61. Recommended documentation organization

The following structure was proposed as a way to organize the source
material. It is not a claim that these files already exist. Preserve
current wiki files and history; do not overwrite them blindly.

``` text
orra-erp-wiki/
├── 00-START-HERE.md
├── 01-PRODUCT-AND-BUSINESS-CONTEXT.md
├── 02-ORGANIZATIONAL-STRUCTURE.md
├── 03-ROLE-RESPONSIBILITIES.md
├── 04-REAL-WORLD-CONSTRUCTION-WORKFLOWS.md
├── 05-PROJECT-LIFECYCLE.md
├── 06-TECHNICAL-WORKFLOWS.md
│   ├── RFI.md
│   ├── RFA.md
│   ├── Drawing-Management.md
│   ├── Document-Revisions.md
│   └── Issue-Resolution.md
├── 07-PROCUREMENT-AND-FINANCE.md
├── 08-HR-AND-WORKFORCE.md
├── 09-ROLE-BASED-UI-UX.md
├── 10-DIGITAL-LITERACY-AND-ACCESSIBILITY.md
├── 11-UI-UX-DESIGN-STANDARDS.md
├── 12-PROCORE-AUTODESK-MONDAY-BENCHMARKS.md
├── 13-AI-AND-DECISION-SUPPORT.md
├── 14-DATA-AND-BUSINESS-RELATIONSHIPS.md
├── 15-SECURITY-AND-PERMISSIONS.md
├── 16-OPEN-DECISIONS-AND-BLOCKERS.md
├── 17-IMPLEMENTATION-ROADMAP.md
├── 18-ACCEPTANCE-CRITERIA-AND-TESTING.md
├── 19-DEVELOPER-AND-AI-AGENT-RULES.md
└── 20-CHANGELOG-AND-DECISION-HISTORY.md
```

## 62. Change control

Every meaningful change to this master document should record:

-   Date.
-   Author/agent.
-   Section changed.
-   What changed.
-   Source/decision that justified the change.
-   Whether the change is confirmed, recommended, pending, or
    historical.
-   Affected repository modules.
-   Required implementation/test follow-up.

Do not remove historical decisions merely because they are no longer
current. Mark them historical or deprecated and link the superseding
decision.

------------------------------------------------------------------------

# PART XVI --- CANONICAL INSTRUCTIONS FOR FUTURE AI AGENTS

## 63. Agent operating directive

The following rules apply to Claude Code/Desktop and other AI agents
working on Orra ERP:

1.  Treat this master document as the consolidated product/business
    baseline, but do not treat every recommendation as an approved
    requirement.
2.  Read root `CLAUDE.md` first and follow all referenced instructions.
3.  Read `refactor-notes/wp7-progress.md` and
    `refactor-notes/wp7-design-decisions.md` before any WP7-related
    work.
4.  Inspect the actual current branch and implementation before
    proposing or changing code.
5.  Distinguish verified implementation from intended behavior.
6.  Preserve the existing architecture, domain entities, permissions,
    and workflow semantics.
7.  Reuse existing hooks and APIs before creating new ones.
8.  Do not use mock data to simulate production functionality.
9.  Do not create duplicate tables/entities for an existing business
    concept.
10. Do not change business rules, status transitions, approval
    authority, payroll rules, or project lifecycle without confirmation.
11. Do not expand excluded scope without approval.
12. Make UI changes visible, coherent, responsive, and accessible.
13. Explain the actual user-visible outcome of every UI task.
14. Test the complete workflow with relevant roles.
15. Run appropriate tests, typecheck, lint, and build.
16. Update progress/design documentation where required.
17. Report exact files changed and checks run.
18. State unresolved questions and unverified assumptions.
19. Never claim a check or browser verification was completed if it was
    not.
20. If sources conflict, stop and document the conflict rather than
    guessing.

## 64. Standard task prompt template

Use this structure when assigning a future repository task:

``` text
You are working on the Orra ERP repository.

MANDATORY PRE-WORK:
1. Read the root CLAUDE.md in full.
2. Read refactor-notes/wp7-progress.md.
3. Read refactor-notes/wp7-design-decisions.md.
4. Read every additional instruction/document referenced by CLAUDE.md that applies to this task.
5. Confirm the active branch, working-tree state, and latest WP7 checkpoint.
6. Inspect the existing implementation before proposing changes.

SOURCE OF TRUTH:
Read ORRA-ERP-MASTER-SOURCE-OF-TRUTH.md.
Treat CONFIRMED and VERIFIED IMPLEMENTATION items according to their labels.
RECOMMENDED items are not approved requirements.
PENDING CONFIRMATION and BLOCKED items must not be implemented by assumption.
Current code must be inspected; historical conversation notes are not proof of current branch state.

TASK:
[Describe the exact task and intended business outcome.]

REQUIREMENTS:
- Identify the affected roles and complete workflow.
- Identify existing pages, hooks, APIs, schema, permissions, and tests.
- Reuse existing domain entities and patterns.
- Do not add mock production data or duplicate domain models.
- Preserve existing functionality and unrelated modules.
- Do not change business rules or permissions without explicit approval.
- Make the UI change visible and explain where it can be inspected.
- Ensure responsive behavior and accessibility.
- Include loading, empty, error, and success states as appropriate.

PROCESS:
1. Report findings and implementation plan before significant changes.
2. Implement only the approved scope.
3. Run relevant tests, typecheck, lint, and build.
4. Inspect the actual UI and test role permissions when possible.
5. Update WP7 progress/design documentation where required.

FINAL REPORT:
- Business outcome.
- Existing behavior found.
- Exact files changed.
- Visible UI behavior and route.
- Business rules and permissions affected.
- Tests/typecheck/lint/build results.
- Manual/browser and role-based verification.
- Documentation updated.
- Remaining work and blockers.
- Any recommendation that needs approval.

Do not claim success for checks that were not actually run.
```

------------------------------------------------------------------------

# PART XVII --- CONSOLIDATED DECISION SUMMARY

## 65. Strongly established product direction

The following points are central to the consolidated direction:

-   Orra ERP is a construction operations system, not a generic task
    board.
-   Project context should connect tasks, technical records, documents,
    people, and operational activity.
-   Paper-heavy/manual processes and difficulty finding archived
    information are key business problems.
-   Accountability, next action, and traceability are essential.
-   Employees have different levels of digital confidence; UI must be
    clear and approachable.
-   Procore, Autodesk Construction Cloud, and monday.com are reference
    patterns, not policy sources.
-   AI is a decision-support assistant and must preserve human
    professional authority.
-   The system's current finance/payroll scope is limited; do not assume
    full accounting or statutory payroll.
-   Server-side permissions and separation of duties are essential.
-   Existing repository architecture and WP7 decisions must be
    respected.
-   UI refactoring must preserve behavior and produce a demonstrable
    user-visible result.
-   Recommendations, unresolved decisions, and confirmed requirements
    must remain distinguishable.

## 66. Highest-value product recommendations

Ranked recommendations from the prior product synthesis:

1.  Improve My Work as the primary personal work hub.
2.  Create a coherent Project Overview.
3.  Make current responsibility/next action visible ("Ball in Court").
4.  Connect issues, tasks, RFIs, documents, and evidence.
5.  Strengthen document/drawing revision management.
6.  Improve mobile field operations.
7.  Standardize approval/review experiences.
8.  Make forms understandable and recoverable.
9.  Provide actionable notifications.
10. Add meaningful activity timelines.
11. Improve global search.
12. Provide role-appropriate dashboards.
13. Add contextual AI grounded in authorized records.
14. Consider offline field support after requirements are confirmed.
15. Add analytics only when metric definitions and data quality are
    reliable.

These are ranked recommendations, not a promise that every item is
approved or already in the roadmap.

## 67. Final product model

Orra ERP should be understood as five connected layers:

1.  **User experience layer** --- navigation, My Work, project views,
    responsive screens, forms, notifications, and search.
2.  **Business operations layer** --- project coordination, technical
    workflows, documents, workforce, and agreed finance/procurement.
3.  **Workflow/accountability layer** --- ownership, statuses, review,
    approval, assignment, escalation, and audit history.
4.  **Intelligence/DSS layer** --- proposal validation, document
    analysis, requirement generation, impact awareness, and reporting.
5.  **Trust/data foundation** --- permissions, reliable records,
    relationships, revisions, security, and traceability.

The product succeeds when these layers work together to help the
organization coordinate real construction work with reliable information
and clear accountability.

------------------------------------------------------------------------

# APPENDIX A --- QUICK REFERENCE: WHAT MUST NOT BE ASSUMED

-   A UI mockup or recommendation is not an approved business process.
-   A current code path is not necessarily the correct policy.
-   A role name in a discussion is not proof of a role enum.
-   A task status is not a project status.
-   A completed task is not proof of physical construction progress.
-   A submitted document is not an approved document.
-   A project marked complete does not mean every related record is
    closed.
-   A Consultant dashboard must not be populated with fabricated data.
-   A Finance workflow must not bypass the HR/Finance separation of
    duties.
-   AI output is not an engineering/architectural certification.
-   Google Drive integration is not finalized.
-   Leave Management is not confirmed in current scope.
-   Full accounting, tax, statutory payroll, government integration,
    supplier integration, and IoT are not established as in-scope.
-   Offline capability is not established as implemented.
-   The WP7.36 checkpoint must be revalidated against the current
    branch.
-   Do not assume a new DCO role or PM role structure without checking
    the role model.
-   Do not replace `CLAUDE.md` or ignore its referenced WP7
    documentation.

# APPENDIX B --- FIRST AUDIT TO PERFORM WHEN THIS FILE IS ADOPTED

A developer or documentation agent should perform the following audit
before treating every section as implementation-ready:

1.  Read the entire current Orra ERP wiki and inventory every page.
2.  Read root `CLAUDE.md` and all linked project instructions.
3.  Read `refactor-notes/wp7-progress.md` and
    `refactor-notes/wp7-design-decisions.md`.
4.  Inspect the active repository branch and working tree.
5.  Inventory routes, modules, roles, permissions, hooks, API endpoints,
    schema, and migrations.
6.  Compare the role model in code with the role descriptions in this
    document.
7.  Verify the payroll review implementation and migration history.
8.  Verify the My Work List/Board implementation and latest WP7
    checkpoint.
9.  Verify Consultant dashboard data sources and ensure there are no
    production mocks.
10. Map each wiki requirement to a section and status in this master
    document.
11. Identify contradictions, missing business decisions, and
    undocumented behavior.
12. Create a traceability matrix with source links and implementation
    evidence.
13. Propose corrections to this master document for review.
14. Do not implement unresolved policy decisions as part of the
    documentation audit.

------------------------------------------------------------------------

**End of master source-of-truth document.**
