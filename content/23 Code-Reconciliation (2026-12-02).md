---
title: Orra-ERP — Code Reconciliation (2026-12-02)
tags: [orra-erp, moc, reconciliation, source-of-truth]
aliases: [Reconciliation, Code Reconciliation, Source of Truth]
---
# Code Reconciliation — what the wiki said vs. what actually shipped

Up: [[00 Start Here]] · Visual version: **[[Orra-ERP Mind Map.canvas]]**

This note exists because most of this vault (notes 01–19) was written during the **client-interview / planning phase** (21 Nov – 30 Nov 2026), before the `orra-erp` code repository had resolved several open questions by actually shipping something. By 2026-12-02 the repo (branch `wp7/ui-redesign`) has gone through WP1–WP7.42, with real roles, real permission checks, real security fixes, and a real (and already client-accepted) UI direction — none of which this vault's earlier notes could have reflected. This note reconciles the two, item by item, citing the repo's own evidence files so nobody has to take my word for it. **Where this note and an earlier wiki note disagree, this note and the repo win** — update the older note's own text if you want it to stop looking wrong, rather than deleting it (it's still a useful record of what was asked/proposed at the time).

A parallel, more detailed version of this reconciliation (with full file:line citations) lives in the code repo itself: `refactor-notes/orra-wiki.md`. This note is the Obsidian-vault-flavored summary of the same reconciliation, written to point at *this vault's* notes specifically.

---

