---
tags: [orra-erp, ui-ux, mockups, wp7, design-revision]
aliases: [Design Revision Visual Templates, Mockup Gallery, Page 19]
Up: [[00 Start Here]]
---

# Design Revision Visual Templates

> [!danger] Superseded direction. These mockup templates belong to the earlier navy/Inter design revision ([[17 UI-UX Design Plan]]), superseded before any code shipped. The current direction is Board-as-Home / operational-green — see [[21 Consolidated Business Process and UI-UX Refactoring Report]]. Kept as historical reference, not a current spec.

> [!summary] What this note is
> A single gallery of every sample image behind the proposed UI/UX redesign, organized so the reasoning can be backtracked end to end: current-state evidence → reference-platform comparison → interaction-principle sketches → the four WP7 priority-screen templates. This note does not stand alone — see **Correlation chain** below for exactly how it connects to [[16 Platform Benchmarking (Procore, Monday, Payroll)]], [[17 UI-UX Design Plan]], and the WP7 proposal.
>
> **Note on numbering:** this is note 19, not 18. [[18 UI-UX Sample Images]] is a separate note you started yourself (vendor-by-vendor reference screenshots — monday.com, Fieldwire, Autodesk Construction, Procore — plus typography/color direction). Both exist for now; see the callout at the end of this note for how they relate and what's still missing from 18.

## Correlation chain

This note is the last link in a chain, not an independent page:

```
14 Interview Integration Plan  →  14 System Flowchart (built gates)
            │                              │
            ▼                              ▼
   16 Platform Benchmarking  ───────────────┘
   (Procore / monday.com / payroll)
            │
            ▼
   17 UI-UX Design Plan
   (PART 9 brief → PART 16 four-platform scope → PART 17 prototype spec)
            │
            ├──────────────────────────────┐
            ▼                              ▼
   18 UI-UX Sample Images         19 Design Revision Visual Templates  ← you are here
   (raw vendor reference shots,   (curated gallery: current-state evidence +
    organized by platform)         bridging concept + interaction sketches +
            │                      the 4 WP7 priority-screen templates)
            └──────────────┬───────────────┘
                           ▼
   WP7 UI/UX Redesign Proposal (Claude Project doc, codebase-grounded,
   16 real mockups, approved tokens, implementation roadmap)
```

Reading order if you're backtracking a decision: **16 → 17 → 18 and/or 19 → the WP7 proposal.** Each step either confirms the one before it or corrects it (16 §"Correlation with the existing wiki" and §17.8 record every place later steps overrode earlier ones).

## A. Current state — real evidence, not illustration

![[Pasted image 20261128220427.png]]

**This is a real screenshot of the current application**, not a mockup — and it happens to show a live bug: an "Internal server error" banner on the sign-in screen (demo account `pm@easyconstruct.demo`). Below it is the current public landing page, still branded "EasyConstruct." Two things to carry forward: (1) the sign-in error is worth a bug report, independent of any redesign; (2) the branding rename to "Orra-ERP" is already tracked as WP7 Decision H in the proposal doc (§17.8 below has the summary).

## B. The bridging concept

