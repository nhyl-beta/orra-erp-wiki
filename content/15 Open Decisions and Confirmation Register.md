---
title: 15 Open Decisions and Confirmation Register
tags:
  - orra-erp
  - open-decisions
  - register
aliases:
  - Open Questions
  - Assumptions Awaiting Confirmation
  - Client-Driven Changes
---

# Open Decisions and Confirmation Register
Up: [[00 Overview]]

Pointer coverage: **12.1–12.11**

> [!summary] What this page is
> The **single consolidated register** for every unresolved business decision across this wiki — merged from the old "08 Open Questions" (27 items), "11 Assumptions Awaiting Confirmation" (8 items), "06 Client-Driven Changes," and the master-document open-decisions register, with duplicates removed. Nothing here is decided by this restructuring; each row states where things stood at migration time (4 Dec 2026) and what would resolve it. Items that were already definitively answered by what shipped are marked resolved below, with the evidence, rather than left open.

Each entry: **ID · Subject · Current position · Evidence/source · Status · Affected modules · Next action.** Decision-maker is ORRA (client) unless noted otherwise.

## 12.1 Google Drive integration
| ID | Subject | Current position | Evidence | Status | Next action |
|---|---|---|---|---|---|
| DEC-01 | Google Drive as file store | Proposed (single-account OAuth, 1–2 TB plan) in interviews; **never built**. Storage shipped as Filebase instead. | [[13 Technical Architecture, Hosting and Integrations]] | **Blocked** | ORRA to confirm whether Drive is still wanted at all, given Filebase already ships; if yes, needs a security-issue resolution + ORRA policy approval first (`CLAUDE.md` rule) |
| — | Old Q15–17, 20–21 | 2TB single account vs. Workspace; import scope; post-go-live direct Drive access; upload model (OAuth vs. manual paste); legacy-server migration cutoff | old "08 Open Questions" page (retired; original preserved in `archive/legacy-wiki-content/content/`) | **Pending Confirmation** | Re-ask only if DEC-01 is revived |

## 12.2 Payroll rules
| ID | Subject | Current position | Evidence | Status | Next action |
|---|---|---|---|---|---|
| DEC-03 | Gross-pay formulas, deductions, cutoffs | SSS/PhilHealth/Pag-IBIG/tax/overtime rules and company-specific deductions not confirmed; current deductions are placeholders | [[06 Procurement, Finance and Workforce Operations]] §4.4; old Q11 | **Pending Confirmation** | ORRA to supply actual payroll rules and cutoff/pay dates |
| DEC-04 | Payroll as a budget-ledger line | Should an approved payroll batch post as a labor-cost line against project budget, or stay standalone? | Old Q24 | **Pending Confirmation** | ORRA decision needed |

## 12.3 Leave management
| ID | Subject | Current position | Evidence | Status | Next action |
|---|---|---|---|---|---|
| DEC-05 | Leave Management | **Not confirmed as part of current backend scope.** Do not implement without approval. | Master consolidated draft (archived) | **Not In Scope** unless approved | ORRA to confirm whether leave tracking is wanted at all |

## 12.4 Project lifecycle transitions
| ID | Subject | Current position | Evidence | Status | Next action |
|---|---|---|---|---|---|
| DEC-06 | Final lifecycle statuses | Statuses are fixed: Proposal, Design, Pre-Construction, Construction, Closeout, Completed, Archived, On Hold, Cancelled (names fixed; On Hold live; Completed and Archived separate) — **Confirmed**. Exact gate/transition rules per status: unverified this pass. | `CLAUDE.md` §F | **Confirmed (names) / Pending (gates)** | Re-verify gate logic against current `orra-erp` schema, not the retired thesis gate codes ([[02 System Flowchart]]) |
| DEC-07 | NOA/NTP/COC as tracked fields | Start date = day after NTP date, never guessed — **Confirmed** rule. The fields themselves need a data-model proposal first. | `CLAUDE.md` §F | **Confirmed rule / Pending schema** | Data-model proposal before building the fields |

## 12.5 Government project workflows
| ID | Subject | Current position | Evidence | Status | Next action |
|---|---|---|---|---|---|
| DEC-08 | Government vs. private project steps | First/last steps and owner-side signatory for a government job not confirmed | Old Q2 | **Pending Confirmation** | ORRA to walk through a real government project example |
| DEC-09 | Pre-award bidding stage | Does ORRA ever need a pre-award bidding/tender stage before Proposal, or does it always arrive as already-selected contractor? | Old Q23 | **Pending Confirmation** | ORRA to confirm |

## 12.6 Document retention
| ID | Subject | Current position | Evidence | Status | Next action |
|---|---|---|---|---|---|
| DEC-02 | Confidentiality labels / document-type register | Shipped as a fixed 4-type deny-list, not the proposed 24-type register / 3-level confidentiality scheme | [[05 Technical and Document Workflows]] §3.1 | **Pending Confirmation** (would need a data-model proposal + migration) | ORRA to confirm whether richer confidentiality labeling is actually needed |
| DEC-10 | Retention periods, who may delete/download legal & CAD files | Not established | Old Q7, Q8 | **Pending Confirmation** | ORRA to confirm |
| DEC-13 | Document-upload authorization gap | An open authorization gap on one document route is tracked internally. **Detail intentionally not published on this wiki** — see [[12 Data Relationships, Security and Accountability]]. | Repository's own restricted security documentation | **Blocked (dev task)** | Fix is a straightforward dev task once prioritized; no ORRA decision needed, just scheduling |

