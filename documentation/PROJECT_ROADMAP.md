# HUSTLYTASKER DEVELOPMENT ROADMAP

## HT-SUBTASK-CLEANUP — Development migration complete — 05/12/2026

Development đã áp dụng tasks.0008; 49 migrations, plan rỗng. Xem HANDOVER.md để đối chiếu backup và dữ liệu.

Các checkpoint dưới đây ghi nhận trạng thái tại thời điểm trước rollout.

## Phạm vi đồ án v5 — HT-SUBTASK-CLEANUP, 04/12/2026

Project và Subtask được loại khỏi phạm vi theo quyết định ngày 25/11/2026. Task độc lập thuộc Workspace. Source đã bỏ hỗ trợ phân cấp; development còn cột cũ đến khi Owner duyệt tasks.0008. Xem PROGRESS.md và phần kiểm kê v5 của API_DOCUMENTATION.md, DATABASE_SCHEMA.md. Các mốc triển khai hierarchy trước đây được giữ làm lịch sử.

## HT-AI-MVP Vision blocker resolution — 2026-12-02

The two-slot Vision diagnostic is closed. A targeted prompt change
corrected the observed category pairing on F1. Remaining content
errors prevent a full Vision PASS. Feature scope and the 50+50 input
preflight remain at Owner Review.
[Vision blocker report](AI_VISION_BLOCKER_RESOLUTION_REPORT.md)

## HT-AI-MVP targeted quality completion — 2026-12-02

Both AI features remain in the Owner-approved scope. Detailed
Feedback passed. Vision acceptance remains incomplete after a
reconciled response validation failure. The two-slot live session
is closed. The draft 50+50 evaluation input is compatible with
the evaluator and Groq encoder. Batch execution awaits Owner
review and authorization.
[Completion report](AI_TARGETED_QUALITY_COMPLETION_REPORT.md)

## HT-AI-MVP targeted website closeout — 2026-12-02

Feature scope stays frozen at Owner Review. Text passed previously.
Scoped Video synthesis and Task persistence passed in the final
retest. Vision coverage and Feedback analysis still failed quality
review. The approved website session is closed. Evaluation 50+50
still needs the Owner dataset. [Retest report](AI_FINAL_TARGETED_RETEST_REPORT.md)

## HT-AI-MVP final website acceptance — 2026-12-02

Feature scope stays frozen at Owner Review. Text Generator passed.
Video Vision and Feedback analysis failed content review. The remaining
website synthesis slot was unused and the approved session was closed.
Any follow-up needs a separate Owner decision. The 50+50 evaluation
awaits the Owner dataset. [Website report](AI_FINAL_WEBSITE_ACCEPTANCE_REPORT.md)

## Historical HT-AI-MVP feature freeze and final website plan — 2026-12-02

Use the existing website paths for the final Text, Video and Feedback
acceptance. The four-slot manifest awaits Owner approval and a
schema-ready synthetic PostgreSQL environment. The prior synthesis-only
launcher proposal stays historical. [Website plan](AI_FINAL_WEBSITE_ACCEPTANCE_PLAN.md)

## HT-AI-MVP synthesis budget and Vision replay — 2026-12-02

The synthesis budget fix and replay of the three saved Vision receipts
passed offline. The earlier potential one-request synthesis-only review
is superseded by the final website plan. The old multiframe latch
remains consumed. [Evidence and scope](AI_PHASE3B_SYNTHESIS_BUDGET_FIX_REPORT.md)

## HT-AI-MVP Phase 3B controlled live v2 result — 2026-12-02

The Owner accepted the separate F1 historical record for preflight.
Settlement remains unverified and keyless preflight passed. The approved
launcher stopped before dispatch on a PowerShell variable type collision.
The scoped launcher fix and rebaseline passed. The approved window then
sent three Vision requests and stopped before synthesis dispatch because
the reviewed payload exceeded the existing input cap. Live acceptance
failed and the latch is consumed. Offline review of the synthesis
selection budget is pending. Phase 3C awaits its own authorization.
[Execution report](AI_PHASE3B_CONTROLLED_LIVE_ACCEPTANCE_REPORT.md)

## HT-AI-MVP final offline QA, Phase 3A — 2026-12-02

Controlled live v2 guard, runner and approval launcher passed 13 keyless
end-to-end rehearsals against the current Django contract. The next gate
is separate Owner approval and quota confirmation for one controlled
window. Owner website acceptance and the evaluation dataset await review.
[V2 rehearsal report](AI_PHASE3_CONTROLLED_LIVE_V2_REPORT.md) ·
[QA report](AI_PHASE3_FINAL_QA_REPORT.md) ·
[Controlled live plan](AI_PHASE3_LIVE_ACCEPTANCE_PLAN.md)

## HT-AI-MVP website integration, Phase 2 — 2026-12-01

Website integration now includes the upload quota ceiling and an explicit
handoff from Feedback analysis into the existing Task discussion composer.
Phase 2 uses a keyless, scoped v2 rehearsal. Phase 3 covers full QA and an
Owner-approved controlled live window. Multi-frame website analysis across
rolling quota windows and real output quality remain separate from the
offline proof. [Phase 2 report](AI_PHASE2_WEBSITE_INTEGRATION_REPORT.md)

## HT-AI-MVP Video AI core, Phase 1 — 2026-12-01

The offline core now keeps usable findings across reconciled frame content
failures and requires explicit partial review. Video draft criteria resolve
to approved source references. The next gate requires an Owner-approved
controlled window and a newly rehearsed v2 runner, followed by content
scoring against a synthetic fixture. Website acceptance and evaluation are
separate pending gates. [Phase 1 report](AI_PHASE1_VIDEO_CORE_REPORT.md)

## HT-AI-MVP video reference and Vietnamese UX — 2026-11-28

