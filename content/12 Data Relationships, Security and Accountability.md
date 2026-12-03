---
title: 12 Data Relationships, Security and Accountability
tags:
  - orra-erp
  - data-model
  - security
  - accountability
aliases:
  - Data and Security
  - Security Testing
---

# Data Relationships, Security and Accountability
Up: [[00 Overview]]

Pointer coverage: **10.1–10.10**

> [!note] This page keeps security discussion at the level of principle and open question. Specific unresolved vulnerabilities, exploit paths, or sensitive endpoint behavior are **not detailed here** — they belong in the code repository's own restricted security documentation, not in a page this wiki publishes to a public GitHub Pages site. Where a gap is referenced below, it is referenced by tracking ID only.

## 10.1 Project-centered data relationships — **Recommended** (conceptual, not a final schema)
A **Project** has team members, tasks, milestones, documents, technical records, issues, reports, procurement records, and activity. Do not create new tables or duplicate domain entities simply to support a new dashboard — inspect the existing schema and hooks first.

## 10.2 Employee relationships — **Recommended**
An **Employee** belongs to the organization and may be assigned to multiple projects; employee records are organizational, not duplicated per project (see [[06 Procurement, Finance and Workforce Operations]] §4.6).

## 10.3 Task relationships — see [[01 Task View]]
A **Task** belongs to a project and may have an assignee, due date, dependencies, and related records.

## 10.4 Technical record relationships — **Recommended**
A **Document** belongs to a project and may have multiple **Revisions**; an **RFI** may reference documents, revisions, issues, and responses; an **RFA/submittal** has its own submission/review history; an **Issue** may generate a Corrective Task, which links back to the issue and its evidence. See [[05 Technical and Document Workflows]] §3.8.

## 10.5 Procurement relationships — **Recommended**
A **Purchase Request** may lead to a **Purchase Order** and a delivery record; attendance/tracksheet records relate to employees and periods; a **Payroll Batch** groups payroll-related records for review. See [[06 Procurement, Finance and Workforce Operations]].

## 10.6 Workflow history — **Confirmed principle**
A **Workflow History/Audit Event** records meaningful transitions and decisions — actor, time, action, affected record, and relevant before/after state, as security policy requires. Keep the user-facing activity feed ([[08 UI-UX Design and Navigation]] §6.7) distinct from this formal audit log.

## 10.7 Entity-specific statuses — **Confirmed, hard rule**
Statuses are entity-specific; there is no single universal status enum for every record type. In particular:
- A task completing does **not** automatically approve an RFI, RFA, drawing, payroll batch, or purchase request.
- A completed task is **not** proof of physical construction progress.
- A submitted document is **not** automatically an approved document.
- Project completion does **not** silently close unresolved related records (see [[04 Construction Operations and Project Management]] §2.9).
Preserve status history for every consequential transition.

## 10.8 Authorization — **Confirmed principle**
Authorization is enforced **server-side**; a user must never see a record merely because they can guess its identifier or URL. Sensitive actions verify both role and the relevant record/project assignment. Dashboards and search results respect the same permissions as the underlying record detail page — no permission shortcuts through aggregated views. See [[03 Business Foundation and Organizational Structure]] §1.4.

## 10.9 Data integrity — **Confirmed principle**
Enforce referential integrity; avoid duplicated sources of truth; validate inputs server-side; handle concurrent updates and duplicate submissions safely; protect confidential employee and finance data; avoid exposing internal records through search or AI responses ([[11 AI Assistance and Decision Support]] §9.9); preserve original submitted evidence and revision history.

## 10.10 Project closure controls — see [[04 Construction Operations and Project Management]] §2.9
Covered there in full to avoid duplication — the short version: completion is not automatic closure.

## Security posture — summary, not detail
An independent security review (external, tool-assisted) and the repository's own internal security checklist have each identified a small number of findings, including one open authorization gap tracked as **DEC-13**. By design, this page does not reproduce findings, endpoint names, or exploit paths — that material lives in the code repository's restricted security documentation (`docs/architecture/SECURITY_CHECKLIST.md` and equivalent), which is not published by this wiki's Quartz build. A prior version of this wiki's reconciliation notes (the old "23 Code-Reconciliation (2026-12-02)" page) did name the specific affected endpoint in a page that was published; as of the 4 Dec 2026 corrective pass that page has been removed from the published `content/` directory entirely (its original text is preserved only in the non-published `archive/legacy-wiki-content/`), so that disclosure is no longer live on the site. See [[15 Open Decisions and Confirmation Register]] §12.6 for the tracking entry.

## Pending decisions
DEC-02 (confidentiality labels), DEC-13 (authorization gap) — [[15 Open Decisions and Confirmation Register]] §12.6.

## Related pages and sources
[[05 Technical and Document Workflows]] · [[01 Task View]] · [[13 Technical Architecture, Hosting and Integrations]] · [[14 Implementation, Testing and Development Standards]] (testing tooling, incl. the ARTEX pentesting option)
