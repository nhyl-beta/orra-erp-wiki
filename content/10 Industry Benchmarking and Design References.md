---
title: 10 Industry Benchmarking and Design References
tags:
  - orra-erp
  - benchmarking
  - procore
  - monday
  - autodesk
aliases:
  - Platform Benchmarking
  - Procore Monday Payroll
  - Reference Systems
---

# Industry Benchmarking and Design References
Up: [[00 Overview]]

Pointer coverage: **8.1–8.5**

## Purpose and scope
What Orra-ERP should learn from three reference platforms — and, just as importantly, what it should **not** copy wholesale. All content on this page is **Recommended** design reference, never a source of ORRA business policy.

## 8.1 Procore
**Useful interaction pattern:** construction operations accountability — field workflows, RFIs, submittals, issues, and project coordination, with a clear sense of who currently owns the next step.
**Business problem it addresses:** fragmented operational information and unclear accountability — directly matches ORRA's own stated pain points (see [[00 Overview]]).
**Orra adaptation:** the "Ball in Court" pattern ([[01 Task View]] §E, [[08 UI-UX Design and Navigation]] §6.6) and the RFI/RFA workflow structure ([[05 Technical and Document Workflows]] §3.4–3.5).
**What should not be copied:** Procore's full module breadth and its own confidentiality/contract model — ORRA's actual document model is the much simpler deny-list in [[05 Technical and Document Workflows]] §3.1, not Procore's.
**Implemented or recommended:** reference/recommendation only.

## 8.2 Autodesk Construction Cloud
**Useful interaction pattern:** technical document/drawing management — revisions, markups, design/construction coordination.
**Business problem it addresses:** manual archived-file retrieval and unclear drawing authority (which revision is actually current).
**Orra adaptation:** the document-register fields and current-vs-superseded revision discipline in [[05 Technical and Document Workflows]] §3.2–3.3.
**What should not be copied:** Autodesk's full CAD/BIM coordination surface — out of scope for Orra-ERP's stated objectives.
**Implemented or recommended:** reference/recommendation only.

## 8.3 monday.com
**Useful interaction pattern:** approachable work management — boards, lists, task ownership, status visibility, configurable views.
**Business problem it addresses:** the UI's accessibility for employees with varying digital confidence (see [[09 Digital Literacy, Accessibility and Adoption]]).
**Orra adaptation:** the My Work List/Board pattern in [[01 Task View]] §B — same underlying filtered records reused across views, never a second parallel task dataset.
**What should not be copied:** monday.com's fully generic, configurable-board-for-anything model — Orra-ERP's boards are **purpose-built** around construction records (projects, RFIs, issues), not a blank-slate work-management tool.
**Implemented or recommended:** the List/Board toggle was reported as implemented in a historical checkpoint (see [[01 Task View]] §B) — unverified against the current `orra-erp` branch in this pass.

## 8.4 Comparative design principles
The recommended direction combines Procore-like operational accountability, Autodesk-like document/revision discipline, and monday-like accessible task visualization — layered with ORRA's own specific roles, scope, and business rules. None of the three platforms is a source of ORRA business policy; they inform interaction patterns only.

## 8.5 Orra-specific UI/UX direction
The current, shipped direction is **Board-as-Home** (three information levels, operational-green theme, Space Grotesk) — see [[08 UI-UX Design and Navigation]] §6.1. This supersedes an earlier navy/Inter direction that drew more heavily and literally on these three platforms' individual visual languages; that earlier direction is archived, not current.

## Related pages and sources
[[08 UI-UX Design and Navigation]] · [[01 Task View]] · [[05 Technical and Document Workflows]]

Deeper platform-by-platform notes from the original benchmarking pass are preserved in the archive (`archive/legacy-wiki-content/content/16 Platform Benchmarking (Procore, Monday, Payroll).md`) for anyone who wants the full original detail; this page distills the parts that actually inform current Orra-ERP decisions.
