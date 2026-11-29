---
tags: [orra-erp, ui-ux, reference, design-system]
aliases: [UI-UX Sample Images, Reference Screenshots, Page 18]
Up: [[00 Start Here]]
---

# UI-UX Sample Images

> [!summary] What this note is
> A raw, vendor-by-vendor reference library — real screenshots of monday.com, Fieldwire, Autodesk Construction Cloud, and Procore, each annotated with the specific interaction patterns worth copying into Orra-ERP, plus the typography/color direction for the redesign. It feeds [[17 UI-UX Design Plan]] PART 16 (the four-platform design scope) and [[19 Design Revision Visual Templates]] (the curated gallery built from this research). See [[19 Design Revision Visual Templates]]'s "Correlation chain" diagram for how this note sits in the bigger sequence: [[16 Platform Benchmarking (Procore, Monday, Payroll)]] → [[17 UI-UX Design Plan]] → this note / 19 → the WP7 proposal.

> [!warning] Several embeds below are broken
> A few of the pasted screenshots in this note didn't save to disk — the embed shows as a broken image link in Obsidian until they're re-pasted. Missing as of this update: `20261129231050.png` and `20261129230708.png` (Fieldwire), `20261129230952.png`, `20261129231013.png`, `20261129231025.png` (Autodesk Construction), and `20261129231323.png`, `20261129231332.png` (Procore) — 7 in total. `20261129230322.png` is also sitting in the folder but isn't referenced anywhere in this note; it may be a stray duplicate of `20261129230404.png` (same file size) worth checking before it's used.

> [!note] Copyright flag before this goes public
> The screenshots below are real product UI from monday.com and Fieldwire (and, once pasted, Autodesk Construction and Procore) — someone else's copyrighted interface design, not an illustrative sketch. This note lives in the public wiki folder as-is. Worth a decision once it's complete: publish it on the public GitHub Pages site, or keep it vault-only like the two third-party shots excluded from [[19 Design Revision Visual Templates]] §E.

# Typography

**Color:** revolve around green hues, light to dark, as the main subject color — add complementary colors around it, but green stays dominant. This should become the base palette entry in whatever design-token system WP7 settles on (see [[17 UI-UX Design Plan]] §17.8 for the token work already done there — reconcile the two rather than running two separate palettes).

**Font:** still to find — a more professional font than whatever the current build uses. Flag this as an open item for [[08 Open Questions]] if it isn't already tracked there, since a type choice affects every screen, not just this reference set.

# User Interface (monday.com)

Also refer to the UI/UX this website has more broadly, not just the two states captured below — monday.com's whole interaction model (boards, views, automations) is the single biggest reference point for the "simple interactions over complex processes" principle already written up in [[17 UI-UX Design Plan]] §9.5–9.6.

**Study these patterns:**

- Tasks grouped into understandable stages. — This is the lifecycle-gate idea already in [[14 System Flowchart]] (Registration → NOA → Contract → NTP → Monitoring → COC → Archive); monday.com's grouped-by-stage board is a ready-made visual language for it rather than a new invention.
- Clear ownership and responsibility. — Maps directly onto Orra's existing role matrix ([[03 Roles and Permissions]]): every task needs a visible, single accountable owner, the same way monday.com shows one person per row.
- Status indicators visible directly in the board. — Color-coded status (Working on it / Done / Stuck) is exactly the kind of at-a-glance signal the 8-signal advisory tiles in [[17 UI-UX Design Plan]] PART 9 are trying to achieve; worth reusing the same three-color logic (amber/green/red) for consistency.
- Multiple ways to view the same work, such as table and Kanban. — This is the "one data source, multiple views" principle from §9.5.6 of [[17 UI-UX Design Plan]], almost verbatim.
- Dashboard widgets for overdue and completed work. — Feeds the Owner/Admin dashboard split already specced in PART 17 §17.5.1 ([[19 Design Revision Visual Templates]] §D, Screen 1).

## Project Management Interface

Focus here on how the task allocation function works and how it interacts with the user — who assigns a task, how ownership transfers, what the assignee sees versus what the assigner sees, and whether reassignment needs an approval step or is a simple drag.

![[Pasted image 20261129230110.png|700]]

## Workflow Behaviour

Focus here on how monday.com behaves on workflows, specifically how this can be made more construction-management-related — monday.com's automations (status-change triggers, due-date reminders, cross-board dependencies) are generic project-management primitives; the useful exercise is mapping each one onto a specific Orra workflow (e.g., an RFI going "Stuck" after N days without a reply, or a document moving from "Draft" to "For Review" auto-notifying the reviewer).

![[Pasted image 20261129230404.png]]

# User Interface (Fieldwire)

## Task Allocation

