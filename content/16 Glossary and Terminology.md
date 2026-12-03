---
title: 16 Glossary and Terminology
tags:
  - orra-erp
  - glossary
aliases:
  - Glossary
  - Terminology
---

# Glossary and Terminology
Up: [[00 Overview]]

No pointer range (reference page).

> [!note] Scope
> Definitions here cover terms used across this wiki. Where a term describes something that was proposed but never built, that is marked **Historical/Deprecated** rather than omitted, since old interview notes and archived pages still use it.

## Construction and project documents
- **RFI (Request for Information)** — formal question from the field/design team to clarify drawings, specs or requirements. See [[05 Technical and Document Workflows]] §3.4.
- **RFA (Request for Approval) / Submittal** — formal submission (shop drawing, material sample, method statement) requiring sign-off before work proceeds. See [[05 Technical and Document Workflows]] §3.5.
- **NOA (Notice of Award)** — document confirming a contractor has been awarded a project.
- **NTP (Notice to Proceed)** — document authorizing construction to begin; **Confirmed rule**: project start date = day after NTP date, never guessed or calculated (see `CLAUDE.md` §F in the `orra-erp` code repository — not a page in this wiki).
- **COC (Certificate of Completion)** — document certifying a project phase or whole project is complete.
- **DSR / DTR / DAR** — Daily Site Report / Daily Time Record / Daily Accomplishment Report — field/attendance reporting formats referenced in interviews; exact shipped equivalents are in [[06 Procurement, Finance and Workforce Operations]] §4.5.
- **Transmittal** — formal cover record logging that a specific document was sent from one party to another, with date and purpose.
- **BCR (Budget Change Request)** — request to formally revise an approved project budget.
- **Milestone** — a significant, trackable point in a project's schedule (e.g. "foundation complete").

## Lifecycle and phases
- **Project lifecycle statuses (Confirmed, names fixed)**: Proposal, Design, Pre-Construction, Construction, Closeout, Completed, Archived, On Hold, Cancelled. See [[02 System Flowchart]] and [[15 Open Decisions and Confirmation Register]] §12.4.
- **Gate codes (P1–P5, D1–D3, DP1–DP2, C1–C6, K1–K4, X1–X6, T1–T5)** — **Historical/Deprecated.** These were the thesis (`construction-system-easyconstruct`) repo's internal phase-gate labels, carried into early Orra-ERP wiki drafts by mistake. They do not describe `orra-erp`. The real system's own business-process inventory uses **P1–P10**, tracked in `refactor-notes/wp7-23-d1-business-process-inventory.md`. See the retirement notice in [[02 System Flowchart]].

## Roles
- **The 10 shipped roles (Verified in Code)**: Owner, Admin, IT Designer, Project Manager, HR, Finance Manager, Architect, Engineer, Site Personnel, Consultant. See [[07 Roles and Role-Based Experiences]].
- **DCO (Design Coordination Officer, or similar)** — **Historical/Deprecated — proposed only.** A role discussed in interviews; it does not exist in the shipped 10-role enum. See [[15 Open Decisions and Confirmation Register]] §12.7.
- **Super Admin** — **Historical/Deprecated — proposed only.** Not a shipped role; Owner carries the highest-privilege account. See [[07 Roles and Role-Based Experiences]] §5.2.
- **"Admin + HR merge"** — a claim from 11 Nov 2026 interview notes that these two roles were combined. **Contradicted by the shipped code**, where they remain separate. Flagged as an unresolved conflict, not resolved by this wiki — see [[15 Open Decisions and Confirmation Register]] §12.7.

## Purchasing and procurement
- **PR (Purchase Request)** — internal request to buy materials/services, pending approval.
- **Order (Purchase Order / PO)** — approved, issued order to a supplier.
- **Settled** — a purchase/order record marked as fully paid and closed out.

## Technical and software terms
- **JWT (JSON Web Token)** — signed token format used for authentication sessions.
- **SSE (Server-Sent Events)** — one-way server-to-browser push channel, used for live updates without polling.
- **SHA-256 / AES-GCM** — cryptographic hash / authenticated-encryption algorithms; AES-GCM appears in historical Google Drive integration proposals, not in anything shipped.
- **API (Application Programming Interface)** — the contract through which the frontend (`apps/web`) calls the backend (`apps/api`).
- **CRUD** — Create, Read, Update, Delete — the basic data-operation set a resource typically supports.
- **Webhook** — a server-to-server HTTP callback triggered automatically when an event occurs (e.g. a notification service calling out on a new approval).
- **Workflow template** — a predefined, reusable sequence of approval/review steps; discussed as a **Recommended** future capability, not shipped generically today.
- **Break-glass role** — an emergency-access pattern (temporary elevated permissions with audit logging) discussed as a **Recommended** safeguard, not a shipped mechanism.
- **Quartz** — the static-site generator that publishes this Obsidian vault to `https://nhyl-beta.github.io/orra-erp-wiki/`. See [[13 Technical Architecture, Hosting and Integrations]].
- **JSON Canvas** — the open file format behind Obsidian's `.canvas` files. This wiki no longer publishes any `.canvas` file on-site; the two that existed (`System Flowchart.canvas`, `Orra-ERP Mind Map.canvas`) were retired to `archive/legacy-wiki-content/content/` on 2026-12-04, superseded respectively by [[02 System Flowchart]] and the 00-16 page structure.
- **Gate** (in a workflow sense) — a mandatory checkpoint a record must pass before moving to the next lifecycle stage; see [[15 Open Decisions and Confirmation Register]] §12.11 for the hard-gate-vs-conditional-gate open decision.
- **Advisory signal** — a non-blocking dashboard indicator (e.g. "budget trending over") that flags a condition without stopping a workflow; part of the Recommended decision-support direction in [[11 AI Assistance and Decision Support]].

## This wiki's own terms
- **Evidence label** — the bolded tag (Confirmed / Verified in Code / Recommended / Pending Confirmation / Blocked / Historical-Deprecated / Not in Scope) attached to claims throughout this wiki. See [[00 Overview]] for the full legend.
- **Pointer ID** — the stable numeric reference (e.g. "5.5") assigned to a page's sections, used for cross-linking and meant never to be renumbered once published.
- **Task View** — this documentation project's own TaskNotes-generated Kanban/List snapshot, not a feature of the Orra-ERP product. See [[01 Task View]] §H.
- **Legacy wiki content** — the pre-restructuring pages and both draft master documents, preserved unmodified in `archive/legacy-wiki-content/` outside the published `content/` directory.
