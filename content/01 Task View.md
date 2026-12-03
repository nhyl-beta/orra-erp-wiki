---
title: Task View
tags:
  - orra-erp
  - task-view
  - my-work
aliases:
  - Task View
  - My Work
  - Live Task Board
---

# Task View
Up: [[00 Overview]]

> [!warning] Two different "task boards" are discussed on this page — do not conflate them.
> 1. **The Orra-ERP application's own "My Work" feature** — a feature of the product being built, for its end users (PM, Engineer, Site Personnel, etc.).
> 2. **This wiki's own generated Task View** (below) — a read-only snapshot of the *development team's* to-do list for building Orra-ERP, kept in Obsidian with the TaskNotes plugin. It is project-management scaffolding for this engagement, not an Orra-ERP feature.

## A. Three information levels (product feature — Recommended)
The product direction calls for three distinct board levels. **Status: Recommended — not confirmed as built this pass.**

1. **Portfolio Board** — one item represents one project (management/Owner-level view across all projects).
2. **Project Operations Board** — one item represents a real project record or activity within one project (PM/team-level view).
3. **My Work Board** — one item represents an existing task or action assigned to the current user, across any project.

These must stay distinct: a Portfolio Board row is never the same record type as a My Work card, even when both relate to the same project. Conflating them produces a board that looks complete but misrepresents what's actually assigned to whom.

## B. Work views (product feature — Recommended / partially Verified in Code)
List and Board views should reuse the **same underlying filtered/searched/sorted task records** — never two separate task datasets for the two views. A historical implementation checkpoint (reported as WP7.36 in the prior consolidated draft) described exactly this for the application's My Work screen:
- List/Board toggle in `apps/web/src/pages/roles/shared/my-work.tsx`
- `groupTasksForBoard()` helper in `apps/web/src/features/tasks/lib/my-work.ts`
- Completed tasks checked before overdue tasks; tasks without dates fall into "Later"; local `todayIso()` used for date grouping

**Status: Verified Implementation (historical checkpoint only) — re-check the current branch before relying on this; it was not re-verified against the live `orra-erp` repo in this pass.** Calendar/Timeline views are Recommended only, not confirmed.

## C. Task information (product feature)
A task record should carry: title, project reference, status, assignee, due date, priority (where supported), related business record, overdue indicator, and a way to navigate to the full record. **Status: Recommended minimum field set**, not a confirmed schema.

## D. Task status vs. business-record status integrity (Confirmed principle)
A task's status and its originating business record's status are **different things and must never be conflated**:
- Completing a task must **not** automatically approve an RFI, RFA, drawing, payroll batch, or purchase request.
- A task can be marked complete while the related RFI is still awaiting a response.
- A document can be approved while its corrective task is still in progress.

This is a hard rule, not a recommendation — see [[12 Data Relationships, Security and Accountability]] §10.7.

## E. Ball in Court (Recommended)
Every actionable record should show: the current responsible person/role, the next required action, when it's expected, and what happens after. "Ball in Court" is a useful label borrowed from construction-management practice, but the exact assignment semantics and terminology must match ORRA's approved workflow before being built as a literal field. See [[08 UI-UX Design and Navigation]] §6.6.

## F. Role-specific workspaces (Recommended)
Each role should receive a workspace scoped to the data it's actually authorized to see — not a cut-down version of one universal screen. See [[07 Roles and Role-Based Experiences]] for each role's specific workspace content.

## G. Acceptance criteria (for the product feature, once built)
Authorization matches the backend permission model for every row shown (never client-side-only filtering); empty states explain what to do next; errors are recoverable; sorting/filtering behave consistently between List and Board; responsive down to a single-column mobile layout; no task is shown to a user who isn't authorized to see its underlying record.

## H. This wiki's own Task View (the actual, current implementation)
This is the part of "Task View" that genuinely exists today, in this vault — it tracks the **development/documentation work for this engagement**, not Orra-ERP's own in-app task feature.

**Source and mechanism (Verified — these are the vault's real files):**
- `kanban-default.base` — an Obsidian Bases file defining a `tasknotesKanban` view, filtered to notes tagged `task` and not `archived`, grouped by `status`, with formulas for due-date category, urgency score, time tracking, etc. (TaskNotes plugin).
- `tasks-default.base` — companion Bases file with `tasknotesTaskList` views (e.g. "Today"), same formula set, filtered to tagged `task` notes.
- The published page was `20 Live Task Board.md` (retired from the numbered sequence in this restructuring, content folded into this page) — described in its own header as **"a read-only snapshot of the TaskNotes Kanban board kept in Obsidian ([[kanban-default]]), regenerated automatically every time this wiki is pushed to GitHub."**
- Generator: `scripts/build_task_board.py`, run as a step in the deploy workflow before each Quartz build, reading `TaskNotes/Tasks/*.md` and coloring/grouping per `.obsidian/plugins/tasknotes/data.json`.

**Limitations, stated plainly:**
- It is **not interactive** — visitors to the published site cannot move cards from the wiki page; the board itself only moves in Obsidian.
- It reflects "where things stood as of the last push," not a live state.
- **This page must not be hand-edited for its task-board content** — edits to task data must go through TaskNotes in Obsidian itself; the generator overwrites any manual edit on the next push. (This restructuring did not touch the generator or the underlying TaskNotes files — only retired the separately-numbered page wrapper.)

Do not read this generated snapshot as evidence of Orra-ERP application progress — it describes the wiki/documentation team's own backlog, built from whatever the team has tagged `task` in Obsidian, not from the `orra-erp` repository's commit or WP7 history. For that, see `refactor-notes/wp7-progress.md` in the code repository.