The standalone localization and feedback selection work stays on the existing
contracts. Video implementation and development rollout of
`ai.0005_video_analysis` are verified. The first isolated Groq acceptance
stopped when reported Qwen usage fell below the local accounting floor.
The fix passed a new one-frame/one-synthesis Groq Free technical retest.
The synthesis promoted an unsupported static-frame motion claim into an
editing requirement. The video grounding guard and explicit review prevent
the recorded draft from becoming required work. The next gate is separately
authorized multi-frame live acceptance. Website video remains off.
[Quality guard and rehearsal](AI_MVP.md#video-grounding-guard-and-management-review)

## HT-AI-MVP — 2026-11-27

**GROQ CONTROLLED LIVE ACCEPTANCE PASSED — READY FOR OWNER WEB ACCEPTANCE AND EVALUATION.**

Smart Task Generator and Feedback Analyzer reuse the existing Task and Review
workflows. The code path for OpenAI and its isolated validation are tracked in
[HANDOVER](HANDOVER.md) and [AI_MVP](AI_MVP.md). Its controlled live preflight
is an earlier checkpoint. Owner web acceptance and formal evaluation remain
pending. `estimated_hours` is implemented and its
development rollout is verified. Project and Subtask are
outside the live AI MVP scope.

Last updated: 2026-11-27

## Giai đoạn hiện tại

`PHASE 4 - HT-AI-MVP Groq controlled live acceptance passed`

The current provider decision targets `openai/gpt-oss-120b` on Groq Free at
the Owner-confirmed Free tier. OpenAI remains explicitly selectable. The
development rollout of `ai.0004_groq_governance` is verified. Both approved
synthetic Groq requests passed in the new isolated window. Development live
remains off. The next gate is Owner web acceptance, followed by separately
approved dataset evaluation.
See [AI_MVP](AI_MVP.md#groq-free-provider-integration).

## Final development activation — 2026-12-03 — HT-TRASH

Manual permanent delete is enabled on development after Owner approval. The
corrected policy allows Owner confirmation immediately after soft deletion
and applies the 30-day deadline to automatic purge and restore expiry.
The separately approved development scheduler is active every 15 minutes.
Production remains separately gated.
[Current evidence](HANDOVER.md#ht-trash--automatic-purge-enabled-on-development--2026-12-03)

## Historical development rollout — 2026-11-20 — HT-TRASH-V1

**HT-TRASH-V1 — DEVELOPMENT MIGRATION COMPLETE — PENDING OWNER MANUAL ACCEPTANCE.**

Only workspace0006 then tasks0006 are now APPLIED development after protected
backup/actual isolated restore and exact-target gates. History 41 → 43; 31 tables
and all original rows/hash projections are preserved, with nine legacy-NULL
columns and the approved constraints/indexes only. AI0002 remains UNAPPLIED.
Fresh isolated 59/59 and 46 read-only handler/27 real HTTP GET checks pass, exits 0;
official loopback backend/Vite startup succeeds. Full implementation suite counts
below are historical, not rerun by this rollout. See [rollout](TRASH_V1_ROLLOUT.md).

That rollout handed off soft-delete/restore for Owner acceptance. The
manual purge flag was still disabled at that checkpoint.

## Historical implementation checkpoint — 2026-11-20 — HT-TRASH-V1

Soft-delete/restore Task, Workspace and Profile; global React Trash; conditional
30-day purge. Keep archive/status, independent child deletion and revoked rights.
Owner approved no ledger: Review/financial/Invitation/Audit/FK obligations block
unsafe purge. Source, two new migration files and isolated verification are
complete. See [design](TRASH_V1_DESIGN.md) and
[HANDOVER](HANDOVER.md).

Current focused PostgreSQL59/59, full frontend1295/1295 and real Trash browser7/7
pass, with typecheck/lint/build0 and owned cleanup. The current Workspace/Task/
Start and collaboration browser regressions also passed 7/7 each. The first full
backend run executed 1,167 tests with 17 failures, exit 1, including a Profile-create
serializer-context capability discrepancy and outdated strict field assertions.
Corrected contexts/current-role contracts pass 141/141. Corrected full backend
passes 1,168/1,168 in 448.046 seconds, 0 fail/error/skip, Python/launcher 0 and
owned cleanup; actual history 44 includes AI0002 only in disposable tests.
Reassignment and corrected Workspace-members browser regressions pass 4/4 each;
the eight suites contain 44 unique passing tests. Final post-spec quality checks
also pass. Final Trash rerun 7/7 in 51.1 seconds, source audit and owned-resource
cleanup pass; this repeated Trash run is not counted twice.

AI governance migration is allowed only in disposable regression if needed,
never development. No development migration/purge, scheduler enable, deployment
or next feature is authorized.

**HT-TRASH-V1 — IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION AND PURGE APPROVAL.**

The next action is Owner review of the schema, retention holds and separate
rollout/purge controls.

## Historical controlled rollout — 2026-11-13 — HT-ORG-INVITATION-V2

**DEVELOPMENT ROLLOUT COMPLETE — PENDING OWNER MANUAL ACCEPTANCE.** Only
workspace0005 then notifications0004 applied after fresh backup/restore/planner/
preservation gates, exits0. Development history39→41/tables29→31, original
business fingerprints preserved; ai.0002 remains UNAPPLIED. New backend/Vite
loopback startup,19isolated synthetic API/service checks,5read-only existing-
Owner projections and25HTTP GET direct/proxy checks pass. Previous implementation
backend1108/frontend1236/browser25 counts were not rerun by this rollout.
No other migration, production, real mail or next feature is authorized.
[Rollout evidence/checkpoint](ORG_INVITATION_V2_ROLLOUT.md) and
[HANDOVER](HANDOVER.md) define the safe continuation and manual-acceptance gate.

## Historical implementation — 2026-11-13 — HT-ORG-INVITATION-V2

Owner approved D01–D07 and scoped code/new migrations/isolated tests. Source
implementation is present for directory/account-create/recipient decisions,
typed Notification, independent mail failure/retry, durable PostgreSQL quotas
and React picker/inbox/actions. D01 retains current-month Workspace grant only
after accept and preserves safe rejoin/inherited ADMIN rules. New migrations:
workspace.0005_account_invitations then notifications.0004_invitation_context.

**HT-ORG-INVITATION-V2 — IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION APPROVAL.** Corrected focused
backend 62/62 and full 1108/1108 PASS; final frontend 1236 tests / 36 files, quality checks and
real browser 25/25 across six final suites pass with actual process exits 0 /
owned cleanup. Initial failed attempts/corrections remain recorded in
[PROGRESS](PROGRESS.md) and [HANDOVER](HANDOVER.md). No rollout was performed.
Development rollout needs separate authorization plus fresh identity/backup/
restore rehearsal/scoped plans. No general migrate or ai.0002 development apply,
live email/provider, outbox worker, deployment or next feature is authorized.

## Historical design review — 2026-11-13 — HT-ORG-INVITATION-V2

**DESIGN READY — PENDING OWNER DECISIONS.** Account picker, recipient Web decisions
and notification-only email are specified, not implemented. Source audit exposes
SENT/token and Notification schema requirements plus the current-month Workspace
grant conflict. See [spec/design](ORG_INVITATION_V2.md), INV2-D01–D07 and its
phased implementation/testing proposal. No runtime or migration authorization is
implied; no AI or adjacent feature begins. Previous rollout remains complete
with Owner manual UI acceptance pending.

## Verified previous rollout — 2026-11-13

**HT-DB-REASSIGN-ANALYTICS-SAFE-ROLLOUT-01 — DEVELOPMENT ROLLOUT COMPLETE —
PENDING OWNER MANUAL ACCEPTANCE.** Exactly reviews.0003_review_compensation_snapshot
and notifications.0003_task_unassigned applied after full regression, protected
backup/archive verification, real isolated restore/two-target rehearsal and
writer/preservation gates. Development has39migration records; tasks.0005 APPLIED,
ai.0002 UNAPPLIED and no AI governance tables.

Fresh backend1056/1056/no failures-errors-skips PASS323.323s, launcher/Python0;
frontend1182/1182/quality0.19direct/proxy HTTP GET checks and native read-only
Owner API checks PASS; official Django/Vite startup and final preservation
verified. No new browser regression was run in this rollout. Actual receipts:
[PROGRESS](PROGRESS.md), [HANDOVER](HANDOVER.md).

The explicit ai.0002 exception was used only in a separate disposable full-test
PostgreSQL database, never development or backup-restored rehearsal. Owned
test/rehearsal resources removed; protected archive retained. Owner must now
manually verify reassignment/removal, analytics, notifications, money/RBAC and
history through React. Do not begin another task, general migration or deployment.
The earlier blocked snapshots below remain historical.


Historical stop before test-isolation approval: **HT-DB-REASSIGN-ANALYTICS-SAFE-ROLLOUT-01 — WAITING OWNER
CLARIFICATION ON ISOLATED FULL-TEST SCOPE / ROLLOUT BLOCKED**. Owner authorizes exactly the Review snapshot
and TASK_UNASSIGNED notification0003 targets after fresh full regression, real
development backup and isolated restore/migration rehearsal, exact plans and
verified old-writer shutdown. Fresh inventory/scoped plans/read-only preservation
pass as recorded below; full backend, backup/hash/restore, execution and
new-backend GET smoke remain unperformed in [HANDOVER](HANDOVER.md). Prior
preflight evidence is not a new full test result
or a restored-backup rehearsal. No ai.0002, general migrate, automatic rollback,
restore-over-development, production/deployment or next feature is authorized.
Successful rollout still ends with Owner manual UI acceptance pending.

Fresh frontend1182/1182 PASS46.46s and typecheck/lint112/build0; read-only Django
preflight06:03:20Z confirms37migrations and exact single-candidate/noAI plans,
valid schema guards and no model drift. Fresh development has5Tasks/3Deliverables/
0Reviews/9Notifications/42Audits, not the old4Task checkpoint. Full backend has
not run because AI governance tests need ai.0002 on disposable PostgreSQL and
the prompt's AI-migration ban needs scope clarification. The single pending
question is about that test database only, not renewed candidate rollout approval.
No new backup/actual restore/apply has occurred. Keep development preserved and
resume only after the clarification resolves the full-regression gate.
Final read-only06:05:25Z confirms the rollout baseline fingerprint unchanged:
886193d95cb05c6cbc54ffed2e481ac97d9652452b78463b5f46d7d21bb81937,
29tables/37migrations retained; candidates/ai.0002 UNAPPLIED. No process stopped
or backend startup occurred. Current result: ROLLOUT BLOCKED — DEVELOPMENT STATE
PRESERVED, with archive/rehearsal/full backend/execution NOT EXECUTED.

Historical task: **HT-TASK-REASSIGN-ANALYTICS-OWNER-PREFLIGHT — BUSINESS PASS /
MIGRATION PREFLIGHT PASS WITH COORDINATED WRITER STOP REQUIRED**.
Unassign now resets to PENDING per the Owner-supplied SRS V3 section4.2.1.
Fresh guarded business/security/migration preflight158/158 PASS, launcher/Python0;
full frontend1182 PASS, guarded real browser4/4 PASS47.7s and actual exits0/owned
cleanup. Typecheck/lint112/build0 (Vite10.33s, chunk639.43kB advisory). Final
read-only preservation05:43:43Z PASS, exact29-table fingerprint and37migrations
retained; both candidates and ai.0002 remain UNAPPLIED, tasks.0005 APPLIED,0owned
resources. Development approval stays PENDING.
The isolated37-record baseline matches development schema, exact plans apply only
the two candidates and finish39 without ai.0002. This is not a backup/restore
rehearsal or safe mixed-version writer/automatic-rollback approval. The earlier
preserve-status choice is superseded; prior full1051 is historical, not rerun here.
No development migration is authorized.
Stop at OWNER APPROVAL GATE; [HANDOVER](HANDOVER.md) records actual fresh results.

Historical task: **HT-TASK-REASSIGN-ANALYTICS-V1 — IMPLEMENTATION COMPLETE /
PENDING DEVELOPMENT MIGRATION APPROVAL — OWNER REVIEW GATE**.
Reuses existing locked Task assignment and Review workflow; adds confirmed
transfer/unassign and real scoped analytics, exact VND totals and approved-work
uploader attribution. React Thống kê is between Tổ chức and Thông báo. Two
candidate leaves add future approval compensation snapshots and TASK_UNASSIGNED;
legacy compensation stays unknown. Fresh full PostgreSQL1051/frontend1181 and
41real browser cases across9 final passing suites PASS, actual exits0; quality,
four-size accessibility/visual checks and resume→final development preservation
verified. November10→13 independent AuditLog activity is distinguished from
resume preservation. Definitions and evidence: [task design](TASK_REASSIGN_ANALYTICS_V1.md),
[HANDOVER](HANDOVER.md).

Development rollout of reviews.0003 and notifications.0003 requires separate
Owner approval, fresh backup and isolated restore/migration rehearsal. No general
migrate or ai.0002 apply. tasks.0005 remains APPLIED. Do not restart persistent
development onto schema-dependent new Review code before that rollout. Owner
UI acceptance follows approved rollout; no automatic AI/Project/next-task work.

Historical task: **HT-FE-TASK-ASSIGNEE-NAME-FIX-01 — IMPLEMENTATION COMPLETE / OWNER REVIEW GATE**.
The assignee fallback was caused by an old --noreload Django server serving
localhost. Current name/username/DTO/cache logic is retained. One verified fresh
server now handles direct/proxy traffic; launcher refuses an occupied port before
loading configuration. Fresh PostgreSQL59/frontend122/launcher15 and quality
checks PASS; read-only4existing Task handlers match names, development29-table
fingerprints unchanged. No schema, AI, membership, pay or frontend redesign.
Owner reload/Task review next; no migration or next feature starts automatically.

Historical task: **HT-FE-TASK-UX-REFINEMENT-01 — IMPLEMENTATION COMPLETE / OWNER REVIEW GATE**.
Four Owner-requested improvements implemented: boundeddescription scrollcard,
newHTTP(S)DeliverableURLs with immutablelegacyhistory, stackedUTCdatefilters and
currentserver-derivedassignee names. No schema/migration, RBAC/workflow/SMTP/AI
change. Fresh191/full996PostgreSQL, full1123frontend/quality0 and37/37realbrowser
cases across8suites PASS, actualexits0/ownedcleanup. Exact29-tabledevelopment
preservation and22testedsourcehashes verified. Django8000/Vite5173 started,
GET9/9/read-only ORM PASS;13docs synchronized. Current results and limitations
in HANDOVER. NextOwner
manualreview only, noautomaticfeature/migration/deployment; ai.0002UNAPPLIED.

Historical task: **HT-DB-TASK-BRIEF-ROLLOUT-01 — DEVELOPMENT MIGRATION COMPLETE /
OWNER UI ACCEPTANCE PENDING**. Targeted tasks.0005 applied development only,
36→37history; ai.0002 remains unapplied. External restrictedbackup/archive/restore/
isolatedtargetedrehearsal and exactlegacydata/schema preservationPASS. Actual
backendTaskORM/Djangochecks/localViteproxy/HTTPGET9/9PASS, no datafixtures or real
mail/AI. Existingruntimecode and all prior dirty work preserved; docs current.
Owner manual Create/Edit/Detail/assignment/payprivacy/VI24h acceptance is next.
No automatic next feature, general migration, AI rollout or public deployment.

Historical task: **HT-FE-TASK-COMPENSATION-RBAC-01 — IMPLEMENTATION COMPLETE /
PENDING DEVELOPMENT MIGRATION APPROVAL**.
Owner narrows compensation disclosure to legitimate managers/current assignee,
with server-side NULL redaction and unchanged metadata write rules. No schema
change or migration apply. Shared Task DTO and inspection-only Admin hardening,
React privacy/caching tests and isolated Network/DOM checks are implemented.
Final targeted164/full969 PostgreSQL, fullfrontend1067 and Brief4/4 browsers
PASS/actual exits0; final43real browsers/quality/ownedcleanup and exact29-table
development fingerprints preserved.12docs synchronized; current source frozen,
no models/migration/SMTP/Workspace/AI change. Initial unchanged Workspace focus
failure and subsequent21/full1067 passes remain documented, not disguised as fix.
Next gate: Owner reviews this RBAC correction before separately authorizing
controlled tasks.0005 rollout. ai.0002 remains unrelated and UNAPPLIED.

Historical task: **HT-FE-TASK-BRIEF-24H-VI-01 — CANDIDATE IMPLEMENTATION COMPLETE /
PENDING DEVELOPMENT MIGRATION APPROVAL**.
Owner approves optional resource URLs/whole-Task VND pay, Vietnamese24h deadline
UI and ordinary Subtask UI removal while preserving backend/history/AI contracts.
tasks.0005 candidate only, no development apply; source requires new columns
before Task use there. Final backend132/full937, frontend1047, quality0 and
real Chromium47/47 PASS/actual exits0/owned cleanup. Four-sizeaxe0/focus/reflow,
mobile calendar fix/visual inspection and exact29-table development preservation
verified in HANDOVER. Its earlier all-reader compensation policy is superseded
by the current approved RBAC task; no broader editor writes, SMTP/
Workspace/Invitation/AI changes. Next requires separate Owner-approved inventory/
backup/rehearsal and targeted tasks.0005 rollout; keep ai.0002 UNAPPLIED. No
automatic migration/next implementation, development manual E2E or public deploy.

Historical task: **HT-FE-WORKSPACE-INHERITANCE-01 — IMPLEMENTATION COMPLETE /
OWNER REVIEW GATE**.
Owner-approved bounded migration-free membership snapshot on Workspace creation,
confirmed first-Workspace MEMBER selection and exact-current-month onboarding
after successful Invitation acceptance. No revival of revoked rows, no tasks
copied, no source mutation or later cascade. Final PostgreSQL132/full905,
frontend68/full955,quality0 and6real browser suites24/24 PASS; actual Python/
Playwright/backend/launcher exits0, owned cleanup and full29-table development
fingerprint/schema/history preservation verified.36 migrations/5 Users/2 Sessions
and Owner rows retained,ai.0002 UNAPPLIED. Owner reports working Gmail SMTP;
no real send/config change here. Manual acceptance next; no further implementation,
migration rollout, live provider or deployment starts automatically.

Historical task: **HT-FE-INVITATION-DELIVERY-FIX-01 — APPLICATION FIX VERIFIED /
REAL EMAIL CONFIGURATION PENDING OWNER**.
Actual no-send settings diagnostic confirms console preflight rejection and
missing SMTP host/username/password; read-only Invitation/audit counts0. Console
credential suppression is intentional, not a delivery service defect to bypass.
Fixed mutation pagination/new FAILED row visibility and durable resend error
notice; added actual commit/fake transport and browser failure coverage.
Backend48/UI32/full frontend908/quality PASS; delivery2+Members4+Workspace4+
stability4+foundation6=20/20 browsers PASS with actual exits0/owned cleanup.
Final29-table development fingerprint/schema/history comparison exact,36 migrations/
5 Users/2 Sessions retained, ai.0002 unapplied. No genuine email sent, runtime
backend/settings/schema/AI or persistent development change. Owner selects and
privately configures mail service, then separately approves a real delivery test.
No paid service, automatic provider setup, rollout or follow-on task is authorized.

### Historical completed Workspace access integration

Historical task: **HT-FE-WORKSPACE-MEMBERS-01 — IMPLEMENTATION COMPLETE / OWNER REVIEW GATE**.
Source-backed WorkspaceMember read/grant/role/revoke integration reuses existing
locked services and approved role ceilings. Added only the missing scoped
candidate GET/current capability hints; no schema or new authority. Existing
Workspace Detail hosts native forms/confirmations with User/Profile/Workspace
scope, stable draft and current Task-assignee refresh. Profile invitation and
Task workflows remain independent and unchanged.
Current backend95/full863, API67/finalUI34 and type/lint/build PASS; broader
frontend902 precedes only the final semantic fieldset/CSS reset, covered by final
focused/browser checks. Real Workspace4+Members4+stability4+foundation6=18/18
PASS, all actual browser/backend/launcher exits0 and owned cleanup. Final29-table
development fingerprints/schema/history exact;36 migrations/4 Users/2 Sessions
retained, ai.0002 still UNAPPLIED. No live AI or migration apply.
Owner manual acceptance is the next action after verification; later Profile
membership role/remove contracts need their own scope. No automatic follow-on.

### Historical completed organization Members integration

Historical task: **HT-FE-MEMBERS-01 — IMPLEMENTATION COMPLETE / OWNER REVIEW GATE**.
Discoverable React Profile members/invitation management and explicit authenticated
recipient accept/decline now use existing Invitation services. Minimal additive
GET Profile members supplies authorized sanitized roster/current capabilities;
no schema, new role or membership-mutation policy. Owner invites ADMIN/MEMBER,
Admin only MEMBER; organization membership never implies Workspace membership.
Transient masked token entry, fixed safe login/signup return and current User/
Profile-scoped cache/abort preserve session/CSRF/RBAC and Task stability.
Fresh backend51 targeted/full839, frontend801, browser14 and type/lint/build
PASS; full Python/browser child exits verified0, targeted child-event limitation
recorded in HANDOVER. Exact development data/schema/history preservation verified,
36 migrations/4 Users/2 Sessions retained; ai.0002 still UNAPPLIED.
Real email/Owner manual website acceptance remain unverified. Next recommended
frontend slice is separately approved Workspace membership candidate/management
integration; Profile role/remove or recipient inbox need separate contracts.
No automatic next task, AI activation or rollout.

### Historical completed frontend stability fix

Historical task: **HT-FE-STABILITY-01 — IMPLEMENTATION COMPLETE / OWNER REVIEW GATE**.
Fixed routine auth focus/visibility/60s checking fallback that unmounted the
Task-create form. Same-user pending/success preserves local state while active
authority/data refreshes; true identity/tenant denial still clears/hides private
state and a403 probe cannot create a refetch loop. Existing visual identity,
Task workflows, session/CSRF/RBAC and AI/backend schemas are preserved.
Final frontend689/689, current real Chromium21/21 and type/lint/build exit0;
reproduction, HMR/viewport/axe and exact development preservation in HANDOVER.
No backend suite rerun, live activation or new migration. Next action is Owner
manual website review; do not begin04D or apply ai.0002 automatically.

### Historical completed P4-04C offline governance

Historical task: **HT-AI-P4-04C — OFFLINE GOVERNANCE IMPLEMENTATION READY /
DEVELOPMENT MIGRATION PENDING**.
Three metadata-only models and candidate ai.0002_dispatch_governance implement
shared dispatch claims, stable lifetime GLOBAL/Profile/User budget/request/inflight
reservations, keyed input/policy identity, simulated accounting and uncertain
outcome preservation. New services default disabled before candidate-table SQL;
existing fixture/confirmation/stateless Analyzer and OpenAI adapter stay intact.
Live mode, raw input storage, paid calls and HTTP/React integration are absent.
Focused52/52 PASS15.286s and full isolated826/826 PASS231.558s; launcher/Python0,
dependency/Django/migration checks/cleanup verified. Final29-table development
row/schema/sequence/history/identity proof exact;36 migrations/4 Users preserved,
0002 UNAPPLIED. No frontend tests rerun. See HANDOVER for earlier fixture fixes,
simulated-bound/reconciliation and generic hard-delete-before-migration limits.

Next proposed slice: controlled ai.0002 development migration readiness with
fresh backup and isolated restore rehearsal; actual apply needs separate Owner
approval. Live/provider/data/billing/contract activation and manual website
acceptance remain pending. Stop at **HT-AI-P4-04C — OWNER REVIEW GATE**.

### Historical completed P4-04B offline adapter

Historical task: **HT-AI-P4-04B — OFFLINE OPENAI ADAPTER COMPLETE / OWNER REVIEW GATE**.
Approved target OpenAI gpt-5.4-mini/Responses/strict JSON is implemented behind
existing provider port with explicit default-off fake transport only. No SDK/key/
network transport, existing HTTP/React wiring or migration. Focused55/55 PASS
0.038 seconds and final AI270/270 PASS13.347 seconds, launcher/Python0/checks/
cleanup verified. All245 prior sources match; final29-table development snapshot
exact with4 Users/36 migrations preserved. Current fixtures/confirmation/stateless
Analyzer are unchanged. Live provenance, durable dispatch/cost and data/retention
approvals remain open; proposed schema needs separate review. No live call or
automatic follow-on task. See HANDOVER for evidence and manual acceptance limits.

### Historical completed P4-04A readiness review

Historical task: **HT-AI-P4-04A — DESIGN READY / PROVIDER IMPLEMENTATION BLOCKED**.
The source-backed provider/Generator/Analyzer/privacy/cost/contract audit is
recorded in [AI_ARCHITECTURE_DESIGN](AI_ARCHITECTURE_DESIGN.md#ht-ai-p4-04a--live-provider-readiness-2026-11-08).
No live provider/model is approved, so the task's explicit section7 gate prevents
speculative adapter code. Existing confirmation/RBAC/stateless analysis stay;
fixture-specific provenance, absent paid dispatch/budget accounting and actual
network timeout/cancellation remain gaps for a separately approved slice.
Fresh AI215/21516.523s PASS, launcher/Python0/checks/cleanup. No runtime or schema
change; full719/frontend675/browser36 remain historical. Development's current
4 Users are protected; see HANDOVER for final preservation proof. Next is Owner
review of provider/model/data terms, costs and minimum provenance/accounting
design. No live activation, migration, Project or deployment is authorized.

### Historical completed P4-03C checkpoint

`PHASE 4 - Feedback Analyzer React integration and isolated acceptance`

Historical task: **HT-AI-P4-03C — Feedback Analyzer React Integration — IMPLEMENTATION
COMPLETE / OWNER REVIEW GATE**.

The Owner authorizes the smallest accessible Task Detail integration with the
verified stateless fixture backend. Existing authorized Review/Task Comment
reads supply source IDs; current manager capability and shared fixture
availability are reused. Local analysis cannot change Task/Review/Comment,
create Notifications, save history or apply suggestions. No live provider,
schema, persistence redesign or persistent development flag/data mutation.

Final frontend675/675, focused transport/client153/153 and UI32/32 pass.
TypeScript/Biome/build exit0. All10 real isolated browser suites36/36 pass,
including Analyzer5/5, disabled Analyzer1/1, current Generator and existing
onboarding/Auth/Workspace/Task/collaboration/workflow/account regressions.
Launcher/Playwright/backend exit0 and owned database/resource cleanup are
verified for every suite. Current isolated AI215/215 PASS16.494s has actual
backend child0/cleanup; backend160 source hashes remain unchanged. Full719 and
P4-02C537/30 remain historical. Initial browser4/5 setup failure was corrected;
the real shared-cache deletion race was fixed and covered before final reruns.
Final read-only preservation matches all29 tables' row fingerprints, schema/FKs/
indexes, sequences, migrations and cluster identity; all33 tested hashes remain
stable and0 owned test resources remain. The375px/1440px screenshots were
visually inspected in addition to four-viewport axe/keyboard/reflow checks.
P4-03B persistence is not a dependency of this stateless fixture MVP and has not
been delivered. FE05/Generator manual Owner acceptance remains pending. Stop at
the P4-03C Owner review gate; the permanent predeployment Owner question remains.

### Historical completed P4-03A checkpoint

`PHASE 4 - Feedback Analyzer domain/security and fixture backend foundation`

Historical task: **HT-AI-P4-03A — DESIGN AND FIXTURE BACKEND COMPLETE /
OWNER REVIEW GATE**.

The Owner delegates a source-backed audit and safe migration-free stateless
fixture backend, not the complete Analyzer product. Chosen current scope:
selected Review.comment/nondeleted TaskComment.content for one authorized Task,
active manager/internal-review gate, existing strict analysis/citation validator,
offline fixed output and pre/post source/permission revalidation. No applying
suggestions, AiProposal/AiOperation persistence, frontend, media processing or
live provider. See [foundation](FEEDBACK_ANALYZER_FOUNDATION.md).

Current AI215/215 PASS15.272s (43 new Analyzer tests) and full isolated719/719
PASS217.696s; actual launcher/Python exits0 and owned DB/container/network cleanup
verified. Dependency/Django/model/migration checks pass. Final read-only29-table
development fingerprints/schema/sequences/history/cluster exactly unchanged:
36 migrations,3 Users/2 Sessions,1 Profile/membership/Workspace/Task,Reviews/Comments/
AI0. Existing235 runtime/test baselines preserve232 exact hashes; safe error/route/
service-docstring edits only, final tested hashes stable. No frontend/browser/
live tests run; historical676/537/30 results belong to P4-02C.
No development fixtures/flag/schema writes were performed. The fixed first-source
example is not semantic analysis; optimistic authority/source checks are not
serializable locking or delivered-content revocation, and process-local quotas
are not multi-worker production controls. There is no analysis history/replay/apply.
FE05/P4-02C manual acceptance remains pending. Next recommended slice is an
Owner-reviewed Analyzer frontend integration using this verified backend contract;
do not automatically start P4-03B/P4-03C or enable providers. Any live/persisted
analysis or production rollout still needs its separate security/cost/schema gate.
The permanent Owner website-readiness question and explicit deployment approval
are required before any public hosting/release or production migration.

### Historical completed P4-02C checkpoint

Historical task: **HT-AI-P4-02C — Smart Task Generator React Preview / Edit /
Confirm — IMPLEMENTATION COMPLETE / OWNER REVIEW GATE**.

The Owner approves fixture-only React integration and explicitly approved the
optional synthetic brief (max6,000, no raw storage/echo/log, HMAC body binding).
The scenario output stays fixed and labeled as simulation. Source now contains
permission-checked availability metadata, strict shared-client transport and
local proposal editing/explicit atomic confirmation/recovery. Current manager
and original-actor checks, Task services, AI schema and persistent fixture flags
are preserved. No live provider, Analyzer or another business module is included.

Targeted AI PostgreSQL172/172 passed12.169s; full isolated backend676/676
passed213.712s. Frontend537/537 PASS24.35s/18 files; typecheck/Biome/build exit0,
build8.97s with advisory chunk warning. Real isolated Generator enabled4/4
PASS49.5s, disabled1/1 PASS8.4s and onboarding3/3 PASS43.4s. Actual launcher/
Python/Playwright/backend exits0 and owned cleanup are verified. Four-size
preview/confirmation axe/keyboard/focus checks and representative PNG inspection
passed. Foundation6/6, Workspace/Task7/7, collaboration7/7, whole workflow1/1 and
account1/1 also pass: **30/30 across8 real isolated Chromium suites**. Every
actual launcher/Python/Playwright/backend exit0 and owned cleanup is verified;
final resource inspection finds0 owned test containers/networks. Final read-only
development comparison matches all29 table fingerprints/schema/sequences/history/
cluster identity and45 protected source hashes; no persistent data change.
Initial browser2/4/unit527/537 failures remain in ignored logs;
corrected final-source runs supersede them. Historical FE05 662/426/25 results
below are not new P4-02C evidence.
Fresh read-only development baseline is36 migrations,3 Users/2 Sessions,
1 Profile/1 membership/1 Workspace/1 Task and0 AI rows; preserve these newer
records. Do not infer manual acceptance from their presence. Stop at the
**P4-02C OWNER REVIEW GATE**; no automatic next task or feature enablement.
The remaining limits are fixture-only/fixed output, nondurable local edits
(including SPA Back/Forward loss), advisory build chunk size and unverified
manual development acceptance, live provider, real email/CI/production.

### Historical completed FE05 checkpoint

Historical task: **HT-FE-P3-05 — Create Profile & First-Time User Onboarding —
IMPLEMENTATION COMPLETE — OWNER REVIEW GATE**.

The Owner now approves the missing first-party bootstrap flow: authenticated
name-only Profile creation, atomic initial Owner membership, React zero-Profile
onboarding and selection through the existing Profile URL, followed by the
existing Workspace creation flow. No schema/migration or new role is needed.
Invitation UI, member-candidate/general membership management and AI UI remain
outside this task. **HT-AI-P4-02C** is reserved for AI Generator preview/edit/
confirm; the older R3 suggestion using HT-FE-P3-05 for AI was not approved and
is superseded by the Owner's explicit onboarding task name.

Implemented source: POST on /api/v1/profiles/ reuses create_profile_with_owner;
React /profiles/new uses the current API client, private-cache policy and design
tokens. Success selects /profiles/{id}/workspaces without a parallel tenant store
or automatic Workspace creation. Repeated names remain legal independent Profiles;
frontend blocks rapid duplicate submits without inventing backend idempotency.

Current isolated targeted backend40/40 PASS1.577s and full662/662 PASS245.938s;
native launcher and actual Python PID1 exits0, owned cleanup verified. Frontend
426/426 PASS28.98s across16files; typecheck/lint/build PASS, build7.58s/native0.
All six real isolated browser suites25/25 PASS: onboarding3, foundation6,
work7, collaboration7, MVP acceptance1 and account-security1. Every launcher,
Playwright and backend exit0; owned database/container/network cleanup verified.
Historical643/395/22 are not reused as current results. Starting source was clean
main/32ccad220bee20540ba7a0e0f6f532250139d48c.
Final read-only development comparison preserves every row fingerprint, schema,
sequence and migration:36 migrations/ai.0001 applied,3 Users/2 Sessions/business0/
AI0. All52 model/migration/AI hashes and19 tested changed-file hashes are stable;
no test resource remains. No development fixture, schema change or AI mutation.
See [HANDOVER.md](HANDOVER.md) for evidence and manual Owner acceptance steps.
**STOP at HT-FE-P3-05 OWNER REVIEW GATE**; no automatic next task.

### Historical completed R3 checkpoint

Historical task: **HT-AI-P4-02B-R3 — DEVELOPMENT MIGRATION SUCCESS — OWNER REVIEW GATE**.

After the Owner's exact conditional approval and immediate safety rechecks,
`manage.py migrate ai 0001_initial --noinput` completed once on the verified
development target at2026-11-02T04:07:32Z (11:07 Asia/Saigon), actual child exit0.
Current schema:36 migrations,29 tables,136 indexes; both AI tables exist with
15/9 columns,7 FKs,18 constraints and14 indexes valid/ready. Existing data stayed
intact:3 Users/2 Sessions/business0/AI0; only1 migration,2 ContentTypes and8
permissions were added, with corresponding sequence increments1/2/8.

The current pre-apply snapshot matched R2's data/schema/sequences exactly. Its
retained110161-byte archive/hash/TOC251/full-read/readability and actual isolated
restore evidence remained valid; no duplicate backup/rehearsal was necessary.
Current Django system/model/graph/history checks, empty pending plan,
showmigrations/migrate-check and8 actual loopback HTTP GET smoke checks passed.
Preflight/immediate-preflight/migration/post child exits are0. No login, POST,
business fixture, provider or production operation occurred. Fixture flag stays
false and210 reviewed runtime hashes are unchanged. Historical72/158/643 tests
were not rerun for this schema rollout.

See [AI_DEVELOPMENT_MIGRATION_READINESS.md](AI_DEVELOPMENT_MIGRATION_READINESS.md)
and [HANDOVER.md](HANDOVER.md) for backup and execution evidence. Overall Generator
remains PARTIAL: React AI and live provider are absent. Proposed next task is
**HT-FE-P3-05 — fixture proposal preview/edit/confirmation UI**, requiring separate
Owner scope approval. Do not start it, enable AI, or begin Analyzer/Project/onboarding
automatically. Stop at **OWNER REVIEW GATE**.

### Historical completed R2 checkpoint

Historical task: **HT-AI-P4-02B-R2 — READY FOR DEVELOPMENT MIGRATION EXECUTION —
OWNER APPROVAL REQUIRED**.

R2 preflight verified the original development target, fresh protected backup
and successful isolated restore of the newer User/Session state. New custom
archive110161 bytes/SHA-256/TOC251/full-read/readability checks passed; details
are in [AI_DEVELOPMENT_MIGRATION_READINESS.md](AI_DEVELOPMENT_MIGRATION_READINESS.md).
All27 restored table/schema/sequence/history/row fingerprints matched. A
read-only Django helper passed5 checkpoints with Python PID1 exit0, including
model/graph/history consistency and the exact pending ai.0001 plan. The restored
target remained35 migrations with no AI tables; no AI migration was applied
anywhere during R2 and no test suite/fixture/provider was run.

Owned resources were cleaned with exit0. Final development read-only schema,
sequences and all row fingerprints match the fresh R2 baseline:35 migrations,
0 AI migrations,3 Users/2 Sessions/business0; original container49ef93152944 and
volume preserved. All210 runtime hashes are unchanged. No matching Django/Vite
process or other active DB connection/transaction was observed at initial/final
checks; no server or user session was stopped. Recheck this immediately before
any separately approved execution, along with backup freshness and the exact plan.

Stop at **PRE-EXECUTION OWNER GATE**. The approval still required is for exact
ai.0001_initial on the verified development target only; no production, feature
enablement, frontend AI/Create Profile, Analyzer or next task is included. The
normal launcher has no -Migrate mode; future environment-loading/command guidance
is documented only. R1's72/158 and earlier full643 results below are historical,
not new R2 test results. Overall Generator remains PARTIAL, fixture backend only.

### Historical completed R1 checkpoint

Historical task: **HT-AI-P4-02B-R1 — MIGRATION READINESS VERIFIED — OWNER REVIEW /
DEVELOPMENT APPLY NOT AUTHORIZED**.

R1 execution evidence from 2026-10-28: a fresh 110161-byte custom development backup, 251-line TOC,
full archive read and isolated restore passed, with matching SHA-256 recorded in
[AI_DEVELOPMENT_MIGRATION_READINESS.md](AI_DEVELOPMENT_MIGRATION_READINESS.md).
The restored27-table legacy schema/data/sequence comparison passed after explicit
logical catalog normalization; only exact ai.0001 was then applied in isolation.
Its two tables/7FK/18constraints/14indexes are valid/ready; original rows remain
intact, with only1 migration/2 ContentTypes/8 permissions added as expected.

Direct restored-database synthetic security checks:72/72 PASS7.337s,0 failure/
error/skip, no substituted Django test database. Fresh separate AI158/158
PASS12.242s (`edc9c2a3ee964c9c9843abb7aa141ad8`) covers concurrency/regression;
actual rehearsal Python PID1 and fresh launcher/Python exits0. Owned DB/container/
network cleanup passed. Full643 was not rerun for R1 and remains historical.

At the end of R1 execution on 2026-10-28, development read-only fingerprints/schema/sequences were unchanged:
35 migrations/0AI migrations,3 Users/2 Sessions/business0; original container/
volume preserved.210 runtime file hashes are unchanged. Backup stays protected
and retained; worker ACL limitations and the safe binary-transfer workaround are
documented without claiming manual Owner readability. No .env read or live call.

The 2026-10-29 resume rechecked the retained backup checksum and responsive
Docker 29.8.2/original container, with no isolated resources left; it did not
rerun backup/restore/tests. Current schema/history/sequences and counts still
match 35 migrations/0 AI, 27 tables/122 indexes, 3 Users/2 Sessions/business 0.
One User-row and one Session-row fingerprint changed since the prior R1 final
snapshot. Cause/actor is unverified; this resume performed no User/Session
mutation, repair or rollback. Do not describe all current rows as unchanged
since 28 October. Require fresh inventory/backup and a quiet window before any
later approved apply, preserving the newer data.

Next gate is separate explicit Owner approval for controlled development rollout
of exact ai.0001 after fresh identity/inventory/backup/plan verification and a
reviewed quiet window. Do not
perform apply, frontend AI, Analyzer or another task automatically. Overall
Generator remains PARTIAL, fixture backend only; physical purge and shared quotas
are not implemented.

### Historical completed AI02B checkpoint

Historical task: **HT-AI-P4-02B — IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT
MIGRATION APPROVAL / OWNER REVIEW**.
Owner-approved scope is durable fixture proposals, current manager authorization,
generate/read/confirm/recovery APIs and atomic confirmation through unchanged
Task services. `AiProposal`/`AiOperation` and additive `ai.0001_initial` exist in
source following [schema review](AI02B_SCHEMA_REVIEW.md); no development apply.

Every access requires the original actor and current active Profile Owner/Admin
or Workspace Admin authority in the same tenant. SessionAuthentication/CSRF,
existing Task validation/hierarchy and PENDING creation remain unchanged. No
automatic assignment, staff shortcut or permission grant comes from a proposal.
Generation creates only proposal/operation rows, no Task or AuditLog. Scoped
idempotency, one-confirmation guards and locks passed current PostgreSQL
race/rollback/security verification. Confirmation commits Task audits, safe AI
confirmation metadata and outcome atomically through existing services.

Approved fixture lifecycle: 30-minute confirmation, 7-day unconfirmed payload and
30-day recovery bounds. Logical expiry/read masking and confirmation scrub do
not implement physical retention purge. Fixture generation throttles 3/minute
and 20/day/user are process-local/non-atomic, not multi-worker enforcement.
Default-off flag, production refusal, fixed synthetic scenarios and zero live
budget/cost preserve the bounded demo scope. Live SDK/provider, Analyzer runtime
and frontend AI remain separate approvals. Docker Engine recovery and isolated
resource ownership were independently verified before running new tests.

Current AI 158/158 PASS 11.208s (bf34f0b7fd384c7a9958b4513cea18ac), targeted
Task/Review/Workspace/RBAC 378/378 PASS 165.639s
(d41c6561e93f4b6489e0a858d87a75de), and full isolated backend 643/643 PASS 215.115s
(6bdba3440f8d46edb28df73a9b30fe03). Actual launcher and Python PID1 container-die
exits 0, pip/Django/no-drift/graph/full-chain checks and owned cleanup all pass;
PostgreSQL 137 was intentional cleanup. 210 protected runtime hashes did not drift.
Fresh read-only development: PostgreSQL 16.14, 35 migrations/3 Users/2 Sessions/
0 business rows, AI tables absent; no .env read or development write.

Stop at OWNER REVIEW GATE. Proposed next task is separately approved controlled
ai.0001 development rollout (fresh inventory, backup/restore rehearsal and plan),
before separately authorized 02C fixture UI. Overall Generator remains PARTIAL
without frontend/live integration. AI02A 77/full 562 below are historical only;
do not start rollout, frontend, live AI or another implementation automatically.

### Historical completed AI02A checkpoint

Current task: **HT-AI-P4-02A — IMPLEMENTATION COMPLETE / OWNER REVIEW PENDING**.
Owner approves
stateless typed contracts, strict validation, one provider interface and an
offline deterministic fixture adapter only. Code is in an uninstalled
`backend/apps/ai/` package, with explicit test/development construction and
fixture-service opt-in. No public AI route, live SDK/provider, key, model call,
Task mutation, database model/migration or frontend AI is authorized.

The default-deny AccessPort preserves the undecided AI feature permission gate;
future integration must delegate to current tenant/RBAC helpers. Service pre/
post checks and current-source citation validation do not grant authority from
client IDs. Fixture output has clear synthetic provenance and zero cost/usage.
Fixture contract bounds are technical safety limits, not approval of live
rate/token/budget policies. Other AI-D01–AI-D10 decisions remain pending.

Final new AI contracts/boundary tests: 77/77 PASS, 0.046s, run
`98c2aecfd05649b0b12c34bc6c617352`. Full isolated PostgreSQL backend: 562/562
PASS, 201.889s, run `28724dd1667a4fb59dd4932567b9ca3f`. Actual launcher/Python
exit codes 0; required pip/Django/drift/graph/full migration-chain checks and owned
DB/container/network cleanup passed. All 209 original runtime hashes remain
unchanged; the 8 new AI code hashes match the final tested source. Normal git
diff --check passes. Earlier 45/73/558 counts are interim, not final evidence.
Frontend is unchanged and its historical suites were not rerun. No live provider
integration is claimed. Persistence/retention/locking review is
[AI_PERSISTENCE_REVIEW.md](AI_PERSISTENCE_REVIEW.md), proposal only; no durable
confirmation or budget guarantee is implemented. Stop at OWNER REVIEW GATE
before HT-AI-P4-02B or any schema/live-provider work.

### Historical completed AI01 design checkpoint

Historical task: **HT-AI-P4-01 — DESIGN COMPLETE / PENDING OWNER APPROVAL**. Owner authorizes
architecture/provider/API/JSON/security/UX documentation only. See
[AI_ARCHITECTURE_DESIGN.md](AI_ARCHITECTURE_DESIGN.md) for the source-backed
shared adapter proposal, official provider snapshot, cost calculations, tenant
threat matrix and human-confirmation boundary. No runtime endpoint, SDK, key,
provider call, billing, schema/migration, database access or .env read today.

Smart Task Generator proposes a bounded Task/Subtask plan; only separate human
confirmation can invoke unchanged Task services. Feedback Analyzer returns
authorized-source analysis and never decides Review or mutates business data.
Disabled-by-default fixture-first demo, provider candidates, durable usage/
idempotency state, feature authority and numeric policies are PROPOSED pending
Owner approval. Project and onboarding remain separately gated. Final source/
document checks preserve209 runtime hashes/path set and change only8 docs;
5 JSON blocks/2 schemas/3 examples were checked with a limited in-memory
validator plus DAG/depth/citations, cost arithmetic, 20 local links and normal
git diff --check pass. This is documentation validation, not AI/runtime or full
JSON Schema engine testing. Old395/22/13/backend485 results below are historical.
AI implementation remains NOT STARTED; STOP at OWNER REVIEW GATE.

### Historical completed FE04 checkpoint

Historical task: **HT-FE-P3-04 — COMPLETE / OWNER REVIEW GATE**. Owner confirms
the bounded MVP: account lifecycle plus existing Workspace/Task/Review/Comment/
Notification flows. Invitation UI, Profile Creation, membership candidate API
and remaining onboarding/management stay OUT OF CURRENT TASK SCOPE / PENDING
OWNER REVIEW, retained in the product roadmap for separate approval.

Existing-API register/recovery/verification frontend, cohesive real UI specs,
test-only locmem delivery bridge and safe PowerShell startup launcher are in
source. No backend/schema/workflow/RBAC change, AI or Project. Owner-provided
values are now in ignored root .env; example secret fields are blank. Existing
venv ValidateOnly/Django check and READ ONLY PostgreSQL connection pass, exits0.
Development remains35 migrations/3 Users/2 Sessions/0 business rows, pending
migrations0. Current frontend395/395 PASS15.94s/typecheck/Biome52/build6.65s PASS,
native exits0. All five isolated browser suites22/22 PASS: acceptance1/1
43.6s, account-security1/1 22.4s, collaboration7/7 1.2m, work7/7 1.0m and
foundation6/6 36.3s; actual native/Playwright/backend exits0 and owned cleanup.
Local Django8000/Vite5174 READ ONLY/non-mutating connectivity smoke PASS,
orchestrator0; child server stops intentionally exit-1. Manual Owner browser
check remains pending; real email/production/remote CI are unverified. Current
axe0/keyboard/focus/overflow at375/768/1440/landscape and safe PNG review pass.
Application backend/schema/services remain unchanged;485 is historical only.
See FRONTEND_MVP_ACCEPTANCE.md/HANDOVER for evidence and AI design-only notes.
Stop at OWNER REVIEW GATE after verification; no automatic next task.

### Historical completed API03A checkpoint

Historical task: **HT-API-FE-P3-03A — COMPLETE / OWNER REVIEW GATE**.
**HT-FE-P3-03 — IMPLEMENTATION COMPLETE.**

Owner approved resolving the three FE03 collaboration gaps without schema,
migration, role, workflow or authentication changes. Existing read responses
now expose Task.can_submit, Deliverable.can_approve/can_request_changes and
Comment.can_edit/can_delete. Authenticated request and live tenant context bind
these UI hints to the existing service predicates; locked mutation services
remain the final authority. No new endpoint or client identity inference.

Frontend source now supplies actual Submit/Approve/Request Changes forms and
existing-comment edit/delete after reload using the server hints, existing
Session/CSRF client, scoped Query cache and shared teal/native-dialog patterns.
Targeted isolated PostgreSQL95/95 PASS13.020s (a718df8ac97a4813aa6c2aebfff0ccd8),
actual native/Python exits0 and owned cleanup verified. Frontend356/356 across
12files PASS41.49s; typecheck/lint46/build6.69s PASS, exits0.

Full isolated PostgreSQL485/485 PASS231.054s, run3b2abcd913324644b6240bfc49ca1c18,
actual native/Python exits0/DjangoOK/owned cleanup verified. Current real browser
collaboration7/7 PASS1.3m (ff6abc6459954d6d83f47ec94c426a62), Workspace/Task/Start
7/7 PASS1.1m (3074e74939f84f3b8039665dab7196ba) and foundation Auth/CSRF/tenant
6/6 PASS43.0s (c125145b536b480badeccfba582f4c90), actual native/Playwright/backend
exits0 and owned cleanup. Submit, separate-reviewer Approve/Request Changes and
old-comment editing after reload/pagination are real React UI actions. Axe0,
keyboard/focus/overflow at375/768/1440/landscape pass;24 collaboration PNGs
retained and three new form images visually reviewed.

Fresh read-only development remains35 migrations/3 Users/2 Sessions/0 checked
business/token/Notification/Audit rows;137 protected source assets unchanged.
No new model/migration, persistent write or business-rule change. No remaining
implementation blocker; both extension and FE03 accepted scope now pass. Stop at
OWNER REVIEW GATE. Project stays PENDING OWNER DECISION; real email/remote CI/
production remain unverified. No next frontend/AI task begins automatically.

### Historical FE03 partial checkpoint before the approved capability extension

Historical task: **HT-FE-P3-03 — PARTIAL — API GAP / OWNER REVIEW**.

Owner authorizes frontend collaboration only. Existing Task Detail now includes
Deliverable/revision/nested Review reads and scoped Comments; shared shell adds
personal Notification preview/count/feed/mark-read and `/notifications`. Existing
teal/neutral master, SessionAuthentication/CSRF and tenant cache policy are reused.
No backend/model/migration/workflow/security-setting change is authorized.

`FE03_CONTRACT_MATRIX.md` records missing object-level Submit/Review capabilities
and general current-author proof for old Comments. Unsupported controls stay
hidden. New own-comment author actions use only exact legitimate POST-response
UUIDs in the current mounted authenticated scope; manager soft-delete remains
bounded by existing capability. No fake endpoint, identity probe or role bypass.

Frozen frontend322/322 (21.69s), focused106/27/12, typecheck/lint44/build13.75s
PASS. Current real collaboration7/7 (1.4m; ca613d41c174462c9375f03c201ac4c8) and
Workspace/Task/Start regression7/7 (1.6m; f97f35926ad24bc2abb174f9a4edd83d) PASS,
with actual native/Playwright/backend exits0 and owned cleanup. Responsive/axe0/
keyboard checks and four representative visual PNG reviews pass.144 protected
backend/config hashes and lock unchanged; backend448 remains historical.
Current foundation Auth/CSRF/tenant6/6 (55.6s; f7f4970fb102434699fcd26c9ef9d8e2)
PASS with actual exits0 and owned cleanup. Fresh read-only development stays
35 migrations/3 Users/2 Sessions/0 checked business/token/Notification/Audit rows;
no owned frontend test containers/networks remain. Independent scope verification
is done; stop Owner review with PARTIAL — API GAP. Proposed HT-API-FE-P3-03A
would supply bounded Submit/Review/Comment capability hints after separate
approval, never automatic backend expansion, AI, Project or next frontend work.

### Historical completed API extension checkpoint before FE03 authorization

Historical task: **HT-API-FE-P3-02A — COMPLETE / OWNER REVIEW GATE**.
**HT-FE-P3-02 — IMPLEMENTATION COMPLETE.** Both API gaps are resolved.

The approved limited extension adds Task.can_start and manager-roster
display_label/is_assignable to existing read contracts, plus frontend Start and
label/eligibility integration. Identity comes from the authenticated request,
verified tenant context and actual TaskAssignment User FK; assignment still
submits ProfileMembership ID. Existing mutation services remain authoritative.
No new endpoint, schema, migration, authentication/RBAC rule or workflow change.

Targeted PostgreSQL91/91 (8.358s), full isolated PostgreSQL448/448 (199.251s),
frontend targeted107/full224 (10.20s), typecheck/lint36/build6.42s PASS. Current
real work-browser7/7 and foundation Auth/CSRF/tenant6/6 (36.3s) PASS. Actual
native/Python/Playwright/backend exits0 and owned cleanup verify. Fresh development
remains35 migrations/3 Users/2 Sessions/0 business rows;135 protected assets
unchanged. Full accepted scope is complete; stop at OWNER REVIEW GATE.
HT-FE-P3-03 remains proposed only. Project stays PENDING OWNER DECISION;
no persistent database write or automatic next task.

### Historical FE02 partial checkpoint before the approved API extension

Historical authorized task: **HT-FE-P3-02 — PARTIAL — API GAP / OWNER REVIEW**.

Workspace creation/metadata/lifecycle and Task list/detail/create/edit/assignment,
Subtask hierarchy, deadline/priority and server filters are implemented in the
existing React SPA. Reuse the established design master, SessionAuthentication,
CSRF transport, scoped backend APIs and pagination; no backend or schema change.
Permission controls use verified scoped OPTIONS POST metadata as UI hints and
current archive state. The server revalidates every mutation and assignment;
the sanitized roster exposes ProfileMembership IDs without invented identities.

START is blocked in the frontend by a verified API gap: current User identity
cannot be safely mapped to assignment ProfileMembership identity. OPTIONS only
proves role-level execution permission, not current-assignee identity. Keep the
button absent and record a separate contract proposal for Owner review. Legacy
CANCELLED is read-only source compatibility, not a new workflow transition.

Final implemented-surface verification PASS: typecheck, Biome 36 files, build 7.01s,
mock 201/201 (11.35s), real work 7/7 (56.5s) and foundation 6/6 (34.2s). Both isolated runs
verify launcher/Playwright/backend exits0 and owned cleanup. Responsive/axe/
keyboard checks pass; visual PNG review completed. The API gap still limits
overall task completion; historical415 backend suite was not rerun.
Read-only development remains PostgreSQL16.14,35 migrations,3 Users/2 Sessions
and0 checked business/token/notification/Audit rows. No persistent migration,
business fixture, login, backend feature or production action is authorized.
Project stays PENDING OWNER DECISION. Stop at OWNER REVIEW GATE with the actual
partial status; do not start Review/Comment/Notification UI or another task.

### Historical completed frontend checkpoint — HT-FE-P3-01 — 2026-10-26

The foundation evidence and scope below precede the separate FE02 authorization.

Historical authorized task: **HT-FE-P3-01 — IMPLEMENTATION COMPLETE / OWNER REVIEW GATE**.

Owner authorizes one frontend SPA for the existing Django/DRF APIs: layout,
design system, SessionAuthentication/CSRF login/logout/current-user integration
and read-only Profile/Workspace pages. Source now uses React19.3.1, strict
TypeScript6, Vite6.4.5, React Router7.18.4, Tailwind4, TanStack Query5 and
Biome2.6.3 with npm lockfile. No parallel backend, JWT, schema change or
persistent development test mutation is authorized.

ui-ux-pro-max local skill/CLI research informs the shared design master and
semantic tokens, not a new style for each screen. Final strict typecheck, Biome
lint24 files, production build6.67s and mocked frontend96/96 across4 files
(8.60s: API47/primitives15/Auth16/App18) PASS. Separate real isolated Django/
PostgreSQL/Chrome integration6/6 PASS (40.7s); native launcher/Playwright/backend
exits0 and owned DB/containers/two-network cleanup PASS. Session/CSRF/identity/
tenant reads, expiry/revocation and no cross-tenant access verify. Responsive
375/768/1440 and812×375 landscape, keyboard/native dialog and axe WCAG2/2.1 AA
checks PASS with0 violations;13 screenshots retained and visual PNG review done.
Interactive manual-browser testing and persistent authenticated flows were not run.
Final development35 migrations/3 Users/2 Sessions/0 checked business rows and143
protected asset hashes unchanged. Historical backend415/415 was not rerun because
no backend implementation changed. No production deployment, email or remote CI
verification claim. No blocker. Stop at OWNER REVIEW GATE. HT-FE-P3-02 Workspace &
Task Management UI is proposed only. Project remains PENDING OWNER DECISION;
no Task/Review/AI screens or automatic next task are part of this slice.

### Historical completed backend checkpoint — HT-DB-P1-11 — 2026-10-26

Historical authorized task: **HT-DB-P1-11 — COMPLETE / OWNER REVIEW GATE**.

The Owner-approved development rollout applied `tasks.0004_task_comments` once,
then `notifications.0002_notification_context` once, after fresh inventory,
custom-backup validation and an isolated restore/rehearsal of both targets.
These were separate migration transactions; no other migration or feature
change was included. PostgreSQL 16.14 `hustlytasker_db` remains on the original
`hustlytasker_postgres` container, loopback port 5432 and `docker_postgres_data` volume.

Verified state: 33→34→35 migration records, Comment 6→8/Notification 7→12 columns,
40→40→44 valid foreign keys without orphans. New CHECKs, history/feed indexes
and partial event/recipient UNIQUE index are valid/ready; nullable new fields
have no permanent defaults or guessed legacy mapping. Exact legacy rows are
unchanged: 3 Users, 2 Sessions, 0 business/token/Audit rows; metadata 23 content
types/92 permissions/7 Admin logs. System/model-drift/graph/history/empty-plan
and migration checks PASS.

Development smoke PASS: 67 anonymous handler requests in READ ONLY transaction
plus 28 serializer-only checks, without login, fixtures, email, row changes or
HTTP 500. Authenticated success/mutations remain isolated-test-only. Current
post-rollout evidence:

| Group | Result |
|---|---|
| Comment/migration | 40/40 PASS — 13.140s |
| Notification/migration | 34/34 PASS — 8.431s |
| Task/Comment/hierarchy/Review | 128/128 PASS — 41.694s |
| Authentication/security/Invitation/Workspace/RBAC/API | 253/253 PASS — 224.745s |
| Full PostgreSQL | 415/415 PASS — 259.978s |

All five runs have actual launcher/Python exits 0, Django OK and owned cleanup;
dependency/system/model-drift/graph/full-chain checks PASS. Final read-only
integrity and exact legacy-row comparison PASS after all tests. Owned rehearsal
database/container dump copy are removed; host backup retains its verified
size/hash. No test database/container/network remains; original development
container/volume and all 143 protected source/configuration/harness hashes are
unchanged. Historical 415/415 below is not reused for this rollout.

Backup and exact apply timestamps are recorded in HANDOVER.md. No blocker.
Stop at OWNER REVIEW GATE. Proposed next step is Owner Project A/B′ scope
review; Project remains PENDING OWNER DECISION. No implementation starts
automatically. Remote CI and real email delivery remain unverified.

### Historical implementation checkpoint — HT-COM-P2-06 — 2026-10-25

The following pre-rollout status is historical and superseded by HT-DB-P1-11.

Historical authorized task: **HT-COM-P2-06 — IMPLEMENTATION COMPLETE — PENDING
DEVELOPMENT MIGRATION APPROVAL / OWNER REVIEW GATE**.

Task/Subtask Comments and typed personal in-app Notifications are implemented
in source using the existing models. Comments are limited to 4000 characters,
use author-only editing, manager/author soft deletion and redacted tombstones;
Viewer remains read-only. Notification producers cover assignment, submission,
approval, requested changes and Comment creation, with current-recipient
filtering, AuditLog-event deduplication and atomic business/audit persistence.
Own feed/count/read APIs repeat live Task access; Notification grants no access.

Current isolated evidence: Comment **40/40 PASS (6.919s)**, Notification
**34/34 PASS (5.401s)**, Task/Review **128/128 PASS (22.637s)**, security/RBAC
**253/253 PASS (165.756s)** and full PostgreSQL **415/415 PASS (191.226s)**.
All five runs have native launcher exit 0, Python runner Docker die-event exit 0,
Django OK, dependency/system/drift/graph/full-chain checks and owned cleanup.
Historical 341/341 below is not reused for these new features. Additive
`tasks.0004_task_comments` and `notifications.0002_notification_context` are
source-only, not applied to persistent development. Actual read-only baseline
remains 33 migrations, 3 Users/2 Sessions and 0 Comment/Notification/business/
token/Audit rows. No development migration is authorized in this task.

Final read-only inspection confirms both new migration records/columns remain
absent. Only original development PostgreSQL remains; no disposable test DB,
container or network is left. Protected assets and applied migration files
remain unchanged. The shared strict-input Unicode-key guard is the documented
minimal integration change outside the Comment/Notification modules.

Project remains PENDING OWNER DECISION. Stop at Owner review before a separately
authorized controlled rollout of the exact two new migrations; no automatic task.
No AI provider, worker, email/push or frontend is introduced.

Historical completed preceding task: **HT-DB-P1-10 — COMPLETE / OWNER REVIEW GATE**.

The exact `tasks.0003_task_hierarchy` was applied once to approved development
at `2026-10-25 03:43:19.588793 UTC`, after fresh inventory, verified backup,
exact-row restore comparison and isolated rehearsal. Development is the
original PostgreSQL 16.14 `hustlytasker_db`, loopback/container/volume unchanged.
It now has 33 migration records, 11 Task columns and 40 valid FKs/no orphans;
nullable UUID parent, self-parent CHECK/FK and lookup index all verify.
Legacy rows and metadata are unchanged: 3 Users/2 Sessions, 0 business/token/
AuditLog rows, 23 content types/92 permissions/7 Admin logs.

Development read-only smoke 51 requests +16 serializer-only checks PASS.
Authenticated success/mutations are NOT TESTED ON PERSISTENT DEVELOPMENT.
Current isolated Task 88/88 PASS (11.780s), related regression 253/253 PASS
(162.615s) and full PostgreSQL 341/341 PASS (170.987s), each with actual
launcher exit 0, Python-container die-event exit 0, Django `OK` and owned DB
cleanup verified. Final checks, empty pending plan and exact legacy-row
comparison pass. Fresh backup is retained; owned rehearsal/temp copy cleaned;
no test container/network/DB remains. All 129 baseline backend/configuration/
Docker/harness assets have unchanged hashes. No source/business rule changed.

Project remains PENDING OWNER DECISION. Stop at Owner review; proposed next
step is Project A/B′ scope selection or a separately authorized roadmap task.
Do not reapply tasks.0003 or start adjacent implementation automatically.

Historical preceding implementation gate: **HT-TASK-P2-05 — IMPLEMENTATION COMPLETE — PENDING
DEVELOPMENT MIGRATION APPROVAL / OWNER REVIEW GATE**.
Task hierarchy/deadline/priority code is present. Current isolated evidence:
Task API 42/42 PASS (4.990s), hierarchy and existing workflow services 43/43
PASS (4.770s), hierarchy migration tests 2/2 PASS (1.465s). Dependency,
Django, model-drift and migration-chain checks pass with these runs.
Workspace/RBAC regression passes 122/122 (60.495s); full PostgreSQL passes
341/341 (174.058s), including Authentication, security, Invitation and workflow
regression. Django reports `OK`; required checks and owned-test-DB cleanup
are verified in the run logs. No launcher child exit-code claim is made.

The Owner authorized `HT-TASK-P2-05` independently of Project. This supersedes
the earlier proposed bundled `HT-PROJ-P2-05` scope. **PROJECT ARCHITECTURE
REVIEW — PENDING OWNER DECISION** is documented in
`PROJECT_ARCHITECTURE_REVIEW.md`; no Project model/API/migration is authorized.
At that implementation gate, additive `tasks.0003_task_hierarchy` had run only
on isolated PostgreSQL; persistent development apply was not yet authorized.
Its read-only development inventory was 32 migrations, 3 Users,
2 Sessions, zero verified Users/tokens and zero checked business/AuditLog rows.
There was no tasks.0003 migration record or parent column on development.
No test database/container/network remained. That proposed controlled rollout
was later authorized and completed as HT-DB-P1-10 above; do not apply it again.
Project decision remains a separate gate; no next task starts automatically.

Historical preceding task: **HT-TEST-P1-01 — COMPLETE / OWNER REVIEW GATE**.
**LOCAL TEST HARNESS VERIFIED**. Dedicated test
settings, a shared guarded PostgreSQL runner, a disposable local Docker
launcher, and GitHub Actions backend CI are implemented. Historical tooling
evidence is 14/14 harness safety tests, targeted API 10/10, and full PostgreSQL
286/286 in 166.382s, with dependency/system/migration-chain, failure/ownership
cleanup, actionlint, and unchanged-development checks passing.
**CI WORKFLOW IMPLEMENTED — REMOTE RUN NOT VERIFIED.**

HT-DB-P1-09 is the completed development-rollout baseline: `accounts.0002`
applied once, 32 migration records, 3 active Users/2 Sessions preserved,
zero verified Users/tokens/business/AuditLog rows, and full PostgreSQL 286/286
PASS at that earlier gate. That completed tooling task did not migrate
development or change business rules and stopped at Owner Review Gate;
`HT-PROJ-P2-05 — Project, Subtask, Deadline & Priority` was the proposed next
task at that historical gate. The current Owner instruction replaces that
bundle with HT-TASK-P2-05 plus a separate Project design gate above.

Nguyên tắc thực hiện: hoàn thành P0/P1 và test gate trước khi mở business API; không tạo frontend, migration nghiệp vụ lớn hoặc thay đổi business rule khi contract chưa được chốt.

`HT-DATA-P2-01` và `PROFILE/WORKSPACE SCHEMA FOUNDATION` đã hoàn tất.
`HT-RBAC-DESIGN-P0-01` đã được chốt qua ủy quyền của Owner. Slice
`HT-RBAC-P1-03 - Tenant Access Context and Scoped Service Foundation` đã hoàn
thành và được Owner cho phép dùng làm nền cho `HT-API-P1-04`. Slice read-only
`HT-API-P1-04 - Profile/Workspace Read API & DRF Permission Integration` đã
hoàn thành. Owner sau đó phê duyệt có điều kiện task vận hành
`HT-DB-P1-05` để inventory, backup, áp dụng `workspace.0002` trên development
và smoke API. Task đã `COMPLETE / OWNER REVIEW GATE`: backup và restore
rehearsal đạt, migration đã áp dụng an toàn trên development, direct smoke đạt,
và full PostgreSQL suite PASS 101/101. Sau khi Owner review và mở task kế tiếp,
`HT-WORK-P2-02` đã hoàn tất cả write/membership foundation lẫn phần phụ thuộc
schema: lifecycle Profile/Workspace, monthly period, và soft revoke/reactivate
Workspace membership. Owner sau đó mở `HT-DB-P1-06`; additive migration
`workspace.0003` đã được backup/rehearsal rồi áp dụng an toàn lên đúng
development database. Direct development smoke, targeted suites và full
PostgreSQL 169/169 đều PASS. `HT-DB-P1-06` đã dừng đúng Owner review gate và
Owner sau đó mở `HT-TASK-P2-03`. Task/Deliverable/internal Review workflow hiện
đã implement trong source; targeted PostgreSQL 33/33, regression 169/169 và
full PostgreSQL 202/202 đều PASS. Owner tiếp tục phê duyệt rollout development
có kiểm soát qua `HT-DB-P1-07`; backup/restore rehearsal, explicit apply
`tasks.0002` rồi `reviews.0002`, post-check, fixture-free smoke và current full
202/202 đều đạt. Development hiện có 30 migration records; production không bị
tác động. Owner sau đó mở `HT-INV-P2-04`; Profile Invitation và membership
onboarding hiện đã hoàn tất implementation trong source, targeted PostgreSQL
39/39 và full suite 241/241 PASS. Owner đã phê duyệt controlled development
rollout `HT-DB-P1-08`: backup/restore rehearsal, exact apply
`workspace.0004`, schema/inventory post-check và fixture-free direct smoke đã
đạt. Development hiện có 31 migration records và bảng Invitation trống; mọi
count hiện hữu không đổi. Current Invitation 39/39, Auth/API 29/29,
Workspace/RBAC/Task/Review 173/173 và full PostgreSQL 241/241 đều PASS. Trạng
thái hiện tại là **HT-DB-P1-08 COMPLETE / OWNER REVIEW GATE**. Production và
mọi target khác không được tác động.

The HT-DB-P1-08 state above is the immediate completed baseline, not the
current task. The Owner subsequently authorized HT-AUTH-P1-02 and then the
controlled development rollout HT-DB-P1-09 recorded above and below. Older
inventory/test counts in this narrative are historical snapshots.

## P0 - An toàn và khả năng kiểm chứng

### HT-OPS-P0-01 - Đồng bộ dependency backend — COMPLETE

- **Mục tiêu:** tạo manifest có thể review/cài sạch và vá dependency bảo mật.
- **Phạm vi:** `backend/requirements.txt`.
- **Ảnh hưởng:** dependency runtime; không đổi schema hay API contract.
- **Dependencies:** không.
- **Acceptance criteria:** UTF-8 không BOM/NUL; Django 6.1.2 và DRF 3.18.3; fresh install, `pip check`, system check, version assertion và API smoke test thành công.
- **Kiểm thử:** Python 3.12 container cô lập; `makemigrations --check --dry-run`; `migrate --check`; Django test discovery.
- **Rủi ro:** DRF 3.18 thay đổi một số validation/error shape, nhưng rủi ro hiện tại thấp vì chưa có serializer/view DRF.
- **Kết quả:** hoàn thành và kiểm chứng ngày 2026-10-13; test discovery cho thấy hiện có 0 automated tests.

### HT-SEC-P0-02 - Baseline cấu hình an toàn — COMPLETE

- **Mục tiêu:** loại bỏ secret/credential khỏi tracked source và tách development/production behavior.
- **Phạm vi:** `backend/config/settings.py`, `docker/docker-compose.yml`, `.gitignore`, env template sạch và tài liệu setup.
- **Ảnh hưởng:** cách khởi động backend/PostgreSQL; không đổi business schema.
- **Dependencies:** HT-OPS-P0-01.
- **Acceptance criteria:** secret, debug, allowed hosts và DB config lấy từ environment; production thiếu biến bắt buộc phải fail rõ; `.env.example` được track; DB port không bind rộng mặc định; credential từng dùng ngoài local được rotate.
- **Kiểm thử:** compose config; development `manage.py check`; production-like `check --deploy`; kết nối PostgreSQL development; không chạm production.
- **Rủi ro:** có thể làm môi trường local không khởi động nếu env migration không được hướng dẫn đầy đủ.
- **Kết quả:** hoàn thành và kiểm chứng ngày 2026-10-13. Config bắt buộc fail-fast; template không chứa secret; Compose bind PostgreSQL vào loopback mặc định; production-like deploy check sạch. Secret/credential cũ vẫn có thể tồn tại trong Git history theo yêu cầu không rewrite và phải được rotate nếu từng dùng ngoài local.

### HT-AUTH-P0-01 - User Authentication Foundation — COMPLETE

- **Mục tiêu:** cung cấp nền authentication backend để frontend tích hợp sau này mà không kéo theo Workspace/RBAC.
- **Phạm vi:** session + CSRF, register/login/logout/me, serializer, URL, throttle cơ bản, admin User và tests.
- **Ảnh hưởng:** thêm contract `/api/auth/`; DRF chuyển sang SessionAuthentication và deny-by-default. Không đổi model/schema/migration.
- **Dependencies:** HT-SEC-P0-02; owner đã cho phép chọn session cho foundation ngày 2026-10-14.
- **Acceptance criteria:** password dùng Django validation/hash; login lỗi trung tính; inactive user bị chặn; logout revoke current session; CSRF và throttle được test; không tạo Profile/Workspace.
- **Kiểm thử:** 19 integration tests trên PostgreSQL; `check`, migration drift/applied checks và server/API smoke test.
- **Rủi ro còn lại:** activation/OTP/reset chưa triển khai; throttle LocMem chưa phải production distributed control; case-insensitive identity chưa có DB constraint race-proof.
- **Kết quả:** hoàn thành và kiểm chứng ngày 2026-10-14; dừng tại review gate theo yêu cầu owner.

### HT-API-P0-03 - API deny-by-default và health endpoint — COMPLETE

- **Mục tiêu:** ngăn business endpoint tương lai vô tình public.
- **Phạm vi:** DRF settings, `backend/api/`, health/policy tests và tài liệu API liên quan.
- **Ảnh hưởng:** permission mặc định; legacy `/api/test/` được gỡ và thay bằng `/api/health/`.
- **Dependencies:** HT-SEC-P0-02; phần global `IsAuthenticated` và public auth views đã được thiết lập trong HT-AUTH-P0-01.
- **Acceptance criteria:** global permission là `IsAuthenticated`; public endpoint phải khai báo `AllowAny` rõ ràng; mọi route trong API URL tree dùng DRF; health không auth/throttle/DB, hỗ trợ `GET`/`HEAD`/`OPTIONS`; mutation method và `TRACE` trả `405`; anonymous view dùng permission mặc định bị từ chối.
- **Kiểm thử:** 10 API health/policy tests; full suite 29/29 tests trên PostgreSQL cùng system/migration/startup smoke checks.
- **Rủi ro:** `/api/health/` chỉ là liveness của HTTP process, không chứng minh PostgreSQL hay external service sẵn sàng.
- **Kết quả:** hoàn thành và kiểm chứng ngày 2026-10-15; `/api/health/` có payload JSON tối thiểu, không cache và không query DB; `/api/test/` trả `404`; authentication regression tests vẫn pass.

## P1 - Hoàn thành Phase 2.2

### HT-DB-P1-10 - Controlled Task Hierarchy Development Migration — COMPLETE / OWNER REVIEW GATE

- **Scope:** exact existing tasks.0003 development rollout only; no feature,
  migration rewrite, guessed backfill, demo data or production operation.
- **Safety gates passed:** read-only identity/schema/history/data inventory;
  migration graph/model drift; plan containing only three additive operations;
  fresh retained custom archive and exact-row restore/rehearsal.
- **Backup:** `.local_backups/HT-DB-P1-10/hustlytasker_dev_pre_tasks_0003_20261025T034208Z.dump`,
  102,780 bytes, SHA256
  `5225dc8a531df81c30d932bf400c896e707f9562d627e0336c51e1ee50ff4c83`.
  Matching host/container size/hash, 237-line TOC and full archive read PASS;
  backup stays Git-ignored and retained.
- **Applied:** tasks.0003 once at 2026-10-25 03:43:19.588793 UTC. Post-check:
  33 migrations, nullable UUID parent, validated self-parent CHECK/FK (SQL NO
  ACTION, deferrable; ORM PROTECT), ready/valid index and 40 FKs without orphans.
  Exact legacy rows remain unchanged; only migration record added.
- **Current evidence:** dependency/Django/drift/migration checks, development
  read-only 51-request smoke and 16 serializer checks PASS. Isolated Task 88/88
  PASS (11.780s), related regression 253/253 PASS (162.615s), full PostgreSQL
  341/341 PASS (170.987s). All actual launcher/Python-container exit codes are
  0; summaries and owned DB cleanup verify. Authentication/mutation success
  uses isolated fixtures only. Historical 341/341 is not reused as current.
- **Final preservation:** post-test system/drift/migration checks, empty plan
  and exact legacy-row comparison against rehearsal PASS. Only ownership-
  verified rehearsal DB/container dump copy removed; host backup size/hash
  unchanged and retained. No test/rehearsal resources remain; all 129 baseline
  source/configuration/harness asset hashes unchanged.
- **Gate:** stop for Owner review, then Project A/B′ scope selection or another
  separately authorized roadmap task. No further tasks.0003 apply is needed.
  Project remains a separate pending decision; no new implementation follows.

### HT-TEST-P1-01 - PostgreSQL Test Harness & CI Baseline — COMPLETE / OWNER REVIEW GATE

- **Mục tiêu:** chuẩn hóa full/targeted PostgreSQL regression gọn và lặp lại
  được, bảo toàn development cùng mọi business rule hiện có.
- **Phạm vi đã triển khai:** dedicated test settings/environment, shared
  `scripts/test_backend.py`, guard tests, PowerShell local launcher, test-only
  Compose/Dockerfile/context ignore, và backend GitHub Actions workflow.
- **Commands:** full `.\scripts\test-backend.ps1` from repository root;
  targeted `-TestLabel apps.accounts.tests,api.tests`; verified hard-interruption cleanup
  `-CleanupRunId <printed UUID>`.
- **Isolation:** fresh PostgreSQL 16 tmpfs cluster/local internal network,
  read-only source, no development credentials/ports/volume. Shared core
  refuses stale/non-fresh targets, creates a uniquely marked owned DB,
  validates the migration chain, uses serial tests, and validates ownership
  before cleanup. Test environment does not fall back to `.env`/deployment
  configuration; existing venv is untouched.
- **CI:** Python 3.12, job-local PostgreSQL 16 service, pinned requirements,
  dependency/system/model-drift/graph/history/chain/full-test checks, PR and
  push to `main`, `contents: read`, no deploy or production secrets. Required
  failures return nonzero. **REMOTE RUN NOT VERIFIED.**
- **Kiểm thử thực chạy:** guard unit tests 14/14 (0.513s), targeted API
  10/10 (0.044s), full PostgreSQL 286/286 (166.382s), dependency/system/model-
  drift/graph/history/chain checks PASS. Intentional nonexistent-label exit 1
  propagates and cleanup succeeds; owned interruption fixtures clean while a
  wrong-repository fixture is refused. PowerShell parser/Compose/actionlint/
  diff checks PASS. Original development User/Session fields match before/after;
  32 migrations, 3 Users/2 Sessions and zero token rows remain unchanged. No
  owned test container/network/DB remains.
- **Review gate:** **LOCAL TEST HARNESS VERIFIED**; local acceptance criteria
  and documentation are complete, remote GitHub execution remains unverified.
  Dừng Owner review tại gate lịch sử này. Owner sau đó mở HT-TASK-P2-05 và
  Project design gate riêng; không authorize Project implementation.

### HT-AUTH-P1-02 - Xác minh và khôi phục tài khoản — IMPLEMENTATION COMPLETE / DEVELOPMENT MIGRATION APPLIED

- **Mục tiêu:** bổ sung email verification và password recovery an toàn trên
  Django SessionAuthentication hiện có, không biến verification thành activation
  gate và không khóa các tài khoản legacy.
- **Phạm vi đã triển khai:** token-by-email ngẫu nhiên, digest-only, purpose-bound,
  one-time và có hạn; verification 24 giờ; reset 1 giờ; rotation/replay/expiry;
  email-change invalidation cho cả verification/reset kể cả `A -> B -> A`;
  HTTP-status/body-neutral reset request; Django password validation; session
  invalidation after password change; audit không chứa secret; bốn API POST
  strict/no-cache/CSRF và cache throttles theo endpoint/identity. Reset token
  còn bind với fingerprint của encoded password state: `User.save()` đổi
  password revoke pending reset, còn direct queryset update fail khi confirm.
- **Schema:** additive
  `accounts.0002_accountsecuritytoken_user_email_verification` thêm hai trường
  verification nullable vào `User` và `AccountSecurityToken`, gồm reset-only
  `password_fingerprint` cùng `acctok_fingerprint_by_purpose`. Không backfill
  verification cho User hiện hữu. Migration đã được backup/rehearse và apply
  đúng development qua HT-DB-P1-09; production và target khác chưa authorize.
- **Compatibility:** đăng ký/login bằng session giữ nguyên; ba legacy User vẫn
  active và unverified. Profile Invitation tiếp tục dùng proof độc lập gồm
  session + unique current-email match + delivered invitation token; task này
  không thêm verification gate hoặc thay đổi invitation lifecycle.
- **Access:** email verification request/confirm yêu cầu authenticated session;
  password-reset request/confirm là hai `AllowAny` endpoint được review rõ ràng.
  Cả bốn POST đều bắt buộc CSRF. Reset không auto-login.
- **Abuse/error hardening:** reset-confirm dùng hai throttle độc lập: token
  fingerprint `10/hour` và client address `30/hour`; malformed Unicode trên
  public reset và Invitation recipient input fail closed thành `400`, không
  `500`. Cache key không lưu raw email/token.
- **Kiểm thử cuối:** `pip check`, system check, migration drift và diff check
  PASS; account-security 44/44 (32.336s), Authentication/API/Invitation
  113/113 (99.629s), Workspace/RBAC/Task/Review 173/173 (93.895s), và full
  PostgreSQL 286/286 (188.592s) PASS trên test database cô lập.
- **Rủi ro/giới hạn:** **REAL EMAIL DELIVERY NOT VERIFIED**; chưa cấu hình provider
  thật. Default cache throttle là process-local và chưa phải distributed
  multi-worker enforcement. Reset request trung tính về HTTP status/body nhưng
  timing không được equalize hoặc xác minh indistinguishable. Standalone
  logout-all/account deactivation vẫn là task riêng.
- **Review gate:** implementation review đã dẫn đến authorization rollout
  development riêng qua HT-DB-P1-09. Dừng sau verification của task đó; không
  bắt đầu task mới hoặc migrate target khác khi chưa được Owner authorize.

### HT-DB-P1-09 - Controlled Account Security Development Migration & Verification — COMPLETE / OWNER REVIEW GATE

- **Scope:** operational rollout of the existing exact `accounts.0002` to
  repository-owned development PostgreSQL only. No feature/schema-source/API
  change is authorized by this task.
- **Safety completed:** actual inventory, target identity, exact dependency/
  empty-after-apply plan, fresh verified backup, isolated restore with exact
  legacy row comparison, and additive migration rehearsal.
- **Applied:** `2026-10-24 06:30:28.634074 UTC`; development has 32 migration
  records, verified User/token constraints/indexes, zero orphan FKs, unchanged
  3 Users/2 Sessions, no verified User/token, and no business data changes.
- **Direct smoke:** 45 read-only, fixture-free requests PASS with CSRF,
  including eight Task/Review anonymous-boundary requests and an extra bootstrap;
  authenticated success/mutation is not run on persistent development.
- **Current tests:** security 44/44 in 30.549s, Authentication/API 29/29 in
  7.523s, Invitation 40/40 in 61.679s, Workspace/RBAC 140/140 in 79.717s,
  and Task/Review 33/33 in 8.457s PASS. Completed targeted runs were reused
  after resume with unchanged source/schema; final full PostgreSQL rerun
  passes 286/286 in 197.049s, exit 0, with a retained ignored log.
- **Final gate:** system/dependency/migration checks, exact legacy-row
  comparison, and cleanup PASS. No test/rehearsal database or runner remains;
  host backup is retained. Stop at **OWNER REVIEW GATE**. No task starts
  automatically and no implementation blocker remains.
- **Limits:** REAL EMAIL DELIVERY NOT VERIFIED; DISTRIBUTED RATE LIMITING NOT
  VERIFIED; process-local throttles and non-equalized reset timing remain.

### HT-RBAC-DESIGN-P0-01 - Capability, tenant scope và invitation contract — COMPLETE / ACCEPTED BY OWNER DELEGATION

- **Mục tiêu:** chốt permission contract trước khi một endpoint tenant nào được mở.
- **Phạm vi:** action-level capability matrix hai tầng; request/query/service
  boundary; IDOR/error contract; ORM/Admin/bulk bypass controls; Profile
  Invitation lifecycle; planned API; negative/concurrency tests; dependency
  order. Chi tiết tại `documentation/RBAC_DESIGN.md`.
- **Ảnh hưởng:** chốt contract cho access context, role compatibility,
  invitation và operator boundary; không tự triển khai Invitation/API.
- **Dependencies:** 11 quyết định của HT-DATA-P2-01 và schema foundation đã
  kiểm chứng; source/reference/PostgreSQL inventory đã được đối chiếu.
- **Acceptance evidence:** matrix phân biệt approved/proposed/open; Profile
  scope và same-tenant rules đầy đủ; invitation token hash/state/concurrency
  contract; planned routes; isolation/negative tests; implementation order;
  bảng đối chiếu đủ 11 quyết định đã duyệt. Audit ban đầu ghi nhận nhóm 4 có
  xung đột nhãn và nhóm 6–9/11 thiếu nội dung; tài liệu đã sửa để cả 11 nhóm
  đều `MATCH` mà không yêu cầu owner phê duyệt lại.
- **Phát hiện bắt buộc trước implementation:** refactor membership update để
  scope membership trước lookup, và Workspace direct-add để scope cả Workspace
  lẫn target member/User; không expose Client/Finance/Audit khi chưa có tenant
  path; không dùng Workspace owner FK hay selected Profile làm quyền.
- **Kết quả:** 14 quyết định chi tiết được chốt với trạng thái
  `APPROVED BY OWNER DELEGATION`; role compatibility, least-privilege ceilings,
  non-enumeration, Invitation TTL/rate/retention và platform Admin boundary đã
  được ghi trong `RBAC_DESIGN.md`/`DECISION_LOG.md`. Reviewer role/states và
  các domain downstream vẫn dành cho task riêng.

### HT-RBAC-P1-03 - Tenant Access Context and Scoped Service Foundation — COMPLETE

- **Mục tiêu:** tạo boundary dùng lại được để resolve Profile/Workspace từ User
  và membership thực tế, chống cross-tenant/IDOR trước khi mở business API.
- **Phạm vi đã hoàn thành:** immutable verified contexts; scoped Profile và
  Workspace selectors; read/edit/member-management capabilities; refactor
  `update_profile_membership()` và `add_workspace_member()`; role ceilings,
  duplicate/concurrency handling, audit atomicity và security regression tests.
- **Compatibility:** `WorkspaceMember.ADMIN` = Workspace Admin,
  `MEMBER` = Editor, `VIEWER` = read-only Viewer; legacy `OWNER` fail closed và
  không được cấp mới. Không đổi enum hay schema.
- **Kiểm thử:** final targeted Workspace 51/51 và full PostgreSQL 80/80 PASS;
  system check, dependency check và migration drift check PASS ngày 2026-10-18.
- **Không thuộc scope của P1-03:** DRF permission classes/endpoints, Workspace
  API, Invitation model/API, Client/Finance/Audit selectors, Task/Review
  workflow, User deactivation/session-revocation lifecycle và áp dụng migration
  `0002`. Slice P1-04 sau đó chỉ hiện thực phần read API/DRF permission tối thiểu.
- **Rủi ro còn lại:** direct ORM/bulk/raw/Admin có thể bypass services; các
  domain chưa có tenant path chưa thể được expose an toàn.
- **Kết quả review gate:** Owner đã cho phép mở task riêng P1-04 cho read API và
  DRF permission integration tối thiểu. Invitation vẫn để sau account/email
  verification và một task được phê duyệt riêng.

### HT-API-P1-04 - Profile/Workspace Read API & DRF Permission Integration — COMPLETE

- **Mục tiêu:** mở read-only Profile/Workspace API an toàn dưới `/api/v1/` và
  nối trực tiếp DRF với access context/scoped selector của P1-03.
- **Phạm vi hoàn thành:** bốn route Profile list/detail và nested Workspace
  list/detail; minimal read serializers; active-identity/Profile/Workspace read
  permissions; bounded pagination; stable ordering; non-cacheable responses;
  generic non-enumerating `404`; tài liệu API.
- **Access contract:** SessionAuthentication và global deny-by-default giữ
  nguyên; không `AllowAny`. Profile Owner/Admin đọc mọi mapped Workspace cùng
  Profile; ordinary Member chỉ đọc Workspace có effective `ADMIN`, `MEMBER`
  hoặc `VIEWER`; legacy `OWNER`, transitional owner FK và staff/superuser không
  bypass tenant scope.
- **Response contract:** Profile chỉ có `id/name/created_at/updated_at`;
  Workspace có `id/profile_id/name/description/created_at/updated_at`;
  UUID render thành chuỗi. List envelope dùng `count/next/previous/results`,
  page size mặc định 20 và tối đa 100.
- **Dependencies:** P1-03 đã hoàn thành và existing SessionAuthentication đang
  hoạt động. HT-AUTH-P1-02 không chặn authenticated read slice này nhưng vẫn là
  dependency của Invitation/onboarding production.
- **Kiểm thử:** targeted API 21/21; Authentication/API Foundation 29/29; final
  full PostgreSQL suite 101/101; system/dependency/compile/migration-drift
  checks PASS ngày 2026-10-18.
- **Không thuộc scope:** write/CRUD lifecycle, membership management,
  Invitation, Client/Project/Task/Finance, model/schema/migration và frontend.
- **Operational gate:** HT-DB-P1-05 đã hoàn tất rollout development-only: plan
  khớp migration additive, `workspace.0002` đã apply, direct smoke và current
  101-test PostgreSQL regression đều PASS. Việc này không mở write/membership/
  Invitation API hoặc tạo bằng chứng rollout cho môi trường khác.

### HT-DB-P1-05 - Controlled Development Migration & API Smoke Verification — COMPLETE / OWNER REVIEW GATE

- **Mục tiêu:** áp dụng an toàn migration đã có
  `workspace.0002_profile_workspace_foundation` lên đúng development database,
  sau đó smoke read API và chạy regression gate.
- **Authorization:** development database only; không production, không reset,
  delete, fake migration, auto-rollback, mapping giả định hay tạo hạ tầng mới.
- **Đã hoàn thành:** xác minh local Compose target; inventory/schema/relationship
  checks; review migration additive; Git-ignored backup với SHA-256/TOC/full
  read; restore rehearsal trên database tạm; target-specific plan; apply đúng
  `workspace.0002`; post-check schema/data/constraints; direct HTTP smoke; và
  full regression gate.
- **Inventory trước/sau:** trước apply có 3 active Users, 0 checked business
  rows, 26 migration rows và chưa có Profile schema. Sau apply có 27 migration
  rows, Profile/ProfileMembership và nullable `Workspace.profile_id`; business
  counts vẫn 0, không mapping giả định, orphan hoặc constraint chưa validate.
- **Environment:** không tạo `.env`; dùng secret development ngẫu nhiên chỉ
  trong process và runtime credential sẵn có, không log giá trị. Owner host
  shell báo venv hoạt động nhưng Codex managed context exit 103 và không thấy
  base path; vì vậy dùng cached Python 3.12 container tạm với source read-only
  và xóa sau khi chạy, không sửa venv.
- **Verification:** direct health `200`; bốn tenant route anonymous `403`;
  CSRF behavior đúng; targeted API 21/21, auth/API 29/29, full PostgreSQL
  101/101; system/migration consistency checks PASS; không còn database hoặc
  container tạm.
- **Review gate:** dừng để Owner review. Không tự động mở HT-WORK-P2-02 hoặc
  Workspace Write/Membership/Invitation; mọi môi trường khác vẫn cần inventory,
  backup và authorization riêng.

### HT-DB-P1-06 - Controlled Workspace 0003 Development Migration & Verification — COMPLETE / OWNER REVIEW GATE

- **Mục tiêu:** áp dụng an toàn migration hiện hữu
  `workspace.0003_workspace_lifecycle_and_period` lên đúng development database
  sau backup/rehearsal, rồi xác minh schema, API và regressions.
- **Authorization:** development database only; không production, reset,
  delete, fake/reverse migration, mapping giả định, business fixture hoặc module
  mới.
- **Đã hoàn thành:** xác minh local Compose PostgreSQL 16.14 target; inventory
  migration/schema/data; backup custom-format Git-ignored với SHA-256, TOC và
  full-read; full restore rehearsal; exact migration plan; apply `0003`; và
  post-check columns/constraints/indexes/data.
- **Inventory trước/sau:** migration rows tăng 27 → 28; 3 active Users, 2
  sessions và zero checked business rows không đổi. Không có invalid
  lifecycle/period, duplicate Profile/month, unvalidated constraint, orphan,
  test/rehearsal database hoặc guessed tenant/month mapping.
- **Verification:** dependency/system/migration checks PASS. **DEV SMOKE
  PASSED** không tạo fixture: health/CSRF đúng và toàn bộ tenant route từ chối
  anonymous, inventory không đổi. **ISOLATED INTEGRATION TEST PASSED:** targeted
  lifecycle/schema 17/17, Workspace 140/140, auth/API 29/29 và full PostgreSQL
  169/169. Test databases và runner tạm đã được hủy.
- **Review gate:** dừng để Owner review. Không tự mở Task, Invitation,
  Client/Project/Finance/Review hoặc frontend. Mọi persistent environment khác
  cần inventory, backup, risk review và authorization riêng.

## P2 - Business domains tiếp theo

### HT-DB-P1-11 - Controlled Comment & Notification Development Migration — COMPLETE / OWNER REVIEW GATE

- **Rollout DONE:** fresh custom backup/validation/owned restore rehearsal,
  then tasks.0004 and notifications.0002 applied exactly once to development.
  Integrity and fixture-free READ ONLY smoke pass; source/business rules unchanged.
- **Current isolated evidence:** Comment/migration 40/40 PASS (13.140s) and
  Notification/migration 34/34 PASS (8.431s), Task/Review 128/128 PASS (41.694s),
  security/RBAC 253/253 PASS (224.745s), full PostgreSQL 415/415 PASS (259.978s),
  all with launcher/Python exits 0, required checks and owned cleanup.
- **Final preservation:** exact legacy rows, schema and backup size/hash verify;
  owned rehearsal database/temp copy removed, host archive retained. All 143
  protected asset hashes unchanged. No rollout blocker remains.
- **Gate:** stop at OWNER REVIEW GATE. Proposed next step is Project A/B′ scope
  review, not automatic implementation. See HANDOVER.md for complete evidence.

### HT-COM-P2-06 - Task Comments & In-App Notification Foundation — IMPLEMENTATION COMPLETE

The separate HT-DB-P1-11 rollout has applied its exact two migrations to approved
development. The implementation test evidence below is historical; current
post-rollout verification is recorded under HT-DB-P1-11.

- **Scope:** reuse TaskComment and Notification, not a new app or parallel
  event system. Subtasks use the same Task Comment API.
- **Comment rules:** text up to 4000 characters on new writes; current managers
  and Editors create; author with current capability edits own text; author or
  manager soft-deletes. Managers cannot rewrite another author's text, Viewer
  cannot mutate, revoked/inactive membership loses access, and archived
  Profile/Workspace preserves readable history while denying business writes.
  Deleted body is retained internally but API returns a tombstone; edit/delete
  facts are audited without copying body/PII. Full text revision history is not
  added. Comment→Task is protected; scoped reads use a batched author projection.
- **Notification events:** assignment→new eligible assignee; submitted review→
  current eligible managers; approved/requested changes→persisted uploader;
  new Comment→Task creator+active assignee. Actor, duplicate and inaccessible
  recipients are excluded. No parent cascade or whole-Profile member broadcast.
- **Consistency/access:** AuditLog FK identifies the event; unique(event,user)
  protects repeat emission. Notification inserts are atomic with business/audit
  mutations, and failures roll back the whole operation. Stored/rendered text
  is constant, not Task titles, Comment bodies or identity. Own list/count/read
  share current tenant scope; mark-read is idempotent and supports archived
  targets that remain readable. SessionAuthentication/CSRF are unchanged.
- **APIs:** scoped Comment list/create/detail/edit/delete under existing Task
  routes; `/api/v1/notifications/`, `unread-count/`, `{id}/read/`; pagination and
  stable ordering. Minimal malformed-Unicode field-name hardening prevents
  unrenderable strict-input errors without changing normal error contracts.
- **Schema:** additive tasks.0004 plus notifications.0002; new nullable legacy
  lifecycle/context fields, constraints/indexes, no guessed tenant mapping or
  destructive data migration. Unscoped legacy Notifications are retained but
  hidden from the new API. The exact migrations are now applied development
  through HT-DB-P1-11; no other persistent environment is authorized.
- **Historical implementation evidence:** Comment 40/40 (6.919s), Notification 34/34 (5.401s), Task/Review
  128/128 (22.637s), security/RBAC 253/253 (165.756s) and full PostgreSQL
  415/415 (191.226s) PASS. All five launcher/Python runner exits are 0; Django
  OK, dependency/system/drift/graph/full-chain and owned cleanup checks pass.
- **Limits:** Comment edits are last-writer-wins, with audit facts and edit
  timestamps but no full text revision history. Event/recipient deduplication
  does not provide an HTTP POST idempotency key. Hidden notifications can
  reappear after access restoration with prior read state preserved. Atomic
  notification insert failure intentionally rolls back business state/audit.
- **AI readiness:** Task/Workspace, Review feedback, Comment and authorized
  Deliverable/revision sources are available for a future Feedback Analyzer.
  Precise Comment revision attribution, full edit history, suggestion acceptance
  semantics and retention remain future design gaps. Human confirmation must
  precede corrective Task creation; retained deleted bodies are not AI-readable
  by default and future retrieval must honor authorization/tombstone redaction.
  No LLM/Suggestions table/AI writer here.
- **Gate:** implementation and the approved HT-DB-P1-11 development rollout
  are complete. Do not reapply either migration or start Project/AI/another
  task automatically. Stop at Owner review.

### HT-TASK-P2-05 - Task Hierarchy, Deadline & Priority Foundation — IMPLEMENTATION COMPLETE

The separate Owner-authorized HT-DB-P1-10 has applied and verified the existing
tasks.0003 on approved development; current full regression is 341/341 PASS
(170.987s) with actual launcher/Python exit codes verified.
The implementation evidence below is historical, including its original
unapplied-development state and wrapper exit-code limitation.

- **Authorized scope:** Task/Subtask foundation; Project architecture review
  only. The prior proposed bundled HT-PROJ-P2-05 does not authorize Project.
- **Source:** nullable protected `Task.parent`, self-parent database CHECK,
  same-Workspace/cycle/depth validation and subtree move validation. Root depth
  is 0, maximum depth is 3; hierarchy mutations reuse the Profile/Workspace
  locks, scoped parent resolution, manager capability and atomic audit.
- **Workflow:** each node keeps its own assignee, Deliverable, Review and
  status. Parent completion may coexist with unfinished children; no upward
  or downward status, priority, assignment or deadline propagation occurs.
- **Deadline/priority:** reuse existing fields, nullable aware deadline and
  LOW/MEDIUM/HIGH/URGENT (default MEDIUM), manager-only mutations, safe
  datetime validation. No scheduler, notification, AI writer or duration field.
- **API:** additive `parent_id` on Task reads/create/update; read-only
  paginated direct-children route; flat list retains all Tasks by default,
  with optional root/parent/status/priority/deadline filtering and bounded
  ordering. Existing nested Task and review endpoints remain canonical.
- **Schema:** only additive `tasks.0003_task_hierarchy`; no guessed backfill,
  no Project migration, existing Tasks remain roots. Initially tested only on
  isolated PostgreSQL, later applied to approved development by HT-DB-P1-10;
  production and other persistent targets remain unauthorized.
- **Historical implementation evidence:** API42/42 (4.990s), hierarchy/workflow43/43 (4.770s),
  migration2/2 (1.465s) PASS through the shared harness. Required dependency,
  system, model-drift, graph/history/full-chain checks pass. Workspace/RBAC
  122/122 (60.495s) and full PostgreSQL341/341 (174.058s) PASS. Django `OK`
  and owned-DB cleanup are verified in logs; no unretained child exit code is
  claimed. Final read-only development remains unmigrated for this feature:
  32 migration records, 3 Users/2 Sessions, zero verified/token/business rows,
  no parent column; no disposable test resources remain.
- **Project review:** A now is recommended; literal Workspace-owned B
  conflicts with the accepted cross-month Project boundary. Optional future
  B′ retains Profile/Client ownership and Task.workspace. Owner decision and
  separately scoped implementation approval are required.
- **Gate:** the separate controlled rollout is now complete as HT-DB-P1-10.
  Stop at Owner review; Project scope remains a separate Owner decision.
  No further tasks.0003 apply or automatic next-task implementation.

### HT-DATA-P2-01 - Chốt tenancy và schema gaps — COMPLETE / ACCEPTED

- **Mục tiêu:** quyết định Profile/Workspace ownership, public link scope và retention trước migration mới.
- **Phạm vi:** ADR/schema design; không tự động sửa migration trong bước quyết định.
- **Ảnh hưởng:** Client, ShareLink, Invoice, AuditLog, invitation và Profile.
- **Dependencies:** audit source/reference/documentation hoàn tất; 11 nhóm quyết định được owner phê duyệt ngày 2026-10-16.
- **Acceptance criteria:** mỗi business object có một ownership path; delete policy và backfill plan rõ; migration mới không sửa `0001_initial`.
- **Kiểm thử:** design được đối chiếu với source/model/migration và outsource; implementation và migration rehearsal thuộc task foundation riêng bên dưới.
- **Rủi ro:** quyết định sai có thể gây migration dữ liệu lớn hoặc lộ cross-tenant.
- **Quyết định:** Profile là tenant root; Workspace là scope vận hành theo tháng; User là identity global; Profile membership và Workspace membership tách lớp; Client/Project thuộc Profile; Invoice thuộc Workspace và Client cùng Profile; external Client/Guest dùng principal tách biệt.
- **Kết quả:** audit/ADR, ownership matrix, isolation invariants và kế hoạch migration/backfill hoàn tất; owner phê duyệt 11 nhóm quyết định ngày 2026-10-16. Chi tiết billing, link capabilities/default expiry, retention duration và Task/Review/payroll vẫn được defer đúng phạm vi.

### PROFILE/WORKSPACE SCHEMA FOUNDATION — COMPLETE

- **Mục tiêu:** hiện thực phần tenant foundation nhỏ nhất mà không mở Workspace API hay RBAC.
- **Phạm vi implemented in source:** `Profile`, `ProfileMembership`; Profile roles `OWNER/ADMIN/MEMBER`; partial unique active/check/index membership constraints; nullable transitional `Workspace.profile`; protected `Workspace.owner`; one-way tenant mapping guard including stale legacy-save locking; transactional Profile-owner service; audited direct Workspace add cho active Profile member; model persistence validators; additive migration `workspace/0002_profile_workspace_foundation.py`; model/migration tests.
- **Dữ liệu:** read-only inventory development PostgreSQL có 0 business rows và 3 User rows. Không tạo tenant mapping giả định.
- **Migration state:** `0002` đã được kiểm chứng trên disposable PostgreSQL test databases và được áp dụng có kiểm soát trên development ngày 2026-10-19 sau inventory, backup và restore rehearsal; chưa có authorization cho môi trường khác.
- **Verification:** rerun 2026-10-17; targeted `apps.workspace` 32/32 PASS; full PostgreSQL suite 61/61 PASS, gồm Authentication/API regressions; `pip check`, `manage.py check` và `makemigrations --check --dry-run` PASS.
- **Không thuộc task:** Invitation/API, Project/Client/Finance migrations, soft delete, full RBAC/query scoping, public-link flows, detailed Task/Review workflow hoặc frontend.
- **Review gate:** implementation/verification và controlled development apply
  qua HT-DB-P1-05 đã hoàn tất. Authorization này không mở Workspace write,
  membership, Invitation hoặc rollout sang môi trường khác.

### HT-WORK-P2-02 — COMPLETE — DEVELOPMENT ROLLOUT VERIFIED

- **Mục tiêu:** mở write surface nhỏ nhất cho Workspace và direct membership
  management sau tenancy/access foundation, không kéo theo Invitation hoặc
  business domain khác.
- **Đã implement trong source:** `POST` nested Workspace collection với
  canonical first-of-month `period`; `PATCH` Workspace detail cho
  `name`/`description`; Profile và Workspace archive/restore; `GET`/`POST`
  nested member collection; `PATCH` role; và `DELETE` member detail dưới dạng
  soft revoke. Strict input không cho mass assignment/re-parent; response
  member không có User PII.
- **Quyền:** Profile Owner/Admin tạo và sửa Workspace, quản lý membership cùng
  Profile; Workspace Admin chỉ sửa metadata Workspace được phân công và quản lý
  Editor/Viewer. Editor/Viewer bị deny; legacy Workspace `OWNER` fail closed.
- **Lifecycle/access:** Profile Owner archive/restore Profile; Profile
  Owner/Admin archive/restore Workspace. Archived tenant/workspace records vẫn
  đọc được trong tenant scope nhưng ordinary metadata, child và membership
  writes bị chặn. Không expose hard delete cho Profile/Workspace.
- **Membership history:** revoke đặt `WorkspaceMember.is_active=False`, mất
  effective access ngay và giữ row lịch sử; eligible re-add tái kích hoạt đúng
  row đó. Profile Owner/Admin và Workspace Admin tiếp tục bị giới hạn bởi role
  ceilings đã duyệt.
- **Service boundary:** resolve tenant trước target, revalidate dưới lock,
  transaction + AuditLog atomic; duplicate active member hoặc monthly period
  map `409`, invalid input `400`, thiếu action capability `403`, unknown/
  wrong-parent/cross-tenant `404`.
- **Schema source:** additive
  `workspace.0003_workspace_lifecycle_and_period` thêm lifecycle status,
  monthly period constraints/indexes và member active state. Uniqueness
  `(profile, period)` áp dụng cả Workspace archived; legacy `NULL` period được
  giữ để rollout an toàn, còn supported create bắt buộc first-of-month.
- **Late-revocation hardening:** roster selector gắn authority hiện tại của
  actor vào SQL và chỉ trả assignment có active same-Profile membership; revoke
  role sau permission check nhưng trước lazy evaluation sẽ fail closed.
- **Kiểm thử implementation:** `pip check`, Django check và
  `makemigrations --check --dry-run` PASS; Workspace PostgreSQL 140/140 và full
  PostgreSQL 169/169 PASS. Rehearsal migration `0002 -> 0003` trên PostgreSQL cô
  lập bảo toàn Task/Deliverable/Review.
- **Development evidence:** `HT-DB-P1-06` ngày 2026-10-20 đã backup/rehearse và
  apply `workspace.0003` lên local loopback Compose PostgreSQL 16.14. Sau apply
  có 28 migration rows, 3 active Users, 2 sessions và zero checked business
  rows; columns/constraints/indexes mới hợp lệ, không guessed mapping hay
  schema/data anomaly. Current direct smoke và full PostgreSQL 169/169 PASS;
  production không được truy cập.
- **Dependencies đã đạt:** `HT-RBAC-DESIGN-P0-01`, `HT-RBAC-P1-03`,
  `HT-API-P1-04`, và controlled development rollout `HT-DB-P1-05`.
- **Review gate:** development rollout đã hoàn tất qua `HT-DB-P1-06`; dừng tại
  Owner review. Không tự mở feature mới, Invitation, Profile creation,
  Client/Project/Task/Finance, Review workflow hay frontend.

### HT-TASK-P2-03 - Task Management & Internal Approval Workflow — COMPLETE — DEVELOPMENT ROLLOUT VERIFIED

- **Mục tiêu:** hiện thực workflow backend từ Task assignment đến Deliverable
  và internal Review mà không kéo theo Client approval, Payroll/Payment,
  Marketplace, media pipeline hoặc Comments API.
- **Phạm vi đã implement trong source:** Task create/read/update/assign/start;
  Deliverable history/list/submit; approve/request changes; scoped DRF
  permissions; locked transactional services; audit; constraints/indexes;
  additive `tasks.0002` và `reviews.0002`; tests.
- **Workflow:** `PENDING -> ASSIGNED -> WORKING -> REVIEW`, sau đó
  `COMPLETED` chỉ khi latest submitted Deliverable được internal approve, hoặc
  trở lại `WORKING` khi request changes để revise/resubmit. Không có arbitrary
  status API; `CANCELLED` chưa có public transition.
- **RBAC:** Profile Owner/Admin và Workspace Admin manage/review trong active
  scope; active Profile `MEMBER` + Workspace `MEMBER` (Editor) chỉ start/submit
  khi là current active assignee; self-review bị cấm. Mọi effective Workspace
  reader có thể đọc Task và Deliverable history trong Workspace được cấp.
- **Security/API boundary:** SessionAuthentication + CSRF + deny-by-default;
  strict input; no User PII; nested tenant-scoped lookup; generic `404` cho
  malformed/wrong-parent/cross-tenant; không PUT/DELETE/Task status endpoint.
- **Schema/backfill:** legacy assignment được đặt inactive và legacy Deliverable
  revision để `NULL`; không đoán current assignee hay revision. Trước rollout
  phải inventory invalid enum, duplicate Review/Deliverable, assignment legacy,
  backup và review exact plan.
- **Verification:** dependency/system/migration-drift checks PASS; targeted
  service/API/migration PostgreSQL **33/33 PASS** trong 7.673s; existing
  Authentication/API/Workspace regressions **169/169 PASS** trong 87.783s; và
  final full PostgreSQL **202/202 PASS** trong 92.343s. Test databases đều được
  hủy; independent final code review PASS.
- **Development rollout:** `HT-DB-P1-07` đã inventory/backup/rehearse và apply
  explicit `tasks.0002` rồi `reviews.0002` trên đúng local development target.
  Post-check có 30 migrations, schema objects validated/valid, inventory không
  đổi, direct fixture-free smoke PASS và current full PostgreSQL 202/202 PASS.
  Mọi target khác, đặc biệt production, vẫn cần authorization và controlled
  rollout độc lập.
- **Remaining product boundaries:** Task soft delete/retention, Client approval,
  actual file upload/storage, comments, payroll pricing/eligibility/trigger,
  and external review remain separate tasks. Internal approval không tạo
  Payroll/Payment hoặc tính tiền.

### HT-DB-P1-07 - Controlled Task & Review Development Migration — COMPLETE / OWNER REVIEW GATE

- **Mục tiêu:** rollout an toàn hai additive migration workflow đã review lên
  development sau target verification, inventory, backup và restore rehearsal.
- **Target:** local Docker Desktop/Compose PostgreSQL 16.14
  `hustlytasker_db`, loopback-only, volume `docker_postgres_data`; không truy
  cập production.
- **Preflight/backup:** baseline 28 migrations, 3 active Users, 2 sessions,
  zero checked business/workflow rows; schema/history và integrity checks sạch.
  Backup custom-format 75,502 bytes có matching SHA-256, readable 192-line TOC
  và full archive read; isolated restore/apply rehearsal PASS và đã cleanup.
- **Apply:** explicit `tasks.0002` lúc 2026-10-20 23:35:36 UTC, intermediate
  gate PASS; explicit `reviews.0002` lúc 23:36:12 UTC. Post-state có 30
  migrations, expected columns/constraints/indexes/FKs hợp lệ, counts không đổi
  và zero integrity/duplicate/orphan anomaly.
- **Verification:** fixture-free development smoke PASS không `500`; Task
  33/33, Auth/API 29/29, Workspace 140/140 và full PostgreSQL 202/202 PASS;
  dependency/system/migration consistency checks PASS; temporary resources đã
  cleanup.
- **Boundary/review gate:** successful authenticated business mutations được
  verify trên isolated test DB, không tạo fixture trên persistent development.
  Dừng tại Owner review; Owner phải chọn và authorize task roadmap kế tiếp.
  Không tự mở module mới hoặc rollout sang môi trường khác.

### HT-INV-P2-04 - Profile Invitation & Membership Onboarding — COMPLETE — DEVELOPMENT ROLLOUT VERIFIED

- **Mục tiêu:** hiện thực hóa consent-based Profile onboarding mà không thay
  Authentication, tự cấp Workspace access, hoặc mở domain lân cận.
- **Schema:** `ProfileInvitation` trong Workspace app và additive
  `workspace.0004_profileinvitation`; digest-only credential, TTL 7 ngày,
  lifecycle/delivery/terminal metadata, resend lineage, checks, partial unique
  constraints và indexes; không backfill hoặc đoán mapping.
- **Lifecycle/services:** create, revoke, resend/rotate, accept, decline và
  expiry chạy transaction/locking; revalidate inviter; tạo hoặc reactivate duy
  nhất membership history tương thích; soft-revoke stale Workspace access khi
  rejoin; audit atomic; archived Profile và ambiguous identity fail closed.
- **Identity/security:** recipient phải authenticated, active, có current email
  normalize khớp duy nhất và credential đã được mail backend chấp nhận. Đây là
  proof theo từng invitation, không phải global email verification. Token chỉ
  lưu SHA-256 digest, không xuất hiện trong API/AuditLog/documentation.
- **API/RBAC:** Owner mời/quản lý `ADMIN` hoặc `MEMBER`; Admin chỉ `MEMBER`;
  không `OWNER`, không Workspace-role escalation. Có manager
  list/create/detail/revoke/resend và recipient accept/decline; giữ
  SessionAuthentication, CSRF, strict input, no-cache, IDOR-safe scoping. Không
  có anonymous preview hoặc recipient inbox.
- **Delivery/abuse:** `transaction.on_commit`, trạng thái
  `QUEUED`/`SENT`/`FAILED`, resend sau failure luôn rotate token; durable
  PostgreSQL issuance ceilings cộng cache throttles. Default cache vẫn
  process-local cho multi-worker và **REAL EMAIL DELIVERY NOT VERIFIED**.
- **Verification:** `pip check`, system check và migration drift PASS;
  Invitation 39/39, Auth/API 29/29, Workspace/RBAC/Task/Review 173/173, full
  PostgreSQL 241/241 PASS. Test databases bị hủy.
- **Development rollout:** Owner đã mở `HT-DB-P1-08`; fresh backup và restore
  rehearsal đạt, rồi `workspace.0004` được apply đúng development lúc
  2026-10-23 05:09:39.628419 UTC. Post-state có 31 migrations, bảng Invitation
  trống, expected constraints/FKs/indexes hợp lệ và inventory không đổi.
  Fixture-free smoke đạt; authenticated success/mutation không chạy trên
  development trống. Current isolated Invitation 39/39, Auth/API 29/29,
  Workspace/RBAC/Task/Review 173/173 và full PostgreSQL 241/241 đều PASS.
- **Review gate:** development rollout đã được xác minh qua `HT-DB-P1-08`.
  Dừng Owner review; không tự mở feature kế tiếp hoặc rollout sang target khác.

### HT-DB-P1-08 - Controlled Invitation Development Migration & Verification — COMPLETE / OWNER REVIEW GATE

- **Mục tiêu:** rollout an toàn additive `workspace.0004_profileinvitation`
  lên development sau inventory, fresh backup, restore rehearsal và exact plan
  review; không thay đổi production hoặc feature contract.
- **Preflight/backup:** baseline 30 migrations, 3 Users, 2 sessions, zero
  checked business rows và table absent. Backup custom-format Git-ignored
  78,758 bytes có SHA-256 matching, readable 198-line TOC và full archive read.
- **Rehearsal/apply:** isolated restore/apply/schema check PASS và rehearsal DB
  đã xóa. Exact 0004 apply trên development hoàn tất lúc
  2026-10-23 05:09:39.628419 UTC; post-state 31 migrations, empty 22-column
  table, 7 validated CHECKs, 7 validated FKs, 2 partial unique constraints và
  16 valid/ready indexes; counts không đổi.
- **Direct smoke:** health/CSRF/anonymous denial đạt, không 500 và không thay
  đổi dữ liệu. Successful authenticated Invitation flows **NOT TESTED ON
  PERSISTENT DEVELOPMENT** vì không có fixture/session hợp lệ.
- **Regression:** Invitation 39/39 (62.528s), Auth/API 29/29 (7.475s),
  Workspace/RBAC/Task/Review 173/173 (97.378s), và full PostgreSQL 241/241
  (167.960s) PASS trên isolated Django test databases; từng test DB đã bị hủy
  và full run báo system check 0 issues.
- **Cleanup:** không còn test/rehearsal database; container temp archive và
  runner `htp_p108_runner` đã xóa. Host backup giữ nguyên, Git-ignored và
  hash/size không đổi. Development PostgreSQL vốn đang chạy khi task bắt đầu và
  được giữ chạy có chủ ý.
- **Review gate:** dừng để Owner review/chọn task tiếp theo. **REAL EMAIL
  DELIVERY NOT VERIFIED** và process-local throttle limitation vẫn còn.

HT-COM-P2-06 now authorizes only the bounded in-app Notification foundation
above. Review/Guest/Client Portal, CRM/Finance/Payroll, broader automation and
frontend business screens remain separately scheduled by approved scope and
dependencies. HT-FE-P3-01 below separately authorizes the web foundation only.

## P3 - Quality, delivery và mở rộng

### HT-FE-P3-01 - Frontend Architecture, Authentication & UI Foundation — IMPLEMENTATION COMPLETE / OWNER REVIEW GATE

- **Scope:** a single strict TypeScript React SPA, shared design system/components,
  responsive shell/routes, SessionAuthentication/CSRF and read-only tenant pages.
- **Source:** frontend app/API/auth/layout/pages/tests, documented design master,
  and separate isolated integration helpers; existing backend files are preserved.
- **Current evidence:** strict typecheck, Biome lint24 files, build6.67s and
  mocked API47/primitive15/AuthProvider16/App18 (96/96 total,8.60s) PASS.
  Real isolated Django/PostgreSQL/Chrome6/6 PASS40.7s, actual launcher/Playwright/
  backend exits0 and owned cleanup PASS. Responsive/keyboard/native-dialog and
  axe0-violation checks PASS;13 screenshots/visual PNG review retained.
- **Safety/limits:** development inventory and143 protected assets unchanged;
  backend415 baseline is historical, not rerun. No authenticated persistent test,
  interactive manual browser verification or production deployment claim.
- **Gate:** stop for Owner review. No Task/Review write UI, Project/AI, production
  action or persistent database mutation is included; no blocker remains.

### HT-FE-P3-02 - Workspace & Task Management UI — IMPLEMENTATION COMPLETE / OWNER REVIEW GATE

- **Authorized scope/source:** existing Workspace create/edit/archive/restore
  APIs and Task list/detail/create/edit/assignment, Subtask navigation/create,
  existing deadline/priority and paginated server filters. Shared design master,
  native accessible dialogs, strict forms and Session/CSRF client are retained.
- **Authority:** fail-closed current-scope capability hints from OPTIONS POST
  metadata plus archive state; every write is still server-authorized. The
  assignment chooser now consumes server labels/is_assignable while submitting
  ProfileMembership ID; server Profile eligibility remains final.
- **API extension:** Owner approved HT-API-FE-P3-02A below. Task.can_start now
  derives the correct actor/assignee and current capability server-side; the UI
  uses it without guessing ID equivalence. CANCELLED remains a legacy display
  status with no cancellation action. No business rule or schema change.
- **Verification:** current frontend224/224 (10.20s), typecheck/lint36/build6.42s,
  targeted backend91/91 (8.358s), full PostgreSQL448/448 (199.251s), real
  work-browser7/7 and foundation6/6 (36.3s) PASS. Actual exits0 and cleanup
  verify. Prior415/201/7/6 counts remain clearly historical.
  The integration runner selects foundation/work-management in separate fresh
  owned databases/runtimes and preserves the existing login throttle.
- **Gate:** no persistent development mutation/migration, Project, AI, Review UI,
  Comments/Notifications UI or automatic next task. Both API gaps and accepted
  UI criteria pass; this completed gate predates the separate FE03 authorization.

### HT-API-FE-P3-02A - Task Identity, Assignment Roster & Start Capability — COMPLETE / OWNER REVIEW GATE

- **Scope:** additive read-only Task.can_start and manager-roster display_label/
  is_assignable, existing Start action/assignment selector integration only.
- **Security:** request/context-scoped User-assignment comparison, existing active
  Editor/state checks and locked mutation revalidation; no arbitrary client actor
  ID, email matching, new role or staff override. Full-name/safe-code roster labels
  expose neither email nor global User ID. Existing visibility/pagination retained.
- **Evidence:** targeted PostgreSQL91/91 (8.358s), full PostgreSQL448/448
  (199.251s), frontend targeted107/full224 (10.20s), typecheck/lint36/build6.42s,
  real work-browser7/7 and foundation6/6 (36.3s) PASS. Actual exits0 and owned
  cleanup verify; fresh development35/3/2/0 and135 protected hashes unchanged.
- **Gate:** no models/migrations/persistent-development mutations. Both gaps and
  FE02 acceptance criteria pass; this completed gate predates FE03 authorization.

### HT-FE-P3-03 - Deliverable, Review, Comment & Notification UI — IMPLEMENTATION COMPLETE

- **Scope/source:** existing Task Detail collaboration sections, paginated
  Deliverable/revision/Review reads, Comment creation/scoped author actions and
  manager moderation; personal Notification preview/feed/count/mark-read route.
- **Security:** User/tenant/Task query keys, Session/CSRF transport, safe external
  Deliverable URLs and internal Notification targets; server-confirmed writes,
  redacted comment tombstones, no optimistic review completion or new permission.
- **Gap resolution:** the separately approved HT-API-FE-P3-03A adds request-bound
  Submit, per-Deliverable Review and per-Comment edit/delete hints. Frontend now
  uses server capabilities for actual Submit/Approve/Request Changes forms and
  existing-author controls after reload. Backend service authority is unchanged.
- **Current verification:** frontend356/356 PASS41.49s, typecheck/lint46/build6.69s
  PASS, targeted95/95 PASS13.020s and full isolated PostgreSQL485/485 PASS231.054s.
  Real React collaboration7/7, Workspace/Task/Start7/7 and Auth/CSRF/tenant6/6 PASS;
  actual launcher/Python/Playwright/backend exits0 and owned cleanup verified.
  Four-size axe0/keyboard/focus/overflow and new-form visual review pass. Older
  baselines above remain historical; no API-only mutation is claimed as UI E2E.
- **Gate:** all accepted FE03 criteria pass, then stop at OWNER REVIEW GATE.
  No persistent development writes/schema changes or automatic Project/AI/
  frontend-domain expansion. No remaining implementation blocker.

### HT-API-FE-P3-03A - Collaboration Mutation Capabilities — COMPLETE / OWNER REVIEW GATE

- **Approved scope:** five additive read-only capability booleans on existing
  Task/Deliverable/Comment responses, matching live request/tenant/identity and
  existing mutation-service rules; no endpoint, role, model or migration added.
- **Implementation:** serializer context and bounded annotations/prefetch,
  strict frontend contracts, native Submit/Approve/Request Changes forms and
  server-proven existing-comment actions. Locked mutation services, Session/CSRF,
  tenant isolation, atomic Audit/Notification behavior and workflow are preserved.
- **Evidence:** targeted95/95, full PostgreSQL485/485, frontend356/356/typecheck/
  lint46/build and real browser7/7/6 PASS as recorded above. Actual exits0 and
  owned cleanup;137 protected hashes/development35-3-2-0 unchanged.
- **Next safe step:** Owner reviews the completed extension and FE03 before
  separately approving another task. No automatic migration/development fixture
  or next-task implementation; Project remains PENDING OWNER DECISION.

### HT-FE-P3-04 - Frontend MVP Completion, End-to-End Acceptance & Local Development Setup — COMPLETE / OWNER REVIEW GATE

- **Owner-approved scope:** account lifecycle and existing Workspace/Task/Review/
  Comment/Notification MVP. Invitation UI, Profile Creation, membership candidate
  API and remaining onboarding/management stay outside this task pending separate
  review, while remaining in the product requirements.
- **Source:** existing-API register/recovery/own-verification UI, safe CSRF/static
  error handling, cohesive real UI acceptance/account-security specs, isolated
  locmem mailbox bridge and PowerShell local loader. No new application backend,
  schema/migration, auth architecture, role or business transition.
- **Current evidence:**13 launcher guards, validation/Django check and READ ONLY
  PostgreSQL connection pass; local configuration blocker resolved with exact
  Owner-provided values in ignored .env. Development35/3/2/0/pending migrations0
  and144 protected source assets are preserved. Final-source frontend395/395
  PASS15.94s/typecheck/lint52/build6.65s exits0; five real browser suites22/22
  PASS, actual native/Playwright/backend exits0 and owned cleanup verified.
  Current axe0/focus/keyboard/responsive and safe representative PNG review pass.
  Local Django/Vite non-mutating smoke PASS (orchestrator0, intentional child
  stops-1); AUTOMATED VERIFIED / MANUAL OWNER CHECK PENDING.
- **Gate:** implementation/current verification/docs complete, no bounded-MVP
  blocker, then STOP at OWNER REVIEW. Manual Owner/real email/remote CI/production
  remain unverified. Project remains PENDING OWNER DECISION. AI readiness is
  design only; no AI, onboarding or another task starts automatically.

### First-time onboarding follow-up — Owner-approved HT-FE-P3-05

Create Profile & First-Time User Onboarding is **IMPLEMENTATION COMPLETE —
OWNER REVIEW GATE**. It adds only name-only Profile bootstrap and React
selection→existing Workspace creation. No schema/AI expansion; targeted isolated
backend40/40/full662, frontend426 and all six browser suites25/25 passed, with
final development/schema/AI preservation verified in HANDOVER. This task ID is
not the AI UI proposal formerly suggested at the historical R3 checkpoint.

### Phase4 AI tasks — limited fixture slice authorized; later gates retained

| Task | Status | Proposed deliverable / gate |
|---|---|---|
| HT-AI-P4-01 — Architecture & Provider Design | DESIGN COMPLETE — REMAINING DECISIONS PENDING | Architecture is the design baseline, not blanket approval of AI-D01–AI-D10 |
| HT-AI-P4-02A — Contracts, Fixture Adapter & Persistence Review | IMPLEMENTATION COMPLETE — HISTORICAL BASELINE | Stateless DTOs/validators/provider port/fixture/service boundary; historical AI77/full562 passed and are not current02B results |
| HT-AI-P4-02B — Fixture Generator Backend & Durable Confirmation | IMPLEMENTATION COMPLETE; DEVELOPMENT SCHEMA APPLIED VIA R3 / OWNER REVIEW | 3 routes/2 models/ai.0001; implementation-stage AI158/Task-RBAC378/full643 results remain historical; R3 applied exact ai.0001 on development without feature enablement |
| HT-AI-P4-02B-R1 — Development Migration Readiness, Backup & Restore Rehearsal | MIGRATION READINESS VERIFIED — OWNER REVIEW / DEVELOPMENT APPLY NOT AUTHORIZED | 2026-10-28 backup/restore, exact isolated ai.0001, preservation and 72/158 PASS; exits/cleanup verified. Resume 2026-10-29 rechecked artifacts/state without rerunning tests; newer User/Session fingerprints require fresh rollout backup. Full643 remains historical |
| HT-AI-P4-02B-R2 — Controlled Development Migration Rollout, Pre-execution Gate | READY FOR DEVELOPMENT MIGRATION EXECUTION — HISTORICAL R2 GATE | New snapshot backup/restore and exact read-only plan verified; no migration applied during R2. Its separate-approval gate was satisfied by the later R3 request and fresh safety checks; current development apply is recorded below |
| HT-AI-P4-02B-R3 — Controlled Development Migration Execution | DEVELOPMENT MIGRATION SUCCESS — OWNER REVIEW GATE | Exact ai.0001 applied once/exit0;36 migrations, valid AI schema, original rows preserved; current checks/8 HTTP GET smoke pass; feature remains disabled |
| HT-AI-P4-02 — Smart Task Generator | PARTIAL OVERALL — FIXTURE BACKEND/DEVELOPMENT SCHEMA/REACT UI COMPLETE | Live provider/private-data/budget integration remains unimplemented and separately gated; FE05 is onboarding |
| HT-AI-P4-02C — Generator preview/edit/confirm UI | IMPLEMENTATION COMPLETE — OWNER REVIEW GATE | Scoped availability/optional synthetic brief/local edits/explicit atomic confirmation/recovery verified; backend676/frontend537/browser30 pass, actual exits0/cleanup and development preservation verified; fixed output, no persistent flag change |
| HT-AI-P4-03 — Feedback Analyzer | PARTIAL OVERALL — STATELESS FIXTURE BACKEND/REACT COMPLETE | Current stateless fixture integration and preservation verified; live/private-data, durable history and apply-suggestions remain separately gated |
| HT-AI-P4-03A — Domain/security and fixture backend | DESIGN AND FIXTURE BACKEND COMPLETE — HISTORICAL VERIFIED BASELINE | Existing source selection/tenant predicates, stateless POST and typed synthetic response; historical AI215/full719 are not new P4-03C results |
| HT-AI-P4-03B — Durable Analyzer persistence | NOT REQUIRED FOR CURRENT STATELESS MVP; NOT IMPLEMENTED | Any later history/retention/sharing/idempotency/schema work needs separate review; no persistence is implied by React integration |
| HT-AI-P4-03C — Feedback Analyzer React integration | IMPLEMENTATION COMPLETE — OWNER REVIEW GATE | Frontend675/675, real isolated browser36/36, AI215/215 and quality exit0; Task Detail source selection/focus/citations, no domain writes; final29-table preservation/source stability/cleanup verified, manual Owner acceptance pending |
| HT-AI-P4-04A — Live AI readiness / secure provider foundation | DESIGN READY / PROVIDER IMPLEMENTATION BLOCKED — OWNER REVIEW GATE |15-question source audit, privacy/contract/cost proposal; no approved provider/model so no speculative adapter. Fresh AI215/21516.523s, actual exits0;245 source files and current29-table development fingerprints unchanged;4 Users preserved |
| HT-AI-P4-04B — OpenAI provider adapter | OFFLINE OPENAI ADAPTER COMPLETE — OWNER REVIEW GATE |Default-off gpt-5.4-mini Responses/strict JSON through fake transport only; new55/finalAI270 PASS, actual exits0/cleanup; all245 originals and development preserved. Live provenance/shared dispatch/privacy/schema gates pending |
| HT-AI-P4-04C — Durable provenance, shared dispatch & budget safety | OFFLINE GOVERNANCE IMPLEMENTATION READY / DEVELOPMENT MIGRATION PENDING — OWNER REVIEW GATE | Three additive metadata models/0002, one committed pretransport claim and shared lifetime limits; focused52/full826 PASS, actual exits0/cleanup, exact development preservation; no live wiring or development apply |
| HT-FE-STABILITY-01 — UI flicker and Task-create dismissal | IMPLEMENTATION COMPLETE — OWNER REVIEW GATE | Reproduced auth-check remount fixed with stable same-user subtree and explicit authority refresh; frontend689/browser21 and type/lint/build exit0, scope/session security and development/source preservation verified; manual Owner review pending |
| HT-AI-P4-04 — AI Acceptance & Cost/Security Hardening | PARTIAL — OFFLINE SLICES VERIFIED, LIVE ACCEPTANCE PENDING |04A design,04B offline adapter and04C durable governance are verified within their approved scopes; future live E2E/provider/billing/data hardening needs separate approval |

The bounded 02B proposal/operation schema review is recorded in
AI02B_SCHEMA_REVIEW.md. Further additive AI/usage schema still needs review before
migrations. R3 already applied exact ai.0001 on development; FE05 runs the
migration chain only on isolated test PostgreSQL and performs no further
development migration. Do not reapply ai.0001 or infer a new rollout approval.
Live provider smoke requires separate Owner approval with an explicit data/cost
limit, even after an adapter is implemented. No task above starts automatically;
no automatic paid-provider fallback, Project module or estimated-duration field.

### Future work — separate approval gates

- OpenAPI/schema publishing sau khi API contract ổn định.
- Backend CI baseline được triển khai qua HT-TEST-P1-01; remote GitHub run
  chưa được xác minh. Deployment/monitoring vẫn là task riêng.
- Backend container/deployment hardening, logging/monitoring và backup strategy.
- Frontend foundation is now separately authorized by HT-FE-P3-01 and uses the
  existing React SPA/API contract; later business UI and deployment retain their
  own review gates. No Next.js/Prisma backend is introduced.
