---
title: Business Foundation and Organizational Structure
tags:
  - orra-erp
  - business-foundation
  - organization
aliases:
  - Business Foundation
  - Client and Goals
  - Thesis vs Client Version
---

# Business Foundation and Organizational Structure
Up: [[00 Overview]]

Pointer coverage: **1.1–1.7**

## Purpose and scope
Establishes what Orra ERP is for, who ORRA is, and how company administration relates to project execution. Feeds every other page — role detail lives in [[07 Roles and Role-Based Experiences]], workflow detail in [[04 Construction Operations and Project Management]].

## 1.1 Product and business context — **Confirmed**
Orra ERP is a cloud-based construction operations and management system for **Orra Construction Inc.** (Oscar R. Ruivivar & Associates, est. 1985, ~40 years operating history). It replaces manual archived-file retrieval, paper-based worker/task scheduling, fragmented operational information, and paper-heavy workflows with one centralized, project-centered system — a **secured file management system able to hold legal documents**, run optionally on the client's own server, with a safe way to build a fresh, empty database there.

**Two codebases exist and must never be mixed:**
| | Thesis: EasyConstruct | Client: Orra-ERP (this wiki) |
|---|---|---|
| Repo | `nhyl-beta/EasyConstruct` / `construction-system-easyconstruct` (`thesis-final` + staging/test) | `nhyl-beta/orra-erp`, local `C:\Users\nhylc\Dev\OrraERP\orra-erp` |
| Purpose | Capstone submission, fixed 10 role modules | Real use at ORRA; roles driven by interviews, not fixed |
| Hosting | Cloudflare Pages + Render + Neon + Filebase | Cloudflare Pages + Render + Neon, with an own-server option |

For now `thesis-final` is the historical starting point for the client repo, but the two diverge as ORRA's own requirements are confirmed — see [[13 Technical Architecture, Hosting and Integrations]] for why technical claims sourced from the thesis repo must be re-verified before being treated as Orra-ERP fact.

## 1.2 Organizational structure — **Confirmed / Recommended mix**
Management establishes authority and commercial direction; Project Managers coordinate projects; Architects and Engineers prepare/review/resolve technical matters; Consultants provide specialist review; Site Personnel execute physical work; HR manages the workforce; Finance controls financial transactions; IT (Admin) maintains the system and its access; administrative personnel maintain company records. See [[07 Roles and Role-Based Experiences]] for the full, current 10-role list.

## 1.3 Role responsibilities — summary (full detail: [[07 Roles and Role-Based Experiences]])
Each role's primary responsibility, typical records, and realistic day-to-day workflow are documented per-role on page 07. This page covers only the organizing principles that apply across all roles.

## 1.4 Role-based access and accountability — **Confirmed principle**
Authorization must be enforced **server-side**, never only by hiding UI elements — backend authorization is authoritative, and hiding something in the frontend is never a substitute (`CLAUDE.md` §B). Project membership and record assignment may further restrict access beyond role alone. Read, create, edit, submit, review, approve, reject, return, assign, close, and administer are distinct permissions, not one generic "access" flag.

## 1.5 Company-wide operational visibility — **Recommended**
The Owner and Admin need company-wide exception visibility (delayed projects, financial alerts, pending high-level decisions) without being shown every routine task update — dashboards should surface exceptions, not noise. See [[07 Roles and Role-Based Experiences]] §5.1, §5.11.

## 1.6 Separation of duties — **Confirmed, where stated; Recommended elsewhere**
Confirmed rules that hold regardless of role-matrix detail:
- Nobody approves their own request.
- The person who receives a delivery cannot be the one who issued its purchase order.
- Every view, download, and change of consequence is logged.

Recommended separation-of-duties examples (not yet independently verified against the live permission code this pass):
- **Purchasing chain**: requesting → PM endorsement → Finance approval → PO issuance → delivery receipt → payment, each a distinct actor.
- **Payroll chain**: HR prepares → Finance approves/rejects → HR Manager checkpoint — HR preparation must never silently count as Finance approval.

## 1.7 Construction lifecycle workflow — summary (full detail: [[02 System Flowchart]], [[04 Construction Operations and Project Management]])
Conceptual stages: initiation/award → design coordination → pre-construction readiness → construction execution → technical coordination/change management → monitoring/reporting → closeout/handover. This is a **Recommended conceptual lifecycle**, deliberately kept separate from any application-specific database status enum — see [[02 System Flowchart]] for why the vault's former gate-code diagram (P1–P5, D1–D3, etc.) was retired as thesis-sourced and historical.

## Pending decisions
- Whether PM is a standalone system role or a project-level responsibility — [[15 Open Decisions and Confirmation Register]] §12.11.
- Exact final project-lifecycle status transitions — §12.4 of the same register.

## Related pages and sources
[[07 Roles and Role-Based Experiences]] · [[04 Construction Operations and Project Management]] · [[13 Technical Architecture, Hosting and Integrations]] · [[15 Open Decisions and Confirmation Register]]
