---
title: 05 Technical and Document Workflows
tags:
  - orra-erp
  - documents
  - rfi
  - rfa
aliases:
  - Documents and Confidentiality
  - Document Vault
---

# Technical and Document Workflows
Up: [[00 Overview]]

Pointer coverage: **3.1–3.9**

## Purpose and scope
Everything about how documents, drawings, RFIs, RFAs, and transmittals actually move through the system — and, critically, where the earlier interview-stage proposals diverge from what the backend actually ships.

## 3.1 Document management — **Verified in Code vs. Historical/Recommended**
**What actually shipped (Verified in Code):**
- No labelled confidentiality field exists. There is a **fixed 4-type deny-list** — NOA, Contract, NTP, and restricted-legal documents — blocked for Consultant, Engineer, and Site Personnel. Every other role/document combination is allowed by default.
- `stored_files` tracks SHA-256 and size for integrity checks, verified on upload and download.
- A known authorization gap on one document-upload endpoint is tracked internally (DEC-13) and is **not detailed here** — see the note on security findings under [[15 Open Decisions and Confirmation Register]] §12.6 and keep exploit-level detail in the code repository's own restricted security documentation, not in this published wiki.

**What was proposed and never built (Historical):**
- A **24-type document register** with a numbering and confidentiality standard, and 15 filled sample forms.
- **Three confidentiality levels** (Internal, Confidential, Restricted), with Restricted requiring two-step sign-in and server-side encryption before upload to a planned Drive store.
- A **"Mother Library"** — a master template store (door/window/cabinet/wall/ceiling CAD/DWG/RVT details) that architects copy-and-modify from per project, never duplicate-stored. Proposed in the 11 Nov interview; status **Pending Confirmation**, not built.
- A general "Document Vault" with its own access-request/purge/legal-hold flow, distinct from plain file storage.

Adding real confidentiality labels or a document-type register is an **open decision (DEC-02)** needing a data-model proposal and migration — not yet approved. See [[15 Open Decisions and Confirmation Register]] §12.6.

## 3.2 Drawing management — **Recommended**
Drawing/document register fields (recommended minimum): number, title, project, document type, discipline, revision, status, preparer/owner, reviewer/approver, review date, last updated, related records. The system must clearly distinguish current vs. superseded revisions and never present a draft/superseded revision as authoritative.

## 3.3 Document revision management — **Recommended**
A drawing's state should distinguish: Draft → Submitted → Under review → Returned for revision → Approved → Issued for construction (where applicable) → Superseded. The exact status set must be aligned with ORRA's actual document-control procedure before being hardcoded — **Pending Confirmation**.

## 3.4 RFI workflow — **Recommended** (see [[02 System Flowchart]] §C3 for the diagram)
RFI (Request for Information): a formal mechanism for requesting clarification when information is unclear, missing, or conflicting. Answered with free text; no approve/reject outcome. Recommended minimum fields: number, project, subject, question/context, related drawing/document + revision, attachments, initiator/date, assigned recipient, due date (if policy defines one), response + history. Exact numbering convention, contractual deadlines, and response authority: **Pending Confirmation**.

## 3.5 RFA/submittal workflow — **Recommended** (see [[02 System Flowchart]] §C4)
RFA (Request for Approval): needs a formal decision — **approved**, **approved as noted**, or **rejected**. A "returned document" is a separate paper-trail record of when the physical/hard-copy document came back from the contractor's staff after a decision — not itself a rejection. Each submission/revision and its decision history must be preserved; an earlier submission is never overwritten.

## 3.6 Technical review responsibilities — see [[07 Roles and Role-Based Experiences]]
Architect and Engineer prepare/review technical submissions within assigned discipline; Consultant provides specialist review scoped to their assigned project; PM coordinates and monitors response timing. Full per-role detail on page 07.

## 3.7 Document transmittals — **Recommended**
A transmittal is a formal cover record for sending a set of documents to named recipients, tracked separately from RFI/RFA, with its own create → issue → acknowledge cycle.

## 3.8 Document relationships — **Recommended**
A Document belongs to a project and may have multiple Revisions; an RFI/RFA may reference documents, revisions, issues, and responses; a Transmittal references the documents it carries. See [[12 Data Relationships, Security and Accountability]] §10.4 for the full conceptual map.

## 3.9 Technical approvals — **Recommended**
Approve / reject / return-for-revision / request-clarification should be the only available actions, and only where the actual workflow supports them. A return or rejection should capture a reason when policy requires it; the next responsible person and full decision history must always be visible. AI must never independently approve a drawing or certify engineering/architectural compliance — see [[11 AI Assistance and Decision Support]] §9.8.

## Pending decisions
Document retention policy, who may delete/download legal and CAD files, DEC-02 (confidentiality labels), DEC-13 (an open authorization gap, detail kept out of this public page) — all tracked in [[15 Open Decisions and Confirmation Register]] §12.6.

## Related pages and sources
[[02 System Flowchart]] · [[15 Open Decisions and Confirmation Register]] · [[13 Technical Architecture, Hosting and Integrations]] (storage is Filebase, not the proposed Google Drive — see §12.1 of the register)
