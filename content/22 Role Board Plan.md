---
tags: [orra-erp, ui-ux, roles, board-as-home, implementation, security]
aliases: [Role Board Plan, Board-as-Home Rollout, Role Implementation Plan]
Up: [[00 Start Here]]
---

# Board-as-Home — Role-by-Role Implementation Plan

Extends [[21 Consolidated Business Process and UI-UX Refactoring Report]] §19.4 Direction 1 (Board-as-Home) from a single concept screen into a concrete plan covering all 10 real backend roles. Grounded directly in the live code — `apps/web/src/config/role-resources.ts`, `role-mapping.ts`, `features/dashboard/controllers/*`, `apps/api/src/modules/documents/**` — not assumptions, as of the `wp7/ui-redesign` branch (uncommitted) on 30 Nov 2026.

> [!warning] This note is being rewritten to a hard gate
> A corrections document received 30 Nov 2026 found the previous version of this note (and the implementation it described) treated Board-as-Home as flatter and more final than it actually is. It sets an explicit order: **finish this note → verify security far more thoroughly than a unit test → finish and browser-test the PM slice as the primary surface → only then continue to the remaining roles.** Everything below is written to that order. Admin/HR and any further expansion of Consultant/Architect/IT-Designer/Finance's partial coverage stay paused until the PM slice is finished and tested.

> [!note] Status (30 Nov 2026, revised)
> **Branch: `wp7/ui-redesign`**, uncommitted (CLAUDE.md bars committing without explicit permission; nothing stashed either — new work just adds to the same uncommitted tree).
> **Security: a real gap was found and fixed this pass, not just the original F1/F2 widening.** See §6 — `uploads/finance-files.ts`'s `assertCanOpenFile` gated its deny-list check behind `isAssignedScoped`, which excludes Engineer and Site Personnel, so both could still open a Contract/NOA/NTP/COC file directly by URL even after F1/F2 widened the deny-list. Fixed 2026-11-30. A DB-backed test (`documents/confidential.db-test.ts`) now covers this and the listing-filter SQL; it has not been run yet (no DB in this sandbox) — **run `npm run test:db` on the dev machine before trusting §6's "done" status.**
> **`BoardShell` built and wired into 8 of the 9 interface groups** (Site Personnel needed no BoardShell change, but does need the explicit workspace definition in §5 — see the gap found there). Full-project `tsc --noEmit` passed clean once, early on; later it began timing out (170s wall-clock, <2s CPU — looks like I/O stalling against the network-mounted drive, not a compile error) and could not be re-confirmed. **Run `npm run typecheck` on the dev machine.**
> **None of the 8 wired dashboards write anything.** Every one of them is a read-only grouped display over an existing `status` field from an existing summary endpoint. This is stated as an acceptance-criterion check in §4, not an assumption — `BoardItem`/`BoardGroup` (§3) have no mutation field at all, so there is currently nothing to audit for bypassing a workflow gate. That changes the moment anyone adds drag, an inline status pill, or any other write affordance — §4 is what that has to satisfy before it ships.
> **The PM slice is a reference prototype, not the finished redesign.** §7 says what "finished" means and what's still missing.

## 1. Three information levels (this note's organizing model)

The earlier draft of this plan treated every role's board as one undifferentiated "grouped list of things." That conflated three genuinely different kinds of screen, and risked quietly turning a presentation layer into a second source of truth for backend state. Every board built or planned from here on is one of exactly three levels:

**A. Portfolio Board** — one item = one *project*. Grouped by the project's existing `status` / `statusTone` field. This is **project health / operational condition** (on track, at risk, blocked, etc.) — it is explicitly *not* lifecycle phase. ORRA's project-administration checkpoints (Registration → NOA → Contract → NTP → Monitoring → COC → Archive) and EasyConstruct's backend lifecycle phases are two different sequences; neither is what this grouping shows, and this board must not be read as either one. Used by roles whose home view is "which of my projects need attention."

