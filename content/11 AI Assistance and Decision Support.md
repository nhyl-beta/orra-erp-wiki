---
title: 11 AI Assistance and Decision Support
tags:
  - orra-erp
  - ai
  - decision-support
aliases:
  - AI and Decision Support
---

# AI Assistance and Decision Support
Up: [[00 Overview]]

Pointer coverage: **9.1–9.9**

## Purpose and scope
How AI is intended to help Orra-ERP's users — and the hard boundaries on what it must never do on its own. Every capability below is **Recommended / discussed**, not confirmed as built, unless stated otherwise.

## 9.1 AI-driven proposal validation — Recommended
Checking a submitted proposal, PR, or document against the records it references before a human reviews it, to surface missing information early.

## 9.2 Requirement generation — Recommended
Drafting requirement text, checklists, or acceptance criteria from a described need — always as a draft for human review, never as an approved requirement in itself.

## 9.3 Workflow automation / assistance — Recommended
Suggesting the next step in a workflow (who should act, what's missing) without taking the action itself.

## 9.4 Issue-resolution assistance — Recommended
Connecting a reported issue to relevant tasks, owners, RFIs, drawing revisions, dependencies, and schedule records, and explaining which records support a given conclusion.

## 9.5 Impact awareness — Recommended
Flagging what else a proposed change might affect (schedule, budget, related records) before a human commits to it.

## 9.6 AI document assistance — Recommended
Summarizing or analyzing a document the current user is authorized to see — never a document outside that user's access, and never a summary that papers over missing or contradictory information.

## 9.7 Decision support — Recommended
Preparing a recommendation, comparison, or checklist. The authorized person remains responsible for the actual decision — AI prepares, it does not decide.

## 9.8 AI authority boundaries — **Confirmed, hard rule**
AI must **not**, independently:
- Approve or certify engineering drawings, or certify engineering/architectural compliance.
- Approve payroll or financial transactions.
- Issue binding construction instructions.
- Close inspections or certify quality.
- Change contracts or contractual commitments.
- Override authorized professional judgment or bypass a required approval workflow.
- Make a consequential record change without authorized human confirmation.

## 9.9 AI transparency — **Confirmed principle**
AI responses must: use only records the current user is authorized to access; cite or link underlying records where possible; distinguish facts from suggestions; identify missing or incomplete data; never invent project facts, statuses, approvals, or document revisions; explain uncertainty rather than hiding it; never silently change a record; and log AI-assisted actions where appropriate. Example: asked why a foundation task is delayed, the assistant should connect the relevant tasks, owners, RFIs, issues, drawing revisions, dependencies, and schedule records, state which records support its answer, and say plainly where information is missing — not fill the gap with a plausible-sounding guess.

## Pending decisions
Which of these capabilities, if any, are actually scheduled for implementation — see [[14 Implementation, Testing and Development Standards]] Priority 4, and [[15 Open Decisions and Confirmation Register]].

## Related pages and sources
[[12 Data Relationships, Security and Accountability]] · [[05 Technical and Document Workflows]] §3.9 · [[14 Implementation, Testing and Development Standards]]
