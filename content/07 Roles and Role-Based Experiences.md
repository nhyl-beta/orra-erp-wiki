---
title: 07 Roles and Role-Based Experiences
tags:
  - orra-erp
  - roles
  - permissions
aliases:
  - Roles and Permissions
  - Role Board Plan
---

# Roles and Role-Based Experiences
Up: [[00 Overview]]

Pointer coverage: **5.1–5.12**

> [!danger] The role count and names below are **Verified in Code**: 10 fixed roles, no DCO, no Super Admin, Admin and HR **not** merged. Earlier interview notes and draft documents proposed an 11-role model with a new DCO role, a separate Super Admin, and (in one 11 Nov interview) an Admin+HR merge — **none of that is how the system shipped.** Treat every "Super Admin" or "DCO" reference below as historical/proposed, never as a current backend role.

## Purpose and scope
Every role's purpose, actual permissions, workspace, accessible records, allowed actions, approval authority, restrictions, and responsibilities.

## The 10 roles — **Verified in Code**
Owner, Admin, IT Designer, Project Manager, HR, Finance Manager, Architect, Engineer, Consultant, Site Personnel.

## 5.1 Owner
**Purpose:** executive oversight and organizational accountability — read-mostly, with approval authority over purge/legal-hold. Should not be expected to perform routine data entry or supervise every task.
**Workspace (Recommended):** active/delayed/high-risk projects at top; portfolio table (project, PM, health, lifecycle, completion, last update) in the center; decisions awaiting Owner action on the right; recent management reports/significant events at the bottom. The Owner should see **exceptions**, not hundreds of ordinary task updates.
**Workflow:** open company overview → investigate exceptions (unusual cost movement, delay, unresolved issue) → review supporting information (PM report, documents, financial/technical records) → make an authorized decision within Owner-level authority → monitor the result.
**Sensitive mechanism:** an emergency "recover IT access" path via a recovery email link has been discussed — this must be verified against the current implementation and approved security policy, and must never become an undocumented permanent privilege-escalation route. **Status: Pending Confirmation.**

## 5.2 "Super Admin" — **Historical / Proposed, not a current role**
An earlier draft proposed a separate Super Admin role (user/role administration, system configuration, emergency recovery) distinct from Admin. **The shipped backend has no such role.** Where a recommendation elsewhere refers to "Super Admin," read it as referring to the Admin role's own highest-privilege actions, not a distinct backend role, unless this is explicitly re-confirmed.

## 5.3 Admin / IT Designer — **Verified in Code: two separate roles**
The shipped backend keeps **Admin** and **IT Designer** distinct (and keeps **Admin and HR distinct from each other** too — see 5.5 below).
- **Admin** — company-wide overrides, archiving, workflow templates, administrative checkpoints, break-glass access. Primary responsibility: maintain company-level operational information, administrative documentation, required notices/contracts, company directories; assist with organizational compliance.
  **Workflow:** receive an administrative request → open the relevant record → check completeness/validity → identify missing items → request corrections → record verified information → close the action → preserve history.
- **IT Designer** — application administration, account provisioning, access control, system reliability. Primary responsibility: create/manage user accounts, provision access following authorization, assign approved roles, deactivate accounts on offboarding, troubleshoot application problems, maintain configuration/integrations.
  **Workflow (employee account creation):** HR creates/confirms the employee record → authorized request reaches IT → IT verifies the request and required role → IT provisions the account → employee receives access instructions → employee logs in and verifies access.
  **Hard rule:** never allow the IT interface to bypass backend authorization or self-elevate permissions.

## 5.4 Project Manager
**Purpose:** project delivery, coordination, accountability, communication — the primary operational coordinator between technical personnel, site execution, administration, Finance, and the client. Full workflow detail: [[04 Construction Operations and Project Management]] §2.6.
**Workspace (Recommended) — "PM Project Control Center":** project identity/lifecycle, overall health, milestones/schedule, pending decisions, RFIs/RFAs awaiting response, active site issues, procurement/financial checkpoints, recent activity. A PM should be able to identify the five most urgent matters within seconds of opening the project.
**Restriction:** do not infer that the PM can approve every technical, finance, HR, or contractual decision — authority is process-specific.

## 5.5 HR
**Purpose:** workforce records, employment documentation, attendance administration, payroll preparation. **Verified in Code: a role distinct from Admin** — the two are not merged in the backend, despite an 11 Nov interview note proposing the merge (see [[15 Open Decisions and Confirmation Register]] §12.7 for that unresolved conflict).
**Workflow:** employee records attendance → HR reviews exceptions (missing punches, duplicates, out-of-geofence) → HR verifies/corrects records for the cutoff → HR prepares payroll batch → Finance reviews → HR completes the next authorized checkpoint.
**Workspace (Recommended):** should surface exceptions first — missing/unusual attendance, pending verification, incomplete personnel records, payroll batches awaiting preparation or returned by Finance — rather than requiring HR to inspect every employee individually.

