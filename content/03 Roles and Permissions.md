---
tags: [orra-erp, roles, permissions]
---
# Roles and Permissions
Up: [[00 Start Here]]

> [!danger] Superseded by the shipped code. This note records the **pre-interview proposal** (11 roles, a new DCO role, permissions as database rows). None of that is how the system shipped. See "What actually shipped" below, [[23 Code-Reconciliation (2026-12-02)]]#1, and the code repo's own `refactor-notes/wp7-14-permission-matrix.md` for the authoritative, current matrix.

## What actually shipped
- **10 fixed roles**, not 11: Owner, Admin, IT Designer, Project Manager, HR, Finance Manager, Architect, Engineer, Site Personnel, Consultant. **No DCO role was added.**
- **Admin and HR are explicitly not merged** in the backend — every Workforce-module route gates them separately.
- Permissions are **not stored as database rows**. They are route- and UI-level checks in code (`apps/web/src/config/{role-resources,can,route-access,sidebar-nav}.ts`, `apps/web/src/hooks/use-can.ts`, and the API's own per-route authorization). Changing who can do what currently needs a code change and redeploy, not a database edit — the "roles as data, no redeploy" idea below was never built.
- Document access uses a **fixed 4-type deny-list** (NOA, Contract, NTP, restricted-legal) blocked for Consultant, Engineer and Site Personnel — not the per-module confidentiality grant (`G`) cells shown in the table below. See [[05 Documents and Confidentiality]].
- One real gap, still open: `POST /documents` has no role gate at all in the API (tracked as DEC-13 in the repo's open-decisions register) — unlike every other route, which is gated.
- The authoritative, current role-by-module permission mapping lives in the code repo at `refactor-notes/wp7-14-permission-matrix.md`, not in this note. This vault note is kept below as a historical record of what was proposed before the client interviews, not as a current reference.

## Original proposal (pre-interview, 21 Nov 2026 — historical, not built as described)
Eleven proposed roles across 20 modules (one row each below). The client confirms or corrects each cell; the answers become **permission rows in the database**, so roles are data and changing them needs no redeploy. *(This paragraph describes the original plan, which the shipped code did not follow — see above.)*

**Key:** M manage (create, edit, delete) · A approve or decide · C create or submit · V view all · V\* view only projects they are staffed on · M\* manage only own projects · G only files granted to them · own = own records · — no access

| Module | Owner | Admin Manager | IT Designer | Project Manager | HR | Finance | Architect | Engineer | Consultant | Site Personnel | DCO |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Dashboard | V | V | V | V* | V | V | V* | V* | V* | V* | V* |
| Projects: create, staff, advance phase | V | M | V | M* | — | V | V* | V* | V* | V* | V* |
| Phase override, archive | V | M | — | — | — | — | — | — | — | — | — |
| Proposals [PRP] | V | V | V | A | — | V | C | V* | A | — | — |
| Designs, plan sets, blueprints | V | V | V | A | — | — | C | V* | A | V* | V* |
| RFI / RFA | V | V | — | A (sends, signs) | — | — | A (answers) | C | A (remarks) | — | C (logs) |
| Transmittals [TRN] | V | V | — | C | — | — | V* | V* | V* | — | M |
| Purchase requests [PR] | V | V | — | A (endorse) | — | A | — | C | — | — | — |
| Purchase orders, payments [PO] | V | A (above limit) | — | V* | — | M | — | V* | — | — | — |
| Deliveries [DR] | V | V | — | V* | — | V | — | A (inspect) | — | C | — |
| Budgets, budget changes [BCR] | V | A | — | A | — | M | — | C | — | — | — |
| Change orders [CO] | V | A | — | C | — | A | — | A (quantities) | — | — | — |
| Site reports, PM reports [DSR] [WPR] | V | V | — | C | — | — | V* | C | V* | C | V* |
| Attendance [DTR] | — | V | — | V* | M | — | own | own | — | C | C (logbook) |
| Payroll [PAY] | V | V (totals) | — | — | C | A | — | — | — | — | — |
| Documents: Internal | V | M | V | C | V | V | C | C | C | C | C |
| Documents: Confidential and Restricted | V | M | — | G | G | G | G | G | G | — | G |
| Purge, legal hold, retention | A | M (needs 2nd approver) | — | — | — | — | — | — | — | — | — |
| Users, roles, permissions | V | V (proposes) | M | — | — | — | — | — | — | — | — |
| Audit log, security | V | V | V | — | — | — | — | — | — | — | — |

### Rules that were proposed to hold whatever the cells say
- Nobody approves their own request.
- The person who receives a delivery cannot be the one who issued its PO.
- A **Restricted** file needs two-step sign-in.
- Every view, download and change is logged.

### What the proposal changed from the thesis roles
- **New: DCO** (Document Control Officer) — **not added**; see "What actually shipped" above.
- **Admin Manager** replaces the thesis Admin — the shipped role is simply **Admin**, not merged with HR.
- **Project Manager** owns approvals for materials and RFIs; project-staffed visibility (V\*) applies to most field roles — broadly consistent with the shipped business-process inventory (P1–P10 in `refactor-notes/wp7-23-d1-business-process-inventory.md`).
- **Owner** is read-mostly, with approval of purge and legal hold — purge/legal-hold/retention remain an open area; no migration has been approved for it.
- Thesis role list for comparison: Owner, Admin, IT Designer, PM, HR, Finance Manager, Architect, Engineer, Site Personnel, Consultant — this is the list that shipped, unchanged in count.

Related: [[05 Documents and Confidentiality]] · [[11 Assumptions Awaiting Confirmation]] · [[23 Code-Reconciliation (2026-12-02)]]