**B. Project Operations Board** — one item = one real *record or activity* belonging to a project: a document, a drawing, an RFI/RFA, a task, a milestone, an approval, an issue. Not every project needs every category, and not every role sees every category — a board only shows the record types that role's real API data actually provides (per §5). Each item's status is the record's own backend status, never a Board-invented one.

**C. My Work Board** — one item = an existing task, workflow stage, or correspondence action already assigned to *this user*. Every item links back to its original record. This board must never generate a task, approval, or stage to populate itself — if there's nothing real to show, it's empty.

Nothing here replaces backend business process. Lifecycle, gate checks, approval workflows, RFI/RFA rules, document confidentiality, `ROLE_RESOURCE_ACCESS`, and audit history all stay exactly where they are, in the API. Board-as-Home is presentation and navigation over that data, not a parallel implementation of it.

## 2. The real role list, as coded today

`BACKEND_TO_FRONTEND_ROLE` (role-mapping.ts) and `ROLE_RESOURCE_ACCESS` (role-resources.ts) together define exactly 10 backend roles: `admin`, `owner`, `it-designer`, `human-resources`, `finance-manager`, `project-manager`, `architect`, `engineer`, `site-personnel`, `consultant`.

**`admin` and `human-resources` have zero resource overlap today.** Note 21 §8.1's recommended role table already treats Admin/HR as one row; the code hasn't implemented that. Per the corrections document, Admin/HR may share a frontend `BoardShell` config once built, but **backend permissions for the two roles stay fully separate** — this is a presentation convenience, never a permission merge. **Not yet built** (§8, paused until the gate clears).

**Result: 10 backend roles → 9 interface groups** (once Admin/HR shares a config).

## 3. Shared architecture: `BoardShell`

One shared presentation component (`apps/web/src/features/dashboard/components/BoardShell.tsx`):

```
BoardShell({
  title, description, groups: [{ key, label, items: BoardItem[] }],
  loading, error, emptyMessage, viewAllTo,
  defaultView: "table" | "board", allowBoardView,  // false hides the toggle entirely
})

BoardItem = { id, title, subtitle?, status, progress?, dueLabel?, meta?, href? }
```

It renders a flat grouped Table (group-header rows) or a Kanban-style grouped Board — same items, same groups, laid out differently. Uses the app's real primitives (`Card`, `StatusBadge`, `Tabs`, `Progress`) — no new colors, no new status words.

### 3a. Boundary audit (item 7 of the corrections document)

Checked directly against the current `BoardShell.tsx` and every call site built so far:

| Must not do | Status |
|---|---|
| Create its own record database | **Holds.** No local state beyond UI (open group, table/board toggle). Every `BoardItem` is mapped from an existing controller/summary hook each render. |
| Duplicate backend workflow logic | **Holds.** No status-transition logic anywhere in the component; it displays whatever `status` string the backend already returned. |
| Determine authorization independently | **Holds.** The component takes no role or permission prop and makes no `ROLE_RESOURCE_ACCESS` decision; every call site still goes through its page's existing auth/route guard before the hook that feeds it ever runs. |
| Treat project health as lifecycle phase | **Holds, but only by omission.** Every `groupBy: status` instance built groups by the project's health field, per §2a's correction #2 — none group by a lifecycle-phase field, because no per-project one exists in the frontend data. This needs to stay a live check, not a one-time pass: if a `phase`-like field is ever added to a summary endpoint, grouping by it still must not silently become a §A Portfolio Board mislabeled as lifecycle. |
| Permit unrestricted inline editing | **Holds today, by omission, not by design.** `BoardItem` has no mutation field, no `onStatusChange`, no drag handler. There is nothing to edit. The moment any write affordance is added, it must call a real authorized backend operation (the role- and record-specific ones named in §5), never set `item.status` directly — this is the acceptance criterion for any future change here, not something already proven safe for writes that don't exist yet. |
| Assume all roles use the same grouping strategy | **Fixed this pass.** §5 below reclassifies each built instance by its actual level (A/B/C) instead of treating all 8 as the same kind of board — they are not. |

