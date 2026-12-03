---
title: Technical Architecture, Hosting and Integrations
tags:
  - orra-erp
  - architecture
  - hosting
  - integrations
aliases:
  - Hosting and Infrastructure
  - Repo and Working Rules
  - Google Drive Integration
---

# Technical Architecture, Hosting and Integrations
Up: [[00 Overview]]

> [!danger] Repository contamination warning
> An earlier draft master document in this vault (archived) described this section's "verified implementation" using the repository `nhyl-beta/construction-system-easyconstruct` and local paths `D:/TestFiles/Thesis/EasyConstruct/...` — **that is the thesis repository (EasyConstruct), not the Orra-ERP client repository** (`nhyl-beta/orra-erp`, local `C:\Users\nhylc\Dev\OrraERP\orra-erp`). Per [[00 Overview]] and the code repository's own `CLAUDE.md`, the two must never be mixed. Every technical claim below is labeled by which repository it actually traces to; anything sourced from the thesis repo is marked so explicitly and must be re-verified against the real `orra-erp` codebase before being treated as fact for this product.

Pointer coverage: supplementary technical page (no 1.x–12.x range assigned — referenced throughout the other pointer pages).

## Frontend architecture — **Verified in Code (orra-erp)**
`apps/web` — React 19, TypeScript, Vite, Tailwind v4, shadcn/ui, Refine v5, react-router 7, TanStack Query, vitest.

## Backend architecture — **Verified in Code (orra-erp)**
`apps/api` — Express 5, TypeScript, Drizzle ORM, PostgreSQL (Neon), node test runner. API modules are layered: schema → repository → service → controller → routes (see the repository's own `docs/architecture/structure.md`, `docs/adr/`).

## Database and ORM — **Verified in Code (orra-erp)**
Drizzle ORM over PostgreSQL on Neon.

## API organization — **Verified in Code (orra-erp)**
Cross-module imports only through each module's own `index.ts` — a structural rule from the thesis monorepo that `orra-erp` inherited, confirmed still in force by the repo's own CLAUDE.md.

## Authentication and authorization — **mixed evidence, flagged**
Backend authorization is authoritative; hiding something in the frontend UI is never a substitute (`CLAUDE.md` §B — Confirmed for `orra-erp`). A specific JWT payload shape (`sub`, `email`, `name`, `role`) and specific ports/build commands reported in the archived draft trace to the **thesis repository's** prior sessions, not to a verified read of `orra-erp` — **do not assume they apply here without checking**. Google sign-in (Neon Managed Better Auth) and Neon Realtime for live notifications were under evaluation per the original client-goals interview; status not re-confirmed this pass.

## File storage — **Verified in Code (orra-erp)**
Storage is **Filebase** (S3-compatible); files and database backups share one Filebase bucket. A MinIO substitute is available for the client's own-server deployment option. **Google Drive is not the storage backend** — see "External services and integrations" below.

## Hosting and deployment — **Verified in Code / Confirmed (orra-erp)**
Cloudflare Pages (web) + Render (API, Docker) + Neon (Postgres) + Filebase (files/backups). An own-server / MinIO substitute exists and is documented for the client's "run on our own server" requirement (see [[03 Business Foundation and Organizational Structure]] §1.1). Note: a Render free instance (512 MB RAM, sleeps after 15 min idle, disk wiped on restart) is weak for large CAD files if ever relevant — a paid instance is recommended for production use.

## Environment configuration — **Verified in Code (orra-erp)**, not enumerated here
Standard env-var-driven configuration (`DATABASE_URL` and equivalents). This wiki does not reproduce actual secret values or `.env` contents — only `.env.example` templates are ever appropriate reference material, per the repository's own rules.

## External services and integrations
- **Filebase** — Verified in Code, current file store.
- **Google Drive** — **Blocked / not built.** No Drive OAuth adapter, no `gdrive:` storage type, no Picker import exists anywhere in the `orra-erp` codebase. Per `CLAUDE.md`: Drive linking stays blocked until the open security issues are resolved and ORRA approves a policy. A full Drive integration proposal (OAuth adapter, AES-GCM encryption for Restricted files, Picker import for the legacy archive) was designed in detail during the interview phase and is preserved in the archive as historical/unbuilt material — see [[15 Open Decisions and Confirmation Register]] §12.1.
- **ARTEX (pentesting)** — a self-hosted, LLM-driven autonomous pentesting tool evaluated for testing the application; not itself a dependency of the app. See [[14 Implementation, Testing and Development Standards]] for setup notes.

## Backup and recovery — **Verified in Code (orra-erp), partially**
Database and file backups share the Filebase bucket. Backup-window/retention specifics were not independently re-verified against the live Neon/Filebase configuration this pass — owner-level check required.

## Local development — **Verified in Code (orra-erp)**
Local copy at `C:\Users\nhylc\Dev\OrraERP\orra-erp`; validation commands: `npm run typecheck`, `npm run lint`, `npm test`, `npm run build` (web); `npm run typecheck`, `npm test` (API, needs a database for some tests). Known baseline after WP7.3: web typecheck 0 errors, ESLint 0 errors / 37 existing warnings, 543 tests passing + 1 known failure (`src/lib/breadcrumb-trail.test.ts`, route `/plans/:token`), build ≈3,259 kB. **This baseline is from an earlier WP7 checkpoint and must be re-confirmed against the current branch before being relied on** — it was not re-run in this restructuring pass, which touched only the wiki, not the code repository.

## What this restructuring did and did not verify
This page's "Verified in Code" labels for `orra-erp` are carried forward from this engagement's own earlier, independently-performed code reconciliation work (captured in the now-archived "23 Code-Reconciliation" note), **not from a fresh clone-and-inspect of the repository during this specific restructuring session** — this session only had access to the Obsidian vault, not the `orra-erp` repository itself. Treat the labels as the best currently-recorded evidence, and re-verify against the live repository before a release-critical decision rests on any of them.

## Pending decisions
Google Drive integration (§12.1), backup-window verification — [[15 Open Decisions and Confirmation Register]].

## Related pages and sources
[[00 Overview]] · [[05 Technical and Document Workflows]] · [[14 Implementation, Testing and Development Standards]] · [[15 Open Decisions and Confirmation Register]]
