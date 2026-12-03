---
title: 09 Digital Literacy, Accessibility and Adoption
tags:
  - orra-erp
  - accessibility
  - digital-literacy
  - adoption
aliases:
  - Digital Literacy
  - Accessibility
---

# Digital Literacy, Accessibility and Adoption
Up: [[00 Overview]]

Pointer coverage: **7.1–7.8**

## Purpose and scope
Practical requirements for a workforce with widely varying digital confidence — from Site Personnel on a phone in direct sunlight to a Finance Manager on a desktop. All of this page is **Recommended** guidance, not yet confirmed as an implemented standard.

## 7.1 Digital literacy considerations
Employees have genuinely different levels of digital confidence. **Do not assume ability or digital literacy from an employee's age** — design for a range of abilities and habits, not a generational stereotype. Five recurring adoption problems observed in this kind of system: too many unfamiliar terms, users not knowing what to do next, fear of making mistakes, complex navigation, and insufficient training/support.

## 7.2 Simplified interaction design
Use plain, familiar language; label actions explicitly; pair icons with text wherever ambiguity is possible; keep navigation consistent across modules.

## 7.3 Guided workflows
Use clear, step-by-step submission flows; show what happens next after any action; make draft and review states visible rather than implied.

## 7.4 Error prevention
Provide helpful empty states and recoverable error messages; avoid hiding essential actions behind obscure menus; prevent duplicate submissions by design, not by asking the user to be careful.

## 7.5 Accessibility
Recommended target: **WCAG 2.2 AA**, subject to formal project acceptance. Covers: sufficient text/control contrast, full keyboard access, visible focus states, correct labels/accessible names, logical heading structure, clear validation/error association, screen-reader-friendly status, zoom/reflow, touch-friendly controls, and — critically — **never color alone as the only indicator of status or meaning** (pair with text or icon). See [[08 UI-UX Design and Navigation]] §6.1 for where status-color conventions live.

## 7.6 Interface density
A Comfortable/Compact density preference may be worth considering, but it must change presentation only — never remove functionality or alter permissions.

## 7.7 Employee adoption
Recommended training approach: concise onboarding/help without a forced long tutorial, role-appropriate onboarding sequencing, and progressive disclosure of advanced options (see [[08 UI-UX Design and Navigation]] §6.11) so a new user isn't shown everything at once. Useful adoption measures: time to complete common tasks, incorrect-submission rate, return-for-correction rate, unassisted task completion, overdue-action rate, upload-failure rate, duplicate-submission rate, and user-reported clarity/confidence. **Do not measure adoption only by login frequency.**

## 7.8 Mobile usability
Especially important for Site Personnel: a small number of large, clearly-labeled actions (My Tasks, Attendance, Report Issue, Upload Progress Photo, View Drawing, Daily Report) rather than the full enterprise navigation menu — see [[07 Roles and Role-Based Experiences]] §5.10 and [[08 UI-UX Design and Navigation]] §6.12.

## Pending decisions
Whether WCAG 2.2 AA is formally adopted as an acceptance criterion — [[15 Open Decisions and Confirmation Register]] §12.11.

## Related pages and sources
[[07 Roles and Role-Based Experiences]] · [[08 UI-UX Design and Navigation]] · [[14 Implementation, Testing and Development Standards]]
