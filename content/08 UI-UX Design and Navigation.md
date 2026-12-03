---
title: 08 UI-UX Design and Navigation
tags:
  - orra-erp
  - ui-ux
  - navigation
  - design-system
aliases:
  - UI-UX Design Plan
  - UI-UX Sample Images
  - Design Revision Visual Templates
---

# UI/UX Design and Navigation
Up: [[00 Overview]]

Pointer coverage: **6.1–6.12**

> [!warning] Two UI/UX directions exist in this project's history. The **current, shipped direction is Board-as-Home** (3 information levels, operational-green theme, Space Grotesk) — see §6.1 below. An earlier **navy/Inter direction** (the old "UI-UX Design Plan," "UI-UX Sample Images," and "Design Revision Visual Templates" pages) was **superseded before any code shipped** and is preserved only as historical reference in the archive. Do not use the earlier direction as a current spec, and do not treat its mockup screenshots as representative of the shipped UI.

## 6.1 Global application layout — **Verified in Code (current direction)**
The shipped direction is **Board-as-Home**: three information levels (Portfolio Board, Project Operations Board, My Work Board — see [[01 Task View]] §A), an operational-green theme, and Space Grotesk typography. Recommended generic layout structure, consistent with this direction: sidebar/navigation → top header (global search, notifications, account) → page header (title, project context, primary action) → main workspace (register/board/dashboard/document/form) → context panel (related info, next action, activity).

## 6.2 Navigation structure — **Recommended** (not a confirmed final menu)
A proposed taxonomy: Home · My Work (Tasks/Approvals/Reviews/Submissions) · Projects (Directory/Overview/Schedule/Reports) · Construction Operations (Tasks/Daily Site Reports/Issues/Inspections/Meetings) · Technical Documents (Register/Drawings/Revisions/Transmittals/RFIs/RFAs) · Procurement & Finance · HR · Reports · Administration. Before changing navigation, inspect the current route map (`apps/web/src/config/route-access.ts`, `sidebar-nav.ts`) and existing modules — do not duplicate routes or hide existing functionality.

## 6.3 Project Overview — **Recommended**
Project identity/metadata, status/high-level metrics, team, schedule/milestones, "Needs Attention"/blockers, recent activity, related documents, and project-specific tabs (Overview/Schedule/Tasks/Documents/Drawings/RFIs-RFAs/Issues/Daily Reports/Procurement/Team/Reports/Activity) — show only the tabs the product actually supports and the current user is permitted to see. Metrics need explicit definitions, formulas, source data, and reporting periods — a metric without a defined formula is not ready to ship.

## 6.4 My Work interface — see [[01 Task View]]
Full detail (three board levels, List/Board toggle, task fields, acceptance criteria) lives on [[01 Task View]] to avoid duplication.

## 6.5 Document register interface — **Recommended**
Preview before download where supported; clearly identify current vs. superseded revisions; link drawings/documents to RFIs, issues, and tasks; warn field users when a selected document is superseded. See [[05 Technical and Document Workflows]] for the actual (deny-list-based) access model this register sits on top of.

## 6.6 Approval interface — **Recommended**
A review screen should answer: what am I reviewing, who submitted it, which project/record, what evidence supports it, what decision can I make, and who receives the next action. Actions are explicit (approve / reject / return for revision / request clarification) only where the real workflow supports them; a return/rejection captures a reason when policy requires it. "Ball in Court" — current responsible person, expected action, due date, waiting/overdue/blocked/ready state — is a strong recommendation for every actionable record; see [[01 Task View]] §E.

## 6.7 Activity timeline — **Recommended**
A user-facing activity feed (record created, assignment changed, status changed, submission made, comment added, review decision, revision uploaded, corrective action verified) should stay distinct from the formal audit log. Not every page view is a timeline-worthy event.

## 6.8 Notification center — **Recommended**
A useful notification names the event, the related project/record, the actor, the required action, urgency, and a link to the record. Categories: action required / information / warning / completion. Clicking a notification opens the authorized record directly; critical alerts must not rely on a badge count alone; do not invent delivery channels that are not implemented.

## 6.9 Global search — **Recommended**
Should cover projects, tasks, documents/drawings, RFIs/RFAs, issues, and people (by permission). Results must respect authorization, identify record type and project, and never expose restricted snippets or metadata to an unauthorized viewer — this is a hard rule, not a nice-to-have, given document retrieval is one of ORRA's core stated problems.

## 6.10 Forms and data entry — **Recommended**
Persistent labels (placeholders are never the only label); clear required vs. optional fields; specific validation messages; preview before submission where practical; prevent duplicate submissions; never shorten a form by omitting information required for a safe construction or financial decision.

## 6.11 Progressive disclosure — **Recommended**
Keep advanced options available but out of the way by default — this is the mechanism that reconciles "simple enough for Site Personnel on a phone" with "complete enough for Finance on a desktop." See [[09 Digital Literacy, Accessibility and Adoption]] for the accessibility rationale behind this.

## 6.12 Responsive layouts — **Recommended**
Desktop matters for management/coordination/review/administration; mobile matters especially for attendance, field photos, daily reports, and issue reporting. Sidebar becomes a drawer on small screens; forms go single-column; document preview can go full-screen on mobile; approval screens prioritize evidence and decision over chrome. A recommended site-first quick-action home: My Tasks, Attendance, Progress Photo, Report Issue, Daily Report, Assigned Work — only the actions a given user is authorized to perform.

## Design system note
Visual direction, color, and typography specifics are governed by the live `App.css` in the code repository, which is the single source of truth for the theme (`CLAUDE.md` §E) — this wiki page describes structure and interaction patterns, not pixel-level styling. Sample screenshots illustrating role-specific suggested interfaces (Owner, Admin, PM, Architect, Site Personnel, etc.) exist in this engagement's working material but were not re-verified against the current shipped screens in this restructuring pass; they are kept in the archive rather than re-published here as current.

## Pending decisions
Final navigation taxonomy, notification channels, offline support — [[15 Open Decisions and Confirmation Register]] §12.1, §12.11.

## Related pages and sources
[[01 Task View]] · [[05 Technical and Document Workflows]] · [[09 Digital Literacy, Accessibility and Adoption]] · [[10 Industry Benchmarking and Design References]]
