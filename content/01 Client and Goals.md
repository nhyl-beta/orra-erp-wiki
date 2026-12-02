---
tags: [orra-erp, goals]
---
# Client and Goals
Up: [[00 Start Here]]

> [!warning] Dates below are from the pre-interview plan (21 Nov 2026). The engagement has since run through WP7.1–WP7.42 in the `orra-erp` code repo. For the real, current timeline see `refactor-notes/wp7-progress.md` in that repo, or the summary in [[23 Code-Reconciliation (2026-12-02)]].

## Direction
- A **secured file management system** able to hold legal documents, in a more enterprise-ready file-system format. **Status**: shipped as a fixed 4-type deny-list (NOA, Contract, NTP, restricted-legal) blocked for Consultant/Engineer/Site Personnel — not the layered confidentiality model this vault originally proposed. See [[05 Documents and Confidentiality]].
- Code **refactor and adaptability**: the client's real roles and functions override the thesis role list; roles or functions may be removed or reshaped entirely. **Status**: settled — the shipped backend has 10 fixed roles (no DCO added). See [[03 Roles and Permissions]].
- The client has **its own server** and wants the system able to run on it, with a safe way to build a **fresh, empty database** there. Still the documented deployment design — see [[07 Hosting and Infrastructure]].
- Deadline: **first week of December 2026** is still the live deadline (per the repo's own `CLAUDE.md`). The specific **"demo Fri 4 Dec"** date here was a pre-interview placeholder from the 21 Nov plan, not a confirmed date — check `wp7-progress.md` for where the demo actually stands.

## How the work runs
- Input arrived through **weekly interviews**; one interview never gave complete information for a role, so answers accumulated ([[08 Open Questions]]). Several of those questions are now answered by what actually shipped, not by a recorded interview answer — see [[08 Open Questions]] and [[23 Code-Reconciliation (2026-12-02)]].
- The developer was sometimes available only half a day, so work was cut into small finishable pieces ([[09 Plan to December Demo]]).
- The plan was also kept in a Google Drive folder; this vault was the Obsidian copy. (Note: Google Drive here refers to the *planning* folder, not the in-product Drive integration proposed in [[13 Google Drive Integration]] — that integration was never built; see that note.)

## Problem context (from the thesis wiki)
ORRA is a long-established construction and architecture firm. Files sit in folders on a cloud drive, schedules are Excel with coloured cells, attendance and payroll are encoded by hand. See the thesis wiki note *The Problem at ORRA*.

## Sign-in and realtime (under evaluation)
> [!warning] Not re-verified against the shipped code this pass — check the repo's actual auth module (`apps/api/src/modules/auth` or equivalent) before relying on this paragraph.

Google sign-in (Neon Managed Better Auth) for more secure, reliable login, and Neon Realtime for live notifications were under evaluation. Question 14 asked whether Google company accounts suit all staff, including site crews ([[08 Open Questions]]).