## 12.7 DCO responsibilities
| ID | Subject | Current position | Evidence | Status | Next action |
|---|---|---|---|---|---|
| DEC-11 | DCO role | Proposed as a new role in interviews; **the shipped backend has no DCO role** — not established as separate from Admin/Site Personnel duties. | [[07 Roles and Role-Based Experiences]] §5.2; old Q5 | **Not Established** | ORRA to confirm whether DCO work is a duty folded into an existing role, or genuinely needs a new role (which would be a scope change) |
| DEC-12 | Admin + HR merge | Interview notes (11 Nov) state this was "confirmed merged." **The shipped backend keeps Admin and HR as two separate roles.** This is a direct, unresolved conflict between stated interview outcome and actual code. | [[07 Roles and Role-Based Experiences]] §5.5; old Q27, old "06 Client-Driven Changes" | **Conflicting — flagged, not resolved** | Per the conflict-handling rule ([[14 Implementation, Testing and Development Standards]] §11.10): do not silently pick a side. Ask ORRA/the dev team directly which is current — the stated interview decision or the shipped code — before building anything that assumes either |

## 12.8 Consultant access
| ID | Subject | Current position | Evidence | Status | Next action |
|---|---|---|---|---|---|
| DEC-14 | Consultant post-completion access | Does access drop to zero at project completion, or keep read-only access to past TOR/plans? | Old Q19 | **Pending Confirmation** | ORRA to confirm |
| DEC-15 | Architect library isolation | Ever shared between Architects (e.g. senior reviewing junior), or always absolute? | 11 Nov interview | **Pending Confirmation** | ORRA to confirm |

## 12.9 Project closeout
| ID | Subject | Current position | Evidence | Status | Next action |
|---|---|---|---|---|---|
| DEC-16 | Closeout checklist and waiver policy | Recommended but final requirements unconfirmed; the one hard rule already Confirmed is that Completed ≠ all related records auto-closed | [[04 Construction Operations and Project Management]] §2.9 | **Pending Confirmation** | ORRA to confirm the actual mandatory closeout items |
| DEC-17 | Completed → Archived transition trigger | Manual flag, or does it require a formal step (e.g. COC attached first)? | Old 11 Nov interview Q11 | **Pending Confirmation** | ORRA to confirm |

## 12.10 Advanced finance
| ID | Subject | Current position | Evidence | Status | Next action |
|---|---|---|---|---|---|
| DEC-18 | Finance scope beyond gross-pay/tracksheet | Full accounting, tax computation, statutory deductions, government/supplier integration are **explicitly out of current scope** | [[00 Overview]], [[06 Procurement, Finance and Workforce Operations]] §4.7 | **Not In Scope** unless approved | Any expansion needs explicit scope approval first |
| DEC-19 | Finance's actual day-to-day scope | Old Q27 flagged Finance's scope as "too broad" per interview, with day-to-day duties beyond PR/PO/payroll approval still undefined | Old Q27 | **Pending Confirmation** | ORRA/dev team to define concretely |

## 12.11 Workflow gates and remaining migration-time items
| ID | Subject | Current position | Evidence | Status | Next action |
|---|---|---|---|---|---|
| DEC-20 | Lifecycle gates: hard vs. conditional | Should built mandatory gates (consultant required, site coordinates required, etc.) loosen to conditional, or stay hard gates? | Old Q26 | **Pending Confirmation** | Scope decision, not a clarification — needs explicit ORRA sign-off |
| DEC-21 | PM as a distinct system role | Compare actual role enum/assignments against the approved org chart | Master consolidated draft | **Pending Verification** | Re-check against current `orra-erp` role enum |
| DEC-22 | RFI/RFA exact lifecycle, numbering, deadlines | Terminology and process not independently confirmed against ORRA's own documentation | [[05 Technical and Document Workflows]] §3.4–3.5 | **Pending Confirmation** | ORRA to supply actual process documents if they exist |
| DEC-23 | Notification channels/digests | In-app/email/push channels, urgency, and preferences undefined | Master consolidated draft | **Pending Confirmation** | Product decision, low urgency |
| DEC-24 | Offline field support | Future recommendation only; not implemented | Master consolidated draft | **Future Recommendation** | Revisit after core workflows are stable |
| DEC-25 | Wiki/documentation structure itself | This restructuring (4 Dec 2026) replaced 23 overlapping pages and two competing draft master documents with the 17-page structure this register is part of | This page and [[00 Overview]] | **Resolved by this restructuring** | Keep future edits inside the new structure; do not recreate a third competing master document |

## Resolved items (previously open, now answered by what shipped)
| Old question | Resolution | Evidence |
|---|---|---|
| Old Q4, Q5 (role names, DCO) | 10 fixed roles shipped; no DCO added | [[07 Roles and Role-Based Experiences]] |
| "Roles as database rows" (old role-matrix proposal) | Did not ship; permissions are code-level checks | [[07 Roles and Role-Based Experiences]] §5.12 |
| Document confidentiality model | Shipped as a 4-type deny-list, not the 3-level/24-type proposal | [[05 Technical and Document Workflows]] §3.1 |
| Google Drive as storage | Did not ship; Filebase is the actual store | [[13 Technical Architecture, Hosting and Integrations]] |

## Related pages and sources
Every page in this wiki references back to this register for its own open items. This register itself should be read before starting any new `orra-erp` development task, per [[14 Implementation, Testing and Development Standards]] §11.9.
