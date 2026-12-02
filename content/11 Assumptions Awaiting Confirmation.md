---
tags: [orra-erp, assumptions]
---
# Assumptions Awaiting Confirmation
Up: [[00 Start Here]]

> [!warning] Each assumption below is now annotated with its actual status against the shipped code, where known. See [[23 Code-Reconciliation (2026-12-02)]] for the fuller write-up.

1. **Project Management is a service on the Construction type**, not a separate project type. — *Status unconfirmed this pass; not independently re-checked against the current project-lifecycle code.*
2. **A DCO role exists** (separate from Admin and Site Personnel). — **❌ Contradicted.** The shipped backend has 10 fixed roles and no DCO. See [[03 Roles and Permissions]].
3. **PM-only approvals** for materials and RFIs; Admin may override with a written reason. — *Broadly consistent with the shipped business-process inventory (P5 purchasing, P6 RFI/RFA in `refactor-notes/wp7-23-d1-business-process-inventory.md`); the "Admin override with written reason" detail is not independently re-verified this pass.*
4. **Outside-geofence clock-ins are flagged, not blocked.** — *Not independently re-verified this pass; check the attendance module before relying on this.*
5. **Three confidentiality levels** (Internal, Confidential, Restricted); contracts and payroll are Restricted. — **❌ Contradicted.** No labelled confidentiality field exists; the shipped model is a fixed 4-type deny-list (NOA, Contract, NTP, restricted-legal). See [[05 Documents and Confidentiality]].
6. Office clock-in as one button (new, if ORRA confirms). — *Status unknown; not addressed by anything reconciled this pass.*
7. Payroll deductions are placeholders until ORRA confirms the rules. — *Still open — no evidence this has been confirmed or built out further.*
8. **Google Drive is the file repository**: ORRA has a dedicated 1 TB plan on a single Google account; Orra-ERP uploads as that account (OAuth), encrypts Restricted files, and is the only normal way in ([[13 Google Drive Integration]]). — **❌ Contradicted.** No Google Drive integration exists in the codebase (no OAuth adapter, no `gdrive:` storage type, no Picker import). File storage is Filebase (S3-compatible), not Drive. Drive linking is explicitly blocked by the repo's own `CLAUDE.md` until outstanding security issues are resolved and ORRA approves a policy. See [[13 Google Drive Integration]].

Each maps to a question in [[08 Open Questions]]; several of those questions are now answered by what shipped even where the Answer column there is blank — see [[23 Code-Reconciliation (2026-12-02)]].
