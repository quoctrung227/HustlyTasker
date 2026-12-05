# CHANGELOG

## HT-UI-CONSISTENCY — 05/12/2026

Đồng bộ kích thước nội dung, thẻ và điều khiển trên các trang sau đăng nhập. Thanh trên giữ breadcrumb và các thao tác tài khoản trong tầm nhìn khi cuộn.

## HT-SUBTASK-CLEANUP — Development migration complete — 05/12/2026

Development đã áp dụng tasks.0008; 49 migrations, plan rỗng. Xem HANDOVER.md để đối chiếu backup và dữ liệu.

Các checkpoint dưới đây ghi nhận trạng thái tại thời điểm trước rollout.

## 04/12/2026 — HT-SUBTASK-CLEANUP

Đã rút API phân cấp và FK tự tham chiếu khỏi model Task. Migration tasks.0008 đang chờ rollout development. Bản đồ API, schema và quan hệ v5 được cập nhật trong API_DOCUMENTATION.md và DATABASE_SCHEMA.md.

## Final practical completion — 2026-12-04

Reuse the ordinary Task dialog in the Video workflow so managers can edit and save a manual description from the brief and selected frame evidence when generation fails. [MVP handover](AI_MVP.md#final-practical-completion--2026-12-04)

## Video pipeline reliability hardening — 2026-12-04

Document projected Groq schema limits in the Video prompts and reject repeated Vision descriptions across categories. [Contract and acceptance criteria](AI_MVP.md#video-pipeline-reliability-hardening-2026-12-04)

## Unreleased — 2026-12-04 — Video synthesis briefing

- Ask for Video Task titles and descriptions in the manager brief's language
  unless the brief requests a different language. Treat approved observations
  as guidance and omit technical details beyond the brief and supported
  evidence. Grounding and replay checks remain enforced.
  [Verification and live blocker](AI_MVP.md#video-synthesis-blocker-resolution-2026-12-04)

## Unreleased — 2026-12-04 — Video Task count and development activation

- Enable Video on development with the pinned decoder after Evaluation
  cleanup. Clarify the requested Task count in the Video-only synthesis
  prompt and keep steps in descriptions. The local validator still rejects
  mismatched counts. The live rejection and offline regression are recorded
  in [AI MVP](AI_MVP.md#consolidated-acceptance-2026-12-04).

## Unreleased — 2026-12-03 — Compact Dashboard

- Bring recent authorized organizations above the work indicators. Show three
  prioritized work items and three recent notifications, using the existing
  Task and notification access rules.

## Unreleased — 2026-12-03 — Editor personal analytics

- Count currently assigned Editor work and split started estimates from
  completed compensation snapshots. Remove transferred and deleted work from
  personal totals. Use personal metric cards and keep employee and chart data in
  their existing authorized scopes. [Task design](TASK_REASSIGN_ANALYTICS_V1.md)

## Unreleased — 2026-12-03 — Editor Start and Task access

- Show the current Editor's assigned Task as a limited list card until Start.
  Open detail after the locked state transition succeeds. Remove the former
  Editor's access when management withdraws or transfers the assignment.
  Apply the same boundary to documents, pay, discussion, submissions and reviews.
  [Task design](TASK_REASSIGN_ANALYTICS_V1.md)

## Unreleased — 2026-12-03 — Development Trash scheduler

- Enable the approved 15-minute Windows task after a zero-due dry-run.
  Forward the purge command's exit status and output for the restricted
  scheduler log. [Activation evidence](HANDOVER.md#ht-trash--automatic-purge-enabled-on-development--2026-12-03)

## Unreleased — 2026-12-03 — Trash retention policy

- Allow confirmed manual permanent deletion from the moment of soft deletion.
  Apply the 30-day threshold only to restore expiry and automatic purge.
  Provide a disabled 15-minute Windows schedule template. [Design](TRASH_V1_DESIGN.md)

## Unreleased — 2026-12-03 — Trash permanent delete

- Reject cross-Workspace parent references at purge, display unsafe dependency
  blockers on the affected rows and refresh Trash after a refused or uncertain
  purge without resending the mutation. [Design](TRASH_V1_DESIGN.md)

## Unreleased — 2026-12-02 — Vision observation category guidance

- Map visible text, colors, shapes and layout to their existing
  Vision categories. Keep VERIFY with UNKNOWN and preserve the
  existing validator.
  [Vision blocker report](AI_VISION_BLOCKER_RESOLUTION_REPORT.md)

## Unreleased — 2026-12-02 — Vision prompt coverage

- Ask Vision to inspect visible text, main colors, shapes and layout
  in order. Update the existing wire prompt assertion.
  [Targeted verification](AI_TARGETED_QUALITY_COMPLETION_REPORT.md)

## Unreleased — 2026-12-02 — Vision and Feedback prompts

- Ask Vision to return independent, image-grounded claims. Direct
  Feedback to analyze the selected source text when focus is blank
  and cite evidence for each issue.
  [Offline verification](AI_FINAL_QUALITY_FIX_REPORT.md)

## Unreleased — 2026-12-02 — Video synthesis input budget

- Compact the synthesis prompt and run the existing encoder before
  persisting a synthesis claim. Preserve the selected evidence and
  brief on input-budget rejection. Verify the eight-finding request
  against exact copies of the saved Vision receipts.
  [Offline report](AI_PHASE3B_SYNTHESIS_BUDGET_FIX_REPORT.md)

## Unreleased — 2026-12-02 — Controlled Live V2 preflight

- Pin the fixed launcher and matching rehearsal evidence. Recognize the
  single reviewed pre-dispatch abort by its exact run and evidence hashes.
  [Phase 3B result](AI_PHASE3B_CONTROLLED_LIVE_ACCEPTANCE_REPORT.md)

## Unreleased — 2026-12-02 — Controlled Live V2 launcher

- Separate the rehearsal receipt and loopback port variables from the
  dot-sourced Django launcher's parameters. Add a fake-only switch that
  runs live receipt validation before the isolated bootstrap.
  [Phase 3B evidence](AI_PHASE3B_CONTROLLED_LIVE_ACCEPTANCE_REPORT.md)

## Unreleased — 2026-12-02 — Offline evaluation model labels

- Accept a namespaced saved model label such as `openai/gpt-oss-120b` in the
  offline evaluation CLI. Case IDs retain their previous validator.
  [Phase 3A report](AI_PHASE3_FINAL_QA_REPORT.md)

## Unreleased — 2026-12-01 — Website AI workflow, Phase 2

- Video upload announces the configured per-upload ceiling. At 6,000 TPM,
  the standard synchronous upload can plan one frame in a fresh window.
- Transfer edited Feedback actions into the existing Task comment composer.
  Sending is an explicit, normal comment action with existing permissions.
- The isolated v2 runner exercises partial coverage and terminal provider
  failures with fake transport and real FFmpeg, PostgreSQL and Django.
  [Phase 2 report](AI_PHASE2_WEBSITE_INTEGRATION_REPORT.md)

## Unreleased — 2026-12-01 — Video AI core, Phase 1

- Record valid empty Vision responses as `NO_EVIDENCE` for review and keep
  per-frame usage. Retain validated siblings of a blank observation and
  show a warning and coverage before the manager approves a partial result.
- Remove unmeasured model HEX codes and qualify unsupported visual claims.
  Require direct observation and approved source references for completion
  criteria in the editable Task draft. Preserve manager-selected deadlines
  and edited estimates.
- Extend keyless FFmpeg and browser regression for full, partial and empty
  outcomes. [Phase 1 report](AI_PHASE1_VIDEO_CORE_REPORT.md)

## Unreleased — 2026-11-28 — Continue after an empty video frame result

- Continue to the next frame after a reconciled empty-list or blank-description
  response for the current frame. Keep safety stops and count every send.
- Preserve noncontiguous successful frames and list recorded failures. Require
  a direct observation for all new video proposals and consent for partial ones.
- Replay the recorded empty first frame in focused Django and browser tests.

## Unreleased — 2026-11-28 — Partial video analysis recovery

- Retain validated frame results on a known frame failure within the existing
  schema. Report the failed frame and completed/expected count.
- Require explicit consent and direct evidence before drafting from a partial
  result. Offer the existing text generator when the video lacks evidence.
- Keep blank observations invalid and replay the three synthetic Qwen responses
  in focused regression tests.

## Unreleased — 2026-11-28 — Video grounding and manager review

- Separate visual evidence, approved production techniques, unverified
  claims and manager input in the existing video review flow.
- Reclassify unsupported vision claims, verify selected provenance, and
  reject recognizable unsupported technical requirements in video drafts.
- Add offline replay of the two real synthetic completions and a paced,
  four-dispatch fake runner over three actual extracted JPEGs.

## Unreleased — 2026-11-28 — Groq single-frame controlled retest

- Added ACL-restricted acceptance receipts for synthetic content and
  provider usage before validation. The revised harness passed 15 guard
  tests and four fake runner scenarios.
- The live Qwen/GPT-OSS pair passed strict schema, quota and isolated Task
  persistence checks. Recorded the motion-grounding flaw that remains for
  Owner review. Development data and migration state were preserved.

## Unreleased — 2026-11-28 — Groq Vision token accounting

- Accept structurally valid vision usage below the documented image allowance
  and log the count discrepancy. Keep the original reported usage and the
  separate reference estimate. Retain the full per-dispatch reservation in
  the shared and model rolling quotas for that response.
- Prepare a separate controlled retest window with a durable two-attempt
  ceiling, a 61-second interval and an exact 908/355-token fake response.
  Keep the stopped historical window and its receipts intact.

## Unreleased — 2026-11-28 — Controlled video acceptance

- Added a dedicated synthetic acceptance runner and a durable dispatch guard
  for one bounded Groq window. Validated the complete flow and failure cases
  using fake transport on isolated PostgreSQL.
- The real window stopped after one Qwen response reported usage below the
  existing image accounting floor. The dispatch latch and evidence were
  retained. Development schema and data were preserved.

## Unreleased — 2026-11-28 — Video reference analysis

- Added an opt-in video lane with consent, local isolated FFmpeg decoding,
  quota-bounded Groq Vision, sampled frame citations and editable text synthesis.
- Added `ai.0005_video_analysis` and a bounded manual command for expired
  structured payloads. Applied that migration alone on development after a
  verified backup and isolated restore. History went from 47 to 48 with
  legacy rows preserved. Controlled live acceptance is pending.
- Reused the flat proposal preview, estimate editing, confirmation and
  rejection flow and preserved the text generator option.
- Cleared the Groq key field in tracked `.env.example`.

## Unreleased — 2026-11-28 — Vietnamese UX and feedback source selection

- Added select-all and clear-all for eligible comments across Task pages,
  a selected count, and visible source and provider input limits.
- Localized web labels and status/role display across existing flows. AI draft
  dates use the shared Vietnamese date and 24-hour time inputs. Analytics
  and budget values use Vietnamese display conventions.
- Prompts request Vietnamese text from both live providers and preserve source
  quotes. The adapters expose `INPUT_TOO_LARGE` before sending oversized input.
- Documented the proposed video analysis design and schema approval gate.

## Unreleased — 2026-11-27 — HT-AI-MVP Groq development rollout

- Applied only `ai.0004_groq_governance` on development after verified backup
  and isolated restore. Exactly three CHECKs expanded. Legacy rows remained
  intact and live stayed disabled.

## Unreleased — 2026-11-27 — HT-AI-MVP Groq integration

- Added a fail-closed server selector, Django dispatch and React metadata for
  Groq. OpenAI remains explicitly selectable with the existing USD budget.
- Added `ai.0004_groq_governance` and provider-specific rolling token and
  request quotas. The optional isolated acceptance setting pins the synthetic
  inputs and allows at most one durable provider attempt per feature.

## Unreleased — 2026-11-27 — HT-AI-MVP Groq adapter

- Added a standalone Groq Chat Completions adapter, verified with fake
  transport and the current Generator and Analyzer validators. Durable provider
  selection needs Owner approval for three governance constraints.

## Unreleased — 2026-11-21 — HT-AI-MVP Task schema rollout

Applied only `tasks.0007_task_estimated_hours` to development after protected
backup and isolated restore/migration rehearsal. Legacy data is preserved and
all five original Tasks have NULL hours. Controlled live test approval remains
pending. See [HANDOVER](HANDOVER.md).

## Unreleased — 2026-11-21 — HT-AI-MVP estimated hours

Added editable estimated hours to live Generator drafts and persisted the approved
decimal or null at Task confirmation. Task list/detail expose the stored value.
Manual Task requests keep their existing allowlist. The development rollout
of `tasks.0007_task_estimated_hours` is recorded above.

## Unreleased — 2026-11-21 — HT-AI-MVP development rollout

Applied only `ai.0002_dispatch_governance` and `ai.0003_proposal_rejection`
on development after protected backup and isolated restore rehearsal. Verified
catalog and legacy data preservation. Real provider acceptance remains pending.

## Unreleased — 2026-11-21 — HT-AI-MVP implementation

Added an explicitly enabled backend OpenAI Responses path for Task Generator
and Feedback Analyzer. Added model output validation, shared durable quota and
usage, flat editable drafts, terminal rejection and grounded feedback citations.
Added the offline evaluation harness and the isolated fake transport browser
suite. Real provider use remains separately gated.
See [AI_MVP](AI_MVP.md) and [HANDOVER](HANDOVER.md).

Lịch sử thay đổi của dự án HustlyTasker.

## Unreleased - 2026-11-20

### HT-TRASH-V1 — controlled development migration complete

**HT-TRASH-V1 — DEVELOPMENT MIGRATION COMPLETE — PENDING OWNER MANUAL ACCEPTANCE.**

Applied only workspace0006 (10:47:47.315037 UTC) then tasks0006
(10:48:00.223314 UTC) after new restricted 141,777-byte custom backup, full archive
read/actual isolated restore, scoped rehearsal and exact planner/preservation
gates. Each native migration process exited 0. Development history 41 → 43,
tables remain 31; all original business rows/hashes and schema definitions remain,
with only nine nullable legacy-NULL columns and three CHECKs/FKs/due indexes plus
three FK indexes. Content types/permissions remain 27/108; AI0002 is UNAPPLIED.
Fresh isolated 59/59, 46 read-only handler and 27 HTTP GET direct/proxy checks
pass, exits 0. Official backend/Vite loopback startup and final preservation pass;
861 baseline files and all 35 migration hashes remain, with no runtime change.
Backup retained; owned rehearsal resources cleaned. Purge flag false, no purge
process or registered/enabled schedule; no development test fixture, email/AI
call, commit/push or deployment. See [rollout evidence](TRASH_V1_ROLLOUT.md).

### Historical HT-TRASH-V1 implementation verification before development rollout

Source adds deletion metadata and 720-hour deadlines to Task, Workspace
and Profile, Trash APIs, React Trash navigation and server-controlled actions.
Effective deletion suppresses business access without changing archive or Task
status; restore leaves assignment/membership flags intact. Operational analytics
omit Trash while approved snapshots remain under current financial RBAC.

Owner selected conditional purge/no ledger. Remaining Review/financial history,
Invitation retention and unresolved Audit/FK/AI references block unsafe removal;
AuditLog and global Users are retained. Purge is disabled by default; command and
disabled schedule export do not enable a development job. Two candidate migrations
are not applied development. Focused PostgreSQL59/59/full frontend1295 and quality
checks and real isolated Trash browser7/7 pass; work/collaboration regressions
also pass7/7each. First full backend:1,167 tests,17 failures,exit1. Fixed missing
authenticated context in five manual Profile/Workspace mutation serializers,
which incorrectly returned can_delete=false on creation; current-role read/write
contracts now pass141/141. Corrected full backend1,168/1,168 passes in448.046s,
0fail/error/skip, actualPython/launcher0 and owned cleanup;44 disposable migration
records include AI0002 only there. Reassignment/Workspace browser4/4each pass,
bringing the eight suites to44unique PASS; final post-spec typecheck/lint/build
pass. Final Trash rerun7/7 PASS51.1s, source audit and owned cleanup pass; repeated
Trash tests are not double-counted. All33 prior migration hashes remain unchanged,
and final read-only development metadata remains41migrations/noTrashcolumns/noAI2.
**HT-TRASH-V1 — IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION AND PURGE APPROVAL.** Historical
counts below are not new Trash verification. See [design](TRASH_V1_DESIGN.md) and
[HANDOVER](HANDOVER.md).

## Unreleased - 2026-11-13

### HT-ORG-INVITATION-V2 — Development rollout complete, Owner manual acceptance pending

Applied only workspace.0005_account_invitations11:44:56.741107Z then
notifications.0004_invitation_context11:44:58.160588Z after fresh read-only
identity/plans, protected132398-byte custom backup, actual isolated restore and
19synthetic API/service smoke checks/locmem only. Development history39→41 and
tables29→31; all prior business/metadata row fingerprints preserved, with only
expected2content-type/8permission additions and new quota tables empty. Existing
legacy2rows(ACCEPTED/REVOKED,SENT) unchanged; no real PENDING row existed, so
pending-token compatibility used a synthetic isolated fixture. AI0002 remains
UNAPPLIED/no governance tables. Official backend/Vite loopback startup,5read-only
Owner-handler projections and25HTTP GET direct/proxy checks PASS, exits0 and
final preservation0. This is not manual or authenticated browser acceptance.
Previous1108backend/1236frontend/25browser test counts are implementation history,
not rerun rollout results. Initial verifier-only corrections are retained in
[rollout evidence](ORG_INVITATION_V2_ROLLOUT.md); no runtime/migration source,
`.env`, genuine mail, live AI, commit/push/deploy or automatic rollback changed.

### HT-ORG-INVITATION-V2 — IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION APPROVAL

Implemented account-only new invitations, privacy-filtered registered-account
search/picker, personal inbox/ID decisions and typed Web invitation notifications
without pre-existing Profile membership. SMTP failure no longer invalidates a
committed Web invitation; retries use the same Invitation/expiry with durable
attempt quotas. Kept current-month Workspace grant/rejoin cleanup/ADMIN inheritance,
legacy token handling until expiry, role ceilings, SessionAuthentication and CSRF.
New source migrations workspace0005 and notifications0004 remain unapplied to
development. PostgreSQL locks/records enforce approved rolling send/search/mail
limits. Corrected invalid search error mapping, account email-reuse collisions
and implicit joined-User lock ordering; added security/concurrency/migration/UI
tests. Corrected focused 62/62 and full backend 1108/1108 PASS; final frontend 1236
tests / 36 files, quality and six final real browser suites 25/25 pass with actual
exits 0 / owned cleanup. Initial invalid-search errors and browser locator/native
search Escape test failures are retained with their final corrected evidence.
No development/environment/real-email/provider/deployment change is authorized.

### HT-ORG-INVITATION-V2 — Specification and source audit only

Preserved the Owner's full specification in [ORG_INVITATION_V2.md](ORG_INVITATION_V2.md)
and added source-backed gaps, proposed account-bound API/schema/Notification/UI,
legacy compatibility, security/concurrency/BR-E tests and seven pending decisions.
Existing five statuses/delivery states are reused in the proposal. Documented
SENT/token constraints, Task-only notification scope and BR09 current-month grant
conflict, including stale Workspace access cleanup on rejoin. Applied existing
UI UX Pro Max guidance to design only. No runtime/schema/env/DB/mail change or
new backend/frontend/browser test result. Status: DESIGN READY — PENDING OWNER
DECISIONS; implementation and migrations not authorized.

### HT-DB-REASSIGN-ANALYTICS-SAFE-ROLLOUT-01 — Controlled development rollout verified

**DEVELOPMENT ROLLOUT COMPLETE — PENDING OWNER MANUAL ACCEPTANCE.**
Applied only reviews.0003_review_compensation_snapshot06:27:28Z and
notifications.0003_task_unassigned06:27:29Z after fresh backend1056/1056 PASS,
frontend1182/1182/quality0, protected custom backup/archive checks, actual isolated
restore/two-target rehearsal and writer/preservation gates. Development history
37→39, business rows retained, tasks.0005 APPLIED, ai.0002 UNAPPLIED.

Official new Django/Vite loopback startup,19HTTP GET checks, native read-only
Owner API smoke, system/model/constraint/index and final data-preservation checks
PASS. No browser suite rerun or manual Owner UI acceptance is claimed. Backend
Python/launcher0; all owned test/rehearsal resources removed, backup retained.
ai.0002 ran only within a separate disposable full-test database under explicit
Owner approval, never development or restored rehearsal. No runtime/migration/
.env/credentials change for this rollout; no automatic rollback/restore, real
mail/AI request, public deployment or next feature. The first private CHECK SQL
rendering comparison stop is retained with its successful strict-verifier-only
repeat. [PROGRESS](PROGRESS.md) and [HANDOVER](HANDOVER.md) own detailed receipts.


### Historical rollout stop before test-isolation approval

Owner conditionally authorizes only reviews.0003_review_compensation_snapshot
and notifications.0003_task_unassigned on local development after fresh full
regression, new real custom backup, restore of that archive to isolated
PostgreSQL, exact scoped plans and coordinated shutdown of old backend writers.
Fresh frontend1182/1182 PASS46.46s/npm0, typecheck/build0/Vite15.99s and
Biome112files0. Read-only Django preflight06:03:20Z validates37records, exact
single-candidate/noAI plans, no drift and valid constraints/indexes; fresh
development has29tables/5Users/2Sessions/5Tasks/3Deliverables/0Reviews/
9Notifications/42Audits and0app connections/no8000or5173server. Full backend
NOT RUN: AI governance migration tests require ai.0002 on disposable full-test
PostgreSQL, so the absolute AI-migration ban needs one scope clarification.
Candidate authorization is not requested again. **ROLLOUT BLOCKED — DEVELOPMENT
STATE PRESERVED** pending that answer; no backup/restore, APPLIED or startup
claim. The prior preflight proved old Review writers fail23502 and snapshot/event rollback
has data-loss/constraint limits; those limits remain and no automatic rollback
or restore over development is authorized. No migration source or business rule
is changed for this rollout. [HANDOVER](HANDOVER.md) will record actual new
evidence, source/data preservation and final Owner manual acceptance boundary.
No ai.0002 development/rehearsal apply, production, deployment or next feature.
Final read-only preservation06:05:25Z PASS: exact fresh29-table data/schema/history
fingerprint before=after886193d95cb05c6cbc54ffed2e481ac97d9652452b78463b5f46d7d21bb81937;
37records/5Users/2Sessions/5Tasks/3Deliverables/0Reviews/9Notifications/42Audits
retained, candidates/ai.0002 UNAPPLIED. No process stopped, full backend/archive/
restored rehearsal/apply/startup NOT EXECUTED. This is a preserved stop checkpoint,
not completed rollout or Owner manual acceptance.

### HT-TASK-REASSIGN-ANALYTICS-OWNER-PREFLIGHT — SRS correction

**BUSINESS PASS — MIGRATION PREFLIGHT PASS WITH COORDINATED WRITER STOP REQUIRED.** The Owner supplied SRS V3
section4.2.1, superseding the prior unassign-preserves-status interpretation.
The service audit confirms the prior code really kept ASSIGNED/WORKING; this was
an implementation mismatch, not an inaccurate description of otherwise-correct code.
Corrected unassign to PENDING while retaining assignment history, submissions,
reviews, atomic audit/notifications, locks and live authorization. Transfer from
WORKING remains ASSIGNED; REVIEW/COMPLETED ordinary actions remain denied.
Fresh guarded isolated PostgreSQL158/158 PASS60.885s, launcher/Python0/cleanup0;
seven migration tests demonstrate legacy false/NULL preservation and the actual
compatibility/reversal boundaries. The37-record schema-equivalent baseline matches
development; each exact forward plan applies only one candidate, final39 records,
no ai.0002. This is synthetic fixture/schema reconstruction, not backup/restore.
Old Review writers fail23502; reversing snapshots loses amounts and reversing the
Notification CHECK with new events fails atomically. Coordinated activation is
required; no automatic rollback is authorized. Full frontend1182 PASS46.81s/npm0,
lint112files0; typecheck/build0, Vite10.33s/chunk639.43kB advisory. Guarded real
browser4/4 PASS47.7s, run e8cbb590088b42dfba66b8b568d7025e; launcher/Playwright/
backend0 and owned DB/resource cleanup, actual UI removal asserts PENDING.
Final read-only preservation05:43:43Z PASS: exact29-table schema/data/history
fingerprint,37migrations/5Users/2Sessions/4Tasks/38Audits retained; candidates and
ai.0002 UNAPPLIED, tasks.0005 APPLIED,0owned test resources. Full backend1051 was
not rerun here. [HANDOVER](HANDOVER.md) owns fresh receipts; development approval
is PENDING and this task stops at OWNER APPROVAL GATE.

### HT-TASK-REASSIGN-ANALYTICS-V1 — Candidate reassignment and real analytics

**IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION APPROVAL — OWNER REVIEW GATE.**

Historical V1 evidence below; its preserve-status unassign behavior is superseded
by the Owner preflight correction above. The earlier code/tests are retained as history.

- Add scoped POST unassign and extend existing assign with optional reason and
  paired expected assignment ID/timestamp. New confirmed UI always supplies the
  pair; stale/ABA requests conflict. Existing locks/one-active constraint and
  business history are preserved. Unassign keeps status; reassign keeps the
  existing ASSIGNED transition; pending/finished/cancelled review states reject.
- Emit TASK_UNASSIGNED to the eligible previous worker and existing TASK_ASSIGNED
  to the new worker atomically with mutation/audit; no mail, callbacks or AI.
- Add read-only scoped analytics APIs and sidebar Thống kê: six creation-cohort
  KPI, HCM date filters, exact-string VND totals with coverage, status donut,
  approval-event monthly trend and paginated employee/detail results. Nonmanager
  SELF and current compensation permissions constrain server payloads.
- Capture compensation at future approval in an additive Review candidate;
  historical amounts stay unknown, never recalculated from today's Task price.
  Acceptance credit uses the approved Deliverable uploader, independent of later
  responsibility. No payment, payroll, revenue or profit claim is introduced.
- Candidate migrations reviews.0003_review_compensation_snapshot and
  notifications.0003_task_unassigned are prepared for isolated verification.
  **Development application is not authorized/performed by this task.** Existing
  tasks.0005 APPLIED and ai.0002 UNAPPLIED must be retained. Final verification,
  preservation and Owner review status are recorded in [HANDOVER](HANDOVER.md).
  Isolated test success does not imply development UI readiness or Owner manual
  acceptance before the separately approved candidate rollout.
- Fresh frontend full1181/1181 PASS51.84s/npm0, focused279/279 PASS37.61s;
  typecheck, Biome112files and production build0/24.76s. Chunk639.38kB advisory
  remains. Fresh full isolated PostgreSQL1051/1051 PASS373.676s, launcher and
  actual Python0; dependency/Django/model/graph/full-chain checks and owned
  cleanup PASS. First full fixture chronology failure and interrupted corrected
  run remain separate evidence. New isolated real browser4/4 PASS35.8s, actual
  launcher/Playwright/backend0 and cleanup; four-size responsive, keyboard/focus,
  axe0 and dashboard/dialog PNG inspection verified. Initial new-test locator
  failure fixed only by accessible combobox selection; runtime/assertions remain.
  Eight affected browser suites37/37 PASS; combined final41/41 across9 passing
  suites,0failed/0skipped/all actual exits0. Failed attempts remain distinct.
- Final resume→2026-11-13T05:24:15Z29-table data/schema/history fingerprint exact;
  37migrations/5Users/2Sessions/4Tasks/3Deliverables/38Audits retained. Independent
  November11 activity explains the older35→38Audit difference; whole-task equality
  from November10 is not claimed. Both candidates/ai.0002 remain UNAPPLIED,
  Task0005 APPLIED;4backend/10browser run cleanup leaves0owned resources. No
  development write/migration/fixture, real mail/AI, commit/push or deployment.

## Unreleased - 2026-11-10

### HT-FE-TASK-ASSIGNEE-NAME-FIX-01 — Serve the current assignee DTO locally

- Confirmed the old --noreload Django server was still answering8000 while a
  second process also existed. Its serializer predated display_name; health-only
  success had not proven the new code was serving. Name/username, DTO and query
  invalidation logic were already correct and are unchanged.
- Restarted only verified project runserver families; one fresh backend now
  answers direct/Vite-proxied marked GETs. The existing development launcher now
  refuses an occupied loopback port before private environment loading; two
  focused socket tests prevent the ordinary duplicate-start recurrence.
- Fresh PostgreSQL59/frontend122/launcher15 PASS, actual exits0; typecheck/lint/
  Django checks PASS. Read-only4existing Task list/detail handlers expose matching
  current names. Full29-table development fingerprints preserved,37migrations;
  tasks.0005APPLIED/ai.0002UNAPPLIED. No Django/React business code, schema, RBAC or pay change,
  fixtures, live email/AI, commit or deploy. Owner reload acceptance pending.

### HT-FE-TASK-UX-REFINEMENT-01 — Task detail, linked submissions and names

- Task-only description card keeps desktop24rem/fixedheading and keyboard-
  focusable internal verticalscroll, mobileboundednaturalheight and wrappedlong
  tokens. Adjacentfacts keep ownheight; no modeldescription truncation.
- Group from/toUTCdatefilters into one stacked nativefieldset with aligned
  actionrow; queryparams/timezone/validation unchanged. Existingteal/neutral
  design/tokens retained; nativeelements and narrowly justified scrollfocus.
- New product submissions/resubmissions accept HTTP(S)URLmax500 in existing
  file_url; legacy storedtext/path and each revision remain readable. No upload,
  URLfetch/preview/storage/schema/migration. Vietnamese form/section/Mởsảnphẩm,
  safe anchorattributes and explicit unknown-outcome recovery/noautoreplay.
- Addread-only active_assignment.display_name for current readable scoped
  identity; safefullname/username/generic orNULLunavailable, noUUIDlabels/perTask
  rosterrequests. Existing TaskAssignment, execution/pay/edit/RBAC unchanged.
- Fresh backend191/full996,frontend1123/quality and37/37realbrowsercases across
  8suites PASS with actual launcher/test/backend exits0; responsive/keyboard/
  axe0 and current screenshots verified. No history counts reused as fresh tests.
- Exact29-table development fingerprints/schema/history/sequences preserved;
  37migrations/5Users/2Sessions/3Tasks/2Deliverables unchanged, tasks.0005APPLIED,
  ai.0002UNAPPLIED. Existing local launchers started Django8000/Vite5173;9/9
  anonymous GETsmokes and read-only ORM passed.618originals/22tested source hashes
  checked,59initialdirtypaths retained,0owned test resources;13docs synchronized.
  No developmentmutationtests, provider/mailcalls, commit or deploy. OwnerUI
  acceptance remains pending at HT-FE-TASK-UX-REFINEMENT-01 OWNER REVIEW GATE.

### HT-DB-TASK-BRIEF-ROLLOUT-01 — DEVELOPMENT MIGRATION COMPLETE

- Owner-approved development-only `migrate tasks 0005_task_brief --noinput`
  applied successfully after fresh targetedplan, restricted externalcustombackup,
  archive integrity, isolatedrestore and migration rehearsal.36→37records; only
  Task0005 added. ai.0002 remains UNAPPLIED; no migration source altered.
- Verified5nullablecolumns/nonnegativeCHECK and exactlegacyTask/allotherbusiness
  preservation, including Users/Sessions/membership/assignments/invitations. No
  backfill/default, deleted rows, public rollout or datafixtures. Backup retained.
- Existing Django/Vite launched on loopback; system/modeldrift/targetedgraph and
  Task ORMreadPASS,9read-onlyHTTPchecksPASS, no500 or postsmokedatachange.
- Preserved first rehearsal connectivityfailure and fixed only disposabletarget
  routing; SQLrestore was successful and no migration attempted in that first
  target. Subsequent complete rehearsalPASS/cleanup. No runtime/RBAC/SMTP/AIcode
  changes or livecall, no automatic rollback/restore. OwnerUIacceptance pending;
  old fulltests remain labeled historical, not claimed as rerun here.

### HT-FE-TASK-COMPENSATION-RBAC-01 — IMPLEMENTATION COMPLETE / OWNER REVIEW

- Owner supersedes broad Task-reader compensation visibility. Live tenant-safe
  SQL projection permits current Profile managers, Workspace Admin or effective
  ACTIVE assignee only; other readers receive NULL in every shared Task DTO.
  Batched authorization avoids Task-list N+1 and ignores stale assignment caches.
- Inspection-only Task Admin excludes compensation; staff/global Django model
  permission cannot reveal this new field. Metadata write services, single ACTIVE
  assignment, archived read policy, URLs/deadline and workflow remain unchanged.
- Correct React privacy/read-only copy; add response/DOM/cache/role tests and
  real browser Network checks including reassignment. No new client permission
  inference, backend grant, schema/migration, email/provider or development write.
- Targeted164/full969 PostgreSQL, focused159/full1067frontend, quality and43real
  browser cases PASS with actual exits0/ownedcleanup. Includes Network/DOM and
  current-assignee reassignment privacy, read versus write, revoked/stale roles,
  exact VND, no list-query growth, CSRF/tenant and earlier workflow regressions.
  Full suite initial unchanged Workspace focus-test failure, unchanged21test and
  full1067repeats retained. No Workspace product/test workaround introduced.
- All29-table development fingerprints/schema/history/sequences preserved,
  36migrations/5Users/2Sessions and Owner rows unchanged; tasks.0005/ai.0002 remain
  UNAPPLIED.12source hashes/617baseline originals and prior dirty work preserved;
  12 affected docs synchronized. Final verification is tracked in HANDOVER; rollout needs Owner
  approval for tasks.0005. Previous brief results below are historical and its
  all-reader compensation policy is superseded, not current behavior.

### HT-FE-TASK-BRIEF-24H-VI-01 — CANDIDATE VERIFIED / DEVELOPMENT APPROVAL PENDING

- Four nullable HTTP(S) document URLs and exact whole-Task expected VND pay;
  strict shared validation, digit-string API, changed-name-only audit and existing
  Task read/edit RBAC. Candidate tasks.0005 only; no dev apply/backfill.
- Grouped Create/Edit/Detail fields, safe document actions/empty states and exact
  grouped pay. Controlled Vietnamese calendar/date+24h minute inputs, unchanged
  device-local→UTC policy, preserved drafts/edit baselines and legacy AI helpers.
- Ordinary hierarchy controls/queries removed without deleting Task/Subtask/API/
  assignment/review/AI data. Old browser hierarchy-creation expectations adapted
  to explicit absence and historical child preservation, not fake UI E2E.
- Focused132/full937 PostgreSQL and final1047frontend PASS, actualPython/launcher0;
  quality0/build20.37s. Final real Brief4+regression43=47/47 PASS/actual exits0 and
  ownedcleanup, four-sizeaxe0/keyboard/focus/reflow and image inspection. Corrected
  calendar accessible names and small mobile month/year layout; old stability
  test selectors adapted with stronger URL/pay privacy assertions. All attempts
  distinguished, no assertion weakening or hidden failure.
- Final READ ONLY29-table fingerprints/schema/history/sequences unchanged,
  36migrations/5Users/2Sessions and allOwner rows retained; tasks.0005/ai.0002
  unapplied, candidate columns absent.778originals/31task sources preserved,
  initial30dirty work retained;0testresources across15runs,12docs synchronized.
  No SMTP/Workspace/AI/environment change, real mail, development Task manual
  acceptance or production rollout. Stop for independent tasks.0005 Owner approval.

### HT-FE-WORKSPACE-INHERITANCE-01 — IMPLEMENTATION COMPLETE / OWNER REVIEW GATE

- Owner approves migration-free atomic source membership/role snapshots at
  Workspace creation and explicit fixed-MEMBER initial selection; old omitted
  options remain manual. Implemented paginated manager-only safe preview and
  existing React create form integration, source selection/roles/exclusions and
  first-Workspace MEMBER checkboxes; drafts survive normal auth refresh.
- Invitation accept grants only an absent assignment in exact current UTC
  ACTIVE month, preserving revoked history and inherited Profile governance.
  No tasks/source mutations, schema/AI/SMTP changes or real email.
- Final targeted132/full905 PostgreSQL, focused68/full955 frontend and24real
  isolated browser tests PASS; quality/actual child exits0 and owned cleanup.
  Four-sizeaxe0/keyboard/focus/reflow and scrolled PNG inspection pass. Test-only
  normalization/seed-order/AuthProvider fixture failures corrected with runtime
  policies/assertions intact; historical failures distinguished in HANDOVER.
- Full29-table data/schema/history/sequences unchanged,36 migrations/5 Users/
  2 Sessions and Owner rows retained; ai.0002 UNAPPLIED.772 originals/19 frozen
  code hashes preserved,0 resources across11attempts/runs;11 docs synchronized.
  No real Gmail/Owner manual website mutation/remote CI/deploy claimed.

## Unreleased - 2026-11-09

### HT-FE-INVITATION-DELIVERY-FIX-01 — APPLICATION FIX VERIFIED / REAL EMAIL CONFIGURATION PENDING OWNER

- Diagnosed the real configuration failure using the approved local loader and
  no-send Django preflight: console is intentionally refused for credential
  email, SMTP host/username/password absent. Read-only Invitation/audit counts0
  confirm no hidden FAILED record. No security guard or backend service changed.
- Fixed create/resend page reset so new/replacement/FAILED rows appear on page1
  after explicit mutations; normal refetch keeps page/draft. Kept503 resend error
  in scoped parent state when its old row leaves the list. Added truthful static
  configuration/uncertain-persistence guidance without raw transport errors.
- Added10 real-commit backend fake-transport tests and6 UI pagination/error cases;
  backend48/UI32/full frontend908 and type/lint/build PASS. Added dedicated gated
  isolated locmem fail-once suite; real browser2 PASS verifies durable FAILED,
  duplicate409, explicit resend200/new ID/fake SENT and replay denial. Final
  Members4/Workspace4/stability4/foundation6 complete20/20 real browser cases,
  actual exits0/owned cleanup. Final09:15:53Z29-table development preservation
  exact,36 migrations/5 Users/2 Sessions retained,ai.0002 unapplied. Initial
  test-only detached nav/status expectation fixes remain recorded in HANDOVER.
- Clarified console behavior in .env.example comments only; original assignments
  remain identical. Documented exact private SMTP setup and separate Owner authorization before
  genuine email testing. No credentials/provider/runtime settings, persistent
  database, schema/AI or deployment change. Real email remains unconfigured/
  unverified; simulation success is not reported as delivery to a real mailbox.

### HT-FE-WORKSPACE-MEMBERS-01 — IMPLEMENTATION COMPLETE / OWNER REVIEW GATE

- Added manager-only paginated Workspace member-candidates read and additive
  current/per-row capabilities on the existing roster; same-Profile active
  identity, lazy authority rechecks, no User/email directory or new write policy.
- Extended existing inline Workspace Members with grant, confirmed role update/
  revoke, inherited-access warnings and safe current-context display. Reused
  locked services/ADMIN-MEMBER-VIEWER ceilings, Session/CSRF and Task assignment.
- Added User/Profile/Workspace cache scopes, abort/stale-response guards and
  stable refresh behavior. Actual404 purges lost work scope;403 roster preserves
  legitimate Task reads. Native fieldset+small style reset provides semantic
  action grouping without changing visual direction or mutation handlers.
- Added24 PostgreSQL API/integration/query tests,67 client and34 UI tests plus4
  real browser cases. Backend95/full863, client67/finalUI34 and quality0 PASS;
  broader frontend902 passed once before the final semantic-only reset. Current
  Workspace4+Members4+stability4+foundation6=18/18 browsers PASS, actual exits0
  and owned cleanup verified. Final08:17:28Z29-table development data/schema/
  history/sequence/identity proof exact;36 migrations/4 Users/2 Sessions retained,
  ai.0002 still UNAPPLIED,0 WorkspaceMember/Invitation/AI rows added.
- No model/migration/services/AI/credentials or development data changes. Earlier
  test fixture/DTO/timing and quality failures are retained in ignored evidence;
  no policy suppression. Real email/manual Owner/deployment remain unverified.

## Historical unreleased entries - 2026-11-08

### HT-FE-MEMBERS-01 — IMPLEMENTATION COMPLETE / OWNER REVIEW GATE

- Added minimal read-only authenticated Profile members API using existing
  governance authority; sanitized paginated label/role/state DTO and current
  invitation capability envelope. No User PII directory, new role, schema or
  membership write API. Added13 backend security/contract/query tests.
- Added React organization Members roster/history, invitation create/resend/
  confirmed-revoke controls and protected masked-code accept/decline page.
  Reused all existing invitation services, exact role ceilings/identity checks,
  current SessionAuthentication/CSRF and safe fixed login/signup return.
- Scoped cache/abort to User/Profile; preserved routine refresh drafts and
  previous Task-create stability. Strict DTO/token parsing, generic invalid-code
  response and honest QUEUED/SENT/FAILED states; failed post-commit email may
  leave a pending invitation, so no automatic duplicate retry.
- Extended only isolated locmem mailbox bridge and Members browser suite.
  Fresh backend51 targeted/full839 PASS; frontend142 targeted/full801 PASS;
  browser14/14 across Members/stability/foundation PASS. Type/lint/build exit0;
  full Python and browser child exits0/cleanup verified. Targeted child event
  not retained; launcher0/summary verified. Initial label/lint failures corrected
  without security/assertion suppression and retained in ignored evidence.
- Four viewport/keyboard/axe/reflow checks and375/1440 visual inspection PASS.
  Applied UI UX Pro Max confirmation/React cleanup guidance with existing tokens.
  Exact29-table development preservation:36 migrations/4 Users/2 Sessions,
  Invitation0/AI0; ai.0002 remains UNAPPLIED. No .env, AI, migration, deployment
  or Git history change. Real email and manual Owner website acceptance pending.

### HT-FE-STABILITY-01 — IMPLEMENTATION COMPLETE / OWNER REVIEW GATE

- Fixed demonstrated auth focus/visibility/60s fallback remount that discarded
  open Task-create drafts even for successful same-user /me checks. Routine
  checks retain the subtree and explicitly refresh active tenant authority;
  Forbidden probes avoid refetch loops. Initial/recovery/failure remains blocking.
- Keyed protected Outlet by verified User ID to remove same-tenant cross-user
  drafts; preserved existing cache clearing/abort/session/CSRF/RBAC. Added safe
  login-required/unsaved-input explanation. No local draft storage/design reset.
- Added14 hook/real-route unit cases and4 isolated real-browser stability cases,
  dedicated runner suite mapping and test-only effect-focus synchronization.
  Final frontend689/689 PASS27.24s, focused147 PASS, TypeScript/Biome/build exit0.
  Four current Chromium suites21/21 PASS with actual exits0/owned cleanup.
- Verified real response timing, injected pre-backend network failure and real
  successful CSRF mutation, genuine expiry, same document/form across HMR,
  four viewport/axe/keyboard and375/1440 visual inspection. Earlier fixture/type/
  focus and screenshot-capture failures/fixes remain documented in HANDOVER.
- Preserved all backend/AI/migration source and development29-table fingerprints/
  schema/sequences/history;36 migrations/4 Users/2 Sessions,0002 UNAPPLIED.
  No persistent fixtures, secrets read, flag change, commit or deployment.
  Manual Owner website acceptance remains pending; no04D/rollout starts.

### HT-AI-P4-04C — OFFLINE GOVERNANCE IMPLEMENTATION READY / DEVELOPMENT MIGRATION PENDING

- Appended AiDispatch/AiBudgetBucket/AiDispatchReservation and candidate
  ai.0002_dispatch_governance (three new tables only). Preserved old model code,
  applied0001 and fixture rows/contracts; no data migration or inferred mapping.
- Added default-disabled governance.py: tenant-scoped body/policy/evidence HMACs,
  atomic shared lifetime User/Profile/global cost/request/inflight reservations,
  committed single dispatch claim, explicit uncertain outcome holds and
  idempotent simulated reconciliation. No database lock across fake transport.
- Kept actual billing separate from estimates; offline generated_by_ai:false
  and billed_cost NULL. No raw brief/feedback/result storage in accounting.
  Existing Generator confirmation, source-authorized advisory Analyzer, OpenAI
  offline adapter, endpoints and React contracts are unchanged.
- Added46 service/security tests (including two real PostgreSQL connection
  races) and6 migration tests. Final focused52/52 PASS15.286s; full isolated
  826/826 PASS231.558s, launcher/actual Python0 and required checks/cleanup PASS.
  Earlier fixture-only failures/fixes are retained in HANDOVER/evidence.
- Final read-only development data/schema/sequence/history/identity matches
  across29 tables;36 migrations/4 Users/2 Sessions preserved. Candidate0002
  remains UNAPPLIED. All246 other originals and legacy model prefix unchanged;
  five tested source hashes stable. No .env/key/dev flag or data change.
- Documented simulation/billing limits, unresolved-hold operator needs,
  no saved-result recovery and pre-migration generic ORM hard-delete caveat.
  Next rollout requires fresh backup/restore readiness and separate Owner
  approval. No live call, provider cost, frontend/browser rerun or next task.

### HT-AI-P4-04B — OFFLINE OPENAI ADAPTER COMPLETE / OWNER REVIEW GATE

- Added openai_adapter.py behind existing provider port: approved gpt-5.4-mini
  Responses mapping, strict JSON schemas/domain validation, input minimization,
  safe static errors, bounded deadline/token/bytes and no retries/fallback.
- Default disabled, explicit injected offline transport only; no SDK, credential,
  env loader, network implementation or HTTP/React integration. Fake provenance
  openai_offline/offline_simulated with unknown cost avoids live inference claims.
- Added55 deterministic tests, PASS0.038 seconds; final AI270/270 PASS13.347
  seconds, actual launcher/Python0 and checks/isolated cleanup verified.
- Preserved all245 original sources and every development row/schema/sequence/
  migration fingerprint across29 tables;36 migrations/4 Users unchanged.
  Existing fixture services/confirmation/stateless Analyzer remain untouched.
- Documented proposed provenance/dispatch/accounting schema and live/data/cost
  approval gates. No migration, paid request, API key, persistent flag or data
  write; manual website acceptance remains pending. Broader historical suites
  were not rerun. Historical215 timing is16.523 seconds, not16,523seconds.

### HT-AI-P4-04A — DESIGN READY / PROVIDER IMPLEMENTATION BLOCKED

- Audited the existing provider port, fixture-specific orchestration/DTOs,
  strict validation, Generator atomic confirmation and stateless Analyzer.
  Completed a source-backed live integration/privacy/cost/compatibility proposal.
- Confirmed no approved live provider/model; the current task's section7 requires
  a design/Owner gate. No adapter, SDK, runtime, model, migration or new fixture
  feature is added. Existing optional brief already reaches the port, but fixed
  fixture output does not interpret it.
- Recorded paid-dispatch duplication, missing provenance/shared budget and real
  network deadline/cancellation gaps. Proposed schema/config changes remain
  unapproved; provider output cannot be passed off as zero-cost fixture output.
- Fresh isolated AI215/215 PASS16.523s, launcher/actual Python0 and dependency/
  Django/model/migration-chain/owned cleanup checks pass. Other historical suites
  were not rerun. Read-only current development has4 Users, not historical3;
  newer legitimate records are preserved. Final29-table fingerprints/schema/
  sequence/history/identity compare exactly;245 source files unchanged,132 local
  paths valid and git diff --check0. Final proof belongs in HANDOVER.
- Added manual Owner acceptance checklist; FE05/Generator/Analyzer acceptance
  stays pending. Only public official documentation was retrieved; no model call,
  key/.env access, billing, persistent flag/data write or deployment.

## Unreleased - 2026-11-02

### HT-AI-P4-03C — Feedback Analyzer React integration / IMPLEMENTATION COMPLETE

- Owner authorizes a small advisory-only Task Detail integration with the
  existing stateless fixture Analyzer, using authorized Review/Comment source
  IDs and current manager/session/CSRF boundaries.
- Implemented React transport, source selection, optional focus and truthful
  result/citation rendering. No new backend endpoint, schema, persistence,
  live provider or automatic business action was introduced.
- Hardened selected-page refreshes against shared Comment deletion/redaction
  races using tracked reads/cancellation and verifying the actual query signal.
  A cancelled query's reverted cached value is not accepted as fresh validation.
- Current full frontend675/675, focused transport/client153/153, UI32/32 and
  isolated AI215/215 pass. TypeScript/Biome/build exit0; all10 real isolated
  browser suites36/36 pass, including Analyzer5 and disabled Analyzer1. Every
  suite verifies launcher/Playwright/backend0 and owned cleanup. Four viewports,
  keyboard/focus/reduced-motion and axe checks pass; all-model fingerprints
  confirm no domain/AI/Audit/Notification changes during Analyze.
  Actual backend launcher/Python0/cleanup and unchanged160 backend hashes are
  verified. Final read-only29-table row/schema/FK/index/sequence/history/cluster
  preservation is exact, all33 tested hashes match and0 owned test resources
  remain. The375px/1440px screenshots were visually inspected; manual Owner
  acceptance is still pending. Initial browser4/5 helper return-to failure is
  retained and corrected before final5/5; historical full719/P4-02C537/30 are
  not new results.
  P4-03B persistence is not required for the stateless fixture MVP; manual Owner
  FE05/Generator acceptance and the permanent predeployment gate remain intact.

### HT-AI-P4-03A — DESIGN AND FIXTURE BACKEND COMPLETE / OWNER REVIEW GATE

- Audited actual Review.comment and TaskComment.content sources, nested tenant
  access, existing reviewer/manager predicate and independent Review mutations.
- Chose a bounded stateless fixture-only backend slice, reusing existing typed
  analysis/citation validation and the offline adapter; no Generator persistence,
  schema migration, frontend, provider or automatic domain action.
- Implemented the scoped analysis POST with strict source selection, current
  manager/tenant/source revalidation, fixed synthetic response, no persistence
  and no domain/Audit/Notification writes. Current source checks are optimistic,
  not locking/real-time revocation guarantees; local-cache quotas are not shared
  production budgets. The fixed example cites the first selected source only.
- AI215/215 PASS15.272s (43 new tests) and full isolated PostgreSQL719/719
  PASS217.696s, actual launcher/Python exits0 and owned cleanup verified.
  Dependency/Django/model/migration checks pass. Final development29-table row/
  schema/sequence/history/cluster preservation is exact,36 migrations/3 Users/
  2 Sessions/1 Profile/membership/Workspace/Task,Reviews/Comments/AI0; no owned
  test resources remain. Of235 old runtime/test files,232 unchanged; only the
  safe error code, route and service docstring are intentionally edited.
- FEEDBACK_ANALYZER_FOUNDATION.md and API_DOCUMENTATION.md record the implemented
  contracts and limits. No frontend/browser/live tests run for this backend-only
  task; P4-02C results below are historical. The Windows venv was not recreated
  after its missing-interpreter compile failure; actual checks used the existing
  Python3.12 Docker harness. No model/migration, `.env`, persistent flag or data
  write, provider/SDK/key/billing or deployment.
- Recorded the Owner's explicit permanent deployment-readiness review gate.
  Local/isolated authority does not authorize deployment. Manual FE05/P4-02C
  acceptance remains pending and is not inferred from existing development rows.

### HT-AI-P4-02C — Smart Task Generator fixture React UI / IMPLEMENTATION COMPLETE

- Added manager-checked availability metadata to existing generation OPTIONS,
  without consuming generation quota or changing current POST limits/RBAC.
- Added the Owner-approved optional synthetic brief≤6,000, validated without raw
  storage/echo/log and included in keyed body binding. Scenario-only legacy
  canonicalization is preserved; output remains fixed simulation, not analysis.
- Added strict typed AI transport through the existing session/CSRF client,
  scoped Generator entry/page, editable local preview and explicit confirmation
  through unchanged atomic Task services. Known-ID GET recovery and frozen
  explicit retry avoid blind recreation after ambiguous network outcomes.
- Added User/Profile/Workspace AI query isolation/abort/removal and honest
  disabled-state UI. Manual Task creation remains available. No model/migration,
  provider/SDK/key, persistent feature flag, AI Analyzer or workflow change.
- Added targeted contracts/UI and real isolated enabled/disabled browser suites.
  Targeted AI172/172 PASS12.169s and full676/676 PASS213.712s, launcher/actual
  Python exits0 and owned cleanup verified. Frontend537/537 PASS24.35s and
  typecheck/Biome/build exit0; build8.97s/advisory chunk warning. Real enabled
  browser4/4, disabled1/1 and onboarding3/3 PASS, actual process exits0/cleanup;
  four-size axe/keyboard/focus and representative PNG inspection pass. Other
  browser suites all pass: foundation6/6, Workspace/Task7/7, collaboration7/7,
  whole workflow1/1 and account1/1 complete **30/30 across8 real isolated
  Chromium suites**, actual exits0/cleanup. Final resource inspection has0
  owned test containers/networks. Final29-table row/schema/sequence/history/
  cluster comparison is exact and45 protected source hashes are unchanged.
  Initial2/4 browser
  and527/537 unit failures are retained with corrected final runs; FE05 results
  below remain historical. Fixture-only implementation is complete at Owner
  review; local draft/Back limitations, advisory build chunk size and unverified
  manual/live/provider/email/CI/production remain explicit. No next task starts.

### HT-FE-P3-05 — Create Profile & First-Time User Onboarding / IMPLEMENTATION COMPLETE

- Added authenticated POST /api/v1/profiles/ accepting only a validated name;
  current request User becomes the initial active OWNER through the existing
  atomic Profile/membership/audit service. Existing GET DTO and tenant reads
  remain compatible; no model, migration, global uniqueness or AI change.
- Added protected /profiles/new, helpful zero-Profile CTAs on Dashboard/Profiles,
  labeled form/errors/pending guard and existing API client/CSRF handling.
  Success invalidates Profile list pages, caches the returned Profile and selects
  its existing Workspace URL. No manual IDs, second tenant store or auto-Workspace.
- Added focused backend/frontend contracts and isolated browser onboarding
  coverage. Targeted PostgreSQL40/40 PASS1.577s/full662/662 PASS245.938s with
  launcher/Python exits0 and owned cleanup. Frontend426/426 PASS28.98s and
  typecheck/lint/build PASS; all six real isolated browser suites25/25 PASS,
  all launcher/Playwright/backend exits0 and owned cleanup verified. Historical
  643/395/22 are separate results. Final development fingerprints/schema/sequences/
  history exact:36 migrations/ai.0001 applied,3 Users/2 Sessions/business0/AI0;
  52 model/migration/AI and19 tested changed-file hashes stable, no test resources.
- Owner explicitly assigns HT-FE-P3-05 to onboarding and reserves HT-AI-P4-02C
  for future AI UI. Invitation UI/general membership management, live AI and
  production remain outside this scope. Stop at Owner review; manual acceptance
  of the persistent development website remains the Owner's next action.

### HT-AI-P4-02B-R3 — DEVELOPMENT MIGRATION SUCCESS / OWNER REVIEW GATE

- Applied only `ai.0001_initial` once on verified development PostgreSQL16.14
  through the existing venv and repository's private environment loader; exact
  standard Django command returned actual child exit0 at04:07:32Z (11:07 local).
  No secret value was inspected, printed or changed. No runtime code changed.
- Revalidated target/container/volume, source hashes, exact AI-only plan and
  quiet-window observations immediately before apply. Current snapshot matched
  R2 completely; retained110161-byte backup with SHA256
  `c2987ee549e85ee83536f66bd934033cdbe1aa3dd1b06efc6bf9cb6b6195fe5a`
  and its successful isolated restore remained applicable. Hash/readability/
  TOC251/full archive read passed again; no backup was overwritten or recreated.
- Verified two AI tables15/9 columns,7 FKs,18 constraints and14 valid/ready
  indexes; totals36 migrations/29 tables/136 indexes. Preserved all original row
  fingerprints,3 Users/2 Sessions and business rows0; AI tables empty. Only
  1 migration/2 ContentTypes/8 permissions and sequence increments1/2/8 were added.
- Current Django/system/model/graph/history/showmigrations/migrate-check and8
  actual loopback HTTP GET smoke requests passed; preflight/immediate/apply/post
  child exits0. No login, POST or business fixture was used. Listener closed;
  no new isolated resources were created. Historical72/158/643 suites not rerun.
- Fixture/live AI stays disabled;210 runtime hashes unchanged. No production,
  provider call, schema-source edit, credential change, commit or push. R3 stops
  at Owner review; frontend AI/Analyzer and other next tasks remain unapproved.

## Unreleased - 2026-10-29

### HT-AI-P4-02B-R2 — READY FOR DEVELOPMENT MIGRATION EXECUTION / OWNER APPROVAL REQUIRED

- Completed fresh read-only preflight on the original development PostgreSQL16.14
  target:35 migrations/0 AI migrations,3 Users/2 Sessions and0 inventoried business
  rows. Docker29.8.2, container49ef93152944, volume and loopback target verified.
  Initial/final snapshots found no matching Django/Vite process, other DB
  connection or active transaction; no process was stopped or restarted.
- Created a new protected Git-ignored custom backup,110161 bytes, SHA-256
  `c2987ee549e85ee83536f66bd934033cdbe1aa3dd1b06efc6bf9cb6b6195fe5a`.
  TOC251, full archive read, matching hashes and Owner-context file readability
  passed; R1 backup retained. Path and metadata are in the readiness report.
- Restored the fresh snapshot only to owned isolated PostgreSQL; restore exit0
  and all27 legacy table/schema/sequence/history/row fingerprint comparisons
  passed, including the newer User/Session state. A read-only Django plan helper
  passed5 checkpoints, Python PID1 exit0: no model drift, graph/history valid,
  only ai.0001_initial pending. default_transaction_read_only remained ON; no
  migration was applied even to this restored target, which stayed35 migrations
  with no AI tables. No test suite, business fixture or AI provider ran in R2.
- Ownership-checked cleanup exited0 and no test resources remain. Final
  development schema/sequences/all row fingerprints and210 runtime file hashes
  match the R2 baseline. No runtime/model/migration/settings or `.env` change.
- Recorded the execution checklist and pending approval. Two AI tables and
  framework metadata additions remain future expectations, not completed R2
  development changes. **Do not apply until the Owner separately approves exact
  development ai.0001_initial and immediate target/freshness/quiet-window gates
  pass.** Earlier72/158/643 test results remain historical.

### HT-AI-P4-02B-R1 resume — MIGRATION READINESS VERIFIED / OWNER REVIEW

- Finalized the R1 checkpoint and rollout documentation from retained evidence.
  The backup/restore/isolated migration and 72/158 tests ran on 2026-10-28;
  this resume did not rerun them or create/overwrite an archive. Full643 remains
  historical, not a new R1 or resume result.
- Read-only resume checks confirmed responsive Docker 29.8.2, original
  development container/volume, no isolated test resources and the retained
  110161-byte backup's recorded SHA-256/Git-ignore status. Development schema/
  history/sequences remain unchanged: 35 migrations/0 AI, 27 tables/122 indexes,
  3 Users/2 Sessions and 0 business rows.
- One User-row and one Session-row fingerprint differ from the prior R1 final
  snapshot despite unchanged counts. Cause/actor is unverified; no User/Session
  mutation, repair or rollback was performed by this resume. Preserve the newer
  state and require fresh inventory/backup plus a quiet window before any
  separately approved development apply. The 28 October before/after R1
  preservation proof is retained for that execution window.
- No runtime/model/migration, credentials, AI feature scope or development
  rollout change. **Development apply remains NOT AUTHORIZED.** Stop at
  OWNER REVIEW GATE; overall Generator remains fixture backend only.

## Unreleased - 2026-10-28

### HT-AI-P4-02B-R1 — MIGRATION READINESS VERIFIED — OWNER REVIEW / DEVELOPMENT APPLY NOT AUTHORIZED

- Audited existing ai.0001 and verified development read-only identity/history/
  schema/inventory. Retained a fresh Git-ignored protected custom backup:
  110161 bytes,251-line TOC, dump/full-read/restore exits0 and matching SHA-256.
  Metadata/path are in AI_DEVELOPMENT_MIGRATION_READINESS.md. Worker host-file
  ACL limitations were handled through exact-hash binary archive transfer,
  without broadening ACL grants or claiming normal manual Owner readability.
- Restored into owned isolated PostgreSQL with internal network/tmpfs/no public
  DB port. All27 legacy table/schema/sequence/row comparisons passed after
  logical normalization of2 physical dropped-column slots and15 PostgreSQL
  CHECK array-cast reparses; no source constraint was weakened to pass checks.
- Applied only exact ai.0001 on the restored isolated database. Verified two
  new AI tables with15/9 columns,7 FKs,18 constraints and14 indexes valid/ready.
  Only expected metadata additions occurred:1 migration/2 ContentTypes/8
  permissions; original row hashes and3 Users/2 Sessions remained intact.
- Direct restored-DB72/72 synthetic TestCase tests PASS7.337s with0 failures/
  errors/skips. No DiscoverRunner/new test DB replaced the restored target;
  atomic rollback preserved legacy data and left AI tables empty. Final helper
  Python PID1 exit0/command verified; initial helper exit1 attempts were ACL/
  catalog-format checks before migration, resolved without DDL/source edits.
- Fresh separate AI158/158 PASS12.242s, run
  `edc9c2a3ee964c9c9843abb7aa141ad8`, actual launcher/Python exits0 and owned
  cleanup. Full643 was not rerun in R1; earlier results below remain historical.
- Verified owned restored DB identity/owner/comment/system and inactivity before
  DROP, then shared cleanup exit0 removed owned containers/network. Backup is
  retained. Final development read-only schema/sequences/all27 table fingerprints
  are unchanged:35 migrations/0AI/3 Users/2 Sessions/business0, original container
  still running.210 runtime hashes are unchanged. Existing venv Python3.12.5/
  pip check verified via escalated worker; default-agent AST103 is a sandbox
  path limitation, not justification to repair/recreate the Owner's venv.
- No persistent-development migration, .env read, credential change, source/
  model/migration rewrite, live provider, frontend AI or Analyzer. Overall
  Generator remains fixture backend only; physical purge/process-local quota
  limitations persist. Stop for separate exact-ai.0001 development rollout
  approval; passing readiness does not authorize apply or another task.

### HT-AI-P4-02B — IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION APPROVAL / OWNER REVIEW

- Added reviewed dedicated `AiProposal`/`AiOperation` models and additive
  `ai.0001_initial`, app registration and default-false
  `DJANGO_AI_FIXTURE_ENABLED`. Migration passed isolated forward/reverse tests
  and is never applied to persistent development in this task. Existing business
  models, applied migrations and Task/Review/Comment/Notification services are preserved.
- Added tenant-scoped generate/read/confirm APIs; GET also recovers committed
  result mapping. Only the original actor with current active Profile Owner/
  Admin or Workspace Admin authority may access them. Existing tenant locks,
  SessionAuthentication/CSRF and safe errors are reused; staff alone is no grant.
- Generate accepts only server-owned synthetic scenario IDs and creates only
  proposal/operation state, no Task or AuditLog. Separate human confirmation
  revalidates the edited bounded plan and
  creates all nodes through unchanged `create_task` in one atomic transaction.
  Scoped key/body fingerprints, uniqueness and proposal locks guard replay and
  duplicate confirmation. No automatic assignment/status override.
- Implemented 30-minute confirmation expiry, 7-day unconfirmed payload bound and
  30-day recovery checks, with confirmed payload cleared. No automatic physical
  purge exists: 7/30-day retention maxima are NOT physically enforced. Generation
  throttles 3/minute and 20/day/user use process-local, non-atomic cache limits.
- Verified Docker Engine recovery, API/model/migration/security/rollback/concurrency
  and regressions: AI 158/158 PASS 11.208s (bf34f0b7fd384c7a9958b4513cea18ac),
  Task/Review/Workspace/RBAC 378/378 PASS 165.639s (d41c6561e93f4b6489e0a858d87a75de),
  full PostgreSQL 643/643 PASS 215.115s (6bdba3440f8d46edb28df73a9b30fe03).
  Actual launcher/Python PID1 container-die exits 0; pip/Django/no-model-drift/
  graph/full-migration-chain and owned DB/container/network cleanup pass.
  PostgreSQL 137 is intentional cleanup, not test failure. 210 protected runtime
  hashes remain unchanged across final targeted/full runs. Historical 77/562 below
  are not reused as current proof.
- No live provider/SDK/key/network egress/API spend, frontend AI, Analyzer runtime,
  production action or development database mutation. Fresh read-only development
  remains PostgreSQL 16.14/35 migrations/3 Users/2 Sessions/0 business rows, AI tables
  absent; no .env read. Overall Generator remains PARTIAL without UI/live runtime.
  Stop at OWNER REVIEW GATE; proposed next task is separately approved controlled
  ai.0001 development rollout before separately authorized 02C fixture UI.

### Historical HT-AI-P4-02A — Contracts, Fixture Adapter & Persistence Review — IMPLEMENTATION COMPLETE / OWNER REVIEW PENDING

- Added an uninstalled stateless `backend/apps/ai/` package: immutable typed
  contracts, strict JSON/Unicode/type/date/priority/hierarchy/citation validation,
  a provider interface, safe error contracts and deterministic offline fixtures.
  No dependency, live SDK/provider selection, endpoint, model, migration or
  existing business-service change.
- Added fixture-only orchestration with trusted test/development construction,
  explicit opt-in, default-deny authorization ports, pre/post scope checks and
  source revalidation. DTO identifiers never grant permission. Fixture provenance
  says generated_by_ai=false and persisted=false; usage/cost are zero. No Task,
  Review, Comment or Notification mutation, .env read, live call or spend.
- Added [AI_PERSISTENCE_REVIEW.md](AI_PERSISTENCE_REVIEW.md): options versus
  existing models, pseudocode proposal/invocation/confirmation/budget state,
  scoped idempotency, source revocation, expiry versus physical retention and
  business/budget/FK lock ordering. All storage/retention/confirmation proposals
  remain approval-gated; no schema or durable concurrency guarantee is implemented.
- Technical fixture bounds are not approval of live quotas, budgets or other
  pending AI-D01–AI-D10 product/provider/security policies. Current Task hierarchy,
  SessionAuthentication/CSRF and tenant/RBAC/workflow remain unchanged.
- Fixed selected-source fixture citation handling and strict limit/control/
  finite-clock review findings before final verification. New AI contracts/
  boundary tests: 77/77 PASS, 0.046s, run `98c2aecfd05649b0b12c34bc6c617352`.
  Full isolated PostgreSQL backend: 562/562 PASS, 201.889s, run
  `28724dd1667a4fb59dd4932567b9ca3f`. Actual launcher/Python exit codes 0;
  required pip/Django/drift/graph/full migration-chain checks and owned DB/
  container/network cleanup passed. Earlier 45/73/558 snapshots are not final
  evidence. No provider calls or persistent development mutations were tested.
- All 209 original runtime hashes are unchanged; the 8 new AI package code hashes
  match the tested final source. Normal git diff --check passes. Frontend is
  unchanged; frontend 395/browser 22 and backend 485 remain historical baselines,
  not newly run suites. Stop at OWNER REVIEW GATE; do not start HT-AI-P4-02B,
  schema changes, live providers or frontend AI automatically.

### Historical HT-AI-P4-01 — AI Architecture, Provider Selection & Security Design — DESIGN COMPLETE / PENDING OWNER APPROVAL

- Added a source-backed shared design proposal for Smart Task Generator and
  Feedback Analyzer in AI_ARCHITECTURE_DESIGN.md. Reuses Django/DRF/PostgreSQL,
  SessionAuthentication/CSRF, tenant predicates, current Task hierarchy/deadline/
  priority and locked services. No runtime source or database change.
- Documented official provider/pricing/data-policy snapshot accessed2026-10-28,
  fixture/synthetic/private modes, cost assumptions and disabled-by-default
  controls. Specific models/providers, limits and live data use remain proposed
  pending Owner approval; no key, provider request, billing or SDK action.
- Proposed versioned JSON/DRF-compatible contracts, safe failure responses,
  minimized authorized sources/citations, threat tests and mandatory separate
  human confirmation. Durable proposal/usage/idempotency schema is a future
  approval gate, not an applied migration or implemented API.
- Designed UX using the existing master and actual focused local UI UX Pro Max
  searches; no React page/button/theme is created. Proposed P4-02 slices/P4-03/
  P4-04 remain NOT STARTED. Estimated duration, Project and onboarding are not
  silently added. Final review resolves source revalidation on saved-analysis
  replay, shared-client422 handling, cross-family locking/FK test gates and
  replay/TTL/keyed internal fingerprints.
- Documentation checks preserve209 runtime hashes/path set with exactly8 docs
  changed. Five JSON blocks parse; two canonical schemas/three examples checked
  with a limited in-memory keyword validator plus DAG/depth/citations. Cost
  arithmetic and 20 local Markdown links verify; normal git diff --check passes
  with only existing CRLF notices. No full JSON Schema engine or application
  test PASS is claimed. Stop at OWNER REVIEW GATE; AI implementation NOT STARTED.
- Historical FE04395 frontend/22 browser/13 launcher and backend485 tests are
  not rerun or reported as current AI tests. This entry records design work,
  not AI implementation completion or provider integration verification.

## Unreleased - 2026-10-27

### HT-FE-P3-04 — Frontend MVP acceptance and local startup — COMPLETE / OWNER REVIEW GATE

- Added source-backed completeness matrix and design-only AI readiness. Current
  Task/collaboration UI is preserved; account lifecycle fills existing F01 API
  consumer gaps. Profile/bootstrap and broader membership/onboarding gaps are
  explicitly separated from the implemented core, without invented endpoints.
- Added PowerShell local environment loader and13 passing guard tests. Uses
  existing venv, literal ignored configuration and child-scoped environment;
  never creates credentials, applies migrations or seeds development data.
- Added register/forgot/reset/own-email-verification consumers over existing
  APIs, with no auto-login, masked memory-only credentials, CSRF and safe errors.
  Added cohesive UI acceptance and account-security specs with an owned
  container-local locmem mailbox bridge; no application email service change.
- Applied Owner scope decision: Invitation UI, Profile Creation, membership
  candidate API and remaining onboarding/management remain outside this task
  pending separate review, without deleting them from product requirements.
- Resolved local-file mismatch: Owner-provided values in .env.example were
  preserved exactly in ignored root .env and only example secret fields blanked.
  No credential was generated/reset/changed. Existing venv ValidateOnly/Django
  check and Django READ ONLY PostgreSQL connection pass, exits0; development
  stays35/3/2/0, pending migrations0. The earlier missing-config checkpoint is
  historical and superseded by this verification.
- Final-source frontend395/395 PASS14files15.94s, typecheck/Biome52/build6.65s
  actual exits0; two App.test option mismatches were fixed in tests only.
  Current real acceptance1/1 PASS43.6s (6a1ec11fb62741aabcc330571015c828) and
  account-security1/1 PASS22.4s (77a73580faf34927b8970208eca6f658) have actual
  native/Playwright/backend exits0/cleanup. Current collaboration7/7 PASS1.2m
  (8a940dabeedc41ceaf63b8669f461b28), work7/7 PASS1.0m
  (e1470330e0904f9d92e5254324892455) and foundation6/6 PASS36.3s
  (5d6f2f14dbbf4829ad54c0d054584d81) complete22/22 real browser checks, all actual
  native/Playwright/backend exits0 and owned cleanup. Initial acceptance helper
  was corrected to respect the existing safe post-login return-to-Task behavior;
  no workflow or authorization change was used to make it pass.
- Local Django8000/Vite5174 non-mutating smoke PASS, orchestrator0: direct/proxy
  health+CSRF200, anonymous me/profiles403 and register OPTIONS200. Owned child
  servers were intentionally stopped with exit-1; no false server-exit0 claim.
  AUTOMATED VERIFIED / MANUAL OWNER CHECK PENDING; real email is unverified.
  API03A/backend485 results below remain historical baseline, not new FE04 runs.
- Current axe0/keyboard/focus/overflow at375/768/1440 and landscape pass; empty
  register375/reset812 and completed Task1440 PNGs were visually reviewed without
  credentials.144 protected source assets match and development35/3/2/0 remains.
  Accepted bounded MVP implementation/checks/docs are complete; stop at OWNER
  REVIEW GATE. Real email, remote CI, production and interactive manual Owner
  testing remain unverified. No automatic AI/onboarding/Project task starts.

### HT-API-FE-P3-03A — Collaboration Mutation Capabilities — COMPLETE / OWNER REVIEW GATE

- Added request-bound read-only Task.can_submit, Deliverable.can_approve/
  can_request_changes and Comment.can_edit/can_delete to existing responses.
  Same live tenant/membership/identity/state predicates as existing services;
  latest review target is selected by created_at/id, not numeric revision.
  No new endpoint, role, model, migration, workflow or authentication mechanism.
- Connected actual Submit/Approve/Request Changes native-dialog forms and old
  Comment edit/delete to server hints. Retained strict inputs, double-submit
  guards, safe errors, CSRF, confirmed cache updates and soft-delete redaction.
  Shared ui-ux-pro-max/master tokens and form/focus patterns remain in use.
- Added37 capability/security/contract tests and additive expected response
  fields. Corrected one query-growth fixture to compare eligible-review pages
  at both sizes; strict query bound and service authorization remain unchanged.
- Current targeted isolated PostgreSQL95/95 PASS13.020s
  (runa718df8ac97a4813aa6c2aebfff0ccd8), actual native/Python exits0 and owned
  cleanup verified. Frontend356/356 across12files PASS41.49s; strict typecheck,
  Biome46files and production build6.69s PASS, exits0.
- Full isolated PostgreSQL485/485 PASS231.054s
  (run3b2abcd913324644b6240bfc49ca1c18), actual native/Python exits0, DjangoOK and
  owned database cleanup. Dependency/system/model-drift/full migration chain
  checks pass without a new migration or persistent development apply.
- Current real isolated browser collaboration7/7 PASS1.3m
  (ff6abc6459954d6d83f47ec94c426a62), Workspace/Task/Start7/7 PASS1.1m
  (3074e74939f84f3b8039665dab7196ba) and Auth/CSRF/tenant6/6 PASS43.0s
  (c125145b536b480badeccfba582f4c90), actual native/Playwright/backend exits0 and
  owned cleanup. Submit, independent-reviewer Approve/Request Changes and old
  Comment edit after reload/page2 are actual React UI actions, not API-only setup.
  Axe0/keyboard/focus/overflow at375/768/1440/landscape;24 collaboration PNGs
  retained, three new-form PNGs visually reviewed.
- Fresh read-only development35 migrations/3 Users/2 Sessions/0 checked business/
  token/Notification/Audit rows and137 protected hashes verify preservation. All
  three gaps resolved; HT-FE-P3-03 now IMPLEMENTATION COMPLETE. No implementation
  blocker, persistent write, schema change or automatic next task. Real email,
  remote CI and production remain unverified; Project stays PENDING OWNER
  DECISION. Stop at OWNER REVIEW GATE.

## Historical unreleased checkpoint - 2026-10-26

### HT-FE-P3-03 — Collaboration UI — PARTIAL — API GAP / OWNER REVIEW

Historical FE03 checkpoint before the approved HT-API-FE-P3-03A extension above.

- Integrated Task Detail Deliverable revisions and nested Review reads with
  paginated Comments/composer, bounded author actions and confirmed moderation
  soft-delete. Deleted content is redacted from cached copies before refetch;
  tombstones retain only permitted metadata. No submit/review transition invented.
- Added User-scoped personal Notification preview/unread count/feed/mark-read and
  `/notifications`. Unsafe writes retain CSRF and require server confirmation;
  target navigation derives validated internal IDs and rechecks Task access.
- Reused ui-ux-pro-max guidance, existing teal/neutral master, shared controls,
  error/pending/focus patterns and auth cache cleanup. No new framework, backend
  contract, schema/migration, role or security-setting change.
- Recorded source-verified gaps in `FE03_CONTRACT_MATRIX.md`: role metadata lacks
  current-assignee Submit/non-self Review proof; pre-existing Comments lack
  current-author mapping. Unsupported controls stay hidden. Own-comment edit/
  delete proof is restricted to the exact natural POST-returned UUID while the
  authenticated scope remains mounted, never an identity-probe mutation.
- Frozen frontend322/322 (21.69s), focused106/27/12, typecheck/lint44/build13.75s
  PASS. Real collaboration7/7 (1.4m; ca613d41c174462c9375f03c201ac4c8) and current
  Workspace/Task/Start7/7 (1.6m; f97f35926ad24bc2abb174f9a4edd83d) PASS with actual
  native/Playwright/backend exits0 and owned cleanup. Axe0/keyboard/overflow pass
  at four sizes;12 collaboration PNGs retained and four representatives reviewed.
  API-driven Submit/Review checks are distinct from unavailable UI actions.
- Current foundation Auth/CSRF/tenant6/6 PASS55.6s
  (runf7f4970fb102434699fcd26c9ef9d8e2), with actual exits0 and owned cleanup.
  All144 protected backend/config asset hashes and lock are unchanged; backend448
  remains historical. Fresh read-only development stays35 migrations/3 Users/
  2 Sessions/0 business/token/Notification/Audit rows;0 owned frontend test
  containers/networks remain. No unblocked implementation/test work remains.
- Stop at Owner review with PARTIAL — API GAP. Proposed HT-API-FE-P3-03A bounded
  Submit/Review/Comment capability hints require separate approval; no backend
  change or automatic next task is included.

### HT-API-FE-P3-02A — Task Identity, Assignment Roster & Start Capability — COMPLETE / OWNER REVIEW GATE

Historical completed extension before the separate Owner-approved FE03 scope.

- Added read-only Task.can_start, bound to authenticated request, verified tenant
  context, current active Editor assignment and ASSIGNED status. Existing Start
  service still rechecks permission/state under locks; no transition, role or
  identity policy changed. Task list/detail/mutation responses use the same hint.
- Extended the existing manager-only roster with display_label/is_assignable.
  Names use trimmed full name or a safe membership-code fallback, never username
  or email fallback. Eligibility follows current assignment-service predicates;
  existing visibility/pagination and ProfileMembership input identity retained.
  Prefetch/Exists/select_related limit query growth and loaded User fields.
- Integrated Start and roster labels/eligibility into the existing frontend forms,
  shared UI/UX master and scoped Query keys. Existing SessionAuthentication/CSRF,
  safe errors and server-confirmed success behavior retained. No new endpoint,
  dependency, model, schema or migration; no persistent development fixtures.
- Final targeted PostgreSQL91/91 PASS8.358s and full PostgreSQL448/448 PASS199.251s
  (runcb5fc651e02340989ac22c21b64d8857). Frontend targeted107/full224 PASS10.20s,
  typecheck/lint36/build6.42s PASS. Current real work-browser7/7 PASS
  (run0f46f8b31207406c8b073d606b593d36) and foundation6/6 PASS36.3s
  (run10f640b6e0e44666874a9cb1a9939186). Actual native/Python/Playwright/backend
  exits0 and owned cleanup verified; older baselines below remain historical.
- Both approved gaps are resolved and HT-FE-P3-02 is now IMPLEMENTATION COMPLETE.
  Fresh read-only development remains35 migrations/3 Users/2 Sessions/0 business
  rows;135 protected model/service/schema/config hashes unchanged. No persistent
  fixture/login/write/migration or production action. Documentation/checkpoint
  updated; no remaining implementation blocker. Stop at OWNER REVIEW GATE;
  proposed HT-FE-P3-03/Project/AI is not started.

### HT-FE-P3-02 — Workspace & Task Management UI — PARTIAL — API GAP / OWNER REVIEW

Historical FE02 checkpoint before Owner approved HT-API-FE-P3-02A above; its
missing-contract statements and201/7/6 counts are retained as historical notes.

- Reused the existing frontend stack, ui-ux-pro-max-guided design master and
  SessionAuthentication/CSRF client. Added Workspace create/metadata/archive/
  restore forms with strict inputs, confirmation, pending state and safe errors.
- Added scoped Task list/detail/create/edit/assignment and direct Subtask create,
  bounded ancestor/direct-child navigation, pagination and existing nullable
  deadline/priority controls. Server status/priority/hierarchy/deadline/order
  filters are distinct from search within the current loaded page. No Task/
  Review state machine or parent/child propagation rule changed.
- Capability controls fail closed using current scoped OPTIONS POST metadata
  and archive state; backend authorization remains final. Assignment uses
  existing sanitized ProfileMembership IDs and current Workspace MEMBER
  candidates without invented names/User-ID mapping; server eligibility is
  rechecked on mutation. No new role or staff authority is introduced.
- Kept START unavailable because available APIs do not safely map current User
  identity to assignment ProfileMembership identity. Role-only execution metadata
  is insufficient. Recorded API GAP for Owner review instead of adding a backend
  endpoint or assuming current-assignee authority. Existing CANCELLED remains a
  legacy display value without a cancel control or new workflow transition.
- Added contract/component/page tests and seven real Django/PostgreSQL browser
  cases with independent synthetic fixtures. The integration runner selects
  foundation/work-management in separate fresh owned runtimes, preserves all
  six foundation cases and existing throttles, and retains FE02 artifacts under
  its own ignored path. Fixture Python AST, runner PS syntax, E2E lint and diff
  checks pass. Final mock 201/201 (11.35s), typecheck/lint 36/build 7.01s, real isolated
  work 7/7 (56.5s) and foundation 6/6 (34.2s) PASS with actual launcher/Playwright/backend
  exits0 and owned cleanup. Responsive/axe0 violations/keyboard and representative
  visual PNG review passed. Vite now forwards OPTIONS instead of returning its
  synthetic CORS204; modal triggers preserve focus when dialogs close.
- Read-only development confirms PostgreSQL16.14,35 migrations,3 Users/2 Sessions
  and0 checked business/token/notification/Audit rows. No backend/model/migration
  change or persistent development fixture/login/write. Project remains pending
  Owner decision; Review/Comment/Notification UI and adjacent domains are not
  included. Full task completion is not claimed while the START gap remains.

### HT-FE-P3-01 — Frontend foundation — IMPLEMENTATION COMPLETE / OWNER REVIEW GATE

Historical foundation checkpoint before the separate FE02 authorization.

- Added a single React/strict TypeScript/Vite frontend with npm lockfile,
  Router, Tailwind, TanStack Query and Node20-compatible Biome lint tooling.
- Added shared typed same-origin API transport, in-memory CSRF initialization/
  rotation, safe errors and login/logout/me auth-state/cache handling, without
  JWT, browser credential storage or backend security configuration changes.
- Added responsive Sidebar/Topbar, reusable accessible controls/states, protected
  routes and real-contract read-only Profile/Workspace pages. No fake dashboard
  metrics, business write controls, Project/AI or Task/Review screens.
- Documented ui-ux-pro-max search selection and stable tokens/components/layout
  in design-system/hustlytasker/MASTER.md; existing skill and design choices retained.
- Added quiet permission403 identity probes, stale-response/cache guards, public
  tab titles after logout/expiry and a Router-independent fatal fallback.
- Final strict typecheck, Biome lint24 files, production build6.67s and mocked
  frontend96/96 (API47,primitives15,AuthProvider16,App18;8.60s) PASS. JS output
  is388.07kB/gzip116.31kB, CSS31.44kB/gzip9.43kB; Vietnamese fonts are local.
- Separate real isolated Django/PostgreSQL/Chrome6/6 PASS40.7s; actual native
  launcher/Playwright/backend exits0 and owned DB/containers/two networks cleanup
  PASS. Real Session/CSRF/tenant reads/return navigation/expiry/revocation verify.
  Responsive375/768/1440 and812×375 landscape, keyboard/native-dialog and axe
  WCAG2/2.1 AA checks return0 violations;13 screenshots/visual PNG review retained.
- Earlier failed launcher attempts were isolated and cleaned; final frozen-source
  run passes. Final read-only development inventory and143 protected hashes are
  unchanged; no test resources/listeners remain. Backend415 historical baseline
  was not rerun because no backend implementation changed. No authenticated
  persistent test, interactive manual-browser or production-deployment claim.
  Documentation/HANDOVER complete; stop for Owner review before HT-FE-P3-02.

### HT-DB-P1-11 — Controlled Comment/Notification development rollout — COMPLETE / OWNER REVIEW GATE

- Verified original development PostgreSQL16.14 identity,33 applied migrations,
  current inventory and schema before writes; restarted the stopped existing
  container without recreation or volume changes.
- Created fresh104,092-byte Git-ignored custom backup; matching SHA256/size,
  240-line TOC/full-read and owned isolated restore/rehearsal PASS. Exact legacy
  values compared privately in memory; no fixture or inferred tenant mapping.
- Applied only tasks.0004 then notifications.0002, once each in separate
  migration transactions. Development now has35 records,8 Comment/12
  Notification columns,44 valid orphan-free FKs, valid CHECKs/partial unique/
  lookup indexes and unchanged3 Users/2 Sessions/business/metadata rows.
- Development read-only smoke67 anonymous requests +28 serializer-only checks
  PASS. Authenticated success/mutation flows remain isolated-test-only.
- Current isolated Comment40/40 (13.140s),Notification34/34 (8.431s),Task128/128
  (41.694s),security253/253 (224.745s),full415/415 (259.978s) PASS. All actual
  native launcher/Python runner exits0, dependency/system/model-drift/graph/
  full-chain checks and owned cleanup PASS. Historical415/415 is not reused.
- Final exact legacy/schema comparison after regression PASS. Owned rehearsal
  DB/temp dump removed, host backup retained with matching size/hash; no test
  container/network remains. All143 protected source/config/harness assets
  unchanged. Documentation/handover complete; stop for Owner review.
- Existing source, migrations, authentication, RBAC and event transaction
  policy are unchanged. Project remains PENDING OWNER DECISION.

## Unreleased - 2026-10-25

### HT-COM-P2-06 — IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION APPROVAL

- Reused TaskComment for Task/Subtask discussion with 4000-character new-write
  validation, nullable edit/delete timestamps, protected Task history and
  paginated scoped CRUD. Current managers/Editors create; authors edit own
  content while authorized; authors/managers soft-delete, with redacted API
  tombstones and retained internal body. Viewer remains read-only; no manager
  rewrite of another author's text. Audit stores identifiers/facts, not body.
- Reused Notification/is_read with typed nullable legacy-safe tenant/Task/
  AuditLog-event context, completeness/type checks, unique recipient/event and
  feed index. Added only five explicit event producers: assignment, review
  submission, approval, requested changes and Comment creation. Current relevant
  recipients exclude actor, duplicates and revoked/inactive users. Notification
  persistence is atomic with the business mutation/audit; failure rolls back
  all of them. No signals, email/push, worker or second event system.
- Added own current-access-filtered Notification list/unread-count/mark-read
  APIs. Display text is constant; canonical target URLs contain only existing
  route IDs. Notifications grant no access; stale membership hides list/count/
  read mutation alike, including cross-user/tenant denial. Personal read state
  can change on archived targets that retain ordinary Task read access.
- Hardened strict-input malformed Unicode/NUL field names to return safe 400
  responses while preserving existing normal unknown-field errors. Existing
  Task hierarchy/review, authentication mechanism and CSRF remain unchanged.
- Added source migrations tasks.0004_task_comments and
  notifications.0002_notification_context; no guessed legacy mapping, content
  trimming, applied-migration rewrite or persistent development apply.
- Current isolated Comment 40/40 (6.919s), Notification 34/34 (5.401s),
  Task/Review 128/128 (22.637s), security/RBAC 253/253 (165.756s) and full
  PostgreSQL 415/415 (191.226s) PASS; all five native launcher/Python runner
  Docker-die exits are 0, Django OK and dependency/system/drift/graph/full-chain/
  owned cleanup PASS. Historical 341/341 is not reused. Final read-only
  development remains 33 records, 3 Users/2 Sessions and 0 Comment/Notification/
  business/token/Audit rows; new records/columns absent. No disposable test
  DB/container/network remains; only original development PostgreSQL remains.
- Documented limits: last-writer-wins Comment edits/no full text revision
  history; dedup is per event/recipient, not an HTTP POST idempotency key;
  hidden notifications may reappear after access restoration with read state
  preserved. Notification insert failure intentionally rolls back business/audit.
- AI Feedback Analyzer readiness records existing authorized feedback/context
  sources and gaps in full text revision/source attribution/human acceptance;
  no AI provider, Suggestions model or autonomous writer. Project remains
  PENDING OWNER DECISION. Retained deleted text is not an AI-readable source by
  default; future retrieval must honor authorization/redaction. Stop at Owner
  review; next proposed task is controlled development rollout of exact
  tasks.0004/notifications.0002 only after explicit approval. No task starts
  automatically and no persistent migration/commit/push occurred.

### HT-DB-P1-10 — Controlled Task hierarchy development rollout: COMPLETE / OWNER REVIEW GATE

- Verified original repository PostgreSQL 16.14 development identity,
  loopback/container/named-volume, 32 migration records and absent parent column;
  graph/history/drift/plan checks identified only exact additive tasks.0003.
- Retained fresh Git-ignored custom backup
  `.local_backups/HT-DB-P1-10/hustlytasker_dev_pre_tasks_0003_20261025T034208Z.dump`,
  102,780 bytes, SHA256
  `5225dc8a531df81c30d932bf400c896e707f9562d627e0336c51e1ee50ff4c83`.
  Matching host/container size/hash, 237-line TOC/full archive read and isolated
  exact-row restore plus migration rehearsal PASS.
- Applied existing tasks.0003 once at 2026-10-25 03:43:19.588793 UTC. Development
  now has 33 migrations/11 Task columns/40 validated FKs without orphans;
  nullable UUID parent/self-parent CHECK/FK and valid/ready lookup index verify. SQL FK
  is deferrable NO ACTION; ORM PROTECT and service graph validation are unchanged.
  All legacy rows remain exactly equal; 3 Users/2 Sessions and 0 checked business/
  token/Audit rows preserved, metadata 23 content types/92 permissions/7 Admin logs.
- Read-only development smoke 51 requests and 16 serializer-only checks PASS;
  no 500/PII/email/login/fixture/mutation. Authenticated success and mutation
  flows are NOT TESTED ON PERSISTENT DEVELOPMENT. Current isolated Task 88/88
  PASS (11.780s), related Auth/security/Invitation/Workspace/API regression
  253/253 PASS (162.615s), full PostgreSQL 341/341 PASS (170.987s). All three
  actual native-launcher/Python-container die exit codes are 0; Django `OK`
  and owned DB cleanup verified. Historical 341/341 is not reused.
- Final post-test checks/empty migration plan and exact legacy-row comparison
  PASS. Only ownership-verified rehearsal DB/container dump copy removed; fresh
  host backup retains original size/hash. No test/rehearsal resources remain;
  original development container/volume and all 129 baseline backend/config/
  Docker/harness asset hashes unchanged. No shared-harness or business-source
  edit, migration rewrite or new feature was introduced.
- Project remains PENDING OWNER DECISION. This task authorizes no production,
  Project, AI, Notification, frontend, commit/push or automatic next task.

### HT-TASK-P2-05 — IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION APPROVAL

Historical implementation gate; the separate HT-DB-P1-10 rollout above now
applies its exact existing migration to the approved development target only.

- Reused Task for Subtasks through nullable protected `parent`, self-parent
  CHECK, same-Workspace/cycle validation, depth cap3 (root0) and subtree depth
  checks. Hierarchy mutations reuse existing scoped Profile/Workspace locks,
  manager capability and atomic audit. Existing legacy Tasks remain roots;
  no guessed mapping or change to Task/Deliverable/Review keys.
- Added `parent_id` to existing Task create/update/read contracts and a
  read-only paginated direct-children route. The default Task list stays flat;
  optional root/parent/status/priority/deadline filters and structured ordering
  support hierarchy navigation without recursive trees. Active-assignment
  membership lookup is batched for Task list reads.
- Reused existing LOW/MEDIUM/HIGH/URGENT priority (default MEDIUM) and nullable
  aware deadline, with safe API normalization/range validation. Existing
  Task manager permissions control writes. No overdue status changes,
  scheduler, notification, duration field or AI writer is added.
- Each Task/Subtask keeps independent workflow, assignment and review;
  parent completion may coexist with unfinished children. No automatic
  parent/child completion, assignment, priority or deadline propagation.
- Added `tasks.0003_task_hierarchy`, tested only on isolated PostgreSQL.
  Persistent development remains unmigrated for this change; no production
  action is authorized. Existing migration files are preserved.
- Current evidence: Task API42/42 PASS (4.990s), hierarchy/existing workflow
  services43/43 PASS (4.770s), migration2/2 PASS (1.465s), with dependency,
  Django, model-drift and migration-chain checks. Workspace/RBAC122/122 PASS
  (60.495s) and full PostgreSQL341/341 PASS (174.058s), including Auth/security,
  Invitation and Task/Review regression. Django `OK`, required checks and
  owned-test-DB cleanup are verified in logs. The wrapper did not retain the
  child exit code; no launcher exit-0 claim is made.
- Final read-only development: 32 migrations, 3 Users, 2 Sessions, zero verified
  Users/tokens/checked business/AuditLog rows; no tasks.0003 record or parent
  column. No test DB/container/network remains; only development PostgreSQL
  runs. No persistent migration or development business write was performed.
- Added `PROJECT_ARCHITECTURE_REVIEW.md`: **PENDING OWNER DECISION**. Compare
  A/B and future B′ preserving accepted Profile/Client-scoped cross-month
  Projects; no Project implementation. Current HT-TASK-P2-05 replaces the
  earlier proposed bundled HT-PROJ-P2-05 scope. Stop at **OWNER REVIEW GATE**.
  Proposed next operational task is controlled development tasks.0003 rollout
  after explicit approval and target inventory/backup/rehearsal. Project
  architecture remains a separate Owner decision; no automatic next task.

## Unreleased - 2026-10-24

### HT-TEST-P1-01 — PostgreSQL test harness and CI baseline complete

- Added dedicated test environment/settings, a shared serial PostgreSQL test
  command, and meaningful safety guard unit tests. The command checks pinned
  dependency consistency, Django, model/migration drift, graph/history, and
  the complete chain on a uniquely created/marked test DB before tests.
  It refuses non-fresh clusters/existing DBs and validates cluster/role/run
  ownership before cleanup; unsafe settings/runner/keepdb/parallel overrides
  are not exposed.
- Added a one-command PowerShell launcher plus test-only Compose/Dockerfile
  and restrictive build context. Each run gets a separate labelled PG16
  tmpfs cluster/internal network, no published PG port or persistent volume,
  Python 3.12, and read-only source. Verified run-ID cleanup supports hard
  interruptions without touching development resources or the Owner's venv.
- Added PR/push-main GitHub Actions backend CI using a fresh PostgreSQL 16
  service and the same shared core, read-only repository permissions, no
  production secrets/deploy, and nonzero failure propagation.
  **CI WORKFLOW IMPLEMENTED — REMOTE RUN NOT VERIFIED.**
- Current actual evidence: guard unit tests 14/14 in 0.513s, targeted API
  10/10 in 0.044s, and full PostgreSQL 286/286 in 166.382s PASS through the
  one-command launcher, including dependency/system/model-drift/graph/history/
  migration-chain and owned-DB cleanup checks.
  The initial targeted attempt found a harness-only SimpleTestCase DB-selection
  issue, now fixed. A deliberate nonexistent label returns exit 1 and cleans
  its resources. Run-ID cleanup removes owned interruption fixtures; wrong-
  repository ownership is correctly refused. PowerShell parser, Compose,
  actionlint and diff checks PASS after fixing the workflow service-port key.
- README documents full/targeted commands, environment isolation, cleanup,
  and CI result interpretation. No business source/model/migration, API,
  SessionAuthentication/CSRF, or persistent development DB change is included.
  Development remains at 32 migrations, 3 Users/2 Sessions and zero tokens;
  original User/Session fields compare equal before/after in memory. No owned
  test container/network or test DB remains. **LOCAL TEST HARNESS VERIFIED**;
  task COMPLETE / OWNER REVIEW GATE. GitHub execution was not performed, so
  remote CI remains unverified. The full application is not declared complete.

### HT-DB-P1-09 — Controlled account-security development rollout complete

- Verified the repository-owned PostgreSQL 16.14 loopback development target;
  no production or other persistent target was accessed.
- Created a Git-ignored 93,598-byte custom backup, verified matching
  host/container SHA-256
  `195d7406015be1ce4d40f1b0f0f37094282abe7b82b7dd9b9c4b2c070827af49`,
  read its 223-line TOC/full archive, and restored it into an isolated
  PostgreSQL rehearsal database. Legacy rows matched before and after the
  exact additive migration rehearsal.
- Applied only `accounts.0002_accountsecuritytoken_user_email_verification`
  to approved development at `2026-10-24 06:30:28.634074 UTC`. Migration count
  is now 32. Added nullable verification fields and the empty 17-column token
  table with validated constraints/indexes. All 39 FKs have no orphans.
  All existing Users, Sessions, and business/AuditLog rows remain unchanged;
  no legacy User was verified or disabled. Django added only the expected new
  model content type/four permissions.
- Dependency/system/migration checks pass. Direct development smoke passes
  45 read-only fixture-free requests with enforced CSRF, including eight
  Task/Review boundary requests and one extra bootstrap, with no 500, PII/email
  disclosure, or row/session mutation. Authenticated success is not tested on
  persistent development; isolated fixtures cover that behavior.
- Current isolated account security 44/44 (30.549s), Authentication/API
  29/29 (7.523s), Invitation 40/40 (61.679s), Workspace/RBAC 140/140
  (79.717s), and Task/Review 33/33 (8.457s) PASS. Those completed runs were
  reused after resume with unchanged source/schema; the unfinished full-suite
  gate was rerun and passes 286/286 in 197.049s, exit 0. Full-test log/exit
  record remain under Git-ignored `.local_backups/HT-DB-P1-09/`.
  No feature source, model, migration file, or API contract changed.
- Final dependency/system/migration and exact legacy-row preservation checks
  pass. Test/rehearsal databases, the temporary runner, and container-side
  backup copy were removed. The verified host backup remains retained;
  development PostgreSQL remains running. Task COMPLETE / OWNER REVIEW GATE.
- **REAL EMAIL DELIVERY NOT VERIFIED. DISTRIBUTED RATE LIMITING NOT VERIFIED.**
  The process-local cache and non-equalized reset-request timing limits remain.

### HT-AUTH-P1-02 — IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION APPROVAL

Historical implementation gate: the development migration prohibition and
inventory in this subsection were superseded by HT-DB-P1-09 above.

- Added nullable, current-email-bound verification state to `User` and a
  purpose-bound `AccountSecurityToken` aggregate for email verification and
  password reset. Tokens use high-entropy random credentials, persist only a
  purpose-separated SHA-256 digest, expire after 24 hours or one hour
  respectively, rotate on resend, and have locked single-use terminal states.
- Added additive
  `accounts.0002_accountsecuritytoken_user_email_verification` with paired
  verification-state checks, verified-identity uniqueness, token
  purpose/status/delivery/terminal consistency, pending-token uniqueness, and
  lookup indexes. Password-reset rows carry a SHA-256 fingerprint of the
  encoded Django password state, while `acctok_fingerprint_by_purpose`
  requires verification credentials to have no fingerprint and reset
  credentials to have one. The migration performs no verification backfill,
  is tested only on disposable PostgreSQL databases, and is not applied to
  persistent development or production.
- Added authenticated email-verification request/confirm and reviewed public
  password-reset request/confirm endpoints. All four unsafe routes require
  CSRF, strict input, scoped throttles, and non-cacheable responses. Reset
  requests return the same HTTP status/body across account outcomes;
  confirmation applies Django password validators, consumes the credential,
  does not create a session, and causes existing sessions to fail Django's
  password-backed session-hash check. Request timing is not equalized or
  verified indistinguishable.
- Material email changes clear verification and revoke pending verification
  and reset tokens, including an `A -> B -> A` sequence. Password changes via
  `User.save()` revoke pending resets; direct queryset updates still invalidate
  the stored password fingerprint at confirmation. Existing registration/login
  behavior remains available to unverified legacy users. Profile Invitation
  retains its independent authenticated, unique-current-email, delivered-
  invitation-token proof and was not changed into a global-verification gate.
- Extracted the shared configured-mail safety primitive used by Invitation and
  account-security delivery. Credential delivery rejects console/dummy/file
  backends; locmem is permitted only for isolated tests. No raw token or
  password is returned, logged, audited, or persisted. Reset confirmation now
  uses independent raw-token-fingerprint `10/hour` and client-address
  `30/hour` throttles. Malformed Unicode on public reset and Invitation
  recipient input fails closed with `400` instead of reaching a `500` path.
- Final isolated PostgreSQL verification passes account security 44/44 in
  32.336s, Authentication/API/Invitation 113/113 in 99.629s,
  Workspace/RBAC/Task/Review 173/173 in 93.895s, and the full suite 286/286 in
  188.592s. `pip check`, Django system check, migration drift, and
  `git diff --check` pass; diff check emits only existing LF/CRLF notices.
- Read-only development remains PostgreSQL 16.14 `hustlytasker_db` with 31
  migrations, `accounts.0001` only, `workspace.0001`-`0004`, 3 Users, 2
  sessions, zero checked business/AuditLog rows, no verification columns/token
  table, and no test database. `accounts.0002` requires separate Owner approval.
- **REAL EMAIL DELIVERY NOT VERIFIED.** No real provider was configured or
  exercised. Default DRF cache throttles remain process-local rather than
  distributed multi-worker enforcement.

## Unreleased - 2026-10-23

### HT-DB-P1-08 — Controlled Invitation development rollout completed

- Verified the repository-owned loopback PostgreSQL 16.14 development target.
  Its pre-apply state had 30 migrations, 3 Users, 2 sessions, no Invitation
  table, and zero checked business rows; production was not accessed.
- Created a retained Git-ignored custom-format backup (78,758 bytes; matching
  SHA-256
  `57f05837925c74a1bef83200a4211c3ed1cffbbe1e24552377d7efefc9baaf76`),
  verified its 198-line TOC and full archive read, and completed/removed an
  isolated restore-and-apply rehearsal.
- Applied only `workspace.0004_profileinvitation` to development at
  2026-10-23 05:09:39.628419 UTC. Post-check reports 31 migration records, an
  empty 22-column Invitation table, seven validated CHECKs, seven validated
  foreign keys, two partial unique constraints, and all 16 indexes valid/ready.
  Existing row/session counts did not change.
- Django system, migration-drift, and `migrate --check` checks pass.
  Fixture-free direct smoke passes health, CSRF/registration, anonymous
  Profile lifecycle, Workspace read/write/lifecycle, Workspace membership,
  and every Invitation route shape without a 500, token/digest/User-PII leak,
  or row/session mutation. Authenticated success/mutation paths were not run
  on persistent development.
- Current isolated PostgreSQL reruns pass: Invitation 39/39 in 62.528s,
  Auth/API 29/29 in 7.475s, Workspace/RBAC/Task/Review 173/173 in 97.378s, and
  full suite 241/241 in 167.960s. Each Django test database was destroyed and
  the full run reported zero system-check issues. Status is **COMPLETE / OWNER
  REVIEW GATE**.
- Verified cleanup left no test/rehearsal database or disposable runner. The
  exact container temporary archive was hash-checked and removed; the host
  backup remains Git-ignored with its original size/hash. The development
  PostgreSQL container was already running at task start and remains running.
- Final `git diff --check` passes with only existing LF-to-CRLF conversion
  warnings; final Git status preserves the expected uncommitted Invitation
  implementation/documentation files and introduces no operational artifact.
- **REAL EMAIL DELIVERY NOT VERIFIED** and the process-local cache-throttle
  limitation remain unchanged. No API contract, feature source, migration file,
  production target, or other persistent environment was changed by this
  operational task.

### HT-INV-P2-04 — Profile Invitation & Membership Onboarding

- Added `ProfileInvitation` and additive
  `workspace.0004_profileinvitation`: Profile/email/account/inviter scope,
  `ADMIN`/`MEMBER` ceiling, digest-only 256-bit credential, seven-day expiry,
  five terminal/lifecycle states, delivery state, actor timestamps, immutable
  replacement lineage, database checks, partial uniqueness, and indexes.
- Added locked services for create, revoke, resend/rotation, accept, decline,
  expiry, compatible ProfileMembership creation/reactivation, stale
  WorkspaceMember revocation on rejoin, original-inviter revalidation,
  database-backed issuance limits, and atomic AuditLog events.
- Added authenticated manager list/create/detail/revoke/resend and recipient
  accept/decline APIs. SessionAuthentication, CSRF, tenant-safe lookup, role
  ceilings, strict input, non-cacheable output, and no token/hash/User-PII
  disclosure are enforced. No anonymous preview or recipient inbox was added.
- Added `transaction.on_commit` mail delivery with honest
  `QUEUED`/`SENT`/`FAILED` state. Failed committed delivery is recoverable only
  through manager discovery plus resend/token rotation. Unsafe development mail
  backends are rejected; locmem is isolated-test-only.
- Added lifecycle, RBAC, identity, IDOR, CSRF, replay, delivery failure,
  rollback, audit, migration-preservation, throttle, and concurrency coverage.
  Invitation **39/39**, Auth/API **29/29**, Workspace/RBAC/Task/Review
  **173/173**, and full PostgreSQL **241/241** pass. Dependency, Django system,
  and migration-drift checks pass; every test database was destroyed.
- At the HT-INV-P2-04 implementation checkpoint, persistent development still
  had 30 migrations, 3 Users, 2 sessions, zero checked business rows, no
  Invitation table, and `workspace.0004` unapplied. That historical boundary
  was superseded when the Owner separately opened controlled rollout
  `HT-DB-P1-08`; production remains untouched.
- **REAL EMAIL DELIVERY NOT VERIFIED.** No real provider credential was
  configured; current cache throttles are process-local in multi-worker
  deployments. These deployment limits are documented rather than hidden.

## Unreleased - 2026-10-21

### HT-DB-P1-07 — Controlled Task/Review development rollout completed

- Xác minh đúng local Docker Desktop/Compose PostgreSQL 16.14 development
  target, loopback binding và named volume; production không được truy cập.
  Baseline có 28 migration, 3 active Users, 2 sessions, zero checked business/
  workflow rows, schema/history khớp và toàn bộ preflight integrity checks bằng
  zero.
- Tạo backup custom-format Git-ignored 75,502 bytes; SHA-256 host/container
  khớp, TOC 192 dòng đọc được và full archive read PASS. Restore rehearsal
  cô lập tái tạo baseline, apply tuần tự Tasks/Reviews 0002, kiểm tra schema
  thành công rồi được xóa.
- Apply explicit `tasks.0002_task_workflow_foundation` lúc 2026-10-20 23:35:36
  UTC, kiểm tra intermediate gate, rồi apply explicit
  `reviews.0002_review_workflow_foundation` lúc 23:36:12 UTC trên development.
  Migration count tăng 28 → 30; inventory dữ liệu/session không đổi.
- Hậu kiểm xác nhận column nullability/no permanent DB default, năm CHECK và
  Review unique constraint validated, sáu index valid/ready, actor FK validated
  và mọi invalid-enum/duplicate/orphan/cross-tenant/unvalidated check bằng
  zero. Không fake/reverse/edit migration, guessed backfill, fixture hoặc xóa
  dữ liệu.
- Fixture-free development smoke PASS cho health, CSRF/login và anonymous
  denial của Profile/Workspace/Task/Deliverable route shapes; không `500` và
  không đổi row/session. Authenticated business mutation không chạy trực tiếp
  trên development trống; isolated PostgreSQL tests là evidence cho các path
  đó.
- Verification hiện thời: Task 33/33, Auth/API 29/29, Workspace 140/140 và full
  PostgreSQL 202/202 PASS; dependency/system/migration checks PASS. Test/
  rehearsal databases và runner tạm đã được dọn.
- Task vận hành này chỉ thay đổi documentation; không sửa backend source,
  model, migration file, Authentication hoặc API contract. Dừng tại Owner
  review gate; không tự mở module tiếp theo và không authorize môi trường khác.

### HT-TASK-P2-03 — IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION APPROVAL

- Bổ sung service/API foundation cho Task management và internal Deliverable
  approval: create/update/assign/start, revisioned submit, approve và request
  changes; completion chỉ xảy ra sau internal approval hợp lệ.
- Áp dụng tenant-scoped permission hiện hữu: Profile Owner/Admin và Workspace
  Admin manage/review; active Profile Member + Workspace Editor chỉ start/submit
  Task đang được assign cho mình; self-review và stale/repeat review bị chặn.
- Thêm nested `/api/v1/` routes, strict serializer inputs, no-PII attribution,
  bounded pagination, non-enumerating IDOR behavior, SessionAuthentication và
  CSRF; không expose PUT/DELETE hoặc arbitrary status mutation.
- Thêm additive source migrations `tasks.0002_task_workflow_foundation` và
  `reviews.0002_review_workflow_foundation`: actor FK `PROTECT`, status/priority
  checks, indexes, một active assignment/Task, positive revision và một
  Review/Deliverable. Legacy assignment được giữ nhưng inactive; legacy
  revision giữ `NULL`; không guessed backfill.
- Chuyển Task/TaskAssignment/TaskComment Admin thành inspection-only và chặn
  Workspace hard delete trong Admin để tránh cascade xóa Task workflow history.
- AuditLog được ghi atomic cho create/update/assign/reassign/start/submit/
  approve/request-changes. Internal approval được đánh dấu riêng, không phải
  Client approval và không tạo Payroll/Payment hay tính compensation.
- Targeted PostgreSQL service/API/migration suite PASS 33/33 trong 7.673s;
  existing Authentication/API/Workspace regression PASS 169/169 trong
  87.783s; final full PostgreSQL PASS 202/202 trong 92.343s. Dependency,
  Django system và migration-drift checks PASS; test DB được hủy; independent
  final code review PASS.
- Hai migration mới chưa apply development hoặc production. Trước rollout phải
  inventory invalid enum, duplicate Review per Deliverable và legacy assignment,
  backup, review plan và dừng nếu cần mapping/cleanup chưa được phê duyệt.
- Read-only development post-check giữ nguyên 3 Users, 2 sessions và zero
  checked workflow/business rows; `showmigrations` xác nhận Workspace 0001-0003
  applied, Tasks/Reviews chỉ 0001. `migrate --plan` thành công và chỉ liệt kê
  additive `tasks.0002` rồi `reviews.0002`; không migration nào được apply.

## Unreleased - 2026-10-20

### Controlled Workspace 0003 development rollout completed (HT-DB-P1-06)

- Xác minh đúng local development target: Compose container
  `hustlytasker_postgres`, PostgreSQL 16.14, database `hustlytasker_db`,
  loopback-only port và named volume hiện hữu; production không được truy cập.
- Kiểm kê pre-apply có 27 migrations, 3 active Users, 2 Django sessions và zero
  checked business rows. History/schema cùng xác nhận `workspace.0003` chưa
  tồn tại vật lý; exact plan chỉ có 11 additive operations đã review.
- Tạo custom-format backup Git-ignored 73,521 bytes, xác minh SHA-256, TOC và
  full archive read; full restore rehearsal tái tạo đúng 27 migrations/3 Users
  trong database tạm rồi cleanup.
- Áp dụng đúng `workspace.0003_workspace_lifecycle_and_period` lên development.
  Post-check có 28 migrations, bốn field mới đúng nullability/no permanent DB
  default, ba CHECK constraints validated, partial unique Profile/month và ba
  lookup indexes valid/ready. Inventory không đổi; không có invalid lifecycle/
  period, duplicate month, unvalidated constraint hoặc guessed mapping.
- **DEV SMOKE PASSED** không tạo fixture: health `200`, CSRF/login behavior đúng,
  mọi Profile/Workspace/membership route từ chối anonymous `403`, và row/session
  counts không đổi. Authenticated role/tenant/IDOR/lifecycle success cases chỉ
  được chạy trên isolated PostgreSQL test databases.
- **ISOLATED INTEGRATION TEST PASSED:** lifecycle/schema 17/17, Workspace
  140/140, Authentication/API Foundation 29/29 và full PostgreSQL 169/169;
  dependency/system/migration checks PASS. Mọi test database và runner tạm đã
  được hủy.
- Không sửa backend source, applied migration, Authentication hay API contract;
  không reverse/`--fake`, xóa dữ liệu, tạo business fixture hoặc tác động
  production. Task dừng tại Owner review gate.

### Historical HT-WORK-P2-02 implementation checkpoint — superseded by HT-DB-P1-06 rollout

- Bổ sung additive source migration
  `workspace.0003_workspace_lifecycle_and_period`: Profile/Workspace lifecycle
  status, canonical Workspace monthly period, constraints/indexes và
  `WorkspaceMember.is_active`. Unique `(profile, period)` bao gồm cả Workspace
  archived; legacy `NULL` period được giữ cho controlled rollout, còn supported
  create bắt buộc ngày đầu tháng.
- Bổ sung `POST` cho Workspace collection và `PATCH` cho Workspace detail dưới
  nested Profile. Create bắt buộc `period`; non-first-day trả `400`, monthly
  duplicate kể cả archived trả `409`; server-owned/unknown fields bị từ chối,
  không cho re-parent Workspace hoặc giả mạo owner.
- Bổ sung Profile archive/restore cho Profile Owner và Workspace
  archive/restore cho Profile Owner/Admin. Archived record vẫn đọc được trong
  tenant scope, nhưng normal metadata/child/membership mutation bị chặn cho tới
  khi restore. Profile/Workspace hard delete không được expose.
- Bổ sung Workspace-member manager roster `GET`, direct-add `POST` bằng
  `target_profile_membership_id`, role-update `PATCH`, và soft revoke `DELETE`.
  Revoke giữ row lịch sử, mất effective access ngay; eligible re-add tái kích
  hoạt cùng row. Response chỉ gồm assignment/ProfileMembership metadata, role,
  active state và timestamps; không trả User ID, email, username hoặc PII.
- Áp dụng role ceilings đã duyệt: Profile Owner/Admin tạo/cập nhật Workspace và
  quản lý `ADMIN/MEMBER/VIEWER`; Workspace Admin chỉ sửa metadata Workspace của
  mình và quản lý `MEMBER/VIEWER`. Editor, Viewer, Profile Member chưa được gán,
  legacy Workspace `OWNER`, staff/superuser và cross-tenant input đều fail
  closed.
- Roster được ràng buộc với authority hiện tại của actor ngay trong queryset và
  chỉ trả assignment hiệu lực có active User + active same-Profile membership.
  Lookup nested sai tenant/wrong parent không làm lộ tồn tại; API chuẩn hóa
  validation/permission/not-found/conflict thành `400`/`403`/`404`/`409`.
- Các write service dùng transaction, Profile-first row locks, revalidation và
  AuditLog nguyên tử cho create/update/lifecycle và membership create/update/
  revoke/reactivate; rollback cả mutation khi audit thất bại và xử lý
  duplicate/concurrency ổn định.
- Giữ SessionAuthentication, CSRF cho unsafe methods, DRF deny-by-default và
  không thêm `AllowAny`. Verification cuối: `pip check`, Django system check và
  `makemigrations --check --dry-run` PASS; Workspace PostgreSQL 140/140 trong
  79.278s và full PostgreSQL 169/169 trong 82.920s PASS. Migration rehearsal
  `0002 -> 0003` bảo toàn Task/Deliverable/Review.
- Latest successful development inventory ngày 2026-10-19 có 27 migration
  rows, `workspace.0002` applied, `workspace.0003` unapplied, 3 User, zero
  business rows và không còn test database. Read-only check ngày 2026-10-20
  thấy PostgreSQL container đang dừng và không khởi động lại. `migrate --check`
  exit `1` đúng dự kiến do pending migration. Không apply migration/write
  development và không truy cập production; bước tiếp theo chỉ là Owner review
  và quyết định controlled development migration.

### Controlled development migration completed (HT-DB-P1-05)

- Khôi phục Django development runtime bằng biến môi trường chỉ tồn tại trong
  process và cached Python 3.12 container; không tạo `.env`, không ghi secret,
  không reset credential và không sửa venv/source.
- Xác minh lại backup trước migration và thực hiện restore rehearsal đầy đủ
  trên database tạm biệt lập; schema/data trước migration khớp archive và
  database rehearsal đã được dọn.
- Review `migrate --plan` và áp dụng đúng migration additive
  `workspace.0002_profile_workspace_foundation` lên development. Hậu kiểm xác
  nhận 27 migration rows, Profile/ProfileMembership tables,
  `Workspace.profile_id`, constraints/indexes hợp lệ; 3 User và toàn bộ
  business counts vẫn không đổi, không tạo tenant mapping giả định.
- Direct HTTP smoke đạt: health `200`; bốn Profile/Workspace route và
  `/api/auth/me/` anonymous `403`; CSRF bootstrap `200`; login giả thiếu token
  `403`, có token hợp lệ `400`; không có `500` hoặc session mới.
- Regression gate hiện thời PASS: targeted read API 21/21, Authentication/API
  Foundation 29/29, full PostgreSQL suite 101/101; dependency, Django system,
  migration drift/applied checks và cleanup checks đều đạt.
- Không thay đổi backend source, model, migration file, authentication hoặc API
  contract. Chỉ existing migration được apply trên development đã phê duyệt;
  không production, không business fixture, không write/membership/Invitation
  API.

### Pre-migration safety checkpoint (superseded historical evidence)

- Xác minh độc lập PostgreSQL development hiện hữu từ Compose của repository:
  `workspace.0001` đã apply, `workspace.0002` chưa apply; Profile tables và
  `Workspace.profile_id` chưa tồn tại.
- Kiểm kê trước migration ghi nhận 3 User đều active và 0 Workspace,
  WorkspaceMember, Task, Client, Invoice, Payment, AuditLog; không có orphan,
  foreign key chưa validate hoặc test database còn sót.
- Xác nhận migration `workspace.0002_profile_workspace_foundation` không đổi,
  chỉ gồm thay đổi additive và không có backfill/delete/drop/rename hay mapping
  tenant giả định.
- Tạo backup PostgreSQL custom-format trong `.local_backups/HT-DB-P1-05/`,
  thêm thư mục này vào `.gitignore`, và xác minh host/container SHA-256 khớp,
  TOC đọc được, toàn bộ archive stream qua `pg_restore` thành công. Không restore
  vào database nào.
- Dừng trước `migrate --plan` và apply vì repository không có `.env`, runtime
  không có `DJANGO_SECRET_KEY` development hợp lệ, còn Python/venv host không
  hoạt động. Không tự tạo secret, trích xuất/reset credential hay lách settings.
- Không thay đổi backend code, model, migration, API contract, authentication,
  development schema hoặc row. Smoke/regression mới chưa chạy; kết quả 101/101
  của P1-04 vẫn chỉ là bằng chứng lịch sử.

### Profile/Workspace read API and DRF tenant permissions

- Thêm bốn endpoint read-only dưới `/api/v1/`: Profile list/detail và nested
  Workspace list/detail. Giữ nguyên SessionAuthentication, global
  deny-by-default và không thêm `AllowAny`.
- Thêm minimal serializers chỉ trả metadata đã phê duyệt; không expose
  transitional owner, membership, role, email hoặc PII.
- Nối DRF permission trực tiếp với tenant access contexts và scoped selectors
  từ HT-RBAC-P1-03. Profile Owner/Admin đọc mapped Workspace cùng Profile;
  ordinary Member chỉ đọc Workspace có effective `ADMIN`, `MEMBER` hoặc
  `VIEWER`; legacy `OWNER`, Profile-null, transitional owner và platform flags
  không bypass scope.
- Chuẩn hóa list bằng page-number pagination bounded (20 mặc định, 100 tối đa)
  và stable ordering. Malformed, unknown, cross-tenant, wrong-parent và
  out-of-scope IDs cùng trả generic JSON `404`.
- Chỉ hỗ trợ `GET`/`HEAD`/`OPTIONS`, thêm no-cache boundary và xác nhận unsafe
  request phải qua auth/CSRF và tenant permission trước (`403`/`404` nếu fail);
  request đã được authorize với CSRF hợp lệ mới trả `405`. Không nhánh nào thay
  đổi dữ liệu hay AuditLog.
- Sửa race khi Profile membership bị revoke sau DRF permission nhưng trước lúc
  queryset được evaluate: late stale-context exception được map về cùng generic
  `404`; thêm regression cho Workspace list/detail.
- Thêm 21 PostgreSQL API tests cho session access/CSRF, multi-Profile, role matrix,
  revoke/inactive, IDOR, legacy/unmapped data, staff non-bypass, pagination và
  no-write contract. Final full suite PASS 101/101; Authentication/API
  Foundation regression PASS 29/29.
- Không đổi model, schema, migration, authentication, service business rule,
  Docker hoặc development data. `workspace.0002` vẫn chưa apply development;
  rollout và smoke test cần một operational approval riêng.

### Documentation and handover governance

- Thêm root `AGENTS.md` làm quy tắc bắt buộc cho mọi agent: đọc source/docs và
  Git trước khi code, bảo toàn dirty worktree, không scope creep, checkpoint
  task dài, verification trung thực và cập nhật tài liệu theo thay đổi thực tế.
- Thêm `documentation/HANDOVER.md` làm checkpoint bàn giao độc lập với lịch sử
  hội thoại, gồm trạng thái stack, task, Git, test, quyết định, setup và bước
  tiếp tục an toàn.
- README trỏ developer mới tới `AGENTS.md` và `HANDOVER.md`; không ghi secret
  hoặc credential vào tài liệu.

### Workspace architecture decision

- Hoàn tất audit thiết kế `HT-DATA-P2-01` dựa trên current Django source,
  migrations, requirement gốc và legacy discovery evidence.
- Ghi nhận tại thời điểm audit trước implementation: schema chưa có Profile;
  Workspace ownership có hai nguồn truth; Client/Finance/Audit chưa có tenant
  path; Task actors chưa được ràng buộc cùng Workspace.
- Owner phê duyệt Profile làm tenant root và Workspace làm operational scope
  theo tháng; tách Profile membership, Workspace participation và
  Client/Guest access principals.
- Bổ sung ownership matrix, data-isolation invariants, migration/backfill plan
  và test plan vào `DECISION_LOG.md` và `DATABASE_SCHEMA.md`.
- Chốt 11 nhóm quyết định: multi-Profile, multi-Owner, administrator
  inheritance, invitation consent/direct-add boundary, Client/Project,
  Workspace-scoped finance, separate public links, soft-delete target,
  migration safety và high-level Task/Review loop.
- HT-DATA-P2-01 design là `COMPLETE / ACCEPTED`; bản thân task design không
  thay đổi model, migration, User/authentication, API, dữ liệu hoặc frontend.

### RBAC, tenant access và invitation design

- Thêm `documentation/RBAC_DESIGN.md` cho `HT-RBAC-DESIGN-P0-01`; task hiện
  `COMPLETE / ACCEPTED — APPROVED BY OWNER DELEGATION`.
- Hoàn thiện capability matrix hai tầng Profile/Workspace, tách internal roles
  khỏi Client Portal/Guest Review và không coi enum hiện có là quyền đã duyệt.
- Đề xuất request context, tenant-scoped queryset, same-tenant input
  validation, non-enumerating IDOR/error behavior, service/transaction lock
  order và controls cho ORM/bulk/job/Django Admin bypass.
- Ghi nhận `update_profile_membership()` lookup membership globally, còn
  `add_workspace_member()` lookup Workspace globally và nhận target User đã
  resolve ngoài scope; chưa có API khai thác nhưng phải refactor trước exposure.
- Hoàn thiện Profile Invitation contract: recipient consent/binding, token
  hash-at-rest, state/expiry/replay, duplicate/concurrency, audit, planned API,
  negative tests và dependency-ordered rollout.
- Đối chiếu toàn bộ RBAC design với 11 nhóm quyết định đã duyệt: audit ban đầu
  xác định nhóm 4 bị mở rộng sai nhãn từ active Owner sang usable Owner và nhóm
  6–9/11 thiếu ghi nhận một phần/toàn bộ. Đã sửa tài liệu để cả 11 nhóm đều
  `MATCH`, không thay đổi quyết định nghiệp vụ đã duyệt.
- Owner ủy quyền Technical Advisor chốt 14 quyết định: role compatibility và
  action ceilings, last-owner/deactivation target, Invitation identity/TTL/rate/
  retention, non-enumeration và platform-superuser Admin boundary.
- Ghi rõ reviewer role/workflow states và các domain downstream vẫn cần contract
  riêng; Invitation chưa được triển khai và verified email là dependency trước
  production enablement.

### Tenant access context and scoped membership services

- Thêm `backend/apps/workspace/access.py` với immutable verified Profile/
  Workspace contexts, Profile/Workspace scoped selectors và capability checks
  revalidate active account/membership/role trước khi cấp read, edit hoặc member
  management.
- Giữ nguyên enum: `WorkspaceMember.ADMIN` = Workspace Admin, `MEMBER` = Editor,
  `VIEWER` = read-only Viewer; legacy `OWNER` fail closed và không được cấp mới.
- Refactor `update_profile_membership()` để scope actor/Profile trước target,
  áp dụng Profile Admin least privilege, giữ last-active-owner locking và audit.
- Refactor `add_workspace_member()` dùng scoped ProfileMembership target, cho
  Profile Owner/Admin cấp `ADMIN/MEMBER/VIEWER`, Workspace Admin chỉ cấp
  `MEMBER/VIEWER` trong Workspace của mình, và xử lý duplicate/concurrency bằng
  stable domain conflict.
- Harden context trước direct construction, `dataclasses.replace()` role
  forgery và stale User/Profile/Workspace role; denied mutation không tạo audit.
- Không đổi model, schema, migration, SessionAuthentication hoặc route/API.

### Profile/Workspace schema foundation

- Thêm `Profile` và `ProfileMembership` với role
  `OWNER`/`ADMIN`/`MEMBER`, active state, partial unique constraint for active
  Profile/User membership (inactive history is retained), role
  check và tenant lookup indexes.
- Thêm transitional nullable `Workspace.profile`; bảo vệ Workspace owner bằng
  `PROTECT`; thêm validation cho Workspace owner và Workspace member phải có
  active membership trong cùng Profile.
- Thêm transactional services để tạo Profile cùng initial Owner và cập nhật
  membership an toàn: hỗ trợ nhiều Owner, giữ ít nhất một active Owner, chặn
  Admin thay đổi Owner và ghi AuditLog cho thay đổi membership.
- Khóa Profile/Workspace theo thứ tự thống nhất cho normal persistence, chặn
  concurrent re-parent/mapping và yêu cầu reassign transitional Workspace owner
  trước khi bỏ Profile manager status.
- Khóa cả save của Workspace legacy hiện hữu trước khi chấp nhận Profile null,
  ngăn stale instance ghi đè một mapping Profile vừa commit; bổ sung regression
  concurrency test cho tình huống này.
- Thêm audited direct-add service: Profile Owner/Admin chỉ có thể thêm User đã
  có active Profile membership vào Workspace.
- Thêm negative tests xác nhận quyền quản lý ở một Profile không cấp quyền thay
  đổi membership hoặc direct-add Workspace ở Profile khác.
- Thêm additive migration
  `workspace/0002_profile_workspace_foundation.py`, model/service/concurrency
  tests và populated-data migration test. Không sửa `0001_initial.py`.
- Read-only development inventory ghi nhận 0 business rows và 3 User rows;
  không tạo mapping giả định. `0002` mới chạy trên disposable PostgreSQL test
  databases và chưa apply development database.
- Không thay đổi User/session authentication hoặc API contract. Không triển
  khai Invitation, Workspace API/full RBAC, Project/Client/Finance migration,
  public-link flows, soft delete hay detailed Task/Review workflow.

### Authentication

- Thêm session authentication API tại `/api/auth/`: CSRF bootstrap, register, login, logout và current user.
- Dùng Django password validators và `create_user()`; password chỉ write-only, login lỗi trung tính và user inactive bị chặn.
- Bảo vệ register/login/logout bằng CSRF đúng với session flow; logout chỉ dùng `POST` và revoke current session.
- Chuyển DRF sang explicit `SessionAuthentication` và permission mặc định `IsAuthenticated`; public auth endpoints khai báo `AllowAny`.
- Thêm scoped throttle (`10/minute` login, `5/hour` register), giới hạn password input 128 ký tự và mặc định `DRF_NUM_PROXIES=0` để không tin forwarding header chưa được kiểm soát.
- Sửa User admin bằng cách đặt `created_at`/`updated_at` readonly.
- Không thay đổi User model, Profile, Workspace, schema hoặc migration.

### API security baseline

- Hoàn tất implementation deny-by-default cho DRF và thêm regression guard để
  mọi route trong API URL tree đều là DRF view.
- Giới hạn explicit `AllowAny` vào public allowlist đã review; view dùng
  permission mặc định từ chối anonymous và chấp nhận authenticated user.
- Gỡ legacy `/api/test/` và thay bằng `/api/health/` public, không auth,
  throttle hoặc database query; payload chỉ gồm `{"status":"ok"}` và response
  không được cache.
- Health hỗ trợ `GET`, `HEAD`, `OPTIONS`; mutation method và `TRACE` trả `405`.
- Thêm 10 API health/policy tests; chưa thay đổi Workspace, RBAC, business
  models, schema hoặc migrations.

### Security and dependencies

- Chuẩn hóa `backend/requirements.txt` sang UTF-8 để Git và công cụ dependency đọc ổn định.
- Nâng Django từ 6.1 lên 6.1.2 để nhận các bản vá bảo mật hiện hành.
- Nâng Django REST Framework từ 3.15.0 lên 3.18.3 để dùng phiên bản hỗ trợ Django 6.1 và có các bản vá bảo mật mới.
- Externalize Django secret, debug, allowed hosts, PostgreSQL, CSRF, HTTPS/cookie/HSTS và Django 6.1 mailer configuration qua environment variables có validation fail-fast.
- Thêm `.env.example` sạch, giữ `.env` ngoài Git và tài liệu hóa đầy đủ quy trình local setup.
- Chuyển PostgreSQL Compose credential sang biến bắt buộc và bind port vào `127.0.0.1` mặc định mà không thay named volume.

### Verification

- Fresh install và `pip check` thành công trong Python 3.12 container.
- Django system check, migration drift check, applied-migration check và legacy `/api/test/` smoke test từng thành công; endpoint này sau đó được thay bằng `/api/health/`.
- Tại thời điểm HT-OPS-P0-01, test discovery chạy được nhưng dự án chưa có automated tests; các task Authentication/API sau đó đã bổ sung test suite.
- Các case thiếu/sai environment fail rõ; production-like `check --deploy --fail-level WARNING` thành công khi cung cấp HTTPS, secure-cookie, HSTS, host và SMTP values phù hợp.
- Tại checkpoint `HT-SEC-P0-02`, chưa có model/migration thay đổi; PostgreSQL
  development khi đó có 8 domain migrations và 23 public tables trên named
  volume hiện hữu.
- `pip check`, Django system check, migration drift/applied checks và full suite 19/19 tests đều thành công trên PostgreSQL.
- Development server khởi động thành công; `GET /api/auth/csrf/` trả `200` cùng CSRF cookie/token.
- `pip check`, Django system check, migration drift/applied checks và full suite 29/29 tests (19 authentication + 10 API health/policy) đều thành công trên PostgreSQL ngày 2026-10-15.
- Development server smoke thành công: `GET /api/health/` trả `200` JSON/no-store, `POST` trả `405`, legacy `/api/test/` trả `404`, và `/api/auth/csrf/` vẫn trả `200` cùng CSRF cookie.
- Sau audit thiết kế ngày 2026-10-16, chạy lại `pip check`, Django system
  check, migration drift/applied checks và toàn bộ 29/29 regression tests trên
  PostgreSQL: PASS; test database tạm được Django xóa, không có schema hay dữ
  liệu ứng dụng bị thay đổi.
- Verification cuối của schema foundation ngày 2026-10-17: targeted
  `apps.workspace` 32/32 và full PostgreSQL suite 61/61 PASS; `pip check`,
  `manage.py check` và `makemigrations --check --dry-run` PASS. Read-only
  inventory trước/sau test không đổi, và không còn test database tạm.
- Verification tài liệu cho HT-RBAC-DESIGN-P0-01 ngày 2026-10-17: required
  section/status check, UTF-8/no-NUL, secret-pattern scan và
  `git diff --check` PASS (chỉ có cảnh báo LF→CRLF hiện hữu). Không rerun backend
  tests vì task không đổi code và local Python/venv hiện không khả dụng; không
  tạo container hoặc môi trường thay thế mới.
- Verification cuối HT-RBAC-P1-03 ngày 2026-10-18 trên PostgreSQL 16: local
  Python 3.12 virtualenv được đồng bộ đúng Django 6.1.2/DRF 3.18.3; `pip check`,
  compile, `manage.py check` và `makemigrations --check --dry-run` PASS; targeted
  Workspace 51/51 và full suite 80/80 PASS, gồm 19 Authentication và 10 API
  Foundation regressions. Test database tạm được Django hủy; development
  `workspace.0002` vẫn unapplied và development data không đổi.
- Verification cuối HT-API-P1-04 ngày 2026-10-18 trên PostgreSQL 16: targeted
  read API 21/21, Authentication/API Foundation 29/29 và full suite 101/101
  PASS; `pip check`, compile, Django system check và migration drift check PASS.
  Test database tạm được hủy, không còn `test_%` database; development migration
  và data không đổi.


# Version 0.0-foundation

Date:
2026-08-08


## Completed

### Project Structure

- Created project folder structure.
- Created backend folder.
- Created frontend folder.
- Created docker folder.
- Created database folder.


### Documentation

Created:

- ORIGINAL_REQUIREMENTS.md
- DEVELOPER_PROFILE.md
- ARCHITECTURE.md
- TECH_STACK_DECISION.md
- DATABASE_SCHEMA.md
- API_DOCUMENTATION.md
- REQUIREMENT_STATUS.md
- PROJECT_ROADMAP.md
- PROGRESS.md
- DECISION_LOG.md
- AI_INSTRUCTION.md


### Reference Documents

Imported original system documents:

- Discovery documents.
- Architecture diagrams.
- State diagrams.
- Security documents.
- Account documents.


### Version Control

Completed:

- Git initialization.
- First commit.
- GitHub repository connection.


## Historical initial status

Project foundation completed.


## Historical initial next phase

Phase 1:
Development Environment Setup
