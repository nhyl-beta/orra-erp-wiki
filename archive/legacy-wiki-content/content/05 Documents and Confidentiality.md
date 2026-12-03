---
tags: [orra-erp, documents, vault]
---
# Documents and Confidentiality
Up: [[00 Overview]]

> [!danger] Superseded by the shipped code on the confidentiality model. This note's 24-type register and 3-level confidentiality scheme were a pre-interview proposal; the backend shipped something much simpler. See "What actually shipped" below and [[23 Code-Reconciliation (2026-12-02)]]#2.

## What actually shipped
- **No labelled confidentiality field exists at all** — not Internal/Confidential/Restricted, not any other scheme. There is no document-type register with 24 types in the running system.
- Instead there is a **fixed 4-type deny-list**: NOA (Notice of Award), Contract, NTP (Notice to Proceed), and restricted-legal documents are blocked for Consultant, Engineer and Site Personnel. Every other role and document combination is allowed by default.
- **Two-step sign-in for Restricted files was never built** — there is no "Restricted" concept to attach it to.
- Encryption-before-upload (described in the original Google Drive proposal) was never built; there is no Google Drive integration at all — see [[13 Google Drive Integration]].
- Adding real confidentiality labels, a document-type register, or per-document access grants is an **open decision (DEC-02** in the repo's decision register**)** — it would need a data-model proposal and migration, which has not been approved.
- One confirmed gap, tracked as **DEC-13**, remains open — detail intentionally not published here; see [[15 Open Decisions and Confirmation Register]] and the code repository's own restricted security documentation.
- Consultants, specifically, see only their assigned projects and whatever document categories they're approved for, and never confidential contracts, NOA, NTP, or restricted-legal documents — this is a fixed rule (see the repo's `CLAUDE.md`), not something configurable through a confidentiality level.

## Original proposal (pre-interview — historical, not built as described)

### Form codes used across the flows
> [!note] Code meanings are inferred from the flow step each code sits on (see the sample-documents deliverable for the originally proposed register — not an implemented register).

| Code | Document |
|---|---|
| PRP | Proposal |
| NOA | Notice of Award |
| CTR | Contract |
| BLP | Blueprint / plan set |
| TOD | Turnover document |
| CAF | Client acceptance form |
| TRN | Transmittal |
| RFI / RFA | Request for Information / Approval |
| CO | Change order |
| PR / PO | Purchase request / purchase order |
| DR | Delivery receipt |
| BCR | Budget change request |
| DSR | Daily site report |
| WPR | PM weekly progress report |
| PBR | Progress billing |
| FIR | Final inspection report |
| COC | Certificate of completion |
| DTR | Daily time record (attendance) |
| PAY | Payroll |
| DAR | Document access request |

The sample-documents deliverable proposed a **24-type register**, a numbering and confidentiality standard, and 15 filled sample forms (RFI, RFA, TRN, PR, PO, DR, DSR, DTR, PAY, BCR, CO, WPR, PBR, FIR, DAR). None of this register was implemented as a backend data model. See [[10 Deliverables]].

### Confidentiality levels (proposed, never built)
Three levels were proposed: **Internal**, **Confidential**, **Restricted**, with contracts and payroll as Restricted, grant-based access (G in the old matrix), server-side encryption for Restricted files on Drive, two-step sign-in for Restricted, and a second-approver rule for purge/legal hold/retention. **None of this shipped** — see "What actually shipped" above. See [[03 Roles and Permissions]].

### Vault behaviour (status unconfirmed this pass)
- Editable document types; file integrity check on upload; versioned uploads — not independently re-verified against the current code this pass; cross-check against the API's documents module before relying on these claims.
- Download and project-edit actions were proposed to be written to the audit trail.
- Still open: who may delete or download legal and CAD files, retention periods ([[08 Open Questions]], questions 7–8) — these remain genuinely undecided, not resolved by what shipped.
