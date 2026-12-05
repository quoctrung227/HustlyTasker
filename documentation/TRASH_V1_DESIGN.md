# HT-TRASH-V1 — deletion, retention and purge design

## Phạm vi Task sau HT-SUBTASK-CLEANUP — 04/12/2026

Một Task chỉ thuộc Workspace. Restore và purge giải quyết các phụ thuộc của chính Task theo bảng bên dưới. parent_deleted trong API mô tả trạng thái Workspace/Profile chứa đối tượng. Chính sách giữ 30 ngày, quyền Owner, blocker lịch sử tài chính, AuditLog và tệp gốc tiếp tục áp dụng.

## Current retention policy — Owner-approved 2026-12-03

The 30-day window starts at explicit soft deletion. A manager with restore
authority and an available parent can restore the entry until the deadline.
An active Profile Owner can confirm irreversible manual removal as soon as the
entry is in Trash, including after the deadline. Manual purge of a confirmed
aggregate may include its independently deleted children. An active or only
implicitly deleted object cannot be purged directly.

Automatic purge requires the target and every independently deleted descendant
to be at or after its own deadline. The worker rereads deletion state and
deadline after taking the same locks as restore and manual purge. Its audit
record uses a null user and `automatic: true`. The Owner's ID is recorded
only for a manual purge. Both paths honor the existing protection of Review,
financial/completed history, Invitation retention, unresolved AI/FKs, global
accounts, audit records and original deliverable media. These holds can keep
some data past 30 days. The restore window still closes at the deadline.

## Historical manual development activation — 2026-12-03

The Owner approved manual permanent deletion on development. The Git-ignored
`.env` now sets `DJANGO_TRASH_PURGE_ENABLED=true`, which the existing launcher
loads when starting Django. The source default remains false. The flag applies
to the manual UI/API and permits the existing management command only if it is
explicitly executed. No command execution or scheduler registration occurred.

At that activation checkpoint, manual purge still required 720 hours. The
current policy above replaces that gate. The active Owner requirement,
exact-name confirmation for Workspace/Profile and dependency holds still apply.
All five development Trash entries were still within the 30-day window.
Confirmation eligibility beyond that window was exercised with synthetic UI
responses in this session and with isolated PostgreSQL in the previous session.
The activation used only read-only checks on development.