## 5.6 Finance Manager
**Purpose:** financial review, expenditure control, procurement approval, payroll review.
**Workflow (purchase requests):** employee identifies a need → creates a PR with quantity/description/justification/project reference → PM endorses operational necessity → Finance reviews budget/financial information → Finance approves or returns → authorized purchasing personnel proceed with the PO → delivery recorded with supporting documentation.
**Critical separation of duties (Confirmed):** requesting, endorsing, approving, issuing the PO, receiving goods, and recording the transaction must be distinguishable actions — never collapsed into one user's convenience.
**Workspace (Recommended) — "Finance Review Center":** pending PR approvals, pending payroll review, budget change requests, purchase orders, project budget summaries, returned financial records, recent financial activity.

## 5.7 Architect
**Purpose:** architectural design, drawing preparation, technical coordination, review. Sees only their own uploaded documents/library (confirmed scoping decision from the 11 Nov interview; status Pending re-verification against code).
**Workflow (drawing revision):** prepare drawing → upload with project/number/revision → reviewer receives submission → comments recorded → Architect revises → resubmits → approved/issued version identified → Site Personnel and other authorized users see the current applicable drawing only.
**Important distinction:** uploading a drawing is not the same as approving it — see [[05 Technical and Document Workflows]] §3.3 for the full status set.
**Workspace (Recommended) — "Architect Design Workspace":** drawing register, latest revisions, pending reviews, markups/comments, linked RFIs, submission history, related project files.

## 5.8 Engineer
**Purpose:** engineering coordination, technical verification, issue resolution. Full workflow detail: [[04 Construction Operations and Project Management]] §2.8, [[02 System Flowchart]] §C7.
**Workspace (Recommended) — "Engineering Workbench":** active technical issues, RFI register, engineering submissions, drawing revisions, inspection records, tasks requiring verification, overdue technical actions.
**Restriction:** AI must not certify engineering work or replace an engineer's judgment — see [[11 AI Assistance and Decision Support]] §9.8.

## 5.9 Consultant
**Purpose:** specialist/external technical review, professional advice, assigned project submissions.
**Scoping (Confirmed from the 11 Nov interview, Pending re-verification):** sees only the TOR and plans for their assigned project; explicitly blocked from contracts, NTP, and other restricted document types — consistent with the real deny-list in [[05 Technical and Document Workflows]] §3.1.
**Important (Confirmed security/usability rule):** a Consultant must not see every project merely because they hold a Consultant account. The interface must make clear which projects are assigned, which documents are accessible, which submissions require action, which reviews are overdue, and which are already complete.
**Dashboard implementation note:** prior direction specifically favored reusing existing data hooks (`useProposals`, `useProjects`, `useFieldDocuments`) rather than introducing mock data or new tables to make the dashboard look complete — do not fabricate Consultant dashboard data. Post-completion access duration: **Pending Confirmation** ([[15 Open Decisions and Confirmation Register]] §12.8).

## 5.10 Site Personnel
**Purpose:** field execution, reporting, evidence capture. Requires particularly careful interface design — gloves, outdoor sunlight glare, a smartphone, limited connectivity, movement between areas, and typically less familiarity with document-management terminology. Full workflow: [[04 Construction Operations and Project Management]] §2.7.
**Workspace (Recommended) — "Site Personnel Mobile Home":** a handful of large actions only — My Tasks, Attendance, Report Issue, Upload Progress Photo, View Drawing, Daily Report — never the full enterprise navigation menu on a small screen.

## 5.11 Role-based dashboards — cross-cutting (Recommended)
Every role's dashboard/workspace should answer four questions for its own scope: what is currently happening, who is responsible for the next action, what information or decision is required, and what happens after. Dashboards and search results must respect the same permissions as record detail pages — a role never sees more through a dashboard than it would through the underlying record.

## 5.12 Role permissions — authoritative source
The **authoritative, current role-by-module permission mapping** is the code repository's own `refactor-notes/wp7-14-permission-matrix.md` — not the 11-role/20-module table that circulated in this wiki's earlier drafts (preserved as historical material in the archive copy of the old "03 Roles and Permissions" page). That table proposed a DCO role and roles-as-database-rows; **neither shipped** — permissions are route- and UI-level checks in code (`apps/web/src/config/{role-resources,can,route-access,sidebar-nav}.ts`, `apps/web/src/hooks/use-can.ts`, and the API's per-route authorization), changeable only by code change and redeploy today.

A final, fully re-verified role-permission matrix for this restructuring was **not re-derived from a fresh repository read in this pass** — the facts above (10 roles, no DCO, no Super Admin, Admin/HR not merged, deny-list model) are carried forward from the engagement's own earlier, independently-verified reconciliation work and were not re-checked against a live clone of `orra-erp` during this specific restructuring session. Treat them as the best current evidence, but re-verify before a release-critical decision rests on them.

## Pending decisions
Whether PM is a standalone system role or a project responsibility; whether Admin+HR should be merged (contradicts the current separate-roles implementation); Consultant post-completion access — all in [[15 Open Decisions and Confirmation Register]] §12.7, §12.8, §12.11.

## Related pages and sources
[[03 Business Foundation and Organizational Structure]] · [[04 Construction Operations and Project Management]] · [[08 UI-UX Design and Navigation]] · [[15 Open Decisions and Confirmation Register]]
