---
title: 06 Procurement, Finance and Workforce Operations
tags:
  - orra-erp
  - procurement
  - finance
  - hr
  - payroll
aliases:
  - Procurement and Finance
  - Workforce Operations
---

# Procurement, Finance and Workforce Operations
Up: [[00 Overview]]

Pointer coverage: **4.1–4.9**

## Purpose and scope
How a project's material/service needs connect to procurement, how Finance reviews money-related records, and how HR/attendance/payroll work together — including where the scope is deliberately limited.

## 4.1 Procurement workflow — **Recommended**
`Purchase Request → PM endorsement → Finance approval → Purchase Order → Delivery/receipt → Related project/task/cost record`. A rejected Purchase Request is **final** — it cannot be revised, only re-created. The person who receives a delivery can never be the person who created the PR (separation of duties — Confirmed). Real-time supplier integration is explicitly **out of scope**.

## 4.2 Construction lifecycle and procurement relationship — **Recommended**
Procurement activity (purchase requests, budget changes, change orders) runs alongside the construction lifecycle rather than gating it outright; a project's procurement must be **settled** (all PRs/orders paid or completed) before closeout — see [[04 Construction Operations and Project Management]] §2.9.

## 4.3 Finance responsibilities — **Recommended**, scope **Confirmed limited**
Finance reviews budget availability, approves/rejects purchase requests and purchase orders above any set limit, and reviews payroll batches after HR preparation. Finance must **not** be assumed to include advanced accounting, tax computation, or government-integration capability — that is explicitly out of scope (see [[00 Overview]] "Scope and non-objectives").

## 4.4 Payroll workflow — **Recommended / Verified Implementation (unconfirmed repo)**
HR prepares a payroll batch → submitted for Finance review → Finance Manager approves or rejects → HR Manager performs the subsequent checkpoint after approval. A historical checkpoint reported this as implemented, referencing `/api/finance/payroll-review` and migration `0011_reconcile_payroll_batches.sql` — but those references trace to the **thesis** repository, not confirmed re-verified against `orra-erp`. **Critical rule (Confirmed):** HR's preparation step must never silently count as Finance's approval — they are separate events with separate audit trails. Exact gross-pay formulas, tracksheet policy, cutoff rules, and exception handling: **Pending Confirmation** (payroll deductions are currently placeholders).

## 4.5 Attendance management — **Recommended**
Clock-in at office or site; outside-geofence clock-ins are **flagged, not blocked** (a confirmed client-driven decision from the interviews). HR reviews exceptions — missing punches, duplicate records, out-of-geofence submissions — before the attendance record is included in a payroll cutoff.

## 4.6 Employee management — **Recommended**, drawn from the 11 Nov interview (Historical/Pending)
Proposed employee-record elements: employee #, hire date, role, department (addable/removable field), 201-file document set (IDs, legal/employment docs, COC from past company, NBI clearance, health cert, training certs — attached per employee, not per project), auto-flagging of missing/expired documents, a distinct Consultant record type (visit-based, tracks professional-license expiry), and a resignation/offboarding flow (active → inactive → archived → auto-delete after a configurable hold period, ORRA suggested ~2 months). **None of this is confirmed built** — it is the 11 Nov interview's solidified build list, status Pending Confirmation unless independently verified in the current schema.

## 4.7 Payroll scope and limitations — **Confirmed boundary**
In scope: gross pay, tracksheet-related data, gross labor, gross tracker/reporting, and the review/approval workflow above. **Not** in scope: full general ledger/accounting, tax computation, statutory deductions, comprehensive government payroll processing, or real-time government integration. Leave Management specifically was **not confirmed as part of the current backend scope** — do not implement leave tables or workflows without approval.

## 4.8 Financial controls — **Confirmed principle**
Distinguish, as separate and auditable steps: requesting a purchase, endorsing its operational necessity, approving its financial availability, issuing the purchase order, receiving the goods, and recording the financial transaction. The system must not let one user hold all of these responsibilities by convenience.

## 4.9 Workforce allocation — **Recommended**
Project staffing (which employees are assigned to which project) is an organizational record, not duplicated per project; post-completion visibility rules (who keeps access to a completed project) are **Pending Confirmation** — see [[15 Open Decisions and Confirmation Register]] §12.8.

## Pending decisions
Payroll rules, leave management, employee 201-file build-out, post-completion access — [[15 Open Decisions and Confirmation Register]] §12.2, §12.3, §12.8.

## Related pages and sources
[[07 Roles and Role-Based Experiences]] (Finance Manager, HR) · [[13 Technical Architecture, Hosting and Integrations]] · [[15 Open Decisions and Confirmation Register]]