Purge removes eligible Deliverable database rows and their URL references.
Other records sharing a URL or legacy path retain their references. The
application has no ownership record or physical deletion contract for the
referenced media, so the original files remain at their source.
[Activation evidence and config backup](HANDOVER.md#ht-trash--final-development-activation--2026-12-03)

## Manual permanent delete hardening — 2026-12-03

This earlier hardening remains in place. Manual purge revalidates active Profile ownership on the locked target.
A linked parent in a different Workspace blocks purge, including
when the reference points outward from the proposed deletion set. An unsafe
notification or hierarchy no longer interrupts the rest of a Trash page. That row
reports a blocker, with an empty `affected_counts` map when scope cannot be proven.
The UI treats that map as unavailable impact information. Foreign-key inspection
failures also block purge for the affected row.

`Deliverable.file_url` stores a reference. Purge removes in-scope Deliverable
rows and typed Notifications within the same transaction. It never dereferences
the URL or removes a file from local or external storage. A legacy path or a URL
may be shared with another Task. Existing AuditLog records, global accounts,
unrelated Notifications and protected history retain their current policy.
A committed purge creates one metadata-only audit event. A second manual
request for the removed UUID returns 404.

The React confirmation requires acknowledgement and exact names where
applicable. After a scope or eligibility refusal or an uncertain purge response,
React closes the dialog, reports the outcome and refreshes the list. Further
attempts require fresh confirmation. The client never automatically repeats the
POST.

The existing setting `DJANGO_TRASH_PURGE_ENABLED` defaults to false. The
development activation recorded above requires no new migration and registers
no scheduler. Other environments require their own approval.

### Isolated verification

| Command | Result |
|---|---|
| `scripts/test-backend.ps1 -TestLabel @('apps.trash','apps.tasks.test_trash_access')` | 61/61 PostgreSQL PASS, exit 0. Django system check, migration graph/history/model drift and test database cleanup passed. Run `70c19758f301479e93f036f35be12060`. |
| `npm.cmd test -- src/pages/trash.test.tsx src/services/api/trash.test.ts` | 63/63 PASS, exit 0. Includes capability refresh after 403, 404, 409 and ambiguous network failure. |
| `npm.cmd run lint` and `npm.cmd run build` in `frontend` | Both exit 0. Build includes typecheck. Vite emitted a bundle-size warning. |
| `scripts/test-frontend-integration.ps1 -Suite trash` with a temporary Playwright config using Vite port 5174 | 7/7 Chromium PASS, Playwright/launcher/isolated Django exit 0. Verified real Task/Workspace/Profile confirmation and list refresh, keyboard interaction and four viewports with axe. Run `0481067764494a7b9bd59f2814578e45`. |

The first backend run had one fixture error because the second Workspace used
the same Profile period. The rerun used a different period. Playwright startup
on 5173 collided with development Vite. The final run used 5174 and removed
its temporary configuration. Owned test databases and Docker resources were
removed. The existing backend and frontend launchers were reused. No full
regression was run. [Development preservation](HANDOVER.md)

## Historical development migration rollout — 2026-11-20

**HT-TRASH-V1 — DEVELOPMENT MIGRATION COMPLETE — PENDING OWNER MANUAL ACCEPTANCE.**

The Owner subsequently authorized and applied only workspace0006 then tasks0006
after backup, actual isolated restore/rehearsal and exact-target gates. Development
has 43 migrations and 31 tables, with all original rows/hash projections preserved
and nine new legacy-NULL metadata columns. AI0002 remains unapplied. This changes
the earlier migration-approval boundary only; all retention, tenant and business
policies below remain. At that migration checkpoint the purge flag was false
and no scheduler was registered or enabled. No development purge command or
business fixture was run.

[TRASH_V1_ROLLOUT](TRASH_V1_ROLLOUT.md) records backup/checksum, actual schema,
fresh 59-test verification, startup/read-only smoke and the manual acceptance
checklist. Full 1,168/1,295/44 suite results below belong to the historical
implementation checkpoint. Manual feature activation was approved later and
is recorded above. Scheduler activation remains a separate Owner gate.

## Historical implementation-only boundary — resumed 2026-11-20

The earlier implementation task authorized source, additive migration files and
isolated tests. It did not authorize development migrations, real-data purge, scheduler enable,
development AI migration, `.env` edits, backup changes, commit/push or deployment.
The latest resume permits AI0002 only in a disposable PostgreSQL regression
database if required by the suite; the prior blanket test prohibition is historical.
This exception grants no live provider call or persistent AI schema change.

The Owner selected conservative V1 retention: preserve AuditLog; do not introduce
a financial ledger; block all remaining Review history, completed/financial data,
Invitation retention and unresolved-reference purge. A blocked row stays deleted
and retained, with an explicit reason. The 30-day deadline makes these objects
eligible for automatic evaluation only if the applicable holds are resolved.

## Storage and effective deletion

Profile, Workspace and Task receive nullable `deleted_at`, `deleted_by` (global
User FK SET_NULL) and `purge_after`. Each valid deletion sets an exact720-hour
boundary; repeated deletion never extends it. A CHECK requires either all metadata
NULL or non-NULL deletion/deadline timestamps separated by exactly30days; deleted_by
may later be NULL through SET_NULL. A partial deadline index supports due scans.
No existing applied migration is edited. Existing `status`/archive policy remains.

Only the explicitly deleted aggregate is stamped/listed in Trash. Descendant
availability follows Profile → Workspace → Task. Task deletion affects only that Task and its scoped dependencies. Children deleted independently
retain their own timestamps. Restore clears only the target's deletion metadata;
it never rewrites child flags, business status, assignments or membership activity.
Restore requires current management authority, a live parent and `now < purge_after`.
After the deadline, an expired/retention-held object cannot be restored.
Automatic purge of a parent respects each independently deleted child's
deadline. Manual purge applies the same dependency checks across the confirmed
scope, with no age gate for that scope.

Normal model managers remain unchanged. Ordinary API access and mutation services
must explicitly repeat effective-deletion predicates in their live tenant scope.
Related-model managers do not filter JOINs, so membership/Notification/Invitation
queries need their own checks. Trash has its own current-membership authorization
and may resolve an explicitly deleted Profile without granting normal tenant access.

## Authorization and API contract

| Action | V1 authority |
|---|---|
| Profile delete/restore | Current active Profile OWNER |
| Workspace delete/restore | Current active Profile OWNER/ADMIN |
| Task delete/restore | Current active Profile OWNER/ADMIN or effective Workspace ADMIN |
| Any manual permanent purge | Current active Profile OWNER, explicitly deleted target, confirmation and enabled purge |
| Automatic purge | Explicit execution command, enabled purge, elapsed 720 hours on target and explicitly deleted descendants, system audit |

`GET /api/v1/trash/` supports `object_type=TASK|WORKSPACE|PROFILE`, bounded search,
optional authorized `profile_id`, positive page and fixed20-row pagination.
Only explicit deletion entries are returned. Item contract:

```text
id, object_type, title, profile_id, workspace_id|null,
deleted_by:{display_name}, deleted_at, purge_after, days_remaining,
parent_deleted, affected_counts, can_restore, can_purge,
restore_blocker:string|null, purge_blockers:[{code,message}]
```

Mutation routes:
`POST /api/v1/trash/{task|workspace|profile}/{uuid}/{delete|restore|purge}/`.
Delete/restore require strict empty JSON. Purge requires `confirm:true`; Workspace
and Profile additionally require an exact `confirmation_name`. Unknown fields,
bad Unicode, wrong account/tenant and stale authority fail closed. SessionAuth,
CSRF, current backend permissions and non-enumerating404 remain mandatory.

`can_delete` is an additive current-response hint, never a mutation grant.
Before every mutation recheck current role/lifecycle/deletion state under locks.

## Mandatory model impact matrix before purge code

| Model / current FK | Soft delete and restore | Permanent V1 disposition |
|---|---|---|
| Profile | Hide whole descendant scope; retain archive status | Delete only after all scoped dependencies resolved; never global User |
| Workspace → Profile PROTECT; owner User PROTECT | Hide descendant Tasks, retain members/period | Explicit bounded cleanup; unresolved AI/financial references block |
| Task → Workspace CASCADE; creator User PROTECT | Keep status, assignments and workflow history | Scope is the selected Task or Tasks of the selected Workspace/Profile. Unplanned foreign references and protected history block purge. |
| TaskAssignment → Task CASCADE; User PROTECT | Keep active/revoked history unchanged | Remove only for purged Task IDs; do not delete User |
| Deliverable → Task CASCADE; uploader User PROTECT | Preserve revisions/content/author | Delete only if no Review or other protected history remains in scope |
| Review → Deliverable CASCADE; reviewer User PROTECT | Preserve feedback and compensation snapshot | Any Review state blocks V1 purge, including pending/revision feedback; COMPLETED Task history is also protected; no ledger introduced |
| TaskComment → Task/User PROTECT | Preserve independent comment tombstones | Explicit scoped deletion before Task; audit events retained |
| Notification → Profile/Workspace/Task/Invitation/AuditLog PROTECT | Suppress unavailable target through current read policy | Remove only matching target scope; retain referenced AuditLog and global User |
| ProfileMembership → Profile/User PROTECT | Never deactivate/reactivate on delete/restore | Remove only after issuer Invitation references are safely resolvable |
| WorkspaceMember → Workspace/User CASCADE | Never reactivate revoked rows | Explicit scoped deletion; does not delete forward-referenced User |
| ProfileInvitation → Profile/issuer membership/User/replaces PROTECT | Preserve identity/status/expiry/delivery; disable unavailable target actions | Pending/unresolved rows block; terminal rows retained at least 12 calendar months; a complete closed replacement chain may be deleted together after retention, while referencing rows outside the plan block |
| InvitationEmailAttempt → Invitation PROTECT | Preserve delivery history | Cleanup only with safely purgeable Invitation; pending delivery blocks |
| InvitationDirectoryAccess → global User PROTECT | Unchanged | Not Profile-owned; never removed by tenant purge |
| AuditLog → User SET_NULL; resource IDs scalar/JSON | Preserve all events | Retain existing rows and append metadata-only purge proof; no business content copy |
| AiProposal/AiOperation → Profile/Workspace/User PROTECT; created_tasks JSON IDs | Existing access must fail for unavailable scope | Unresolved retained state/recovery references block; no AI retention redesign |
| AiDispatch/Budget/Reservation PROTECT, ai0002 not applied development | No AI behavior changed | Inspect actual tables; no forced missing-table query/migration; present references block |
| Client/ShareLink/Invoice/Payment, no Profile/Workspace/Task FK | Unchanged | No tenant inference and no deletion; finance/audit retention remains protected |
| Global User, Sessions, account security tokens | Unchanged | Never a tenant purge target |

## Financial and Invitation retention

Current approved analytics are live joins through latest Review → Deliverable →
Task. Cascading approved/snapshot history would erase historical totals. V1 blocks
that purge and also retains all other Review history per the resume instruction.
Operational analytics exclude effectively deleted Tasks; historical
financial approval totals retain eligible old snapshots under current live RBAC.
Trash UI does not expose private compensation or reviewer feedback.

The pre-existing terminal Invitation policy retains metadata for at least12months;
V1 does not repeal it. Such references can keep a Profile in retention hold beyond
its30-day trash deadline. No fabricated identity/backfill, expiry extension,
membership revival or delivery state change is used to make purge possible.

## Transaction, FK and scheduler safeguards

Use existing Profile-first scope serialization, then Workspace/Task locks in stable
order. Avoid joined User locks. Delete/restore/purge races must re-evaluate state
after locks; only one terminal outcome may commit. Audit and resource mutations
share a transaction. A dependency/FK failure rolls the whole transaction back.

Purge preflight computes the exact scoped deletion set and rejects unknown FK
references before deleting. Explicit ordered deletion avoids generic Collector
queries against unapplied AI tables. Database FKs remain the final fail-closed
barrier; there is no disabled constraint, forced CASCADE or manual FK-null bypass.

`TRASH_PURGE_ENABLED` defaults to false and gates both paths. Development
keeps its previously approved enabled flag. The management command defaults to
dry-run and evaluates the automatic path. `--execute` requires the flag and
the 720-hour deadline. Use `scripts/purge-trash.ps1` without switches for the
pre-activation preview and review the affected IDs and associated holds before
approval. Recheck just before enabling.

The existing Windows exporter emits Git-ignored disabled XML for a repeat every
15 minutes, `IgnoreNew`, `StartWhenAvailable`, an interactive lowest-privilege
account and a 10-minute execution limit. The next healthy idle scan starts
within 15 minutes of expiry, with up to 10 additional minutes to process the
entry in that run. The 100-eligible default batch, contention, data holds,
workstation downtime or a signed-out runner can extend the delay. There is no
unconditional time-to-purge guarantee. Approval of the affected list and the
schedule is separate from manual activation.
[Windows repetition interval](https://learn.microsoft.com/en-us/windows/win32/taskschd/taskschedulerschema-interval-repetitiontype-element)

### Development Task Scheduler

The Owner approved development registration on 2026-12-03.
`\HustlyTasker-Trash-Purge-Development` is enabled. Its action runs the
existing `scripts/purge-trash.ps1 -Execute` from `D:\da\HustlyTasker` using
the backend virtualenv and Git-ignored development configuration. It records
sanitized purge counters and exit status in the account-restricted
`.local_backups/HT-TRASH-V1/scheduler-development/run.jsonl`. A failed or
missing command summary produces a nonzero task result. Scheduler-level
failure history can be inspected with `Get-ScheduledTaskInfo`. The Windows
Operational log was disabled at activation and its setting was preserved.

Run cadence is 15 minutes with a 10-minute execution limit. `IgnoreNew`
prevents a new instance while the same task is running. The runner requires
an active interactive Windows session. Current settings prevent starting
on battery and stop on transition to battery. A sleeping or signed-out
machine, unavailable PostgreSQL or retention hold can delay deletion.
[Windows task overlap policy](https://learn.microsoft.com/en-us/windows/win32/taskschd/taskschedulerschema-multipleinstancespolicy-settingstype-element) · [Windows interactive logon](https://learn.microsoft.com/en-us/windows/win32/taskschd/taskschedulerschema-logontype-simpletype)

```powershell
Get-ScheduledTaskInfo -TaskPath '\' -TaskName 'HustlyTasker-Trash-Purge-Development'
Disable-ScheduledTask -TaskPath '\' -TaskName 'HustlyTasker-Trash-Purge-Development'
```

Disabling pauses future starts. Check any in-flight run separately. The manual
purge flag can stay enabled. Production requires its own approval.
[Dry-run and first verified sweep](HANDOVER.md#ht-trash--automatic-purge-enabled-on-development--2026-12-03)

Due candidates are streamed in bounded chunks; the command limit counts eligible
evaluations, not an oldest blocked prefix, so retained records cannot starve later
eligible records. Task and Invitation self-references are deleted as a closed
bulk set, with immediate FK verification inside the purge transaction.
Command output is sanitized JSON with dry_run/scanned/eligible/purged/blocked,
already_absent/errors and allowlisted blocker_counts. A concurrent already-gone
target is a safe no-op, and a restored target is reported as blocked.
Unexpected errors produce a nonzero command result and
do not label the failed transaction as purged. Retention-held rows remain for
later evaluation; permanent holds require a separately approved retention policy.

## Historical isolated implementation verification

Required isolated PostgreSQL coverage: deletion/restoration across Task states,
parent independent flags and expiry, current RBAC/revocation, actual concurrent
operations, approval/Invitation/AI holds, unknown FK, rollback/audit atomicity,
no global User deletion, idempotent due purge and dry-run/disabled execution.
Frontend/browser verify effective absence, Trash pagination/filters, accessible
confirmations and status/error handling. `ai.0002` may be applied only in a
disposable regression database if needed under the latest resume authorization;
it remains forbidden on development. Scoped non-AI test mode remains available.

**HT-TRASH-V1 — IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION AND PURGE APPROVAL.**

Fresh final verification is isolated and does not imply development rollout:

| Gate | Executed result |
|---|---|
| Focused Trash/PostgreSQL migration tests | 59/59 PASS, 11.085 seconds; Python/launcher 0; 43 migrations without AI0002 |
| Corrected read/write role contracts | 141/141 PASS, 19.911 seconds; Python/launcher 0 |
| Full PostgreSQL backend | 1,168/1,168 PASS, 448.046 seconds; 0 failures/errors/skips; Python/launcher 0; 44 disposable migrations including AI0002 |
| Frontend | 1,295/1,295 across 38 files; focused Trash 59/59; final typecheck/lint/build 0 |
| Browser | Eight suites, 44 unique PASS; final repeated Trash 7/7 in 51.1 seconds, Playwright/launcher/backend 0; four viewports, keyboard/focus and axe 0 |
| Harness / launcher safety | 19 and 16 tests respectively PASS |
| Ownership / preservation | Owned test resources cleaned; 834 baseline source files retained, 33 prior migrations unchanged |
| Development read-only metadata | 41 applied records; both new0006 migrations and AI0002 absent; no Trash columns or task-issued writes |

The first full run's 17 failures and the initial obsolete Workspace browser
fixture failure are retained in [PROGRESS](PROGRESS.md), with the actual context
fix and passing reruns. No historical baseline is presented as a current run.
Migration/purge rollout, scheduler activation and retention exceptions remain
separately gated. No development business-row recount or manual UI acceptance
is claimed; no new feature is started.
