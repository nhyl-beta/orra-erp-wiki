---
tags: [orra-erp, google-drive, storage]
---
# Google Drive Integration
Up: [[00 Start Here]]

> [!danger] Not built, and explicitly blocked. No Drive OAuth adapter, no `gdrive:` storage type, no Picker import exists anywhere in the `orra-erp` codebase. Per the repo's own `CLAUDE.md`: **Drive linking stays blocked until the open security issues are resolved and ORRA approves a policy.** Everything below this line is a proposal that was never implemented — kept as historical design material, not as a current feature description. See [[23 Code-Reconciliation (2026-12-02)]]#3.

## What actually shipped instead
- File/object storage is **Filebase** (S3-compatible), not Google Drive. Files and database backups share one Filebase bucket; a MinIO substitute is available for the client's own-server deployment option. See [[07 Hosting and Infrastructure]].
- The `stored_files` data model does track SHA-256 and size for integrity checks, consistent with what this note's proposal assumed — that part of the thinking carried over even though Drive itself did not.
- The document deny-list ([[05 Documents and Confidentiality]]) does the restriction job this note's "encrypt Restricted files" step was meant to do, but by blocking access at the API rather than by encrypting ciphertext in Drive.

## Original proposal (21 Nov 2026 — historical, never built)

> [!summary] Requirement and assumption (21 Nov 2026)
> ORRA wanted Google Drive to be the repository where files and documents are stored, organised by the system. **Assumption: ORRA has a dedicated 1 TB plan on a single Google account** (no Workspace shared drives). This was never confirmed, and the feature was never built.

### Decision as proposed: Drive as the main store, Orra-ERP as the gatekeeper
Files would live in ORRA's Drive. Orra-ERP would create the folder tree, record every file in its database, and be the only normal way in. Three parts:

1. **A (main): Drive adapter with OAuth.** One ORRA-owned Google account; the API would hold its refresh token (env secret) and upload as that account, so every file counts against the 1 TB. A new `gdrive:<fileId>` storage type would sit next to `s3:`.
2. **D: encrypt Restricted files** in the API before upload (AES-GCM, key in env, backed up). Drive would hold ciphertext, so anyone opening Drive directly cannot read contracts or payroll.
3. **E: Picker import** for the existing archive: staff pick folders or files in the Google Picker, the app indexes them (file id + SHA-256) and optionally copies them into the managed tree.

Fallbacks considered: **B** (Neon bucket main, Drive as automatic copy) if the client rejected the single-account login or Drive reliability worried them; **C** (move a project's files to Drive when an Admin sets it to Archived) if Neon/Render storage had to stay small. In the event, neither Drive option A, B, nor C was built — Filebase was used instead.

### Why not a service account (reasoning, still valid if Drive is revisited)
A Google **service account has no storage quota and cannot own files in a normal My Drive**, so uploads would fail. A service account plus **shared drive** works only on Google Workspace. This reasoning would still apply if Drive integration were revisited later.

### Account setup considerations (as proposed, never actioned)
- Dedicated mailbox, not a person's; two Admins hold the sign-in and recovery details; 2-step sign-in on.
- OAuth consent screen set to **In production**. Apps left in **Testing** get refresh tokens that expire after 7 days.
- Scope `drive.file` (app sees only files it created) limits the damage if the token leaks. Existing files would come in through the Picker, which grants per-file access.
- Store the refresh token as a secret on the API host (Render env), never in the web build.
- Limits that would matter little at ORRA's size: 750 GB/day upload per user, 5 TB per file, 325,000 API quota units/min per user (a file create costs 50).

### Folder tree as proposed (never built)
```
Orra-ERP (root folder in the 1 TB account)
├── Projects/
│   └── EC-2026-0147 Metro Bulacan Trading Corp/
│       ├── 01 Proposal and Award        (PRP, NOA, CTR)
│       ├── 02 Design                    (BLP, TRN, TOD, CAF)
│       ├── 03 Construction              (RFI, RFA, DSR, DR, CO)
│       ├── 04 Procurement and Finance   (PR, PO, BCR)
│       └── 05 Closeout                  (FIR, COC)
├── HR and Payroll/                      (Restricted, encrypted)
├── Legal and Contracts/                 (Restricted, encrypted)
└── Company Admin/                       (Internal)
```
This tree, and the numbering standard it referenced in [[05 Documents and Confidentiality]], was never implemented.

### What the change would have needed in the code (never actioned)
- The storage router (`core/storage/index.ts`) already picks the backend from the file URL prefix, and an S3-compatible adapter already has `putFile`. A `gdrive.adapter.ts` with the same shape (`put`, `putFile`, `open`, `delete`) was proposed but never added.
- New env vars that were never added: `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`, `GOOGLE_REFRESH_TOKEN`, `GDRIVE_ROOT_FOLDER_ID`, `RESTRICTED_FILE_KEY`.

### Risks that were identified (kept for reference, in case Drive is revisited)
| Risk | Handling considered |
|---|---|
| One account is a single point of failure | Dedicated mailbox, two Admins hold recovery, alert on refresh failure |
| Token expires after 7 days | Consent screen In production; test past 7 days before any demo |
| Staff open Drive directly | Share the root folder with no one except Admins |
| Purge and legal hold | Drive trash ~30 days; permanent delete after second approval; legal hold blocks delete in-app |
| Lost encryption key | Back up the key separately from the API host |
| Drive outage or rate limits | Retry queue, clear error message, database backup copy |

### Alternatives considered (reference)
| Option | Pros | Cons |
|---|---|---|
| A Drive main (OAuth) | Simplest; uses the 1 TB | Drive outage = no files; single account |
| B Neon main + Drive copy | Fast, audited, survives Drive outage | Pays Neon storage; beta object storage |
| C Hot / cold (archive to Drive) | Keeps Neon small; uses Archived step | Not in Drive while active |
| D Encrypt Restricted | Direct Drive access reads nothing | No preview/search; key management |
| E Picker / link attach | Cheap way to bring in old files | Weak control unless copied |
| F Drop folder ingest | Matches how staff work today | Extra moving parts; skip unless asked |
| Shared drive + service account | Clean ownership | Needs Workspace |
| Link-only | Fastest | No integrity, central permissions or audit; not for legal documents |

**None of the above was built.** The actual shipped storage is Filebase (S3-compatible); see [[07 Hosting and Infrastructure]] and [[23 Code-Reconciliation (2026-12-02)]]#3.
