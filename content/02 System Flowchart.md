---
title: 02 System Flowchart
tags:
  - orra-erp
  - flowchart
  - system-flow
aliases:
  - System Flowchart
  - Full Flow
---

# System Flowchart
Up: [[00 Overview]]

> [!danger] Gate-code retirement notice
> The vault previously carried a detailed gate-code flowchart (P1–P5, D1–D3, DP1–DP2, C1–C6, K1–K4, X1–X6, T1–T5) whose own header stated it was **"Based on the `thesis-final` branch of EasyConstruct"** — the separate academic/thesis repository, not the `orra-erp` client repository this wiki documents. Those gate codes are retired from this page as **Historical / Unverified for Orra-ERP**: they describe a different codebase's internal gating logic, not something confirmed built in `orra-erp`. The original diagrams are preserved in the archive (`14 System Flowchart.md`) for reference. The actual `orra-erp` repository has its own, independently-tracked business-process inventory — **P1–P10** in `refactor-notes/wp7-23-d1-business-process-inventory.md`, covering lifecycle, admin checkpoints, confidentiality, public-token flows, purchasing, RFI/RFA, design review, task closeout, attendance, and negative-auth tests — that inventory, not the thesis gate codes, is the current reference for what's actually gated in Orra-ERP. Diagrams below are drawn at a conceptual/business level and labeled by evidence status; none should be read as a literal, verified state machine unless marked **Verified in Code**.

## A. Main system flow — Recommended / conceptual
```mermaid
flowchart TD
    A([User entry]) --> B[Authentication]
    B --> C[Role resolution]
    C --> D[Authorization check]
    D --> E[Role-specific workspace]
    E --> F[Record navigation]
    F --> G[Available actions, scoped to role + record]
    G --> H[Backend validation]
    H --> I{Authorized and valid?}
    I -->|No| J[Reject with specific error]
    I -->|Yes| K[Authorized state change]
    K --> L[Audit / history event recorded]
    L --> M[Notification to next responsible person]
    M --> N([Workflow continues or completes])
```
Authorization must be enforced server-side at step D and again at step H — never only by hiding a UI control. **Status: Recommended pattern**, consistent with the repository rule that backend authorization is authoritative (`CLAUDE.md` §B).

## B. Construction lifecycle — conceptual stages (Recommended)
```mermaid
flowchart LR
    S1[1. Initiation and award] --> S2[2. Design coordination]
    S2 --> S3[3. Pre-construction readiness]
    S3 --> S4[4. Construction execution]
    S4 --> S5[5. Technical coordination and change management]
    S5 --> S6[6. Project monitoring and reporting]
    S6 --> S7[7. Closeout and handover]
```
This is the **conceptual business lifecycle**, kept deliberately separate from any application-specific database status enum or gate logic — those belong to [[12 Data Relationships, Security and Accountability]] §10.7 and to the code repository's own status definitions, which must be read from the schema, not inferred from this diagram.

## C. Individual workflow diagrams

### C1. Project registration (Recommended)
```mermaid
flowchart TD
    A[PM/Admin: register project] --> B[Set client, identity, project type]
    B --> C[Attach NOA and contract reference]
    C --> D[Set NOA date, amount]
    D --> E{NTP issued?}
    E -->|Yes| F[Start date auto-set to day after NTP date — Confirmed ORRA rule, never guessed]
    E -->|No| G[Project remains Pre-Construction]
```
The "start date = day after NTP date, calculated automatically, never filled in by guessing" rule is a **Confirmed** ORRA rule (`CLAUDE.md` §F). NOA/NTP/COC as tracked schema fields are **Pending Confirmation** — they need a data-model proposal before being built (see [[15 Open Decisions and Confirmation Register]] §12.4).

### C2. Design coordination (Recommended)
```mermaid
flowchart TD
    A[Architect: prepare drawing] --> B[Upload with project, number, revision]
    B --> C[Reviewer receives submission]
    C --> D{Review decision}
    D -->|Changes needed| A
    D -->|Approved| E[Mark current + approved revision]
    E --> F[Authorized users see current drawing only]
```
Distinguishing current vs. superseded revisions, and never presenting a superseded drawing as authoritative, is a **Recommended** hard rule pending verification against the actual document-control implementation.