Focus more on how site personnel functions on site allocation, and more on the UI/UX itself — Fieldwire is the one reference platform built for people standing on a job site with a phone, not sitting at a desk, which is exactly the "mobile-first for site personnel" gap flagged in the earlier deliverables review.

**Study these patterns:**

- Task lists organized by priority. — Directly useful for whichever Orra role is closest to "site personnel" in the role matrix — likely Foreman/Site Engineer rather than PM — where a long flat task list is worse than a priority-sorted one on a small screen.
- Mobile-first task navigation. — Large tap targets, minimal nested menus, bottom-anchored primary actions; worth auditing Orra's current mobile rendering against this before WP7 touches it.
- Construction drawing access alongside field tasks. — A drawing viewer linked straight from a task, not buried in a separate document module — relevant to how [[05 Documents and Confidentiality]]'s 24-type register should surface from the task view, not just the vault view.
- Location-based task references. — Less critical for Orra's current scope (single registered project address per job) but worth keeping if multi-site tracking is ever added.
- Photos, comments, and task updates connected to the work item. — This is the "contextual actions beside the record" idea Procore also uses below; a task without an attached photo/comment trail is harder to verify as actually done.

![[Pasted image 20261129230630.png]]![[Pasted image 20261129230659.png]]![[Pasted image 20261129231050.png]]![[Pasted image 20261129230708.png]]

> [!missing] Two of the four Fieldwire screenshots above aren't on disk yet
> `20261129231050.png` and `20261129230708.png` need re-pasting — only the first two (`230630`, `230659`) are actually showing right now.

# User Interface (Autodesk Construction)

Autodesk Construction Cloud is the closest reference for Orra's document-and-issue register specifically — less about task boards, more about how a large volume of formal records (RFIs, submittals, issues) stays navigable without becoming a wall of rows.

**Study these patterns:**

- Document and issue registers with clear columns. — This is the direct model for Orra's Document Vault register ([[05 Documents and Confidentiality]]) and the RFI/RFA flow (flow 2 in the flowchart): fixed, scannable columns (type, status, owner, due date) rather than a free-form list.
- Persistent project navigation. — The left-hand project nav staying visible while the record list and detail panel change underneath it is the same shell pattern as the Project Details screen already mocked up in [[19 Design Revision Visual Templates]] §D, Screen 3 (tabs for Overview/Milestones/Documents/RFI-RFA/Activity/Team).
- Review status and issue classification. — Maps onto the confidentiality-badge idea for the Document Vault (General / Team / HR only / 2-step) — a classification tag shown per row, not a separate access system to go learn.
- Detail panels that open alongside the selected record. — A side panel rather than a full page navigation keeps the list in view while reading one record — worth specifying explicitly as a WP7 interaction decision if it isn't already (check [[17 UI-UX Design Plan]] §17.8's open technical decisions).
- File references and related attachments. — Every issue or RFI record should carry its linked documents and photos inline, not as a separate lookup step, same principle as Fieldwire's task-photo linkage above.

![[Pasted image 20261129230952.png]]![[Pasted image 20261129231013.png]]![[Pasted image 20261129231025.png]]

> [!missing] All three Autodesk Construction screenshots above are missing from disk
> None of `20261129230952.png`, `20261129231013.png`, or `20261129231025.png` have saved yet — this section is currently all broken embeds in Obsidian. Re-paste them to fill this section in.

# User Interface (Procore)

Procore is the primary reference for the Owner/Admin side of the system — portfolio-level visibility across many projects at once, rather than the single-project depth the other three platforms model.

**Study these patterns:**

- Project overview with important project information. — The Owner dashboard split already specced in [[19 Design Revision Visual Templates]] §D, Screen 1: company-wide, read-only portfolio health, not operational detail.
- Open items grouped by urgency and due date. — Same advisory-tile logic as monday.com above, but at portfolio scale — "which of my 12 projects needs attention today," not "which of my tasks."
- Project team visibility. — Who's assigned where, across projects — relevant to the Admin side of the dashboard split (company-administration tools) rather than the Owner side.
- Project timeline and progress. — A cross-project timeline view is the one piece not yet explicitly mocked in the four WP7 priority screens; worth raising as a fifth candidate screen if Owner-side reporting turns out to need it.
- Contextual actions beside the records that need attention. — The same "act from the list, don't navigate away first" principle running through every platform in this note.

![[Pasted image 20261129231323.png]]![[Pasted image 20261129231332.png]]

> [!missing] Both Procore screenshots above are missing from disk
> `20261129231323.png` and `20261129231332.png` need re-pasting.

---

*Expanded 29 Nov 2026 with per-pattern notes tying each study point back to the specific Orra-ERP flow or screen it informs, and flagged the broken image embeds pending re-paste. See [[19 Design Revision Visual Templates]] for the curated gallery this research feeds into, and [[Orra-ERP Mind Map.canvas]] for the visual correlation chain.*
