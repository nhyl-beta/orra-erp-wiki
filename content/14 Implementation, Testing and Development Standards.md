---
title: 14 Implementation, Testing and Development Standards
tags:
  - orra-erp
  - development
  - testing
  - governance
aliases:
  - WP7 Governance
  - Security Testing ARTEX
  - Repo and Working Rules
---

# Implementation, Testing and Development Standards
Up: [[00 Overview]]

Pointer coverage: **11.1–11.10**

## Purpose and scope
How implementation work on `orra-erp` is actually prioritized, tested, and governed — including the permanent instruction hierarchy every coding agent must follow.

## 11.1 Implementation priorities — **Recommended** ranking, not a fixed schedule
1. **Operational foundation** — roles/server-side permissions, project context, My Work, task ownership, audit, notifications.
2. **Construction workflows** — Project Overview, schedule/milestones, RFIs/RFAs, issues, daily site reports, documents/drawings.
3. **Workforce and finance** — employee records, attendance/tracksheets, payroll prep/review, purchasing (if approved).
4. **Reporting and decision support** — role dashboards, operational reporting, AI assistance.
5. **Advanced capabilities** — Google Drive integration/architecture (currently blocked), advanced drawing comparison, offline field workflows, analytics, external integrations (only after scope/security approval).

## 11.2 Incremental UI/UX refinement — **Confirmed principle**
Do not redesign every screen simultaneously. Complete one connected workflow, test it with real role scenarios, then reuse the pattern elsewhere.

## 11.3 Shared components — **Confirmed principle**
Reuse existing hooks/services/components before creating new ones; do not introduce a second competing data-fetching or domain architecture without justification; do not create new database tables when an existing entity already represents the concept.

## 11.4 Acceptance criteria — **Recommended checklist**
A feature is not complete merely because the UI renders. Evaluate: business correctness, role correctness, clear ownership/next-action, valid and traceable status transitions, real (not fabricated) data, clear loading/success/empty/error states, accessibility, mobile usability where relevant, auditability, practical performance, consistency with shared patterns, and regression safety.

## 11.5 Role-based testing — **Recommended**
Test complete outcomes per role, not just page loads — e.g. can the PM identify overdue work and trace a blocker to its technical record; can the Consultant open only their assigned project's data; can Finance apply correct separation of duties on a payroll batch. See [[07 Roles and Role-Based Experiences]] for each role's expected scenario.

## 11.6 End-to-end testing — **Recommended**, with a noted tool option
A self-hosted, LLM-driven autonomous penetration-testing tool (**ARTEX**) was evaluated as a dev/staging-only testing aid — Go backend, Next.js UI, PostgreSQL storage, runnable via Docker on the dev laptop, pointed only at a local/staging instance, never the client's live deployment. **Status: researched and feasibility-checked, not yet set up or run.** Specific findings from any security testing pass, whether from this tool or elsewhere, are **not published on this wiki** — see [[12 Data Relationships, Security and Accountability]] for why, and keep that material in the repository's own restricted documentation.

## 11.7 Performance and reliability — **Recommended**
Practical response/rendering behavior; be mindful that a free-tier Render instance sleeps after 15 minutes idle and wipes disk on restart — weak for large file streaming; use a paid instance for anything production-facing (see [[13 Technical Architecture, Hosting and Integrations]]).

## 11.8 Documentation standards — **Confirmed, this wiki's own rule**
Every topic page uses the standard format (purpose/scope, business context, current process, roles, system requirements, workflow rules, data relationships, UI/UX behavior, permissions, acceptance criteria, implementation evidence, pending decisions, related pages), is independently understandable, and uses the evidence-label convention from [[00 Overview]]. One topic, one primary home; other pages link to it rather than repeating it.

## 11.9 AI coding agent rules — **Confirmed, permanent**
Before any development task on `orra-erp`, an agent must read: the root `CLAUDE.md`, `refactor-notes/wp7-progress.md`, `refactor-notes/wp7-design-decisions.md`, and any further document `CLAUDE.md` references. **This wiki does not duplicate `CLAUDE.md`'s content** — it is the permanent instruction source and lives in the code repository; this page only explains the hierarchy and points to it. An agent must also: confirm the active branch/working-tree state before coding; inspect existing implementation before proposing change; distinguish verified implementation from intended/recommended behavior; preserve existing architecture, permissions, and workflow semantics; never use mock data to simulate production functionality; run the relevant tests/typecheck/lint/build after coding; and never claim a check was run if it wasn't.

**Required report shape for a substantial implementation task:** task/goal, business requirement addressed, existing implementation found, exact changes/files, visible UI/UX result and where to inspect it, business-rule/permission impact, verification performed (and what wasn't), regression review, documentation updated, remaining work, and a final assessment of complete / partial / blocked / not implemented.

**Installed Claude Desktop skills** (as last reported — reconfirm rather than assume): Ponytail, Ponytail Audit, Ponytail Review, Shadcn, Vercel React Best Practices, Web Design Guidelines. Do not assume other skills are installed without the user confirming the current list.

## 11.10 Change management — **Confirmed, this wiki's own rule**
When this wiki's sources disagree (business documentation vs. current code, or two documents against each other): identify the disagreement, check current repository evidence, check the latest confirmed business decision, preserve the historical explanation where useful, put the current accepted position in the correct topic page, and leave any genuinely unresolved question in [[15 Open Decisions and Confirmation Register]] rather than guessing. Never resolve a conflict by picking whichever answer is easiest to implement.

## Pending decisions
See [[15 Open Decisions and Confirmation Register]] for every item still open as of this restructuring.

## Related pages and sources
[[00 Overview]] · [[07 Roles and Role-Based Experiences]] · [[12 Data Relationships, Security and Accountability]] · [[13 Technical Architecture, Hosting and Integrations]] · the code repository's own `CLAUDE.md` (authoritative, not duplicated here)