### C3. RFI (Recommended)
```mermaid
flowchart TD
    A[Any role: raise RFI] --> B[Attach drawing/document reference]
    B --> C[Assign recipient / reviewer]
    C --> D[Recipient responds]
    D --> E[Response + history recorded]
    E --> F{Clarification sufficient?}
    F -->|No| C
    F -->|Yes| G[RFI closed, linked record updated]
```

### C4. RFA / submittal (Recommended)
```mermaid
flowchart TD
    A[Submit for review] --> B[Reviewer evaluates]
    B --> C{Decision}
    C -->|Approved| D[Record outcome, notify next actor]
    C -->|Approved as noted| D
    C -->|Rejected / returned| E[Revision required]
    E --> A
```
Exact RFI/RFA lifecycle, numbering, and response-deadline policy: **Pending Confirmation** ([[15 Open Decisions and Confirmation Register]] §12.11).

### C5. Purchasing (Recommended, broadly consistent with P5 in the repo's own inventory)
```mermaid
flowchart TD
    A[Engineer/PM: Purchase Request] --> B[PM endorsement]
    B --> C[Finance approval]
    C --> D{Approved?}
    D -->|No| E[Rejected — final, re-create only]
    D -->|Yes| F[Purchase Order issued]
    F --> G[Delivery received]
    G --> H[Different person than PO issuer receives delivery — Confirmed separation of duties]
```

### C6. Attendance and payroll (Recommended)
```mermaid
flowchart TD
    A[Employee: clock in — office or site] --> B[HR reviews exceptions]
    B --> C[HR prepares payroll batch]
    C --> D[Finance reviews batch]
    D --> E{Decision}
    E -->|Approved| F[HR Manager checkpoint]
    E -->|Returned| C
```
A payroll review flow (HR prepares → Finance approves/rejects → HR checkpoint) was reported as implemented in a historical checkpoint referencing `/api/finance/payroll-review` and migration `0011_reconcile_payroll_batches.sql` — but that reference traces to the **thesis** repository context, not confirmed re-verified against `orra-erp`. **Status: Verified Implementation (unconfirmed repo, re-check required)** — see [[13 Technical Architecture, Hosting and Integrations]].

### C7. Field issue and corrective action (Recommended)
```mermaid
flowchart TD
    A[Site Personnel: report issue + photo] --> B[Engineer reviews against current drawing]
    B --> C{Clarification needed?}
    C -->|Yes| D[Create/link RFI]
    D --> E[Architect/Consultant responds]
    E --> F[Engineer determines corrective action]
    C -->|No| F
    F --> G[PM coordinates corrective work]
    G --> H[Site Personnel completes, submits evidence]
    H --> I[Engineer verifies]
    I --> J[Issue closed with full history retained]
```

### C8. Document handling (Recommended)
```mermaid
flowchart TD
    A[Upload document] --> B[SHA-256 integrity hash recorded]
    B --> C{Document type in deny-list?}
    C -->|NOA, Contract, NTP, restricted-legal AND role is Consultant/Engineer/Site Personnel| D[Access denied]
    C -->|Otherwise| E[Access allowed per role]
```
**Status: Verified in Code.** The deny-list (not a 3-level confidentiality scheme) is the actual current access rule — see [[05 Technical and Document Workflows]] §3.1 and [[15 Open Decisions and Confirmation Register]] §12.6.

### C9. Project closeout (Recommended)
```mermaid
flowchart TD
    A[Final inspection approved] --> B[COC uploaded]
    B --> C[Outstanding RFIs/RFAs closed]
    C --> D[Procurement settled]
    D --> E{All closeout items complete?}
    E -->|No| F[Project remains in Closeout]
    E -->|Yes| G[Project marked Completed]
    G --> H[Completed ≠ all related records auto-closed — Confirmed rule]
```
Marking a project Completed must **not** automatically close unresolved RFIs, reviews, issues, or finance items — this is a **Confirmed** integrity rule, not optional UX polish (see [[12 Data Relationships, Security and Accountability]] §10.7).

## D. Flowchart integrity note
Every diagram above identifies its initiating role, responsible roles, decision points, return paths, and completion condition, per the restructuring brief. None of them should be read as copied thesis gate logic — where a diagram reflects an actually-verified `orra-erp` behavior, it says so explicitly (deny-list, the ORRA start-date rule); everywhere else it is marked **Recommended** and awaits confirmation against the current repository and ORRA's approved process, tracked in [[15 Open Decisions and Confirmation Register]].
