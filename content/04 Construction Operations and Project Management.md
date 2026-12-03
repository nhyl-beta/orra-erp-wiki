---
title: 04 Construction Operations and Project Management
tags:
  - orra-erp
  - construction-operations
  - project-management
aliases:
  - Construction Operations
  - Flows Forms and Screens
---

# Construction Operations and Project Management
Up: [[00 Overview]]

Pointer coverage: **2.1–2.10**

## Purpose and scope
How the project, as the central business context, is actually run day to day — scheduling, tasks, site operations, issue resolution, and closeout. Document/drawing-specific workflows live in [[05 Technical and Document Workflows]]; procurement/finance/HR live in [[06 Procurement, Finance and Workforce Operations]].

## 2.1 Project-centered operations — **Confirmed principle**
The project is the principal organizing context. A project relates to: team/assigned employees, tasks/milestones, drawings/documents, RFIs/RFAs, issues/inspections/corrective actions, daily site reports, procurement records, and activity history. Employees may work across multiple projects; employee records are organizational, not duplicated per project. The UI must keep the current project context obvious while navigating related records — **Recommended**.

## 2.2 Project lifecycle — Recommended (see [[02 System Flowchart]] §B for the diagram and the gate-code retirement notice)
Conceptual stages: setup/authorization → team assignment/planning → schedule/task planning → design/technical review → procurement/resource coordination → construction execution → field reporting/inspection/issue resolution → progress monitoring/change coordination → testing/handover/closeout → completion/post-completion access.

## 2.3 Project scheduling — Recommended
Milestones, dated and tracked; schedule/milestone visibility belongs on the Project Overview workspace (see [[08 UI-UX Design and Navigation]] §6.3). Exact milestone/gate requirements: **Pending Confirmation**.

## 2.4 Task management — see [[01 Task View]]
Task ownership, due dates, status history, and the hard rule that **task status is never the same thing as the business-record status it relates to** — covered in full on [[01 Task View]] §D and [[12 Data Relationships, Security and Accountability]] §10.7.

## 2.5 My Work — see [[01 Task View]]
The shared personal work-management view, its three board levels, and its acceptance criteria are documented in full on [[01 Task View]] to avoid duplicating that content here.

## 2.6 Project Manager responsibilities — **Recommended** (realistic workflow)
The PM is the primary operational coordinator between technical personnel, site execution, administration, Finance, and the client:
1. Review the project — lifecycle, schedule, scope, personnel, outstanding work.
2. Assign and coordinate work across Engineer/Architect/Consultant/site team.
3. Monitor daily operations — site reports, issues, progress, correspondence.
4. Resolve coordination problems — overdue responses, missing information.
5. Assess whether an issue affects schedule, cost, quality, or scope.
6. Report project condition and required decisions to management.

Do not infer that the PM can approve every technical, finance, HR, or contractual decision — authority is process-specific, not role-wide. Full role workspace: [[07 Roles and Role-Based Experiences]] §5.4.

## 2.7 Site operations — **Recommended**
Site Personnel execute field work under constraints distinct from an office environment (gloves, sunlight, limited connectivity, unfamiliarity with document-management terms). Realistic daily workflow: open My Work → check instructions → perform work → record progress (photo + status + note) → report issues if needed → submit → respond to follow-up. The interface should be built around a handful of large actions (My Tasks, Attendance, Report Issue, Upload Progress Photo, View Drawing, Daily Report) rather than the full enterprise navigation menu. Full role workspace: [[07 Roles and Role-Based Experiences]] §5.10.

## 2.8 Issue resolution — **Recommended** (see also [[02 System Flowchart]] §C7)
Site Personnel reports → Engineer reviews against the current drawing → RFI created if clarification needed → Architect/Consultant responds → Engineer determines corrective action → PM coordinates the fix → Site Personnel executes and submits evidence → Engineer verifies → issue closed with full history (original report, drawing reference, RFI, response, corrective task, evidence, verification) retained together.

## 2.9 Project closeout — **Recommended**, with one **Confirmed** rule
Marking a project Completed must **not** automatically close unresolved RFIs, technical reviews, issues/inspections, unverified corrective actions, pending procurement, outstanding finance reviews, or required handover documents — this is a hard data-integrity rule, not optional. A closeout checklist and waiver policy is Recommended but its final requirements are **Pending Confirmation** — see [[15 Open Decisions and Confirmation Register]] §12.9.

## 2.10 Construction workflow scenario — end-to-end example (Recommended, illustrative)
Site Personnel notices rebar differs from the current drawing → reports with photo/location → Engineer reviews against the authoritative drawing → creates an RFI if needed → PM coordinates reviewers and monitors response → Architect/Consultant responds within their authority → Engineer determines the corrective requirement → PM coordinates the correction → Site Personnel performs it → Engineer verifies → PM monitors remaining dependencies → the project record retains the full chain (issue, photos, drawing reference, RFI, response, corrective task, evidence, verification, history). This scenario illustrates how the record types in [[05 Technical and Document Workflows]] and [[12 Data Relationships, Security and Accountability]] connect in practice — it is a model to implement toward, not a confirmed existing feature.

## Pending decisions
Final project-lifecycle gates and closeout requirements — [[15 Open Decisions and Confirmation Register]] §12.4, §12.9.

## Related pages and sources
[[02 System Flowchart]] · [[01 Task View]] · [[05 Technical and Document Workflows]] · [[07 Roles and Role-Based Experiences]]