## 1. Roles & Permissions — [[03 Roles and Permissions]] ❌ superseded
- **Wiki said**: 11 roles (10 thesis roles reshaped + a new Document Control Officer/DCO), roles stored as data so a new role needs no redeploy, nobody approves their own request, Restricted access needs 2-step sign-in.
- **Code shows**: exactly **10 fixed roles** — Owner, Admin, IT Designer, Project Manager, HR, Finance Manager, Architect, Engineer, Site Personnel, Consultant. **No DCO role exists or is planned.** No "Super Admin" either (an even earlier idea some stakeholder material referenced). Admin and HR are explicitly **not merged** in the backend — confirmed independently by `wp7-14-permission-matrix.md`: every Workforce write action names `human-resources`/`it-designer`, never bare `admin`.
- **Status**: the repo's own open-decision register (`refactor-notes/wp7-25-client-decision-register.md`, DEC-01) recommends *not* creating a Super Admin/DCO-style extra role. Treat the 11-role model as retired unless ORRA explicitly revives it — that would be a real scope increase this late in the build, not a routine change.
- Roles-as-data: **not** how it's built. Roles are read-only over HTTP by design (`iam/roles` route — "permissions are enforced by `requireRole()` on each route," never edited at runtime).
- Nobody-approves-own-request: **partially true in the real code** — e.g. task close-out, purchase-request approval chains, and design-review decisions are each gated to a different role than the one who created the item (see [[14 System Flowchart]] vs. the repo's P5–P8 business processes).

## 2. Documents & Confidentiality — [[05 Documents and Confidentiality]] ❌ superseded
- **Wiki said**: a 24-type document register, 3 confidentiality levels (Internal / Confidential / Restricted), integrity checks, versions, audit trail.
- **Code shows**: there is **no labelled confidentiality field anywhere in the schema.** What exists instead is a fixed **4-type deny-list** (Notice of Award, Contract, Notice to Proceed, restricted-legal), enforced in `documents/documents/confidential.ts` against three roles: Consultant, Engineer, Site Personnel. Document version is one free-text field (not a history); real revision history exists separately for designs/blueprints only.
- **Open decision** (DEC-02 in the repo's register): add real confidentiality *labels* to the schema, or keep the fixed deny-list as-is. Keeping the deny-list needs no migration; adding labels does, and is not yet approved.
- **Document Vault / "Mother Library"**: no route, resource, or API exists for either. A frontend-only aggregation of the existing document pages is possible without a migration (DEC-04); real new storage needs a decision first.
- **Three security findings are open/partially-open on this exact surface** (see §8 below) — do not treat "the deny-list exists" as "document security is solved."

## 3. Google Drive Integration — [[13 Google Drive Integration]] ❌ not built, blocked
- **Wiki said**: a full OAuth adapter (`gdrive:<fileId>`), a Drive Picker import of the legacy archive, auto-built folder trees, restricted-file encryption, fallback to a Neon copy or archive.
- **Code shows**: **none of this exists.** A full search of `apps/web/src` and `apps/api/src` for "Drive" and "mother" returns nothing (confirmed independently by the design-proposal audit read this session).
- **Rule, straight from the repo's own CLAUDE.md**: Google Drive linking stays **blocked** until the open document-security issues are resolved *and* ORRA approves a policy. Every sentence in this wiki note is a proposal awaiting that approval, not a built feature. Don't let its detail (OAuth scopes, folder structure) read as "in progress" — it's "not started, and gated."

## 4. Flows, Forms and Screens — [[04 Flows, Forms and Screens]] ⚠️ partial match, different granularity
- **Wiki said**: 5 flows (lifecycle, RFI/RFA, purchasing, attendance+payroll, document vault), "14 built · 3 change · 4 new."
- **Code shows** a different, more granular cut: **P1–P10**, each already evidence-traced end-to-end in `refactor-notes/wp7-23-d1-business-process-inventory.md` — project lifecycle (archive is admin-only), administrative checkpoint (on-file status, never "approved"), document confidentiality deny-list, public unauthenticated token flows, purchase-request→procurement, RFI/RFA, design-review decisions (never decided by the design's own author), task assignment/close-out (two distinct single-role gates), attendance (a genuine two-layer check), and a cross-cutting negative-authorization test suite.
- Purchasing (wiki flow 3) ≈ P5; RFI/RFA (wiki flow 2) ≈ P6; attendance+payroll (wiki flow 4) ≈ P9 + the finance purchase chain; document vault (wiki flow 5) has **no backend counterpart** — see §2 and §3.

## 5. Hosting & Infrastructure — [[07 Hosting and Infrastructure]] ✅ verified, close match
- **Wiki said**: Cloudflare Pages + Render, Neon DB + object storage, off Vercel, own-server option.
- **Code shows**: confirmed almost exactly — Cloudflare Pages (static SPA, no server code) + Render (1 Docker instance, API) + **Filebase** (S3-compatible — the one detail this note didn't name specifically; files *and* Postgres backups both live in one Filebase bucket) + Neon (Postgres). Vercel is kept only as a rollback. An own-server/MinIO substitute for Filebase is real and documented (`docs/architecture/deployment.md`, `docs/adr/0001-modular-monorepo.md`'s note on Docker Compose + MinIO for local dev).
- This is the one major branch of the old wiki that needed **no correction**, only one name filled in.

## 6. UI/UX Program — [[16 Platform Benchmarking (Procore, Monday, Payroll)]], [[17 UI-UX Design Plan]], [[18 UI-UX Sample Images]], [[19 Design Revision Visual Templates]] ❌ superseded · [[21 Consolidated Business Process and UI-UX Refactoring Report]], [[22 Role Board Plan]] ✅ current direction
- **Notes 16–19 describe a direction that was never built.** Note 17's "UI-UX Design Plan" is the navy-sidebar / blue-primary (`#1769E0`) / Inter-font proposal with a 44–58-half-day-session estimate and 16 static mockups — explicitly noted in note 21 itself as superseded, and confirmed from the code side: `apps/web/src/App.css` (the live, authoritative theme file) has never carried that palette. Treat 16–19 as historical input, not a description of the product.
- **Notes 21–22 correctly describe the direction that *was* built**: Board-as-Home, with three distinct information levels —
  1. **Portfolio Board** (one item = one project; Lifecycle = `projects.status`, Risk/Health = `projects.risk`, Administrative Checkpoint = real document-row existence — three genuinely separate data sources, not three labels on one number);
  2. **Project Operations Board** (one item = a real record/activity on a project, only showing categories the role's real API actually provides);
  3. **My Work Board** (one item = an existing assigned task/action, never self-generated).
  The live theme is green / Space Grotesk, not navy/Inter — `App.css` is the single source of truth for it (the code's own CLAUDE.md §E says so explicitly).
- **Current rollout status (2026-12-02, moved past what notes 21/22 could have known)**: the PM slice is **user-accepted** — the user wrote "PM accepted proceed to the next" (2026-12-01) in the actual engagement. The WP7.40 role-workspace honesty pass (dash-not-zero, error-not-default across all ten dashboards) is **also user-accepted** ("i accept the changes," 2026-12-01). Owner/Engineer/Admin are done to the same pattern; Architect/Consultant/Finance/IT-Designer are partial (some board categories have real data, some don't — never faked to look complete); **HR and a merged Admin/HR presentation are paused**, pending the open decision on whether Admin/HR should share a presentation layer at all (the backend keeps them separate either way).
- Note 21's §19 "it keeps coming out refactored" finding and its F1/F2 security findings are **real and were separately confirmed and fixed** in the code (see §8).

## 7. Security Testing — [[13 Security Testing (ARTEX Pentesting)]] — reconcile against the repo's own findings
- This vault's own pentest note is a separate input from the repo's own security work. The repo's own general checklist (`docs/architecture/SECURITY_CHECKLIST.md`) independently found and fixed: no login rate limiting (fixed — 5 failed attempts/15min per account, DB-backed), no secure headers (fixed), JWT sessions not revoked on deactivation (fixed), and flagged the Neon backup/restore window as **not verified** (an account-setting check only the owner can do, not visible from the repo).
- **Three separate, currently-tracked document-security findings** (do not re-merge them, per an explicit earlier correction in the engagement):
  - **Finding A** — confidential-type deny-list reachable by direct URL/API: fixed in `confidential.ts`; only pure-unit-tested so far, no live-database test has been run against it from this engagement's cloud sandbox.
  - **Finding B** — `finance-files.ts`'s direct file-open bypass (Engineer/Site Personnel could open a Contract/NOA/NTP/COC file directly, bypassing the deny-list): fixed, deny-list check now runs unconditionally.
  - **Finding C** — `POST /documents` has **no role gate at all** at the route level: **still open** (DEC-13 in the repo's decision register); nothing in the shipped UI currently calls this path, but it's reachable by direct API call.
- Whatever ARTEX's pentest turned up should be cross-checked against this list before either is treated as the complete picture — they may well have found the same gaps from a different angle, or found something new that isn't here yet.

## 8. Open Questions — [[08 Open Questions]] and [[11 Assumptions Awaiting Confirmation]] — several already resolved by the build
These were written as questions for the next client interview; some now have a de-facto answer because the code shipped a decision, even though the Answer column was never filled in:
- **Q4/Q5 (roles, DCO)** → resolved: 10 roles, no DCO (§1 above).
- **Q15–17, Q20–21 (Google Drive)** → resolved: not built, blocked pending security + policy (§3 above).
- **Q7–8 (file deletion/retention, confidentiality levels)** → the *mechanism* is resolved (4-type deny-list, not 24-type/3-level), but retention periods and who may delete remain genuinely open — not answered by the code.
- **Still genuinely open, not resolved by anything built**: payroll deduction specifics (Q11), Leave Management policy (not in this vault's question list at all, but the repo's own DEC-07 says no backend module exists and ORRA's leave policy is needed before one can be designed), and whether `POST /documents`' missing role gate should be locked down (DEC-13, directly related to Q7).
- [[11 Assumptions Awaiting Confirmation]]'s four listed assumptions (PM-as-a-service, DCO exists, PM-only approvals, geofence flag-not-block) should be read against §1 and §4 above — "DCO exists" is specifically **contradicted**, not just unconfirmed.

## 9. What to do with notes 01, 02, 06, 09, 10, 12, 14, 15, 20 and the Glossary
Not independently re-verified against the code this pass (lower risk of drift, or genuinely out of this reconciliation's scope):
- [[01 Client and Goals]], [[02 Thesis vs Client Version]] — high-level framing, likely still accurate; re-check the demo date against [[09 Plan to December Demo]] / [[20 Live Task Board]], which are themselves dated well before this note and may be stale too.
- [[06 Client-Driven Changes]] — a historical log; likely still accurate *as a log* of what happened by its own last-updated date.
- [[12 Repo and Working Rules]] — names a repo (`nhyl-beta/orra-erp`) that should be checked against the actual current remote; the code's own `CLAUDE.md` is the authoritative working-rules document now, not this note.
- [[12 Glossary]] — not re-verified term-by-term; several counts in it (role count, document-type count) are known to have drifted per §1/§2 above.
- [[14 Interview Integration Plan (11-11-26)]], [[15 Deploy Wiki to GitHub Pages]] — process notes, not product-fact notes; out of scope for this reconciliation.

## How to keep this note honest
When a new wiki note or a new client interview changes an answer, update this note's relevant section in the same pass — a stale reconciliation note is exactly the failure mode it exists to prevent. When this note and the code repo (`refactor-notes/wp7-progress.md`, `wp7-design-decisions.md`, `wp7-25-client-decision-register.md`, `wp7-14-permission-matrix.md`) disagree, the code repo wins; fix this note, not the other way around.