![[The one-line summary of the whole design direction: Procore's operational depth plus monday.com's interaction simplicity equals a role-centered construction operations platform — complex business processes, simple user interactions. Everything in [[16 Platform Benchmarking (Procore, Monday, Payroll)]] and PART 9 of [[17 UI-UX Design Plan]] is this sentence unpacked in detail.

## C. Interaction-principle sketches (already embedded in note 16, §9.5–9.6)

These five are reused here so the full visual argument reads in one place; their authoritative home with full explanation is [[17 UI-UX Design Plan]] §9.5–9.6.

**Role-centered dashboards (§9.5.1):**
![[Pasted image 20261128215354.png]]

**Task-first vs. module-first interaction (§9.5.2):**
![[Pasted image 20261128215511.png]]

**Progressive disclosure (§9.5.3):**
![[Pasted image 20261128215555.png]]

**One data source, different user views (§9.5.6):**
![[Pasted image 20261128220241.png]]

**My Work vs. Projects information architecture (§9.6):**
![[Pasted image 20261128220439.png]]

## D. New — four priority-screen templates

These four are new: original illustrative sketches (not reproductions of any vendor's actual software) built specifically for Orra-ERP's four WP7 priority screens, in the same sketch style as section C above, so they read as one continuous set rather than a different artist's hand.

**Screen 1 — Owner / Admin Dashboard** (PART 17 §17.5.1): the split view makes explicit what the spec insists on — Owner and Admin do **not** see the same thing. Owner gets company-wide, read-only portfolio health; Admin gets operational, company-administration tools.

![[Mockup - Owner Admin Dashboard.png]]

**Screen 2 — Project Manager Workspace** (PART 17 §17.5.2): task-first, not module-first — My Actions and My Projects up front, every item linked straight to its project, no invented extra approval step.

![[Mockup - PM Workspace.png]]

**Screen 3 — Project Details** (PART 17 §17.5.3): the project as the single information workspace — tabs for Overview/Milestones/Documents/RFI-RFA/Activity/Team, with the documented lifecycle records (Registration → NOA → Contract → NTP → Monitoring → COC → Archive) always visible as a strip, not buried in a menu.

![[Mockup - Project Details.png]]

**Screen 4 — Document Vault** (PART 17 §17.5.4): search-first retrieval — one register, confidentiality shown as a badge per row (General / Team / HR only / 2-step), not a separate access system to learn.

![[Mockup - Document Vault.png]]

> [!note] Status of these four sketches
> These are conceptual templates for this wiki, at the same fidelity as section C — not the 16 real, codebase-grounded, token-accurate mockups already built in the WP7 proposal (`claude/orra-wp7-design-proposal.md`, published at https://claude.ai/artifact/VyqKCfnBF7WnRgsZfx7Qgp). Where the two disagree on anything concrete — palette, exact fields, which roles see what — the WP7 mockups are authoritative; these four exist to make the written spec in [[17 UI-UX Design Plan]] PART 17 legible as pictures in one glance, for this wiki's own internal reference.

## E. What's deliberately not on this public page

Two real third-party product screenshots (a Procore project dashboard, a monday.com portfolio board) that informed this design direction are kept in the private vault copy of this note only, and are not republished here — they're someone else's copyrighted product UI, not an illustrative sketch. See [[16 Platform Benchmarking (Procore, Monday, Payroll)]] for the text-based comparison instead.

> [!warning] Same flag applies to note 18
> [[18 UI-UX Sample Images]] also embeds real vendor screenshots — monday.com and Fieldwire confirmed so far (a quick look at the two images currently on disk), likely Autodesk Construction and Procore too once those sections fill in. That note is yours to finish, so this is just a heads-up before it goes out on a public GitHub Pages site: the monday.com and Fieldwire UI chrome, logos, and layouts in those screenshots are those vendors' copyrighted product designs, the same category as the Procore/monday.com shots excluded from this note in section E above. Worth deciding, once 18 is done, whether to keep it vault-only (like this note does for its two excluded shots) or publish it as-is.

## F. Relationship to note 18

[[18 UI-UX Sample Images]] and this note serve different jobs and aren't duplicates: 18 is the raw reference library (what monday.com/Fieldwire/Autodesk/Procore actually look like, organized by vendor, with "study these patterns" notes and a typography/color direction at the top — green hues, a more professional font to find); this note (19) is the curated argument (current-state evidence → bridging concept → interaction sketches → the four WP7 screen templates). 18 is also still in progress — as of this note's last update, 6 of the 11 images it references (`20261129231050.png`, `20261129230708.png`, `20261129230952.png`, `20261129231013.png`, `20261129231025.png`, `20261129231323.png`, `20261129231332.png`) hadn't saved to disk yet, so some of its embeds will show broken until those finish pasting.

---

*Added 29 Nov 2026, in response to a request to make notes 15–17 correlate rather than stand independently. Renumbered from 18 to 19 on the same day after discovering [[18 UI-UX Sample Images]] already existed under that number. The Mind Map canvas (**[[Orra-ERP Mind Map.canvas]]**) now draws this same chain as a connected path, not isolated siblings off Start Here.*
