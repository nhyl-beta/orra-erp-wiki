---
title: Overview
tags:
  - orra-erp
  - moc
  - home
aliases:
  - Home
  - MOC
  - Orra-ERP Map
  - Start Here
---

# Overview

> [!summary] What this wiki is
> **Orra ERP** is a cloud-based construction operations and management system built for Orra Construction Inc. (operating as ORRA, est. 1985). This wiki is the restructured, developer- and AI-agent-oriented knowledge base for the system: one page per topic, each labeled by evidence status, so nothing here is mistaken for an approved requirement or a verified feature just because it is written down. Restructured 4 Dec 2026 from 23 overlapping legacy pages plus two competing draft master documents — see [[15 Open Decisions and Confirmation Register]] §12.11 and the archive note at the bottom of this page for how that migration was done.

## What Orra ERP is
Orra ERP centralizes the operational information and workflows of a construction and architecture firm: which projects are active, what work is assigned to whom, which documents/approvals/issues need action, who currently owns the next step, and what is delayed or blocked. It is **not** a generic task board, a full accounting system, or a replacement for professional engineering, architectural, or management judgment — see [[09 Digital Literacy, Accessibility and Adoption]] and [[11 AI Assistance and Decision Support]] for the boundaries that follow from that.

**Business problem it addresses** (from the original client interviews): manual archived-file retrieval, paper-based worker/task scheduling, fragmented operational information, paper-heavy workflows, and unclear accountability/next-action visibility. **Status: Confirmed** (client-stated problem context).

## Scope and non-objectives
In scope: project-centered operations, technical/document workflows, procurement and basic finance, HR/attendance/payroll preparation (gross-pay/tracksheet level), role-based access, and AI-assisted decision support.
**Explicitly out of scope** unless a future decision changes it: full accounting/tax/statutory payroll, real-time government or supplier integrations, IoT site telemetry, and (per [[13 Technical Architecture, Hosting and Integrations]]) Google Drive as the file store. **Status: Confirmed scope boundary.**

## Two codebases — do not confuse them
There are two separate repositories and two separate products, and this wiki is only about the second one:
- **EasyConstruct** (thesis build) — `nhyl-beta/EasyConstruct` / `construction-system-easyconstruct`, academic capstone version.
- **Orra-ERP** (client build, this wiki) — `nhyl-beta/orra-erp`, local copy `C:\Users\nhylc\Dev\OrraERP\orra-erp`, due first week of December 2026.
See [[03 Business Foundation and Organizational Structure]] §1.1. Technical claims sourced from the thesis repo are marked as such throughout this wiki (notably in [[13 Technical Architecture, Hosting and Integrations]]) and must not be assumed true of Orra-ERP without checking the actual client repo.

## The main organizational roles
Owner, Admin, IT Designer, Project Manager, HR, Finance Manager, Architect, Engineer, Consultant, Site Personnel — **10 roles, verified in the shipped backend**, with no separate DCO or Super Admin role and Admin/HR **not** merged in the backend, despite earlier interview notes proposing otherwise. Full detail: [[07 Roles and Role-Based Experiences]].

## The five system layers
1. **User experience** — navigation, My Work, project views, forms, notifications, search ([[08 UI-UX Design and Navigation]]).
2. **Business operations** — project coordination, technical workflows, documents, workforce, procurement/finance ([[04 Construction Operations and Project Management]], [[05 Technical and Document Workflows]], [[06 Procurement, Finance and Workforce Operations]]).
3. **Workflow/accountability** — ownership, status, review, approval, audit history (same pages, plus [[12 Data Relationships, Security and Accountability]]).
4. **Intelligence/decision-support** — proposal validation, document analysis, impact awareness ([[11 AI Assistance and Decision Support]]).
5. **Trust/data foundation** — permissions, reliable records, revisions, security, traceability ([[12 Data Relationships, Security and Accountability]], [[13 Technical Architecture, Hosting and Integrations]]).

## Core development and governance principles
Business process before software convenience; project-centered information architecture; clear ownership and next action on every actionable record; separation of duties for sensitive approvals; progressive disclosure; field-friendly/mobile-capable workflows; AI as assistant, never authority; preserve existing functionality during refactoring; evidence-based development; and — the rule this whole restructuring exists to enforce — **distinguish a recommendation from an approved requirement.** Full governance rules: [[14 Implementation, Testing and Development Standards]].

## How to read the evidence labels used throughout this wiki
Every page uses these labels; they are not interchangeable:

| Label | Meaning |
|---|---|
| **Confirmed** | An established business decision (client-stated or explicitly approved) |
| **Verified in Code** | Checked against the actual current `orra-erp` implementation |
| **Recommended** | A design/workflow recommendation — not automatically approved |
| **Pending Confirmation** | Needs a decision from ORRA |
| **Blocked** | Cannot proceed until a dependency is resolved |
| **Historical / Deprecated** | An earlier proposal or superseded direction, kept for context only |

## Navigation — all pages and their pointer ranges
| Page | Covers | Pointers |
|---|---|---|
| [[01 Task View]] | Work-management experience: Portfolio/Operations/My Work boards | — |
| [[02 System Flowchart]] | Main system flow, construction lifecycle, individual workflow diagrams | — |
| [[03 Business Foundation and Organizational Structure]] | Product context, org structure, role responsibilities, separation of duties | 1.1–1.7 |
| [[04 Construction Operations and Project Management]] | Project lifecycle, scheduling, task management, site operations, closeout | 2.1–2.10 |
| [[05 Technical and Document Workflows]] | Documents, drawings, RFI, RFA, transmittals, technical approvals | 3.1–3.9 |
| [[06 Procurement, Finance and Workforce Operations]] | Procurement, finance, payroll, attendance, employees | 4.1–4.9 |
| [[07 Roles and Role-Based Experiences]] | Every role's purpose, permissions, workspace | 5.1–5.12 |
| [[08 UI-UX Design and Navigation]] | Layout, navigation, document register, approvals, search, forms | 6.1–6.12 |
| [[09 Digital Literacy, Accessibility and Adoption]] | Plain language, guided workflows, accessibility, adoption | 7.1–7.8 |
| [[10 Industry Benchmarking and Design References]] | Procore, Autodesk Construction Cloud, monday.com | 8.1–8.5 |
| [[11 AI Assistance and Decision Support]] | AI capabilities, grounding, authority boundaries | 9.1–9.9 |
| [[12 Data Relationships, Security and Accountability]] | Record relationships, statuses, authorization, data integrity | 10.1–10.10 |
| [[13 Technical Architecture, Hosting and Integrations]] | Frontend/backend architecture, hosting, storage, integrations | — |
| [[14 Implementation, Testing and Development Standards]] | Priorities, acceptance criteria, agent rules, change management | 11.1–11.10 |
| [[15 Open Decisions and Confirmation Register]] | Every unresolved business decision, one register | 12.1–12.11 |
| [[16 Glossary and Terminology]] | All acronyms and terms | — |

## Where the old material went
The previous 23 numbered pages and the two earlier draft master documents (`00 Overview.md`'s prior narrative-only version and `ORRA-ERP-MASTER-SOURCE-OF-TRUTH.md`) are preserved in full, unmodified, at `archive/legacy-wiki-content/` at the repository root — outside the published Quartz `content/` directory. See [[15 Open Decisions and Confirmation Register]] for the disposition of every item that was still open at migration time.
