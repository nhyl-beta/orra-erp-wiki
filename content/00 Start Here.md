---
tags: [orra-erp, moc, home]
aliases: [Home, MOC, Orra-ERP Map]
---
# Orra-ERP — Start Here

> [!summary] What this vault is
> The working notes for **Orra-ERP**, the client-use version of EasyConstruct for ORRA Construction: a secure, enterprise-ready file and project management system that can hold legal documents and run on the client's own server. Demo to the client in the first week of December 2026 (Fri 4 Dec). Refactored weekly from client interviews.
> Sibling vault: the thesis version lives in the EasyConstruct wiki ([[02 Thesis vs Client Version]]).
> Visual version: **[[Orra-ERP Mind Map.canvas]]** (now includes the research-to-design correlation chain: 14 → 14 → 16 → 17 → 18/19, not just flat siblings)

## Notes
- [[01 Client and Goals]]
- [[02 Thesis vs Client Version]]
- [[03 Roles and Permissions]]
- [[04 Flows, Forms and Screens]]
- [[05 Documents and Confidentiality]]
- [[06 Client-Driven Changes]]
- [[07 Hosting and Infrastructure]]
- [[08 Open Questions]]
- [[09 Plan to December Demo]]
- [[10 Deliverables]]
- [[11 Assumptions Awaiting Confirmation]]
- [[12 Repo and Working Rules]]
- [[13 Google Drive Integration]]
- [[14 System Flowchart]]
- [[13 Security Testing (ARTEX Pentesting)]]
- [[14 Interview Integration Plan (11-11-26)]]
- [[15 Deploy Wiki to GitHub Pages]]
- [[16 Platform Benchmarking (Procore, Monday, Payroll)]]
- [[17 UI-UX Design Plan]]
- [[18 UI-UX Sample Images]]
- [[19 Design Revision Visual Templates]]
- [[20 Live Task Board]]
- [[21 Consolidated Business Process and UI-UX Refactoring Report]]
- [[22 Role Board Plan]]
- [[23 Code-Reconciliation (2026-12-02)]]

## Status at a glance (21 Nov 2026)
- Flowchart steps: **21** → 14 already built, 3 need a change, 4 new ([[04 Flows, Forms and Screens]])
- Roles: **11** proposed (10 thesis roles reshaped + DCO) across **20** modules; client confirms each cell ([[03 Roles and Permissions]])
- New requirement: Google Drive as the storage repository ([[13 Google Drive Integration]])
- Open interview questions: **27** (5 added from the Procore/Monday.com/payroll benchmarking pass and the UI-UX design brief), first six block the final flowchart and role matrix ([[08 Open Questions]])
- Deliverables due **Fri 27 Nov**, review **Sat 28 Nov** ([[09 Plan to December Demo]])
- Notes 16, 17 and 19 now cross-reference each other explicitly (see each note's "Correlation" section) and the Mind Map canvas draws the chain between them. 18 (your own vendor reference gallery) is still being assembled and sits alongside 19 rather than inside the chain yet.
- **[[21 Consolidated Business Process and UI-UX Refactoring Report]] (30 Nov 2026) is now the lead reference** — it reconciles the Procore/Autodesk/monday.com benchmark PDFs with 16-19, and its §19 addendum explains, with evidence, why every UI attempt so far (including WP7's shipped screens) has read as a refactor rather than a new design, and proposes two genuinely different navigation directions.
- **[[22 Role Board Plan]] (30 Nov 2026)** extends the Board-as-Home direction to all 10 real backend roles (grounded directly in `role-resources.ts`), folding Admin + HR into one interface group as a frontend-only change. Open decision: which branch to build it on (see note's §4).
- **[[23 Code-Reconciliation (2026-12-02)]] is now the lead reference for what's actually built.** The live `orra-erp` code repo has moved past several of this vault's planning-phase assumptions — 11 roles/DCO (actually 10, no DCO), the 24-type/3-level document register (actually a fixed 4-type deny-list), Google Drive integration (not built, blocked), and the navy/Inter UI direction (superseded by the shipped Board-as-Home/green theme). That note reconciles each item against the real code, and the Mind Map canvas below is colour-coded to match it (🟩 verified · 🟨 open/partial · 🟧 aspirational · 🟥 superseded).

## Map
```mermaid
mindmap
  root((Orra-ERP))
    Client and Goals
      Secure file management
      Legal documents
      Own server
      Weekly interviews
    Roles
      11 roles x 20 modules
      DCO new
      Roles as data
    Flows
      1 Lifecycle
      2 RFI / RFA
      3 Purchasing
      4 Attendance and payroll
      5 Document vault
    Documents
      24-type register
      3 confidentiality levels
      Restricted needs 2-step sign-in
    Hosting
      Cloudflare Pages
      Render API
      Neon DB + storage
      Client server option
    Plan
      27 Nov deliverables
      28 Nov review
      4 Dec demo
```