## 4. Protecting existing workflow behavior (item 3)

Stated as acceptance criteria for the next change, since nothing currently built triggers them (no board writes anything yet):

- An inline status pill is never an unrestricted editor directly against a record's status column. Each record type's status change must go through its own backend operation — e.g. a PM-controlled RFI send (`design-requests` `send`, PM/admin only per `routes.ts`), an authorized RFI/RFA closure (`close`, raiser-only), the current workflow reviewer's approval/rejection (`workflow` stage actions, scoped to the assigned reviewer), a controlled document review/issuance (`transmittals` `issue`, PM/Engineer/Architect/Admin only — `assertWriter` in `transmittals/service.ts`), or an authorized activity/milestone update, or a verified issue closure.
- Dragging an item between board groups (if/when a board becomes draggable) must call the same authorized operation a button click would, and must be refused the same way if the gate, stage, or document authorization doesn't allow it — never a direct group/status reassignment.
- Lifecycle progress, project health (§1's Portfolio Board grouping), and task status are three separate concepts and must never be collapsed into one field or one board's single status column.

## 5. The 9 interface groups — reclassified by level, with real data sources

### Owner — done — **Portfolio Board**
Groups the owner's projects by `status`/`statusTone` (project health). Replaces the `ProjectsNeedingAttention` card on `owner-dashboard.tsx`. Data source: Owner's project-summary endpoint. Rest of the page (hero, KPIs, activity feeds, payroll) untouched. No write actions exist; none planned here.

### Project Manager — done, reference prototype — **Portfolio Board**
Groups the PM's managed projects by `status`. Data source: PM's project-summary endpoint (`findProjectCodesForPm`-scoped). Replaces `ProjectsNeedingAttention` on `pm-dashboard.tsx`. **This is the slice §7 says must be finished before any further role work** — it is currently one card swapped out, not the dashboard's primary surface.

### Engineer — done — **Portfolio Board**
Groups the engineer's assigned projects by `status`. Data source: Engineer's assigned-projects summary. Replaces the custom assigned-projects list on `engineer-dashboard.tsx`. Dead code (`ChevronRight`, `useNavigate`, `onRowKey`) cleaned up in the same change.

### Consultant — partially built — **Project Operations Board** (not Portfolio)
This is a record-level board, not a project-level one — the earlier draft's framing of it alongside Owner/PM/Engineer was wrong on the level, independent of §2a's data-availability point. 2 of 5 originally-planned categories exist as real data: "Proposals to review" and "Recently reviewed" (`ConsultantSummary`'s proposal item list). Designs to Review / Design Reviews / Blueprint Reviews / Advisory Documents have no item-level API data yet — left as quick-link cards, not fabricated board groups. Permission reference: still correctly excluded from Contract/NOA/NTP/COC regardless of project (F1/F2, §6).

### Architect — partially built — **Project Operations Board**
Record-level, same correction as Consultant. Only "Active designs" (the one real item list in `ArchitectSummary`) converted to a 1-category board. Revisions/Proposals/Approvals/Documents stayed quick-link cards (count-only data, no item list to group).

### Finance — partially built — **Project Operations Board**
Record-level. 2 of 4 planned categories built from real item data: "Pending approvals" and "Recent transactions" (`approvals`/`expenses`). `budgets` has aggregate lines only (no per-item status) and "payroll review"/"impact review" have no item list — not built. The chart-heavy main column (budget allocation, expense distribution, cash flow, profitability) is untouched; that's data visualization, not a record list, and §1 isn't trying to replace it.

### IT Designer — partially built — **not cleanly Project Operations; flagged as its own category**
"Configuration check" (orphaned-role / unlinked-employee accounts) converted to a 2-category board. These items are **not scoped to one project** — they're platform-wide account-hygiene records — so they don't fit §1's Project Operations Board definition (which is per-project) or Portfolio Board (projects). Recording this explicitly rather than quietly filing it under Project Operations: if Admin/HR's eventual board has similar platform-wide, non-project-scoped items, this is the pattern to reuse, not Project Operations. "Accounts by role" stayed a count table; the two activity feeds stayed timelines.

### Site Personnel — explicit workspace definition (item 4) — **My Work Board**, with one real gap found
The corrections document asks this to be explicitly defined, not left as "no change needed." Checked directly against `sp-dashboard.tsx` and `sp-dashboard.controller.ts`:

| Required element | Present today | Where |
|---|---|---|
| Assigned work | Yes | `MyTasksCard`, `useAssignedTasks` |
| Today's activities | Partially — attendance only | Attendance KPI + "Log attendance" |
| Relevant project plans | **No — gap.** | Nothing on this page links to blueprints/drawings for the worker's assigned project. |
| Field reports | Ambiguous — conflated with document uploads | "Field documents" KPI / "Upload document" action; not a distinct field-report feature |
| Open issues | Yes | Open-issues KPI + "Report issue" action |
| Photo/evidence submission | Yes, same path as field documents | "Upload document" action (camera icon) |
| Attendance entry point | Yes | "Log attendance" KPI + action |

This page correctly does **not** expose administrative, contractual, HR, or financial records — it has none of those fields or links today, so the "shared component must not leak them" concern in item 4 doesn't currently apply here (it would matter once/if Site Personnel ever shares a `BoardShell` config with another role; it doesn't yet). The one real finding is the missing "relevant project plans" element — recorded here, not fixed, since the corrections document's gate is verify-and-document first, not expand scope mid-gate.

### Admin / HR (merged) — not yet built, paused
Still a design only. The category list from the original draft of this note is unverified against real `admin`/`human-resources` summary data and must get the same §2a-style check before anything is built — and stays paused regardless, per the corrections document's explicit ordering (§7/§8).

## 6. Security verification (item 5) — this pass's findings

Checked every item on the corrections document's list, tracing real code rather than assuming F1/F2's original fix covers it:

| Checklist item | Code path | Result |
|---|---|---|
| Document listing | `documents/controller.ts` `getAll` → `excludeTypes` (`isRestrictedRole`) | Covered. |
| Direct file opening | `uploads/finance-files.ts` `assertCanOpenFile` | **Was broken for Engineer and Site Personnel** — see below. Fixed. |
| Preview and download | `uploads/controller.ts` `download`/`verify` → same `assertCanOpenFile` | Covered by the same fix. |
| Upload | `documents/controller.ts` `upload` → `assertMayFile` (`isDeniedForRole`), with disk cleanup on rejection | Covered. Engineer isn't even in the route's `requireRole` list. |
| Attachments and transmittals | `transmittals` module | N/A for the 4 restricted types — `TransmittalItem` schema has no `fileUrl`/`documentId` field at all; transmittals reference `requestId` + free text, never a document's stored type. |
| Global search | `quick-search` palette's "Documents" source | Covered — it's a pure frontend aggregator calling the same gated `GET /documents` via `useFieldDocuments()`, no separate route. |
| Alternate file-access route | Design-request public reply attachments (`public-reply-routes.ts`) | **Residual finding, not fixed, flagged below.** |

**The real gap, found and fixed**: `assertCanOpenFile` only reached its `isDeniedForRole` check after `if (!isAssignedScoped(auth)) return;`. `isAssignedScoped` (`projects/scope.ts`) is `{architect, consultant, project-manager}` — it does **not** include Engineer or Site Personnel. So for those two roles, opening a stored file by URL returned early and never reached the deny-list check at all, even though F1/F2 had widened the deny-list to include them. Listing and upload were correctly gated (they call `isDeniedForRole`/`isRestrictedRole` directly, with no such gate); this one call site, used by both `GET /api/uploads/file` (preview/download) and `POST /api/uploads/verify`, was not. **This is exactly the "frontend-only, not a real boundary" failure mode F1/F2 was meant to close**, one call site deeper than the original finding. Fixed 2026-11-30 by moving the document lookup and `isDeniedForRole` check ahead of the `isAssignedScoped` early return, so it runs for every role; the project-visibility check that follows it is unchanged and still only applies to assigned-scoped roles, which is a separate, pre-existing concern this fix doesn't touch.

**Residual finding, intentionally not fixed**: design-request "attachments" (`requestFileSchema`) accept a client-supplied `{url, filename, contentType, sizeBytes}` object in the JSON body rather than a re-validated file upload. Once attached, the file is reachable through the *unauthenticated* public reply link (`public-reply-routes.ts`), which checks only token-to-request binding, never role or document type. In practice this doesn't bypass F1/F2 on its own — a denied role still can't discover a restricted document's URL through any now-gated listing/open/download path — but it means URL secrecy is doing real protective work here, not role checks alone. Left alone because it's outside what F1/F2 or the corrections document asked for; recorded so it isn't silently assumed closed.

**Verification method and its limit**: the pure deny-list logic (`confidential.ts`) was re-run via `node --experimental-strip-types --test` on an isolated scratch copy (this sandbox has no esbuild/rollup for the usual `npm test`, and no DB at all) — 22/22 passing. That only proves the pure function, not the DB-backed call sites above. A new `documents/confidential.db-test.ts` was written this pass specifically to cover `assertCanOpenFile` (the function that had the bug) and the real `excludeTypes` SQL filter — **it has not been run anywhere with a live DB yet.** Run `npm run test:db` on the dev machine before treating this section as verified rather than "verified in reasoning, pending an actual run."

## 7. What "finished" means for the PM reference slice (item 6)

Today's PM change is one card (`ProjectsNeedingAttention`) swapped for a `BoardShell`. The corrections document is explicit that this is a prototype, not the redesign: the grouped board needs to become the PM dashboard's **main working surface**, replacing the old primary navigation pattern, with KPIs/analytics staying as secondary information rather than the page's main content. This is not done yet. It also needs an actual browser test — this sandbox cannot run the dev server (Windows-only native binaries for `vite`/`esbuild`), so this step needs either the dev machine or another verification path. **No further role work starts until this is both finished and tested.**

## 8. Migration plan from the old shell

1. PM slice: expand from one swapped card to the dashboard's primary surface (§7), keeping KPIs/analytics as secondary content on the same page rather than removing them.
2. Browser-test the finished PM slice — on the dev machine, since this sandbox cannot run `vite dev`.
3. Run `npm run test:db` for `documents/confidential.db-test.ts` and `npm test` for `confidential.test.ts` on the dev machine; confirm `npm run typecheck` is clean end to end (the full-project run in this sandbox became unreliable mid-session — see the status note).
4. Only after 1–3: carry the same "finished primary surface" treatment to Owner and Engineer (currently also one-card swaps, same prototype status as PM), then decide Admin/HR's design against real data (§5), then revisit the partial roles (Consultant/Architect/Finance/IT-Designer) to decide whether their missing categories get new summary-endpoint work or get dropped from the plan.
5. Nothing is committed, stashed, or discarded at any step without explicit permission, per CLAUDE.md and the corrections document's closing line.

## 9. What this plan still does not decide

- Admin/HR's board design against real data (§5, paused).
- Whether Board-as-Home replaces a role's *entire* dashboard page or only the record-list portion, beyond what §7 asks of the PM slice specifically — every other role built so far did the smaller, card-level change.
- Whether `it-designer`'s and `admin`'s shared legacy resources render as duplicate cards or get deduplicated by canonical record identity once Admin/HR exists — the corrections document is explicit this must be deduplication by record identity, never a permission merge.
- Whether the data gaps in §5 (missing design/blueprint-review/advisory-doc/payroll-review/impact-review item lists, and Site Personnel's missing "relevant project plans" link) get closed with new summary-endpoint work, or get dropped from scope.
- The residual design-request attachment-URL finding in §6 — not asked for by either F1/F2 or the corrections document, recorded rather than acted on.
