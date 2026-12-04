---

# HT-AI-MVP — Video schema and implementation authorization

On 2026-11-28 Owner approved `ai.0005_video_analysis`, scoped structured
result persistence, 24-hour access expiry, explicit payload scrub, and up to
three synthetic-image requests followed by at most one text synthesis subject
to existing quotas. This approval covers implementation and isolated tests.
Development migration, live video acceptance and automatic scheduling remain
separate gates. Owner authorized clearing the value in tracked `.env.example`.
See [video implementation](AI_MVP.md#video-reference-implementation-and-owner-acceptance-2026-11-28).

---

# HT-AI-MVP — Groq Free integration authorization

On 2026-11-27 the Owner approved the Groq provider wiring and the narrow schema
change that permits `GROQ_LIVE` in three governance CHECKs. Groq Free with
`openai/gpt-oss-120b` is the default live provider at a zero USD allocation.
OpenAI stays an explicit choice with its own key and budget. Reported usage
and published-rate estimates stay separate from verified billed cost.

Owner separately authorized development rollout of only AI 0004. The rollout
completed after verified backup and restore. The two synthetic live requests
still require separate approval.
The controlled Django path permits one durable slot per feature and uses the
fixed synthetic manifest. See [AI_MVP](AI_MVP.md#groq-free-provider-integration).

---

# HT-TRASH-V1 — conditional purge Owner decision and resume boundary

## Current Owner decision — manual and automatic retention — 2026-12-03

The Owner removed the manual minimum age. A confirmed purge may run at any time
after explicit soft deletion by the authorized scope. Restore is available within
30 days to an authorized actor. Automatic purge may start after 720 hours and
still respects separately deleted children's deadlines. Existing dependency,
history, audit and original-file protections apply to both paths. Manual
development activation stands. The Owner subsequently approved automatic
purge registration on development after a fresh zero-due preview.
Production activation still requires a separate approval.
[Trash design](TRASH_V1_DESIGN.md)

## Subsequent Owner authorization — controlled development schema only

Date: 2026-11-20.

**HT-TRASH-V1 — DEVELOPMENT MIGRATION COMPLETE — PENDING OWNER MANUAL ACCEPTANCE.**

Owner separately authorized only workspace.0006_soft_delete then
tasks.0006_soft_delete after fresh protected backup, actual restore/rehearsal,
exact-target checks and preservation gates. Both are now APPLIED development;
history is 43, AI0002 remains UNAPPLIED and original data is preserved. This
supersedes only the earlier development-migration pending label. No permission,
retention or workflow policy changes; purge/scheduler enablement, live AI/email
and deployment are not approved. See [rollout evidence](TRASH_V1_ROLLOUT.md).

## Historical implementation authorization and retention decision

Date:2026-11-20. **OWNER APPROVED — scoped implementation; isolated verification complete.**

**HT-TRASH-V1 — IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION AND PURGE APPROVAL.**
The Owner selected conditional V1 purge and explicitly rejected adding a financial
ledger in this task. The resume attachment `7a79508c-1f5c-4201-8dfa-4d67d967a85b`
confirms that30days is evaluation eligibility, not unconditional physical deletion.
Restore is within30days with current authority and an available parent. Separate
child deletion and revoked membership/assignment are not revived.

Any remaining Review, completed/financial history, Invitation within existing
12-calendar-month terminal retention and unresolved references must block purge.
Do not remove important history to satisfy FK constraints. Existing AuditLogs can
survive because their resource IDs are scalar; keep them and append metadata-only
purge proof. Audit/FK links that cannot be handled safely remain blockers. Global
User/accounts, other tenants and unscoped Client/Finance data are not purge targets.

Implementation decisions: separate deleted_at/deleted_by/purge_after metadata;
exact720-hour deadline; no default-manager filtering; explicit effective-deletion
access checks; Owner-only manual purge; default-false purge flag; conditional
command and disabled scheduler export. These do not grant migration, real-data
purge, schedule enable, `.env`/backup changes or deployment.

The latest resume additionally permits AI0002 only in disposable PostgreSQL
regression if needed. This replaces the earlier test-only prohibition while
keeping development AI migration forbidden. No live AI provider is authorized.
See [design and full model-impact matrix](TRASH_V1_DESIGN.md) and
[HANDOVER](HANDOVER.md). Tests verify the scoped implementation; development
migration, real-data purge and scheduler enablement still require separate Owner
approval. No SRS/HLD Word document is silently changed.

# HT-ORG-INVITATION-V2 — D01–D07 OWNER APPROVED — implementation authorized

Date:2026-11-13. The Owner explicitly approved the seven decisions in
[ORG_INVITATION_V2.md](ORG_INVITATION_V2.md), including current-month MEMBER
Workspace grant after acceptance (not the prior no-grant proposal), existing
ADMIN inheritance/rejoin cleanup, account-only new invitations, legacy handling
until actual expiry, safe directory/masked email, replay without regrant, typed
recipient notifications and Web success independent of SMTP. Approved numerical
limits are TTL7days/page20/debounce~300ms,30invites/inviter/24h,5/recipient/24h,
3mail attempts/invitation/24h including initial and30searches/user/minute, with
multiworker-safe enforcement. Outbox/worker is not authorized merely by design.

Scoped runtime/new migration implementation and isolated tests are authorized;
development migration/data/env change, live email/AI, commit/push/deploy are not.
Earlier pending package below is historical. This approval does not approve
unrelated RBAC/Task/AI changes or production rollout.

Implementation choices within that approval: reuse ProfileInvitation with an
EMAIL_TOKEN/ACCOUNT discriminator, conditional credential/SENT checks and
recipient-user pending uniqueness. Email-only pending uniqueness now applies
only to legacy records, so account email snapshot reuse does not change recipient
identity. Extend the existing Notification with PROFILE_INVITED/Invitation FK and
a separate own-recipient projection, not fake Task data or a second permission
system. InvitationDirectoryAccess and InvitationEmailAttempt are durable rolling
quota records; no outbox, automatic worker or retention purge was introduced.
Sorted User locks and explicit select_for_update row scopes avoid reciprocal
cross-Profile joined-User lock reversals. Current isolated backend 1108/1108,
frontend 1236, quality and final browser 25/25 verification pass with actual
exits 0 / owned cleanup. Status is **HT-ORG-INVITATION-V2 — IMPLEMENTATION COMPLETE —
PENDING DEVELOPMENT MIGRATION APPROVAL**; this does not authorize persistent
development migration, mail/provider activation or deployment.

---

# Historical HT-ORG-INVITATION-V2 — specification received; design choices then pending

Date: 2026-11-13. Owner supplied confirmed business requirements for active
registered-account selection, multi-Profile membership, role selection within
existing ceilings, authenticated Web accept/decline, notification-only email and
membership creation only after acceptance. This authorizes specification/source
review, not runtime or migrations. Full original text and audit:
[ORG_INVITATION_V2.md](ORG_INVITATION_V2.md).

INV2-D01–D07 in that document are **RECOMMENDED / PENDING OWNER DECISION**, not
accepted architecture. They cover Workspace auto-grant supersession/cutover,
legacy credentials, safe account identification, inactive rejoin/replay, typed
Notification/schema, email recovery/destination and durable quotas/visibility.
The existing approved current-month inheritance decision below remains current
runtime behavior until a specifically approved V2 implementation changes it.
Do not erase history or silently weaken token/email/role/tenant checks.

No applied migration, source, `.env`, database, email or AI change was made.
Stop at OWNER REVIEW GATE before implementation or preparing schema changes.

---

# Decision: Disposable full-regression AI migration exception

Date:2026-11-13. **OWNER-APPROVED TEST-ONLY EXCEPTION; AUTHORIZED TWO-TARGET
DEVELOPMENT EXECUTION VERIFIED — OWNER MANUAL ACCEPTANCE PENDING.**

HT-DB-ROLLOUT-TEST-ISOLATION-APPROVAL permits ai.0002_dispatch_governance ONLY
inside a separate disposable PostgreSQL full-backend-regression database after
Django configuration/isolation verification. That scope was used for fresh
1056/1056 PASS,0failure/error/skip,323.323s, actual launcher/Python0; observed40
test migration records include ai.0002. Owned test resources were removed.
Development and the actual-backup restored rehearsal were never the full-test
target and retain the ai.0002 prohibition. No .env change or repeated permission
question was required.

The earlier conditional approval for exactly reviews.0003_review_compensation_snapshot
and notifications.0003_task_unassigned was exercised only after the gates passed:
fresh full/frontend tests, restricted real custom backup/archive checks,
actual isolated restore/two-target rehearsal, exact plans and old-writer exclusion.
The two candidates APPLIED06:27:28Z/06:27:29Z; development history39, ai.0002
UNAPPLIED, business data preserved. Official startup/19HTTP GET/native read-only
Owner smoke and final preservation checks PASS. Protected backup retained;
[PROGRESS](PROGRESS.md) and [HANDOVER](HANDOVER.md) own actual receipts, including
the first private comparator stop and successful strict-verifier-only repeat.

This records fulfilled local execution authority, not manual Owner UI acceptance,
production/public rollout or a new architecture/business decision. No general
migrate, migration-file change, business fixture, automatic rollback/restore,
credential change or next feature is approved. Stop at DEVELOPMENT ROLLOUT
COMPLETE — PENDING OWNER MANUAL ACCEPTANCE; retain all historical checkpoints below.


# Historical decision checkpoint: Conditional local Review/Notification schema rollout

Date:2026-11-13. **OWNER-AUTHORIZED CONDITIONAL DEVELOPMENT EXECUTION —
HT-DB-REASSIGN-ANALYTICS-SAFE-ROLLOUT-01; WAITING ISOLATED FULL-TEST SCOPE CLARIFICATION**.

Owner authorizes only reviews.0003_review_compensation_snapshot and
notifications.0003_task_unassigned on the verified existing local development
database after all prompt gates pass: fresh full isolated regression and
frontend checks, new real full custom-format backup, restore of that archive
into isolated PostgreSQL, exact candidate plans, preservation evidence and
shutdown of every positively identified old HustlyTasker writer. No actual apply,
backup/restore or startup success is inferred from this authorization.

This supersedes the earlier need to request approval for those exact development
targets once all gates pass; approval is not requested again merely because the
prior preflight required it. It grants no ai.0002 development/rehearsal execution,
general migrate, migration-file change, data deletion, automatic rollback/restore,
production, deployment or new feature. Old Review writers remain incompatible;
legacy unknown amounts and snapshot/reversal risks remain explicit. Any failed
gate stops rollout with state/evidence preserved. Final successful status is
DEVELOPMENT ROLLOUT COMPLETE — PENDING OWNER MANUAL ACCEPTANCE, which requires
actual post-rollout proof in [HANDOVER](HANDOVER.md), not a new architecture claim.

The prompt also prohibits AI migration, whereas the existing full backend suite
has explicit governance migration tests requiring ai.0002 on disposable test
PostgreSQL. One clarification is pending for that disposable test target only;
no answer is inferred and no AI migration/full backend run has started. This is
not a request to reapprove the two conditional development candidates. Fresh
frontend and read-only scoped plans pass; no new backup/restore or persistent
apply occurred. Until the full-regression gate can be satisfied within clarified
scope, state remains ROLLOUT BLOCKED — DEVELOPMENT STATE PRESERVED.
Final read-only06:05:25Z verifies the fresh29-table/37migration state unchanged,
fingerprint886193d95cb05c6cbc54ffed2e481ac97d9652452b78463b5f46d7d21bb81937
before=after. Both candidates/ai.0002 remain UNAPPLIED, and no process stopped,
new backup, actual restored rehearsal, full backend run, apply or startup occurred.
The pending answer may allow only disposable test scope; it can never be read as
approval for ai.0002 on development/rehearsal or for changing either candidate.

---

# Historical decision checkpoint: SRS V3 unassign state correction

Date:2026-11-13. **OWNER-APPROVED BUSINESS RULE —
HT-TASK-REASSIGN-ANALYTICS-OWNER-PREFLIGHT; DEVELOPMENT APPLY NOT APPROVED**.

The Owner explicitly supplied SRS V3 section4.2.1: unassign ASSIGNED→PENDING and
WORKING→PENDING; transfer WORKING→ASSIGNED; ordinary REVIEW/COMPLETED removal or
transfer is denied. Preserve Deliverable, Review and assignment history. Existing
PENDING compatibility and CANCELLED denial remain, with no permission broadening.

Source audit confirms the earlier unassign implementation really preserved its
status. The prior report matched that code but the code did not meet the supplied
rule. The preserve-status choice in the historical V1 entry below is **SUPERSEDED**,
not retroactively treated as approved SRS behavior. No repository SRS V3 file was
located; this records the Owner's exact excerpt, not independent document approval.
The correction needs no new schema. Fresh guarded business/security/migration
tests158/158 PASS, frontend1182 and guarded real browser4/4 PASS, typecheck/lint/
build0 with actual process exits and owned cleanup. Final read-only preservation
05:43:43Z PASS:29-table fingerprint/history/data unchanged,37migrations, both
candidates and ai.0002 still UNAPPLIED/tasks.0005 APPLIED,0owned test resources.
Migration candidates pass isolated exact-plan checks against a
schema-equivalent37-record baseline, ending39 without ai.0002. This is not a
backup/restore rehearsal. Old Review INSERT fails23502 after apply; rollback
can lose snapshots or fail on new events. Passing preflight therefore recommends
coordinated activation with old writers stopped, not mixed-version writing or
automatic rollback. It does not create an Owner rollout approval.

The same Owner task authorizes isolated-only review/rehearsal of the two existing
0003 candidates. It does not approve development migration, ai.0002, automatic
rollback/restore, data deletion, production or deployment. Stop at OWNER APPROVAL
GATE after actual evidence in [HANDOVER](HANDOVER.md).

---

# Historical decision checkpoint: Task responsibility and analytics V1 boundaries

Date:2026-11-13. **OWNER-APPROVED IMPLEMENTATION SCOPE —
HT-TASK-REASSIGN-ANALYTICS-V1; DEVELOPMENT ROLLOUT PENDING SEPARATE APPROVAL**.

The Owner authorizes finishing Task transfer/removal and a real tenant-scoped
analytics page, including minimal migration candidates tested only in isolated
PostgreSQL. This is not permission to apply migrations, mutate development
fixtures, expand AI, publish or change the existing authentication architecture.

Source-aligned implementation choices within that scope:

Historical interpretation below. Its unassign-preserves-status bullet is
superseded by the later Owner-approved SRS V3 correction above; other boundaries
and old test evidence retain their dated scope.

- Reuse the existing locked assignment service and one ACTIVE row invariant.
  Add soft unassign, optional reason/audit and atomic old/new eligible-recipient
  Notifications. New UI confirms assignment ID plus assigned_at to detect stale
  A→B→A row reuse; old assign clients may omit the additive pair for compatibility.
- Preserve existing reassign→ASSIGNED behavior. Unassign is removal of current
  responsibility, not an invented reset transition, so it preserves Task state.
  REVIEW/COMPLETED/CANCELLED remain protected; an awaiting decision uses the
  existing authorized Request Changes flow. No history/author/accepted credit
  is moved, deleted or automatically recalculated from new responsibility.
- Separate creation-cohort KPI/status/current estimates from approval-event
  monthly counts/values. Inclusive HCM calendar days become a UTC half-open
  range;366-day input bound and existing bounded pagination are technical V1
  limits, not financial policies. Stored subtasks remain included in analytics.
- Credit proven accepted work to the latest approved Deliverable uploader at
  Review.created_at. Current Task estimate is editable and cannot prove its
  old approval amount. A minimal additive Review snapshot candidate captures
  future approval, while legacy amount stays explicitly unknown without guessed
  backfill. Recorded-but-unpriced and exact0 remain different from unknown.
- Keep current Task compensation eligibility. Managers get only legitimate
  management scope; ordinary all-Workspace defaults SELF. A Workspace manager
  explicitly selects their managed Workspace. Viewer receives no money, and
  legacy authorship alone does not grant historical pay access. Staff or known
  UUIDs cannot override tenant scope; unavailable identity labels stay null.
- Use exact Decimal sums/integer strings and disclose coverage. Estimates are
  not money received, paid wages, revenue or profit. Current employee counts move
  after transfer without double-counting or moving approved-work credit.
- Preserve existing teal/neutral/master UI and native confirmation. Add the
  Thống kê sidebar position and real API-backed KPI/finance/charts/employee views;
  no chart dependency, fake statistics, CSS-only money hiding or realtime system.

These choices do not change historical architecture decisions or assert Owner
acceptance of a finished development website. Final test evidence/status belongs
in [HANDOVER](HANDOVER.md), with [metric definitions](TASK_REASSIGN_ANALYTICS_V1.md).
Current implementation verification is complete on isolated PostgreSQL and React:
**IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION APPROVAL — OWNER
REVIEW GATE**. This records test completion, not a new Owner rollout approval.
Separate approval is still required for reviews.0003 and notifications.0003
development rollout after fresh backup and isolated restore/migration rehearsal.
No general migrate, ai.0002 application, automatic rollback/restore or public
deployment is authorized. Candidate reversal may destroy snapshots or fail the
older Notification CHECK once new event rows exist; recovery needs explicit review.

---

# Decision: Task description usability, finished-product URLs and assignee labels

Date:2026-11-10. **OWNER-APPROVED SCOPE — HT-FE-TASK-UX-REFINEMENT-01**.

- Reuse the existing Task description field in a bounded keyboard-focusable
  scroll region with a stable desktop card and responsive short-content layout.
  Do not truncate stored text or stretch adjacent deadline/assignment facts.
- Every NEW Deliverable submission/resubmission uses the existing `file_url`
  contract with a nonempty trimmed HTTP(S) URL, max500 Unicode code points.
  Raw controls/invalid Unicode, internal whitespace, backslashes, embedded
  credentials and invalid host/port are rejected by both serializer and service.
  This supersedes the original arbitrary-text/text-or-URL **write** policy only.
  Historical text/path/reference values remain unchanged and readable, and only
  safe HTTP(S) references become explicit new-tab links. No upload, storage,
  provider fetch, preview or external-access validation is introduced.
- Retain existing immutable revision history, submit/current-assignee rules,
  distinct reviewer/latest-revision checks, state machine, locks, atomic audit
  and Notification consistency. The UI neither retries an unknown submission
  automatically nor assumes approval/completion before server confirmation.
- Stack the existing UTC deadline from/to filters as one semantic group without
  changing query parameters, instant boundaries or timezone policy.
- Add a read-only `active_assignment.display_name: string | null` to existing
  Task DTOs. Use safe full name, then safe username, then a generic label for an
  eligible current identity; never expose an email/UUID fallback. Verify the
  current actor's tenant Task access and the assignee's active same-tenant access
  in batched page SQL. A retained unavailable assignee has a null name; no active
  assignment remains null. Display is not execution/membership/compensation
  authority. No per-Task roster fetch, new role or privilege is authorized.
- Keep existing teal/neutral components and scoped Vietnamese labels. No model,
  migration, Task-brief schema, pay-disclosure policy, AI, SMTP or Invitation
  behavior is changed. tasks.0005 is already APPLIED by the earlier approved
  rollout; ai.0002 and public/production rollout remain outside this approval.

Implementation and fresh isolated-test/preservation evidence are recorded in
HANDOVER. This decision approves the bounded task scope, not automatic next work,
manual Owner acceptance or deployment. Stop at the task's OWNER REVIEW GATE.

---

# Decision: Controlled development rollout of Task brief

Date:2026-11-10. **APPROVED BY OWNER — HT-DB-TASK-BRIEF-ROLLOUT-01**.
Owner authorizes fresh backup outside repository with restricted access, isolated
restore/migration rehearsal and ONLY tasks.0005_task_brief on current PostgreSQL
development after safety gates. This supersedes earlier wait-for-rollout-approval
notes for Task0005, not the compensation policy or other business decisions.
ai.0002, general migrate, production, fixtures, deletion, credential changes and
automatic rollback/restore remain forbidden. Execution completed13:47:38Z,
37historyrecords,Task0005APPLIED/AI0002UNAPPLIED; schema/data/ORM/GETsmoke gates
PASS as documented in HANDOVER. Owner manual UI acceptance remains pending and
does not authorize public rollout or another task.

---

# Decision: Restrict Task compensation disclosure before candidate rollout

Date:2026-11-10. **APPROVED BY OWNER — HT-FE-TASK-COMPENSATION-RBAC-01**.

- Supersedes only the broad compensation-read bullet in the earlier Task brief
  decision below. Current authorized Profile OWNER/ADMIN, Workspace ADMIN and
  effective current assignee may see whole-Task expected VND compensation.
  Unassigned MEMBER, ordinary VIEWER, revoked/inactive/out-of-scope identities
  must not receive its value. This never grants Task metadata write authority.
- Existing Task read/tenant context is mandatory. An effective assignee requires
  ACTIVE TaskAssignment plus current active User/Profile membership and eligible
  Workspace MEMBER access. Historical assignments or a retained assignment after
  MEMBER-to-VIEWER downgrade do not qualify. Domain still permits one ACTIVE
  assignee per Task; no new assignment policy or multiplication is introduced.
- Response projection keeps `estimated_compensation_vnd` present as NULL for
  unauthorized and unset values; authorized amounts remain exact digit strings.
  No flag or request parameter grants access. Managers retain existing metadata
  writes; archived contexts retain existing readable, nonmutable semantics.
- No model/migration change is needed. tasks.0005_task_brief and
  ai.0002_dispatch_governance must remain UNAPPLIED on development. This approval
  authorizes code/isolated tests only, not website acceptance, rollout or deploy.

---

# Decision: Task editing brief, Vietnamese24h inputs and ordinary hierarchy UI

Date:2026-11-10. **OWNER-APPROVED SCOPE — HT-FE-TASK-BRIEF-24H-VI-01**.

- Task gains four optional HTTP(S) resource links (raw/reference/template/script)
  and optional nonnegative whole-Task expected compensation in VND. Script is a
  URL, not a textarea. No URL fetch/upload, payroll/payment/budget or per-assignee
  multiplication. Existing title/description and assignment/workflow remain.
- HISTORICAL, SUPERSEDED by HT-FE-TASK-COMPENSATION-RBAC-01 above: Task read
  scope was explicitly acceptable for this MVP: all current
  authorized readers, including Viewer, may read compensation. A narrower
  Owner/Manager+assigned-Editor policy would require separate Owner approval.
  Current manager-only metadata write permissions are not expanded.
- Ordinary Task UI removes Subtask creation/edit hierarchy controls, filters,
  breadcrumbs/children sections while retaining all stored child Tasks, APIs,
  parent relationships, audit/history and separate AI proposal hierarchy.
- Ordinary date inputs display dd/mm/yyyy and only explicit24h hour/minute;
  current device-local→UTC conversion remains. Untouched edit preserves actual
  legacy deadline by omitting PATCH; explicit changes normalize to minutes.
  Existing AI helper/date contracts are preserved, not globally rewritten.
- Candidate schema/testing is permitted; persistent development apply/deployment
  is NOT approved. Complete isolated verification and stop for rollout review.

Technical implementation choices within that scope:2048-character URL bound;
nullable numeric(18,0) with nonnegative CHECK, canonical digit-string money DTO to
avoid JavaScript float loss; nullable defaults/no data backfill. These are storage
and transport limits, not additional business budget/retention/RBAC decisions.
No new dependency/current timezone/AI provider/SMTP/Workspace policy is introduced.
The updated source requires tasks.0005 before development Task use. ai.0002 is
unrelated and must remain UNAPPLIED. Actual test status belongs in HANDOVER.

---

# Decision: Workspace membership inheritance and accepted-invitation onboarding

Date:2026-11-10. **APPROVED BY OWNER — HT-FE-WORKSPACE-INHERITANCE-01**.

- Creation may explicitly select a readable same-Profile Workspace and snapshot
  only valid direct ADMIN/MEMBER/VIEWER memberships and their current roles.
  Revoked/inactive identities are excluded, no Tasks/Assignments/Reviews/Comments
  copied, no source change and no later cascade. Profile Owner/Admin authority
  stays inherited without redundant fabricated direct rows.
- First Workspace may explicitly confirm active ordinary Profile members at
  fixed MEMBER. Existing creation without membership options stays manual.
- Only successful invitation acceptance may create an absent MEMBER assignment
  in current ACTIVE same-Profile month. Never restore any existing revoked row,
  grant past/future months, assign Tasks or attach grants to sending/login/replay.
  Compatible Profile reactivation is eligible only for a genuinely missing
  current assignment after existing stale-access cleanup.
- Existing canonical period and Profile/month uniqueness plus configured Django
  UTC provide a reliable current-month definition. Source choice remains explicit;
  no latest(created_at) inference/current pointer. A readable archived source
  is allowed for snapshot reading; current onboarding target must ACTIVE.
- Membership grant/Workspace/acceptance/audits are transactional and tenant scoped;
  existing role ceilings remain. No schema/migration/SMTP/AI change authorized.

Implementation/tests status is in HANDOVER, not implied by this approval. Older
no-automatic-Workspace-grant decisions are superseded only in this bounded scope.

---

# Decision: Backend Architecture Setup

Date:

2026-08-08


Decision:

Use Django modular architecture.


Structure:

backend/apps/

with separated business domains.


Reason:

The system contains multiple modules and requires scalability.


---

# Decision: Database Technology

Date:

2026-08-08


Decision:

Use PostgreSQL with Docker.


Reason:

- Free
- Production compatible
- Easy deployment
- Suitable for Django


---

# Decision: Database Design Process

Date:

2026-08-08


Decision:

Complete DATABASE_SCHEMA.md before creating Django Models.


Reason:

Avoid database migration problems and redesign later.


---

# Decision: Authentication Foundation Uses Django Sessions

Date:

2026-10-14


Status:

Accepted for HT-AUTH-P0-01


Decision:

Use Django server-side sessions with DRF `SessionAuthentication` for the
initial authentication API. Register and login are public but explicitly
CSRF-protected; logout and current-user lookup require an authenticated
session. Logout revokes only the current session.


Reason:

- The active requirement describes creating a session after login.
- Django sessions, CSRF middleware, password hashing, and session rotation are
  already part of the current architecture.
- This choice adds no token dependency, blacklist table, or migration.
- The planned frontend does not yet have a cross-origin or native-client
  contract. A same-origin session flow is the smallest safe foundation.


Consequences:

- Browser clients must bootstrap and submit a CSRF token on unsafe requests.
- Session cookies remain HttpOnly, SameSite `Lax`, and Secure according to the
  environment configuration.
- JWT, cross-origin credentials/CORS, logout-all, activation/OTP, and password
  recovery remain separate decisions and are not implied by this foundation.
- Register creates an active user but does not create a session, Profile, or
  Workspace. Activation must be added before claiming full F01 completion.


---

# Decision: DRF API Boundary and Public Liveness Endpoint

Date:

2026-10-15


Status:

Accepted for HT-API-P0-03


Decision:

All endpoint views below `/api/` use Django REST Framework and inherit its
authenticated-by-default policy. Every public API endpoint must declare
`AllowAny` explicitly and pass a focused security review before joining the
public allowlist. `/admin/` remains outside the DRF boundary and continues to
use Django Admin authentication and authorization.

Provide `/api/health/` as a public, JSON-only liveness endpoint. It bypasses
authentication, sessions, CSRF enforcement, and throttling; performs no
database access; returns `{"status":"ok"}` with `200 OK` for `GET`; and marks
responses `Cache-Control: no-store`. Standard `HEAD` and `OPTIONS` handling is
retained. All other methods return `405 Method Not Allowed`.


Reason:

- A single DRF boundary prevents API endpoints from silently bypassing the
  global authentication and response policies through plain Django views.
- Explicit `AllowAny` declarations make the public attack surface reviewable.
- Process monitoring needs a deterministic liveness signal that remains
  independent of PostgreSQL and does not disclose internal dependency state.
- A minimal response and no-store policy reduce information leakage and stale
  monitoring results.


Consequences:

- The public allowlist currently consists of `/api/health/` and the explicitly
  public CSRF, registration, and login endpoints under `/api/auth/`.
- `/api/health/` proves request-stack liveness only; it does not prove database
  readiness. A future readiness check requires a separate endpoint and failure
  contract.
- `HEAD` and `OPTIONS` are supported by DRF. `POST`, `PUT`, `PATCH`, `DELETE`,
  and `TRACE` return `405 Method Not Allowed`.
- The former `/api/test/` route is removed and returns `404 Not Found`.
- Adding another public API requires an explicit permission declaration,
  allowlist update, security review, and contract tests.


---

# Decision: Profile Tenant Root and Workspace Operational Scope

Date:

2026-10-16


Status:

ACCEPTED (`HT-DATA-P2-01`, owner approval 2026-10-16)


Scope:

The architecture decision is accepted. Its first additive implementation is
the separate `PROFILE/WORKSPACE SCHEMA FOUNDATION` task. That implementation
does not authorize Workspace APIs, full RBAC, Project/Client/Finance schema,
public-link flows, frontend work, or the detailed Task/Review workflow.


Authoritative approved decision:

1. `Profile` represents a company or working group and is the tenant root.
   Each Profile can contain many monthly operational Workspaces.
2. A global User may belong to multiple Profiles and switch navigation
   context. A selected Profile never proves authorization; every backend
   operation checks actual active membership.
3. Profile roles are `OWNER`, `ADMIN`, and `MEMBER`. Active Profile Owners and
   Admins administer every Workspace in that Profile. An ordinary Profile
   Member accesses only explicitly assigned Workspaces. Nothing is inherited
   across Profiles, and Workspace membership remains an independent layer.
4. A Profile may have multiple equal Owners and must retain at least one
   active Owner. Owner changes require transaction/concurrency protection.
   An Admin cannot appoint, demote, deactivate, or remove an Owner.
5. Joining a Profile requires accepting an invitation. An Owner/Admin may
   directly add a User to a Workspace only when that User already has active
   Profile membership. Duplicate active memberships are forbidden and
   important membership changes produce audit events.
6. Client belongs to Profile. A Client may have many Projects; a Project may
   span several monthly Workspaces and link Tasks from those Workspaces. A
   Task still belongs to exactly one Workspace. Any Task Client, Project, and
   Workspace references must resolve to the same Profile.
7. Invoice belongs to one monthly Workspace and references a Client from the
   same Profile. A Workspace may contain multiple Invoices. Payment belongs to
   Invoice. Cross-Profile finance links are forbidden. Invoice numbering and
   detailed billing workflow remain undecided.
8. Client Portal supports both authenticated accounts and secure links.
   Client-portal and guest-review links are separate principals; credentials
   are capability-scoped, expiring, revocable, and stored only as hashes. A
   Client account receives no internal Profile/Workspace membership by
   implication. Exact capabilities and default expiries remain future work.
9. Soft delete is the default target for Profile, Workspace, Client, Project,
   and Task. Hard delete is controlled; Invoice, Payment, and AuditLog are
   protected according to the eventual retention policy. A departing User
   must not cascade-delete business data. Retention periods and automated
   purge are not approved.
10. Every target database is inventoried before migration. Existing rows are
    never assumed absent and unknown rows are never assigned a guessed
    tenant. Risky changes require backup and rehearsal. Only new migrations
    after applied `0001` files are allowed.
11. The approved high-level workflow is assignment, execution, Deliverable
    submission, Review, then either approval/completion or revision and
    resubmission. A Task reaches completion only after its Deliverable is
    approved. The later delegated decision requires explicit Review capability
    and forbids self-approval; detailed states and concrete internal reviewer
    authority were delegated to the later Task workflow task, while Client/
    Guest review and Payroll effects remain separate. The later accepted
    HT-TASK-P2-03 result is recorded at the end of this file.


Historical implementation boundary at the schema-foundation checkpoint
(superseded by the later checkpoints in this file):

- **IMPLEMENTED IN SOURCE AT THAT CHECKPOINT:** `Profile`,
  `ProfileMembership`, Profile roles,
  at most one active User/Profile membership while retaining inactive history,
  role check/indexes, a transitional nullable `Workspace.profile`, protected
  Workspace owner deletion, Profile creation with an initial Owner,
  transactional/locked last-owner changes, one-way Workspace tenant mapping,
  and audited direct-add of an existing active Profile member to a Workspace.
- **MIGRATION STATE AT THAT CHECKPOINT:** additive
  `workspace/0002_profile_workspace_foundation.py` exists and has run only on
  disposable PostgreSQL test databases. It has not been applied to the
  development database. The read-only development inventory found 0 business
  rows and 3 User rows; this does not authorize assuming another environment
  is empty.
- **APPROVED TARGET — NOT IMPLEMENTED AT THAT CHECKPOINT:** invitation
  records/APIs, Project,
  Client/Profile migration, Workspace-scoped Invoice, link replacements,
  soft-delete fields/services, tenant-aware RBAC/querysets, and detailed
  Task/Review or billing workflows.
- Authentication remains Django session authentication and no API contract
  changes in this decision.
- **SERVICE BOUNDARY:** locked foundation services preserve the usable
  last-Owner and Workspace-owner invariants for supported writes. Direct
  `ProfileMembership` ORM/bulk mutation or direct `User.is_active` changes can
  bypass them; no account-deactivation workflow was added because User/auth
  changes are outside this task. Future account/membership lifecycle work must
  close that path before claiming a global invariant.
- **VERIFICATION CHECKPOINT — 2026-10-17:** existing legacy Workspace saves now
  lock the persisted row before validating a null Profile, so a stale save
  cannot undo a concurrent explicit mapping. Cross-Profile negative tests
  confirm that manager authority is scoped to one Profile. Targeted Workspace
  tests pass 32/32 and the full PostgreSQL suite passes 61/61; development
  remains on `workspace.0001` after read-only inventory before and after tests.


The material below is retained as the historical design rationale that led to
the approval. Where proposal wording conflicts with the authoritative decision
above, the approved decision controls.


Evidence classification:

- `documentation/ORIGINAL_REQUIREMENTS.md` is the current capability-level
  product requirement. It explicitly describes `User → Profile → Workspace`
  and workspaces used by a selected profile/team.
- `reference/original_document/00-discovery/` is a forensic snapshot of the
  legacy Next.js/Prisma application. It is evidence of prior behavior, not a
  schema to copy into Django verbatim.
- `reference/original_document/02-migration/` is historical Spring research
  and does not authorize replacing Django.
- The active Django source is authoritative for what exists today.


Pre-implementation source findings (historical audit):

- `Profile` does not exist. `Workspace` has a required `owner` FK to `User`
  and `WorkspaceMember` independently permits role `OWNER`; no invariant keeps
  those two ownership representations aligned.
- `Task` is scoped through `Workspace`. Assignment, comment, upload, and
  review actor FKs do not prove that the user belongs to that workspace.
- `Client`, `ShareLink`, `Invoice`, `Payment`, and `AuditLog` have no reliable
  Profile/Workspace ownership path.
- There is no Workspace invitation lifecycle, tenant-aware queryset/service,
  Workspace/RBAC API, or object permission implementation.
- Deleting several actor/owner rows then cascaded into business records;
  detailed retention policy had not yet been approved.


Options considered:

1. **Workspace as tenant root.** This is the smallest change to the current
   Django schema, but it makes the same entity both the durable agency/team and
   a monthly operational period. It also makes cross-month Client, CRM,
   finance, and membership history awkward and conflicts with the documented
   `Profile → Workspace` requirement.
2. **Profile/Organization as tenant root; Workspace as child.** This requires
   additive models and a reviewed data migration, but matches the requirement,
   preserves a durable team boundary across monthly workspaces, and provides a
   canonical home for CRM, finance configuration, and tenant administration.
3. **Profile as the only work scope.** This would discard the existing
   Workspace/Task relationship and the monthly-workspace workflow, causing the
   largest rewrite. It is not recommended.

Comparison against the required decision criteria:

| Option | Business fit | Model impact | Authentication impact | Extensibility | Security/data isolation | Migration complexity |
|---|---|---|---|---|---|---|
| Workspace is tenant root | Low-to-medium: preserves today's Task path but conflicts with the required Profile/team above monthly Workspaces. | Smaller change around Workspace/Task, but Client, Finance, ShareLink, and AuditLog still need new Workspace ownership paths. Shared Client history would be duplicated or coupled to one period. | Session authentication and global User can remain; authorization would use only Workspace membership. | Weak for durable teams, cross-month CRM/finance, organization settings, and many operational periods. | A single scope is conceptually simple, but duplicating or sharing cross-month records creates ambiguous boundaries and IDOR risk. | Medium, not low: Task data maps readily, but current Client/Finance/Audit rows still have no trustworthy Workspace mapping. |
| Profile/Organization is tenant root; Workspace is child | High: matches `User → Profile → Workspace` and the monthly operational workflow in the current requirement/reference. | Adds Profile/ProfileMembership, `Workspace.profile`, and Profile ownership for durable domains while retaining the existing Task → Workspace path. | No User or session change. Authorization adds Profile membership plus explicit Workspace participation on top of authenticated identity. | Strong for multiple Workspaces, durable CRM/finance, future tenant settings, and audit partitioning. | Gives every business object one canonical Profile path while allowing stricter Workspace scope; layered permissions and negative IDOR tests are required. | High but additive and controllable: nullable FKs, explicit mapping, backfill validation, then constraints. Existing Client/Audit rows require owner input. |
| Profile is the only work scope | Low: removes the explicitly documented monthly Workspace layer and conflicts with current Task relationships. | Largest rewrite: replace or deprecate Workspace, WorkspaceMember, and Task ownership paths and migrate all dependent review data. | Global session authentication can remain, but all current Workspace authorization concepts must be replaced with Profile membership. | Supports durable tenancy but loses an explicit operational/period boundary and makes per-Workspace participation/reporting harder. | One final boundary may be simple, but the broad transition creates a large window for incorrectly reassigned rows and authorization regressions. | Highest: destructive relationship rewrite, broad data reassignment, compatibility period, and substantially larger regression surface. |

On balance, the Profile-root/Workspace-child option costs more to migrate than
keeping Workspace as root, but materially less than eliminating Workspace. It
is the only option that matches the confirmed business hierarchy without
discarding working Workspace/Task relationships. The migration plan below
reduces that risk by remaining additive until mappings and constraints are
verified.


Accepted target (historical proposal rationale):

- Use `Profile` as the canonical model for a company or working group and as
  the tenant root. Keep `User` as a global identity; do not add tenant fields
  to the authentication identity itself.
- A Profile contains one or more Workspaces. A Workspace is an operational
  scope/period (the outsource material describes monthly workspaces), not an
  independent tenant.
- Use `ProfileMembership` for User ↔ Profile access.
  Retain `WorkspaceMember` for explicit Workspace participation.
- Prefer one canonical owner representation at the Profile level. Deprecate
  `Workspace.owner` only after data has been backfilled and all code has
  switched; do not maintain an owner FK and an unrelated OWNER membership as
  permanent independent truths.
- A user may belong to multiple Profiles. Any remembered/default Profile is
  navigation state only and must never be accepted as authorization evidence.
- A user may hold independent active `WorkspaceMember` rows in multiple
  Workspaces, including multiple Workspaces inside the same Profile. Enforce
  one membership per `(workspace, user)`; role, lifecycle, and revocation are
  evaluated separately for each Workspace. Access in one Workspace never
  grants access to another merely because both rows share a User or Profile.
- Cross-Profile Workspace membership is valid only when the same User also has
  the required active Profile membership in each Profile. A selected/current
  Workspace is navigation context, not authorization evidence. Profile
  OWNER/ADMIN may administer all Workspaces in their Profile; ordinary Profile
  members require explicit Workspace participation. Action-level content
  capabilities remain for the RBAC task.


Accepted ownership boundaries:

| Domain object | Canonical accepted boundary | Notes |
|---|---|---|
| User/session | Global identity | Session authentication stays unchanged. |
| Profile/ProfileMembership | Profile | Tenant administration and durable team membership. |
| Workspace/WorkspaceMember | Profile → Workspace | Operational period and explicit workspace participation. |
| Task/Assignment/TaskComment | Workspace | Profile is derived through Workspace. |
| Deliverable/Review | Task → Workspace | Uploader/reviewer must be authorized in the same workspace. |
| Client/CRM | Profile | Client history must survive and span monthly workspaces. |
| Project | Profile + Client | May span monthly Workspaces through Tasks; same-Profile invariant required. |
| Invoice/Payment | Workspace → Profile; Invoice → Client; Payment → Invoice | Invoice Client must share the Workspace Profile; numbering/billing details pending. |
| Payroll/performance | Workspace | Monthly operational data; also derives Profile. |
| Client portal link | Client → Profile | Separate from review-share credentials. |
| Review share link | Review asset/task → Workspace | Separate credential and capability set from client portal. |
| Notification | User, optional Profile/Workspace context | Recipient ownership and tenant navigation context are different concerns. |
| AuditLog | Explicit Profile; optional Workspace; nullable actor | Global auth/system events need an explicitly distinguishable null tenant. |


Accepted principal separation and delegated Workspace compatibility mapping:

- Profile roles: `OWNER`, `ADMIN`, `MEMBER`.
- Effective Workspace roles are Admin, Editor, and Viewer. Without a schema
  change, current `WorkspaceMember.ADMIN` maps to Workspace Admin,
  `WorkspaceMember.MEMBER` maps to Editor, and `WorkspaceMember.VIEWER` maps to
  read-only Viewer. Legacy `WorkspaceMember.OWNER` fails closed and is never
  newly assigned.
- `CLIENT` and `GUEST_REVIEWER` are external token principals, not internal
  Workspace roles. A legacy Workspace `GUEST` and an unauthenticated guest
  reviewer are not the same actor.
- Profile OWNER/ADMIN administer same-Profile Workspace content while ordinary
  Profile members require explicit active `WorkspaceMember` access. Profile
  Admin does not inherit sensitive Finance capability. Workspace Admin is
  limited to its own Workspace; Editor performs work and Viewer is read-only.

Requirement-to-capability matrix (design evidence, not an implemented
permission contract):

| Requirement actor | Capabilities explicitly confirmed by `ORIGINAL_REQUIREMENTS.md` | Accepted principal/scope | Remaining implementation detail |
|---|---|---|---|
| Owner | Manage Workspaces, members, Tasks, and finance. | Internal Profile OWNER; multiple equal Owners are accepted and last-owner protection is required. | Exact hard-delete authority and retention duration. |
| Admin | Administer Workspace content and invite ordinary members. | Profile ADMIN administers every same-Profile Workspace, is never equivalent to global Django staff, cannot manage Owners, and receives no implicit sensitive Finance capability. | Workspace archive/restore is now implemented; exact Profile settings and other lifecycle actions remain outside this scope. |
| Member / Editor | Receive and execute Tasks, upload deliverables, and update status; Editor can claim available Tasks. | Ordinary Profile MEMBER plus explicit `WorkspaceMember.MEMBER`, interpreted as Editor. | Allowed Task transitions and review/claim concurrency rules. |
| Viewer | Read within an explicitly assigned Workspace. | `WorkspaceMember.VIEWER` is read-only and receives no mutation capability. | Exact visible fields and download/export rules remain denied until their endpoint contracts are reviewed. |
| Guest Reviewer | Review a product through a public link without an account. | External, capability-scoped `ReviewShareLink` principal; not a membership role. | Exact visible fields, allowed decision/comment actions, expiry, revoke, and identity/audit requirements. |
| Client | View the portal and deliverables; approve or request changes. | Client Portal supports account and secure-link flows, separate from guest review and internal membership. | Exact visible history/actions, account-linking flow, default expiry/rotation, revoke, and audit contract. |

Capabilities not explicitly confirmed above remain denied until their business
rule, tenant scope, and tests are approved. This matrix deliberately does not
authorize Django permission classes or role constants in this design task.


Accepted membership boundary and proposed future invitation lifecycle
(historical `HT-RBAC-P1-03` checkpoint):

The labels in this subsection record what was implemented at the 2026-10-17
RBAC design checkpoint. They are preserved as history and are superseded for
current Invitation behavior by the `HT-INV-P2-04` decision at the end of this
file.

- **[CURRENT IMPLEMENTATION OF APPROVED FOUNDATION]** A new Profile starts with
  its creator as owner in one transaction.
- **[CURRENT]** The implemented partial unique constraint permits inactive
  Profile-membership history but allows at most one active row for each
  `(profile, user)` pair. Role/active changes through the foundation service
  are audited. Workspace membership retains one `(workspace, user)` row and
  now uses `is_active` for locked, audited soft revoke/reactivation; self-leave
  and Profile invitation/rejoin policy remain downstream.
- **[APPROVED TARGET — NOT IMPLEMENTED]** Profile Invitations are email-bound,
  use a one-time expiring credential, enforce a role ceiling, and cannot grant
  `OWNER`. Owner may invite `ADMIN` or `MEMBER`; Admin may invite only `MEMBER`.
  Initial TTL is 7 days; resend/reinvite invalidates the old credential; initial
  limits are 5 attempts/email/24h and 30 invitations/inviter/24h. Terminal
  metadata is retained at least 12 months and no automated purge is authorized
  in `HT-RBAC-P1-03`.
- **[PROPOSED — NOT IMPLEMENTED]** The future record uses normalized email,
  inviter/tenant scope, a hash-only credential, expiry, and immutable terminal
  state. Raw tokens are never stored or logged.
- **[PROPOSED — NOT IMPLEMENTED]** Acceptance locks/consumes the invitation and
  activates at most one membership using a still-unapproved
  create-versus-reactivate history strategy. Duplicate/concurrent behavior is
  defined for review in `RBAC_DESIGN.md`.
- **[APPROVED]** A User without active Profile membership cannot be directly added to a
  Workspace. The User must first accept a Profile invitation; a future combined
  UX may orchestrate both steps only while preserving that explicit consent.
- **[PARTLY APPROVED TARGET — NOT IMPLEMENTED]** Membership removal, leave,
  suspension, role change, and ownership transfer
  are service operations with audit events. The last owner cannot leave or be
  removed/demoted/deactivated when that would violate the last-active-Owner
  invariant; detailed leave/rejoin history behavior remains downstream work.
- **[APPROVED BOUNDARY; DETAILS PENDING]** Users accept/decline invitations when joining a Profile. The accepted direct
  addition exception applies only when an Owner/Admin adds an already-active
  Profile member to a Workspace.
- **[APPROVED TARGET — NOT IMPLEMENTED AT THIS HISTORICAL CHECKPOINT]** A supported User-deactivation flow
  revokes continued session usability and never cascade-deletes historical or
  business data. This checkpoint treated persisted verified-email identity as
  a production dependency because a hashed token alone is not sufficient
  identity verification. `HT-INV-P2-04` later resolves its narrower acceptance
  boundary through an authenticated uniquely matching account plus a token
  actually accepted by the configured mail backend; it does not create or
  claim a global verified-email flag.


Data-isolation invariants:

1. Every tenant business row has exactly one canonical path to a Profile.
2. Every Workspace belongs to exactly one Profile.
3. Every Task belongs to one Workspace; its Client/Project, if present, must
   belong to the same Profile.
4. Task creators, assignees, commenters, deliverable uploaders, and internal
   reviewers must hold the required active access to the Task's Workspace.
5. Public Client/guest access is limited by a hashed, expiring, revocable,
   capability-scoped credential; knowing a UUID is never authorization.
6. API reads start from a queryset already restricted to authorized Profile
   and Workspace IDs. Cross-tenant identifiers return a non-enumerating `404`
   rather than fetching globally and checking afterward.
7. Serializer input never supplies a trusted tenant ID. The server derives
   ownership from the authorized parent resource.
8. Role changes, invitation acceptance, ownership transfer, and last-owner
   checks execute transactionally and use locking where races are possible.
9. Django Admin is a platform-operations surface, not a substitute tenant UI.
   Tenant-wide business-model access is limited to platform superusers until a
   separately reviewed tenant-scoped Admin implementation exists.
10. Deletion must not cascade from a departed user into a whole tenant or from
    a Client into legally relevant finance history without an approved policy.
11. Audit records are append-oriented, retain tenant context and actor
    snapshots, and must not depend only on an unvalidated generic entity ID.


Database and application enforcement split:

- PostgreSQL should enforce unique active membership pairs, valid
  invitation-token hashes, required tenant FKs after backfill, and useful
  tenant indexes.
  Multiple Owners are accepted; the at-least-one-active-Owner invariant is
  preserved transactionally by the service layer.
- Cross-table invariants such as “assignee is a member of the Task workspace”
  require a transactional service/validator unless the final schema adopts
  deliberate composite keys. They must also have negative integration tests.
- Text choices alone are application validation, not PostgreSQL CHECK
  constraints. Critical role/status constraints should be explicit in the
  approved migration design.


Staged migration strategy under the accepted decision:

1. Freeze the final role, owner, delete/retention, Project, and finance-scope
   decisions. Back up and inventory the target environment; never edit any
   applied `0001_initial.py`.
2. Add `Profile` and `ProfileMembership`, plus nullable tenant FKs required for
   transition. Keep existing relationships operational during this additive
   phase.
3. Produce an explicit Workspace → Profile mapping. Do not automatically merge
   workspaces merely because they share an owner. A one-Profile-per-Workspace
   fallback is isolation-safe but should be used only with owner approval.
4. Create owner/profile memberships from the approved mapping and report all
   conflicts between `Workspace.owner` and OWNER membership rows.
5. Map Client rows explicitly because the current schema contains no reliable
   path from Client to Workspace/Profile. Derive Invoice and Payment scope only
   after Client mapping is validated. Treat unmappable rows as a blocking
   reconciliation list, not as a guessed tenant.
6. Derive Task/Review scope through Workspace and report users acting outside
   membership. Decide whether each mismatch is corrected, grandfathered, or
   rejected before enabling constraints.
7. Backfill explicit tenant context for tenant AuditLog rows where the target
   can be resolved; retain clearly classified global/auth events separately.
8. Validate orphan counts, duplicate memberships, owner count, cross-tenant
   references, token exposure, and delete behavior. Rehearse on a copy of
   representative data.
9. Add non-null constraints, uniqueness/check constraints, and indexes only
   after validation is clean. Switch services/querysets to the new canonical
   ownership path.
10. Remove/deprecate `Workspace.owner` or other transitional columns in a
    later migration only after code and data no longer depend on them.


Required tests across the full staged tenant rollout:

- Migration tests for an empty database and representative populated data,
  including a reversible additive phase and an explicit orphan report.
- Profile/Workspace membership and ownership-transfer concurrency tests.
- Full role matrix plus cross-Profile and cross-Workspace read/write/IDOR
  negative tests for every business resource.
- Actor-membership validation for Task creation, assignment, comments,
  deliverables, and reviews.
- Client/Invoice/Payment same-tenant tests and deletion/retention tests.
- Invitation expiry/revoke/replay/concurrent-accept tests and public-link token
  scope/revoke/expiry tests.
- Authentication regression tests proving that existing session login/logout
  behavior is unchanged.


Historical owner-review checklist (resolved or narrowed on 2026-10-16):

1. Approve Profile/Organization as tenant root and define its user-facing name.
2. Confirm that a User may join multiple Profiles and whether a default/home
   Profile is needed for navigation.
3. Approve the two-level role vocabulary and the mapping from current roles;
   decide whether Profile admins automatically access workspace content.
4. Choose one primary owner versus multiple owners, and approve ownership
   transfer/last-owner rules.
5. Decide whether every membership requires invitation acceptance, including
   existing users in the same Profile, and whether a Workspace invite may
   atomically create the required base ProfileMembership or must follow a
   separate Profile invitation.
6. Confirm that Client is Profile-scoped and whether Project is required; if
   it is, decide whether Projects span multiple monthly Workspaces.
7. Confirm Invoice/Payment scope, invoice-number uniqueness, and whether an
   invoice can aggregate Tasks across Workspaces.
8. Approve two separate public-link aggregates and their exact capability,
   expiry, rotation, and revocation policies; decide whether Client portal
   access is token-only, account-backed, or supports both through explicit
   separate flows.
9. Approve soft-delete/hard-delete/retention policies for Profile, Workspace,
   Client, Task, finance records, and AuditLog.
10. Approve the mapping/backfill source for every existing Workspace and
    currently unscoped Client/AuditLog row.
11. Separately approve canonical Task/Review states and the event that may
    complete a Task or trigger payroll; this was required before those APIs.
    HT-TASK-P2-03 later resolved the internal state/completion contract without
    defining a Payroll trigger.


Resolution of that checklist:

- Items 1-11 are approved at the architecture level by the authoritative
  decision above. Profile is the canonical model term; any later UI label does
  not change the tenant boundary.
- The approved policy resolves Profile multi-membership, multiple Owners,
  Profile administrator inheritance, Profile invitation consent, Client and
  Project ownership, Workspace-scoped Invoice ownership, separate public-link
  principals, default soft delete, no guessed backfill, and the high-level
  Task/Review loop.
- The later owner delegation approved the Workspace role compatibility mapping,
  read-only Viewer boundary, invitation role ceilings/TTL/resend limits/rates/
  minimum metadata retention, cross-tenant non-disclosure, and platform-only
  global Django Admin boundary. Those items are no longer pending.
- At this historical checkpoint, details intentionally still downstream were:
  exact Task visibility and
  contributor attribution; concrete Review role/states and payroll trigger;
  general Profile CRUD/settings, self-leave and Profile invitation/rejoin
  policy beyond the implemented bounded lifecycle; verified-email and
  unregistered-recipient onboarding; remaining Invitation delivery/history/
  purge mechanics; invoice numbering/detailed billing; Client Portal and Guest
  Review exact actions/default expiry; and broader retention/legal-hold policy.


---

# Decision: Tenant Capability, Scoped Access, and Profile Invitation Contract

Date:

2026-10-17


Status:

`ACCEPTED — APPROVED BY OWNER DELEGATION` (`HT-RBAC-DESIGN-P0-01`)


Scope and authority:

The owner explicitly delegated the remaining RBAC choices to the Technical
Advisor on 2026-10-17. This entry records the resulting accepted design and
authorizes only `HT-RBAC-P1-03` Tenant Access Context and Scoped Service
Foundation. At approval time this entry did not claim runtime implementation;
the verified implementation outcome is recorded below. It does not authorize a
new API, model, migration, data change, development migration apply, or
Invitation flow. The 11 accepted Profile/Workspace decisions above remain
authoritative. Full matrix, invariants, planned routes, tests, and rationale
are in `documentation/RBAC_DESIGN.md`.


Reconciliation checkpoint — 2026-10-17:

- All 11 accepted groups were compared line-by-line with `RBAC_DESIGN.md`.
  The recorded pre-correction statuses are: 1 `MATCH`, 2 `MATCH`, 3 `MATCH`,
  4 `CONFLICT`, 5 `MATCH`, 6 `NOT DOCUMENTED`, 7 `NOT DOCUMENTED`,
  8 `NOT DOCUMENTED`, 9 `NOT DOCUMENTED`, 10 `MATCH`, and
  11 `NOT DOCUMENTED`.
- Group 4 was a labeling conflict only: the proposal had marked the stronger
  “usable Owner” concept, including `User.is_active`, as approved. The approved
  rule is at least one active Owner membership. The later delegated
  deactivation/session target is recorded separately and cannot weaken that
  approved membership invariant.
- Groups 6–9 and 11 were compatible but incomplete. The design now explicitly
  records Client→Project cardinality, Workspace-scoped finance, both Client
  Portal access modes and independent link principals, complete delete/
  retention boundaries, and completion only after Deliverable approval.
- Group 10 was already represented in the rollout plan and is now also visible
  in the approved baseline. After these documentation corrections, all 11
  groups are `MATCH`; none requires owner re-approval. The detailed comparison
  table is in section 2.2 of `RBAC_DESIGN.md`.


Approved delegated decisions — 2026-10-17:

1. **APPROVED BY OWNER DELEGATION:** Profile Owner/Admin administer Workspace
   content within the same Profile. Sensitive Finance authority is not granted
   to Profile Admin implicitly.
2. **APPROVED BY OWNER DELEGATION:** An ordinary Profile Member must have a
   valid Workspace membership to access work in that Workspace.
3. **APPROVED BY OWNER DELEGATION:** Workspace Admin administers only its own
   Workspace; Editor performs work; Viewer is read-only.
4. **APPROVED BY OWNER DELEGATION:** Only an actor with Review capability may
   approve a Deliverable, and the submitter may not approve their own
   Deliverable. The concrete role/states were intentionally left to the
   dedicated Task/Review task and are now resolved by the later
   HT-TASK-P2-03 decision below.
5. **APPROVED BY OWNER DELEGATION:** Profile creation creates the initial Owner
   atomically in the same transaction.
6. **APPROVED BY OWNER DELEGATION:** Leave, deactivate, demote, or remove is
   rejected when it would violate the last-active-Owner invariant.
7. **APPROVED BY OWNER DELEGATION:** User deactivation must revoke continued
   session usability and must not cascade-delete business or historical data.
   The required account-lifecycle service is later implementation work.
8. **APPROVED BY OWNER DELEGATION:** A Profile Invitation is email-bound, uses
   a one-time expiring credential, enforces a role ceiling, and cannot grant
   `OWNER`.
9. **APPROVED BY OWNER DELEGATION:** Profile Owner may invite `ADMIN` or
   `MEMBER`; Profile Admin may invite only `MEMBER`.
10. **APPROVED BY OWNER DELEGATION:** Direct Workspace add applies only to a
    User with active ProfileMembership in that same Profile.
11. **APPROVED BY OWNER DELEGATION:** Invitation TTL is 7 days; resend/reinvite
    invalidates the previous credential; initial limits are 5 attempts per
    recipient email per 24 hours and 30 invitations per inviter per 24 hours.
12. **APPROVED BY OWNER DELEGATION:** Terminal Invitation metadata is retained
    for at least 12 months. No automated purge is implemented or authorized by
    `HT-RBAC-P1-03`.
13. **APPROVED BY OWNER DELEGATION:** Every current and future tenant API must
    not disclose cross-tenant object existence. Django Admin is a
    platform-operations surface, not tenant RBAC.
14. **APPROVED BY OWNER DELEGATION:** Until tenant-scoped Admin exists,
    tenant-wide Django Admin business-model access is restricted to platform
    superusers.

Compatibility boundary without a schema change:

- `WorkspaceMember.ADMIN` is effective Workspace Admin.
- `WorkspaceMember.MEMBER` is effective Editor.
- `WorkspaceMember.VIEWER` is effective read-only Viewer.
- Legacy `WorkspaceMember.OWNER` fails closed, is never newly assigned, and
  requires explicit later reconciliation if inventory discovers a row.
- Profile Owner/Admin may assign Workspace `ADMIN`, `MEMBER`, or `VIEWER`.
  Workspace Admin may assign only `MEMBER` or `VIEWER` within its own
  Workspace. No supported actor may assign Workspace `OWNER`.
- Under least privilege, Profile Admin may manage an ordinary Profile
  `MEMBER`; it cannot grant or alter Profile `ADMIN` or `OWNER`.

Historical production dependency and implementation boundary:

- Profile Invitation is not implemented by `HT-RBAC-P1-03`.
- At that checkpoint, persisted verified-email identity and reviewed account
  binding were required before enabling Profile Invitation in production. A
  hash-only token remains insufficient proof. The later authorized
  `HT-INV-P2-04` implementation uses the narrower per-invitation proof recorded
  below: an active authenticated account whose current normalized email is the
  sole account match plus a one-time token whose delivery state is `SENT`.
  This does not establish global email verification, and production operation
  still requires a real configured mail provider whose delivery has been
  verified.


Source findings at the design checkpoint before `HT-RBAC-P1-03` implementation:

- DRF authenticates by Django session and denies anonymous access by default,
  but no tenant authorization, Workspace route, or Invitation model/API exists.
- Profile Owner/Admin inheritance, ordinary-member explicit Workspace access,
  cross-Profile isolation, invitation consent, and direct-add boundaries are
  already approved.
- The delegated compatibility mapping now defines the effective meaning of
  `WorkspaceMember.ADMIN/MEMBER/VIEWER`; legacy `OWNER` fails closed.
  `Workspace.owner` remains transitional data, not an authorization source.
- `update_profile_membership()` currently resolves membership ID globally;
  `add_workspace_member()` resolves Workspace ID globally and accepts an
  already-resolved unscoped target User before actor scope is established.
  They are not exposed by an API today, but both boundaries must be refactored
  so lookup/exception differences cannot disclose cross-tenant existence.
- Direct ORM/bulk writes, User deactivation, and global Django Admin operations
  can bypass foundation service invariants. These paths need a separately
  enforced service/platform-operator boundary before tenant APIs open.


Implementation outcome — 2026-10-18:

- `backend/apps/workspace/access.py` implements resolver-produced immutable
  Profile/Workspace contexts, scoped selectors and DB-revalidated read/edit/
  member-management capabilities. Forged, cross-tenant, inactive and stale
  contexts fail closed.
- `update_profile_membership()` now establishes actor/Profile scope before
  target lookup, applies the approved Profile Admin ceiling, and preserves the
  locked last-active-owner/audit invariants.
- `add_workspace_member()` now resolves a scoped Workspace and active
  same-Profile `target_profile_membership_id`, enforces Profile/Workspace role
  ceilings, rejects legacy `OWNER`, and handles duplicate/concurrent adds with
  one stable conflict and no duplicate audit.
- Final PostgreSQL verification passed 51/51 targeted Workspace tests and
  80/80 full tests, plus dependency, compile, system and migration-drift checks.
- No model, migration, API route, authentication mechanism or development data
  changed; at that checkpoint, `workspace.0002` was unapplied to development.


Approved foundation contract and deferred follow-ons:

- Profile Owner governs Owners and the Profile, and inherits management of all
  same-Profile Workspaces. Profile Admin inherits Workspace management but no
  Owner governance. Profile Member receives no Workspace access without an
  explicit, effective Workspace membership.
- Retain Workspace Admin as a narrow, single-Workspace manager; treat
  Workspace Member as Editor; enable Viewer only as read-only; and treat
  Workspace Owner as legacy fail-closed data that no supported service assigns.
  Endpoint-specific Viewer fields/downloads remain denied until reviewed.
- Resolve Profile from nested URL plus an active ProfileMembership on every
  ordinary tenant-resource request. Scope querysets before object lookup,
  derive Task/Review through Workspace, and resolve request-body relationships
  from same-tenant querysets. The only proposed pre-membership contexts are
  creation of a new Profile with its initial Owner and a recipient's own
  sanitized invitation inbox/accept/decline; neither grants access to an
  existing tenant before membership commits. Selected Profile state and
  knowledge of a UUID never grant access.
- Never disclose cross-tenant object existence. The proposed HTTP mapping uses
  the same `404` for nonexistent and outside-scope URL resources, `403` for a
  visible object whose action is forbidden, and generic field-level `400` for
  nonexistent/out-of-scope body references. Exact shared error envelopes and a
  `409` domain-conflict shape remain for the API foundation task.
- Sensitive mutations re-check authorization and same-tenant invariants inside
  transactions, use Profile-first lock ordering, and write material AuditLog
  events atomically. Application bulk/raw/direct writes are not supported
  mutation paths.
- Profile Invitation is separate from Workspace membership. Only after the
  recipient accepts and gains active Profile membership may a Profile
  Owner/Admin direct-add that User to a Workspace.
- The future Invitation credential design uses at least 256 bits of randomness
  and stores only a unique SHA-256 digest. Credentials are never logged or
  serialized and are accepted or declined only by CSRF-protected POST from the
  matching authenticated User.
  Proposed terminal states are `ACCEPTED`, `DECLINED`, `EXPIRED`, and
  `REVOKED`; replacement rotates the token rather than reviving a record.
- The future Invitation acceptance service locks Profile → Invitation →
  relevant memberships, activates at most one membership using the
  still-pending history strategy,
  consumes the invitation, and writes audit events in one transaction.
  Concurrent transitions have one terminal winner and replay never creates
  another membership.


Resolution of the former owner-review checklist:

- The Workspace role vocabulary/action ceiling, Profile/Workspace inherited
  management boundary, initial-Owner transaction, last-active-Owner guard,
  User-deactivation target, invitation role/TTL/resend/rate/retention ceilings,
  cross-tenant non-disclosure, and global Django Admin boundary are accepted by
  owner delegation. They must not be sent back for re-decision.
- At this historical design checkpoint the concrete reviewer role and
  Task/Review states remained downstream. HT-TASK-P2-03 later fixed the
  internal manager/Editor split and state machine; external review and Payroll
  effects remain downstream.
- At the `HT-RBAC-P1-03` checkpoint, verified-email/account binding was a
  production dependency and Invitation was not implemented. This historical
  statement is superseded for the bounded `HT-INV-P2-04` acceptance proof by
  the later decision below; token hashing remains mandatory and is never a
  substitute for authenticated recipient matching or actual email delivery.
- Remaining downstream gates cover Task soft delete/cancellation/comments/
  Marketplace/media and external Client/Guest review; lifecycle policy beyond
  the implemented bounded Profile/Workspace
  archive/restore and Workspace-member revoke/reactivate behavior (including
  self-leave, retention/purge, and Profile-membership rejoin/history);
  Invitation onboarding,
  delivery, inviter revalidation, exact state/history and purge mechanics;
  exact API envelopes/platform-operator API bypass; Invoice numbering/billing;
  Client Portal/Guest Review capabilities/default expiry; and broader
  retention/legal-hold/purge policy. None blocks the scoped access/service
  foundation authorized here.


Consequences:

- `HT-RBAC-P1-03` implemented only reusable access contexts, tenant-scoped
  selectors/capabilities, scoped membership-service refactors, and regression
  tests under the accepted contract. This decision does not authorize routes,
  models, migrations, data changes, or Invitation implementation.
- At completion of `HT-RBAC-P1-03`, the Authentication/Health API contract was
  unchanged. The owner later authorized `HT-API-P1-04`, which added four
  read-only tenant routes with no new `AllowAny`; this chronology does not
  alter the accepted RBAC decision.
- Client/Project/Finance/Audit APIs remain closed until each domain has its
  approved canonical tenant path.
- The safe implementation order is: delegated design approval → access
  context/scoped selectors → membership-service refactor and IDOR tests →
  separately approved target inventory/backup and `workspace.0002` apply before
  any development Workspace API exercise → minimal Profile/Workspace reads →
  separately authorized schema-free Workspace write/member-manager slice →
  Owner-approved lifecycle/period schema and implementation → separately
  approved development application of `workspace.0003` → Invitation or later
  Task and tenant-domain work under their own gates.
- Any existing row that cannot be mapped from verified evidence remains an
  operational blocker for its constraint/backfill phase. It is not permission
  to synthesize a tenant mapping.


Operational rollout checkpoint — 2026-10-19:

- Owner authorized a development-only, condition-gated rollout of the existing
  `workspace.0002_profile_workspace_foundation` migration through HT-DB-P1-05.
  This does not change any accepted tenancy/RBAC decision or authorize a new
  migration/API.
- The target local Compose database was re-inventoried: 3 active Users and no
  Workspace or other checked business rows. No mapping was needed or
  synthesized.
- A Git-ignored custom-format backup passed hash, TOC, and full archive-read
  verification. An isolated full restore rehearsal reproduced the expected
  pre-migration state and its temporary database was removed.
- Runtime configuration was supplied only to disposable processes; no `.env`
  or secret was persisted/logged and no credential was reset. The exact plan
  matched the reviewed additive migration, after which `workspace.0002` was
  applied to development and its schema/constraints/data were post-checked.
- Direct development smoke and current PostgreSQL regressions passed (21/21
  targeted read API, 29/29 Authentication/API Foundation, 101/101 full suite).
  This closes only the authorized development rollout and does not change an
  architecture decision or authorize another target. It did not itself open a
  write/Invitation API; the later HT-WORK-P2-02 authorization is recorded
  separately below.


Historical Workspace write/member schema-free checkpoint — 2026-10-19
(superseded for current source behavior):

- After accepting HT-DB-P1-05, the Owner explicitly authorized
  `HT-WORK-P2-02` for the schema-free Workspace write and membership-management
  subset. This is implementation authorization under the existing delegated
  RBAC decisions, not approval of a new lifecycle, retention, period, rejoin,
  or deletion policy.
- At that checkpoint, endpoints included `POST` Workspace collection, `PATCH` Workspace
  detail, `GET`/`POST` Workspace members, and `PATCH` Workspace-member detail.
  Strict serializers allow only `name`/`description`,
  `target_profile_membership_id`/`role`, or `role` as applicable; Profile,
  transitional owner, actors, IDs, timestamps, and unknown fields remain
  server-controlled or rejected.
- Profile Owner/Admin may create and edit Workspaces and manage supported
  `ADMIN/MEMBER/VIEWER` assignments in their Profile. The assigned Workspace
  Admin may edit that Workspace's metadata and manage only `MEMBER/VIEWER`.
  Editor, Viewer, unassigned Profile Member, legacy Workspace `OWNER`, and
  platform staff/superuser flags grant no additional capability.
- Manager roster queries retain current actor authority in SQL, include only
  supported assignments backed by an active User and active same-Profile
  ProfileMembership, and return no User ID/email/username/PII. Locked services
  revalidate tenant scope and write atomic Workspace/membership AuditLog events.
  API mapping is fail-closed: invalid body `400`, visible forbidden action
  `403`, unknown/wrong-parent/out-of-scope URL resource `404`, duplicate direct
  add `409`.
- Verification passed 111/111 targeted Workspace tests, 29/29
  Authentication/API Foundation regressions, and 140/140 full PostgreSQL tests,
  plus Django system and migration consistency checks. No model, migration,
  authentication, or development-data change occurred; development remains at
  applied `workspace.0002` with 3 Users and zero business rows.
- At that historical checkpoint, no lifecycle decision had yet been inferred:
  `Profile` lacked an active lifecycle, `Workspace` lacked archive state and a
  canonical month/period, `WorkspaceMember` lacked active/history state, and no
  `workspace.0003` existed. The Owner subsequently approved the bounded
  schema-dependent behavior recorded below; broader retention, purge,
  self-leave, and Profile-membership rejoin policy remain separate.


Historical schema-dependent lifecycle/period source checkpoint — 2026-10-19:

- **APPROVED AND IMPLEMENTED IN SOURCE:** `Profile.status` and
  `Workspace.status` use `ACTIVE`/`ARCHIVED`. Profile archive/restore is
  Owner-only; Profile Admin cannot perform it. Profile Owner/Admin may
  archive/restore a same-Profile Workspace; Workspace Admin cannot. Archived
  rows remain tenant-scoped/readable, while an archived Profile blocks normal
  child writes and an archived Workspace blocks normal metadata/membership
  mutations. Hard delete is not exposed by the tenant API/service contract;
  existing platform/Admin destructive paths remain outside this task and
  require separate control.
- **APPROVED AND IMPLEMENTED IN SOURCE:** every supported new Workspace has an
  immutable canonical monthly `period` represented by the first day. A Profile
  may have at most one Workspace for a non-null period, including archived
  rows. Null exists only to preserve unresolved legacy rows; no backfill month
  is guessed, and direct ORM/bulk/raw paths that bypass supported validation
  remain outside the mutation contract.
- **APPROVED AND IMPLEMENTED IN SOURCE:** `WorkspaceMember.is_active` retains
  one `(workspace, user)` history row. DELETE soft-revokes effective access;
  later direct-add reactivates that same row with the requested permitted role.
  Actor ceilings, Profile-first locking, concurrent-conflict behavior, and
  material lifecycle/membership AuditLog events are enforced transactionally.
- Additive `workspace.0003_workspace_lifecycle_and_period` creates only the
  approved fields, checks, conditional Profile/period uniqueness, and indexes.
  An isolated PostgreSQL `0002 → 0003` migration test preserved legacy
  Workspace/WorkspaceMember and Task → Deliverable → Review relationships
  without assigning a period.
- Verification passed `pip check`, Django system check,
  `makemigrations --check --dry-run`, 140/140 Workspace tests in 79.278s, and
  169/169 full PostgreSQL tests in 82.920s.
- **ROLLOUT BOUNDARY:** the latest successful post-suite development inventory
  on 2026-10-19 showed 27 applied migrations with `workspace.0002` applied and
  `workspace.0003` absent, 3 Users and zero checked business rows/test
  databases. A read-only check on 2026-10-20 found the existing development
  PostgreSQL container stopped; it was not started or changed. Production was
  not touched. The source implementation status is therefore `IMPLEMENTATION
  COMPLETE — PENDING DEVELOPMENT MIGRATION APPROVAL`; this checkpoint is not
  permission to apply `0003` anywhere.


Controlled Workspace 0003 development rollout checkpoint — 2026-10-20:

- **OWNER AUTHORIZATION EXECUTED WITHIN BOUNDARY:** the Owner approved a
  condition-gated application of the existing
  `workspace.0003_workspace_lifecycle_and_period` migration to the identified
  development database only. The authorization did not include production,
  another target, a new migration, fixture creation, or feature implementation.
- Runtime identity, 27-migration pre-state, 3 active Users/2 sessions/zero
  business rows, physical schema, additive plan, fresh verified backup and full
  restore rehearsal all passed before apply. No tenant/month mapping was needed
  or synthesized.
- `workspace.0003` was applied successfully. Development now has 28 migrations;
  the four fields, three validated checks, partial unique Profile/month index
  and three lookup indexes are present and valid/ready. Inventory stayed
  unchanged and post-check found no anomaly or temporary database.
- Direct non-mutating development request-stack smoke and current isolated
  PostgreSQL regressions passed: 17/17 lifecycle/schema, 140/140 Workspace,
  29/29 Authentication/API Foundation, and 169/169 full suite.
- This closes only `HT-DB-P1-06` at its Owner review gate. It changes no
  tenancy/RBAC decision and authorizes no Invitation, Task/business feature, or
  rollout to another environment.


---

# Decision: Task Management and Internal Approval Workflow

Date:

2026-10-21


Status:

`IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION APPROVAL`


Approved scope and business boundary:

1. A Task belongs to exactly one Workspace and derives exactly one Profile
   through that Workspace. Supported APIs do not move/re-parent a Task.
2. The internal state flow is `PENDING -> ASSIGNED -> WORKING -> REVIEW`.
   Internal approval moves the Task to `COMPLETED`; request changes moves it
   back to `WORKING` for revision/resubmission. A Task cannot complete before
   its latest submitted Deliverable is approved.
3. Profile Owner/Admin and an assigned Workspace Admin manage Tasks and perform
   internal Review in an active same-Profile Workspace. An ordinary active
   Profile Member with effective Workspace `MEMBER` (Editor) capability may
   execute only a Task for which they are the current active assignee.
4. The current active assignee alone starts and submits. An internal reviewer
   cannot approve or request changes on their own Deliverable. Only the latest
   submitted revision may be decided, and repeated/stale decisions are
   rejected.
5. All callers with effective Workspace read access may read the Task and its
   Deliverable/internal Review history. Viewer is read-only; an unassigned
   ordinary Profile Member receives no fallback access.
6. Internal Review is not Client Portal or Guest Review approval. It does not
   send work to a client and does not create Invoice, Payment, Payroll, or
   compensation calculations. Those contracts remain separate.
7. This slice has no arbitrary status update, public cancellation, hard delete,
   soft-delete implementation, Comments API, Marketplace/claim, actual file
   upload/media pipeline, external review, Invitation, Finance, frontend, or
   Authentication change.


Implementation/security consequences:

- SessionAuthentication, global `IsAuthenticated`, session CSRF, existing
  tenant access contexts and generic IDOR-safe `404` remain unchanged.
- Manager, execute and review capabilities are action-specific. Inherited
  manager authority never implies contributor attribution; execution still
  requires ordinary Profile Member + Workspace Editor + active Task assignment.
- State transitions, assignment replacement, revision allocation, Review
  creation, Task/Deliverable synchronization and AuditLog writes are atomic and
  revalidated under row locks. Audit failure rolls back the mutation.
- Actor references use `PROTECT`. Task/Assignment/Comment Admin is
  inspection-only, and Workspace hard delete is disabled in Django Admin to
  avoid cascade deletion of workflow history. This is bounded protection, not
  a full Task soft-delete/retention implementation.
- Public API output uses current ProfileMembership IDs for tenant attribution
  and omits global User ID/PII. A deactivated/stale membership serializes as
  null rather than exposing its historical tenant identifier.


Schema and migration decision:

- Only new additive migrations are used:
  `tasks.0002_task_workflow_foundation` and
  `reviews.0002_review_workflow_foundation`; no applied migration is edited.
- At most one current active TaskAssignment is enforced. During migration all
  legacy assignments become inactive so the system does not guess which row is
  current; new service-created assignments default active.
- New Deliverables use positive sequential revisions unique per Task. Existing
  Deliverables retain `revision=NULL`; migration does not invent order.
- One internal Review per Deliverable and status/priority/revision checks are
  database-enforced after apply.
- Before any persistent rollout, inventory invalid status/priority values,
  duplicate Reviews per Deliverable, legacy assignments and Deliverable
  revision state. A conflict requires explicit reconciliation/Owner review; no
  record may be silently deleted, deduplicated, activated or renumbered.


Current evidence and rollout boundary:

- Targeted Task service/API/migration verification passes 33/33 in 7.673s;
  existing Authentication/API/Workspace regression passes 169/169 in 87.783s;
  and final full PostgreSQL passes 202/202 in 92.343s. Dependency, Django
  system and migration-drift checks, test-database cleanup, and independent
  final code review pass.
- Development has `workspace.0003` but only `tasks.0001` and `reviews.0001`;
  both new workflow migrations remain unapplied. Neither development nor
  production migration apply is authorized by this task.
- Read-only `showmigrations` and final counts reconfirm that state;
  `migrate --plan` succeeds and lists only additive `tasks.0002` followed by
  `reviews.0002`. No migration was applied.
- Stop at `IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION APPROVAL`.
  A separate controlled rollout must identify
  the exact target, inventory, back up, review the plan, apply, smoke, and
  regress before claiming deployment.


---

# Decision: Profile Invitation and Membership Onboarding

Date:

2026-10-21


Status:

`IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION APPROVAL`


Authority and scope:

The Owner explicitly authorized `HT-INV-P2-04` as a backend implementation
task. This decision applies the already-approved Invitation role, lifetime,
abuse-control, retention, tenancy, and consent boundaries without changing
Django SessionAuthentication or introducing a second authorization model. It
does not authorize a migration on a persistent development/production database
or any Client, Finance, Portal, frontend, or unrelated workflow work.


Accepted implementation contract:

1. Profile Owner may issue and manage invitations requesting `ADMIN` or
   `MEMBER`; Profile Admin may issue and manage only `MEMBER`. `MEMBER` is the
   default. Invitation never grants `OWNER`, Workspace roles grant no Profile
   invitation capability, and Django `is_staff`/`is_superuser` is not tenant
   authorization.
2. The lifecycle is `PENDING` to exactly one of `ACCEPTED`, `DECLINED`,
   `REVOKED`, or `EXPIRED`. The default TTL is seven days. A resend creates a
   new record and credential linked by immutable replacement history; it
   revokes an old still-pending record or replaces an expired record rather
   than reviving or extending the old credential.
3. Credentials contain at least 256 bits of cryptographic randomness. Only a
   unique SHA-256 digest is stored. Raw credentials are excluded from models,
   manager responses, AuditLog metadata, logs, documentation, and exception
   details and are single-use through locked terminal-state transitions.
4. Acceptance/decline requires an active authenticated User whose freshly read
   current email normalizes to the invitation email and resolves to exactly
   that one account. A pre-bound `recipient_user`, when present, must also be
   the actor. The invitation must have delivery state `SENT`, and the actor
   must present the one-time credential received through the configured email
   channel. These facts form proof scoped only to that invitation; they do not
   create or assert a persistent/global verified-email flag. Token possession
   is not authentication.
5. An invitation may be issued before its recipient account exists. After the
   recipient registers/signs in with the uniquely matching normalized email,
   the same authenticated-plus-email-delivered-token proof applies. Ambiguous
   case-insensitive account matches, changed/mismatching emails, inactive
   accounts, a non-`SENT` delivery, and a mismatching stored account binding
   fail closed.
6. No recipient inbox endpoint is exposed. Without a persistent global
   verified-email signal, listing invitations from only a self-asserted account
   email would be a wider disclosure than the one-invitation token proof. The
   public contract therefore exposes only authenticated token accept/decline
   actions and no anonymous preview/inspection route.
7. Acceptance never changes an existing active Profile membership. With no
   history it creates one membership at the requested role. With exactly one
   inactive non-Owner history row, it reactivates that same row only when its
   stored role exactly equals the invitation role. Multiple inactive rows, a
   role mismatch, or inactive `OWNER` history fail closed; history is not
   deleted or silently rewritten.
8. Rejoining a Profile does not restore historical Workspace authority.
   Acceptance locks and soft-revokes any still-active same-Profile
   `WorkspaceMember` rows for that User and writes audit events. A later
   Workspace direct-add remains a separate explicit manager action.
9. The original inviter's active same-Profile membership, active User, and
   authority for the requested role are revalidated when an invitation is
   accepted. Every manager mutation independently revalidates the current
   actor under locks. An archived Profile blocks create, revoke, resend, and
   acceptance; restoration never revives a terminal invitation.
10. Issuance enforces the approved rolling 24-hour ceilings of five
    invitations per normalized recipient email and 30 invitations per inviter.
    Create/resend also use authenticated/cache throttles, and accept/decline
    token attempts share an authenticated-user five-per-day throttle. Database
    counts and PostgreSQL locking protect the issuance ceilings; the default
    process-local cache remains an explicit multi-worker deployment limitation.
11. Terminal metadata follows the approved minimum 12-month retention policy.
    No automatic purge, anonymization schedule, or legal-hold rule is inferred
    by this task.
12. Delivery is scheduled with `transaction.on_commit`, so a rolled-back
    invitation is not emailed. The persisted state distinguishes `QUEUED`,
    `SENT`, and `FAILED`; a failed send is recorded and reported generically,
    never claimed as sent. Console, dummy, and file backends are refused for
    Invitation delivery; locmem is restricted to isolated testing. The source
    abstraction exists, but real SMTP/provider delivery is not yet verified.


Current API contract — six route shapes:

```text
GET/POST /api/v1/profiles/{profile_id}/invitations/
GET      /api/v1/profiles/{profile_id}/invitations/{invitation_id}/
POST     /api/v1/profiles/{profile_id}/invitations/{invitation_id}/revoke/
POST     /api/v1/profiles/{profile_id}/invitations/{invitation_id}/resend/
POST     /api/v1/invitations/accept/
POST     /api/v1/invitations/decline/
```

All routes retain SessionAuthentication, deny anonymous access, enforce CSRF
on unsafe methods, return non-cacheable responses, and use strict inputs.
Manager querysets are Profile-scoped; Admin visibility is additionally limited
to `MEMBER` invitations. Wrong-parent/cross-tenant objects are not disclosed.
Manager output is sanitized and contains neither raw credential nor digest.


Schema, audit, and rollout boundary:

- `ProfileInvitation` is implemented in the existing Workspace app with
  tenant/account/inviter relationships, requested role, digest, lifecycle,
  expiry, delivery metadata, terminal actors/timestamps, and replacement
  lineage. Database checks/unique constraints protect allowed roles/states,
  terminal/delivery consistency, expiry ordering, credential uniqueness, and
  at most one pending Profile/email or bound Profile/User invitation.
- Locked services write material invitation, Profile membership, and stale
  Workspace-access revocation events atomically with their state mutations.
  Recipient email and raw/digested credentials are not stored in AuditLog.
- The additive source migration is
  `workspace.0004_profileinvitation`. It creates the new aggregate only and
  performs no guessed mapping/backfill. As of this checkpoint it is not
  applied to the persistent development database; production is untouched.
- Verification is complete: targeted Invitation model/service/API/migration
  tests pass 39/39, Authentication/API passes 29/29,
  Workspace/RBAC/Task/Review passes 173/173, and the full PostgreSQL suite
  passes 241/241. Dependency, Django system, and migration-drift checks pass.
  The persistent development database is reconfirmed unchanged at 30 migration
  records with `workspace.0004` unapplied and no Invitation table. The status
  is therefore `IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION
  APPROVAL`; this is not authorization to apply the migration or configure a
  real provider.

Operational supersession note (2026-10-23): the Owner later authorized
HT-DB-P1-08, which backed up/rehearsed and applied `workspace.0004` to the
development database. Production and every other target remain unauthorized.


---

# Decision: Account Email Verification and Password Recovery Foundation

Date:

2026-10-23

Implementation reconciliation: 2026-10-24


Status:

`HT-AUTH-P1-02` implementation is complete. Its original implementation gate
did not authorize a persistent migration. The Owner subsequently conditionally
authorized development-only `HT-DB-P1-09`: fresh inventory, verified backup,
restore/migration rehearsal, and exact plan were required before applying
`accounts.0002`. Those gates passed and the exact migration was applied to
development at 2026-10-24 06:30:28.634074 UTC. No production or other persistent
target is authorized. This records the actual rollout authorization/status;
the ten identity/security decisions below remain unchanged. See `HANDOVER.md`
for current verification and the Owner Review Gate.


Decision:

1. Keep Django server-side sessions and DRF `SessionAuthentication`; do not
   introduce JWT, OAuth, a new authentication framework, or automatic login
   after password reset.
2. Email verification proves control of the currently normalized User email.
   Persist a nullable verification timestamp and normalized-email snapshot;
   verification is valid only while both exist and the snapshot still matches
   the current email. A material email change clears verification and revokes
   pending verification and reset credentials, including if the address later
   changes back to its earlier value.
3. Verification is not an activation gate in this slice. Registration still
   creates an active User, and existing unverified Users may continue to log
   in. The three legacy development Users are not auto-verified, deactivated,
   or backfilled.
4. Use a purpose-bound `AccountSecurityToken` for `EMAIL_VERIFICATION` and
   `PASSWORD_RESET`. Generate at least 256 bits of randomness, persist only a
   purpose-separated SHA-256 digest, bind to User and normalized-email
   snapshot, require successful delivery before consumption, and enforce
   expiry, rotation, replay protection, and one terminal transition under
   transaction locks. Password-reset rows also store a SHA-256 fingerprint of
   the encoded Django password state; verification rows must not store one.
5. Email-verification credentials expire after 24 hours. Password-reset
   credentials expire after one hour. Resend revokes the prior pending token
   and creates an independently random replacement; a consumed, revoked, or
   expired credential is never reusable.
6. Email verification request/confirm requires the authenticated User and
   CSRF. Password reset request/confirm is explicitly `AllowAny` because a
   locked-out User cannot authenticate, but both public POSTs still require
   CSRF. All four routes use strict input, no-cache responses, scoped abuse
   throttles, and sensitive-parameter protection. Reset confirmation applies
   independent submitted-token-fingerprint `10/hour` and client-address
   `30/hour` limits.
7. Password-reset request returns one neutral `202` HTTP status/body for eligible,
   missing, ambiguous, inactive, unusable-password, and delivery-failure
   cases. The API never returns a raw token, digest, email-resolution result,
   or delivery outcome. Confirmation uses a generic invalid-token error. This
   contract does not pad execution or claim timing-indistinguishability.
8. Password reset runs Django password validators and `set_password()`. It
   consumes the token atomically, creates no new session, and relies on
   Django's password-backed session authentication hash to invalidate existing
   sessions when they next authenticate. A change through `User.save()`
   revokes pending reset credentials; a direct queryset change that bypasses
   the hook still invalidates the stored fingerprint at confirmation. A
   material email change revokes both verification and reset credentials,
   including an `A -> B -> A` sequence.
9. Security state transitions write AuditLog events without raw credentials,
   digests, email addresses, or passwords. Credential email is scheduled only
   after transaction commit and reuses the configured default-mail safety
   boundary. Console/dummy/file backends are rejected; locmem remains limited
   to isolated tests.
10. Profile Invitation keeps its independent reviewed proof: authenticated
    recipient, unique current-email match, delivery `SENT`, and that
    invitation's one-time credential. HT-AUTH-P1-02 does not retroactively add
    a global-verification gate, change invitation lifecycle, or infer global
    verification from invitation acceptance. Any future stricter coupling
    requires a separately approved compatibility change.


Consequences:

- Additive `accounts.0002_accountsecuritytoken_user_email_verification` adds
  nullable User verification fields plus the account-security-token aggregate,
  checks, partial uniqueness, and indexes. Its
  `acctok_fingerprint_by_purpose` constraint requires password-state binding
  only for reset credentials. It performs no data backfill.
- `UserSerializer` exposes only the derived boolean `email_verified`; internal
  timestamps/snapshots and token records are not serialized.
- Public API allowlist gains only the two password-reset routes. Verification
  routes remain authenticated. The existing registration/login/logout/me and
  Profile Invitation contracts remain compatible.
- Malformed Unicode in public reset and Invitation recipient input is handled
  fail-closed as `400`, not an encoding-driven `500`; cache fingerprints never
  contain raw submitted email/token values.
- Final isolated PostgreSQL checks pass account security 44/44 in 32.336s,
  Authentication/API/Invitation 113/113 in 99.629s,
  Workspace/RBAC/Task/Review 173/173 in 93.895s, and full suite 286/286 in
  188.592s. `pip check`, Django system, migration-drift, and diff checks pass.
- At the historical implementation gate, development was PostgreSQL 16.14 `hustlytasker_db` at 31
  migrations (`accounts.0001`, `workspace.0001`-`0004`), 3 Users, 2 sessions,
  zero checked business/AuditLog rows, and no new columns/token table. The
  separately authorized HT-DB-P1-09 now has 32 migrations and the verified new
  schema, with unchanged Users/Sessions, no verified Users, and no token rows.
  Authorization and inventory for every other target remain separate.
- **REAL EMAIL DELIVERY NOT VERIFIED.** No real provider credential was used.
  DRF throttles currently use the default process-local cache and therefore do
  not provide distributed multi-worker enforcement. These deployment limits
  must not be described as production-verified.

---

# HT-TASK-P2-05 scope and implementation choices — 2026-10-25

Authorization: the Owner explicitly authorized Task hierarchy/deadline/priority
foundation and Project analysis only. This supersedes the proposed bundled
`HT-PROJ-P2-05` task scope; it does **not** approve a Project implementation.
The choices below implement the authorized minimal foundation and are exposed
for the current Owner review gate; they do not amend the 11 accepted tenant/
business decisions or claim a separate Owner approval of each default.

- Reuse Task as both root and subtask. Add only nullable protected self-FK;
  preserve required Task.workspace and existing references. Legacy Tasks remain
  roots with NULL parent; no inferred grouping/backfill. Maximum depth is three
  parent edges (root0, four levels), a small bounded planning hierarchy suitable
  for the thesis/AI proposal target. Same Workspace, acyclicity, self-parent and
  moved-subtree limits are validated under existing Profile→Workspace locks.
- Each node has its own unchanged assignment/execution/Deliverable/internal
  Review lifecycle. Parent may be approved with unfinished children; those
  children remain unfinished. Child request changes/completion never changes
  parent state; finishing all children never auto-completes parent. Reviewers,
  self-review restrictions, stale-revision checks and audit atomicity stay as
  implemented by HT-TASK-P2-03. There is no aggregate completion policy here.
- Existing nullable deadline and LOW/MEDIUM/HIGH/URGENT priority (MEDIUM
  default) are reused. API instants normalize to UTC; timezone-free ISO input
  retains Django's existing UTC interpretation. Service/model validation
  requires aware datetimes and supported UTC range. Parent/child deadlines
  and priorities are independent, with no implicit inheritance/clamping or
  status/priority change when overdue. This preserves existing legacy values.
- Existing managers alone create/reparent/update planning fields using current
  scoped services; an Editor assignment never grants planning/priority rights.
  Existing Task POST/PATCH remain canonical; direct-child GET is paginated.
  Flat all-Task list stays the default. Priority order is LOW→MEDIUM→HIGH→URGENT;
  deadline order places NULL last. No authentication/RBAC role change occurs.
- New tasks.0003 is additive and tested only on isolated PostgreSQL. No
  persistent rollout is authorized. Cross-row graph checks rely on validated
  services/model clean; unrestricted raw SQL/bulk/ORM writes are not an
  authorized business write surface. DB enforces FK and self-parent CHECK.

## PROJECT ARCHITECTURE REVIEW — PENDING OWNER DECISION

The accepted 2026-10-16 group6 already allows Profile/Client Projects spanning
monthly Workspaces while every Task retains one Workspace. Literal option B
(canonical Workspace-owned Project) conflicts with that boundary. No newer
repository SRS/HLD or accepted decision was found that overrides it.

Proposal: A for current delivery (Workspace→Task→Subtask), then optionally B′
(Profile/Client-scoped Project linked to Tasks across months) in a separately
authorized task. Choosing literal B requires an explicit amendment first;
do not silently rewrite the accepted decision. Full A/B comparison, future
migration checklist, SRS/HLD implications and Owner question are in
`PROJECT_ARCHITECTURE_REVIEW.md`. Project model/API/migration and
`estimated_duration` remain unimplemented; the latter is a future AI design
proposal with units/acceptance semantics still open. No LLM/provider/key or
autonomous database writer is introduced.

Verification for this implementation: isolated migration2/2, Task API42/42,
hierarchy/workflow43/43, Workspace/RBAC122/122 and full PostgreSQL341/341
(174.058s) PASS, including tenant/security/review regression and dependency/
system/drift/full-chain checks. Persistent development remains 32 migrations,
3 Users/2 Sessions and zero checked business rows; tasks.0003 is unapplied.
Status: **IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION APPROVAL**;
stop at Owner review. These test results do not resolve the Project decision.

Operational update — 2026-10-25, HT-DB-P1-10 (no business-decision change): the
Owner subsequently conditionally authorized exact tasks.0003 development
rollout. Fresh backup/inventory/restore rehearsal passed; standard Django apply
succeeded at 03:43:19.588793 UTC. Development is now 33 migration records with
parent column/CHECK/FK/index, unchanged 3 Users/2 Sessions and all legacy rows.
Current smoke, Task 88/88, regression 253/253 and full 341/341 (170.987s) PASS;
launcher/Python exits 0 and owned cleanup verified. HT-DB-P1-10 is COMPLETE /
OWNER REVIEW GATE; evidence is in HANDOVER.md. The prior unapplied-development
status above is historical.
No Project, RBAC, workflow or production approval follows from this rollout.

---

# HT-COM-P2-06 implementation choices — 2026-10-25

**IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION APPROVAL.**

Historical implementation gate: the later HT-DB-P1-11 operational approval
and applied state below supersede only the pending-development statements.

Owner scope: Task Comments and In-App Notification Foundation only. Existing
TaskComment and Notification models are extended rather than duplicated;
SessionAuthentication/CSRF, tenant boundaries, Task hierarchy and independent
review workflows remain unchanged. Project remains PENDING OWNER DECISION.

Reviewable implementation choices within that scope:

1. Comment text limit 4000 for new/edited bodies; author edits own text while
   still permitted, author or current manager soft-deletes. No manager rewrite
   of another author's body; Viewer stays read-only. Deletion retains internal
   body with redacted API tombstone and audit metadata IDs, no hard-delete API.
   Nullable edit/delete timestamps and Task FK PROTECT preserve history;
   existing oversized comments are not trimmed by migration or moderation.
2. Notification is atomic database state, not best-effort delivery. Insert
   failure rolls back business mutation/audit/notification. Persisted AuditLog
   is the event key; unique(event,recipient) preserves dedup and read state.
   No signals/on_commit/email/worker/outbox or distributed delivery is added.
3. Assignment→current Editor; review submitted→current manager reviewers;
   approved/changes→uploader; new Comment→creator+current assignee. Exclude
   actor, duplicates and users without current target access. No Profile-wide
   broadcast or parent cascade. Recipient/target proof uses persisted rows.
4. Existing is_read is sufficient; no duplicate read-state field. Nullable
   tenant/type/target/event context keeps old Notification rows unchanged and
   hidden until a future safe mapping exists. All personal operations repeat
   live tenant/target access; read-state updates also work on readable archives.
   Static messages/UUID target references do not copy private feedback or PII.
5. AI Feedback Analyzer remains a design target. Authorized Task/Comment/
   Review/Deliverable-revision data can support future citations; full comment
   text revisions, authorized aggregate retrieval and human acceptance/provenance
   contracts remain gaps. No AI model/API/key or autonomous writes are added.

New tasks.0004/notifications.0002 are isolated-test-only, never authorized for
persistent development here. Current isolated verification: Comment40/40,
Notification34/34, Task128/128, security253/253 and full PostgreSQL415/415
(191.226s) PASS with launcher/Python exits0 and required checks/owned cleanup.
Development remains33 migrations/3 Users/2 Sessions/0 business rows; new
migrations/columns absent. Prior341/341 was not reused as new-feature proof.
Comment edits are last-writer-wins without immutable text revisions; event/
recipient dedup is not HTTP POST idempotency. Hidden Notification rows may
reappear when target access is restored, preserving is_read. Deleted Comment
text stays out of authorized API/AI projections. Stop at Owner Review Gate;
existing accepted decisions are not rewritten by these implementation choices.

---

# HT-DB-P1-11 controlled development rollout — 2026-10-26

Owner approved tasks.0004_task_comments and notifications.0002_notification_context
conditionally after development identity/inventory, fresh backup and isolated
restore rehearsal. All pre-apply gates passed; graph required tasks then
notifications, with no other pending migration. Applied separately once at
2026-10-25T17:54:39.849628Z and 2026-10-25T17:55:08.420459Z (October26 local).
Development now has35 migration records; exact legacy rows are preserved.
Post schema and fixture-free read-only smoke PASS; current full415/415
(259.978s) and targeted40/34/128/253 regression PASS, all launcher/Python exits0.
Final data/backup integrity and owned cleanup PASS; HT-DB-P1-11 COMPLETE /
OWNER REVIEW GATE. Backup/evidence are maintained in HANDOVER. No business/RBAC decision or
production action follows from this operational approval. Project remains
PENDING OWNER DECISION; stop at Owner review after rollout verification.

---

# HT-FE-P3-01 frontend implementation choices — 2026-10-26

Owner approved the first frontend foundation while preserving Django/DRF/PG,
SessionAuthentication/CSRF and read-only tenant UI scope. Chosen within that
scope for review: one React/TypeScript/Vite SPA, ReactRouter,Tailwind,TanStack
Query, self-hosted fonts and shared ui-ux-pro-max-informed design master.
Next.js/Prisma is not introduced. Biome supplies maintained Node20-compatible
lint instead of retaining incompatible/deprecated initial ESLint tooling.
Same-origin proxy avoids CORS/trusted-origin/security-settings expansion.

Mock contracts and real isolated HTTP/browser proof are recorded separately.
Test-only owned PG tmpfs/internal network plus backend-only HTTP bridge permits
loopback browser access without development credentials or database writes.
Frontend state/caching never grants tenant authority; existing backend checks
remain final. No Project/AI/workflow/role decision is reopened or approved.
HT-FE-P3-01 implementation complete, pending Owner review; HT-FE-P3-02 is a
proposal only. See FRONTEND_GUIDE/design master/HANDOVER for actual evidence.

---

# HT-FE-P3-04 Owner scope and local configuration — ACCEPTED 2026-10-27

The Owner explicitly keeps this MVP slice to account lifecycle and the existing
Workspace/Task/Deliverable/internal Review/Comment/Notification journeys.
Invitation UI, Profile Creation UI, a Workspace membership candidate API and
remaining membership onboarding/management are OUT OF CURRENT TASK SCOPE /
PENDING OWNER REVIEW. This sequences future work; it does not remove those
features from the target product or original requirements. No new backend API,
role, model, migration or change to existing workflow is authorized by FE04.

Development configuration is supplied privately once with a stable SECRET_KEY
and existing PostgreSQL credentials. The PowerShell launcher loads a Git-ignored
repository-local file into the existing Python child process; it never generates
credentials, changes security settings or runs migrations/fixtures at startup.
On resume, the provided values were found in .env.example rather than .env.
The exact configuration was preserved into a new ignored .env and example
secret fields blanked, without printing or changing those values. Do not
overwrite/recreate the resulting private file on future sessions.

Real persistent-development checks are non-mutating. Business/UI mutations and
test email delivery remain inside owned isolated PostgreSQL/browser resources.
AI readiness is design only; Project remains PENDING OWNER DECISION. Stop at
OWNER REVIEW GATE after the accepted FE04 checks; no automatic next task.

---

# HT-AI-P4-01 scope authorization and pending design — 2026-10-28

**ACCEPTED scope from the Owner's current instruction:** design/documentation
only for Smart Task Generator and Feedback Analyzer. Retain Django/DRF/PostgreSQL,
React, SessionAuthentication/CSRF, Profile→Workspace→Task→Subtask, existing RBAC
and Task/Deliverable/internal Review/Comment/Notification services. AI proposes;
human review and a separate confirmation precede any Task creation. Analyzer
does not decide Review or mutate business records. No runtime edits, SDK, key,
model API call, billing, .env read, database access or migration in this task.
The scope does not approve P4-02 implementation, Project or deferred onboarding.

**PROPOSED — PENDING OWNER APPROVAL, not accepted product/security rules:**
[AI_ARCHITECTURE_DESIGN.md](AI_ARCHITECTURE_DESIGN.md) records one shared future
AI app/adapter, fixture-first and synthetic-only unpaid demo, private-data provider
review, versioned strict JSON/API proposals, manager/reviewer feature gates,
durable proposal/idempotency/usage reservation, atomic confirmation through
existing create_task, preview expiry and bounded costs/concurrency/timeouts.
There is no existing durable AI schema; a detailed additive migration/backfill/
retention/lock design needs approval before implementation or persistent rollout.

AI-D01–AI-D10 in design section18 are the pending decisions: provider/data mode;
AI authority; app/persistence; expiry/physical retention; numeric limits; strict
plan/atomic batch; ambiguous dates; Analyzer source/citation scope; operator
governance; private-data terms/live evaluation. They are not APPROVED by this
entry. Official pricing/policy snapshot is dated2026-10-28 and must be rechecked
before live use; no account quota, model quality or provider integration claim.
Earlier approved tenant/ownership/soft-delete/migration/workflow decisions remain
effective. Stop at OWNER REVIEW GATE; do not begin the proposed next slices.

---

# HT-AI-P4-02A limited technical authorization — ACCEPTED 2026-10-28

The Owner explicitly approves coding typed contracts, strict validation, one
offline deterministic fixture adapter/provider port, security/unit tests and
persistence/retention/locking review. No live API call, API key, SDK, cost,
endpoint, Task creation, model/migration, AI database persistence or frontend AI
is approved. Live spending is zero. No .env read or development business fixture.
This supersedes the previous no-code gate only for this bounded technical slice.

Implementation uses one stateless internal apps/ai package without AppConfig or
INSTALLED_APPS changes. Frozen dataclasses/tuples and stdlib validation introduce
no dependency. Fixture requires explicit test/development construction and opt-in,
never auto-selected by settings; output is labeled synthetic/not AI processing.
Authorization/source-resolution ports fail closed by default. They do not grant
new AI feature permissions or replace current verified tenant/RBAC predicates.

AI-D01–AI-D10 remain pending except the narrow technical authorization described
above; see [AI_PERSISTENCE_REVIEW.md](AI_PERSISTENCE_REVIEW.md) section11. Bounded
fixture validation profiles are not approval of production quotas or budgets.
Durable proposal/usage/confirmation, exact TTL/physical retention/purge, live
provider/model/data policy, final AI roles and atomic batch creation need review.
No applied migration or Task/Review/Comment/Notification business rule is changed.

The current slice reviews lock graph/FK order only. Actual persistence uniqueness,
concurrency/deadlock/budget proofs require separately approved schema and isolated
PostgreSQL tests later; stateless tests do not establish those guarantees.
Stop at OWNER REVIEW GATE after tests/documentation; no automatic P4-02B.

---

# HT-AI-P4-02B fixture-only backend decisions — ACCEPTED WITHIN SCOPE 2026-10-28

The Owner explicitly authorizes Smart Task Generator backend, dedicated durable
proposal state, safe scoped API operations and atomic human confirmation after
the documented schema review. Additive migration files and isolated PostgreSQL
apply/reverse tests are permitted. Persistent development/production apply,
live providers/SDKs/keys/billing, frontend AI and Analyzer runtime are not.
This supersedes prior gates only within the bounded fixture-only v1 scope.

| Decision | Accepted for this slice | Still outside approval |
|---|---|---|
| AI-D01 | Deterministic fixtures only in explicitly enabled test/development; simulation label, no cost/network; production off | Gemini/OpenAI/live adapter/model/key/account/billing |
| AI-D02 | Active Profile Owner/Admin or active Profile Member with Workspace Admin capability; original proposal actor must retain current permissions for read/confirm/replay; archived generate/confirm denied | Sharing, Editor AI permission, production/live authority |
| AI-D03 | Dedicated minimum Generator persistence, reviewed additive models/migration, isolated tests; no AuditLog/Task/Comment draft storage or raw confidential prompt/provider response | Persistent rollout, live budget ledger |
| AI-D04 | Synthetic preview30 minutes; unconfirmed payload retention maximum7 days; confirmation/recovery metadata maximum30 days; AuditLog follows existing policy | Automatic physical purge may be deferred; must state physical retention not enforced; private-data policy remains separate |
| AI-D05 | Live budget0, fixture cost/usage0, brief6000 chars/request32KiB/plan20 nodes, bounded retry and no paid fallback | Other live/shared multi-worker quotas/budgets. Fixture3 generation/minute and20/day are the Owner's proposed v1 endpoint limits, with process-local limitation disclosed |
| AI-D06 | Generate→human preview/edit→explicit confirm→revalidate→atomic current Task services; scope/body-bound idempotency, one committed confirmation/proposal, whole-batch Task/audit/outcome rollback, no automatic assignment/status/Project | Frontend/live provider or arbitrary new workflow |
| AI-D07 | No guessed ambiguous deadlines; null/warning when context lacks evidence; current aware-date validation; no invented Workspace-month deadline rule | Live model recommendation quality/evaluation |
| AI-D08 | Direction accepted: one-Task authorized nondeleted selected text, read-only, no media/URL fetch or automatic mutations; first analysis ephemeral | No Analyzer runtime in P4-02B |
| AI-D09 | Server-owned provider/model, no client override/provider switching/live budget/billing | Shared live budget ledger and multi-worker controls in a later task |
| AI-D10 | Synthetic-only, no private customer data/egress; separate live-smoke approval; fixtures do not prove Vietnamese model quality | Private-data terms/DPA/region/retention and live evaluation |

The schema review is [AI02B_SCHEMA_REVIEW.md](AI02B_SCHEMA_REVIEW.md). Current
implementation has AiProposal/AiOperation and ai.0001_initial. HT-AI-P4-02B is
**IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION APPROVAL / OWNER REVIEW**
within this fixture-only authorization. Existing business models, Task/Review
state machine, Authentication, membership/last-active-owner rules and Notification
transaction policy remain unchanged. Generate stores proposal/operation state
without Task/AuditLog rows; confirmation commits Task and safe audit changes
atomically through the existing services.

Payload is cleared on successful confirmation; source status/metadata/result
are governed separately. A CONFIRMED marker cannot be reset when payload or
result expires/scrubs. Same-key/body replay returns the stored outcome only to
the current authorized original actor inside recovery. No network/fixture call
occurs during confirmation; existing tenant locks precede proposal/operation.
Body HMAC uses an AI-specific Django purpose salt and configured key/fallbacks;
no secret value or raw canonical body is logged/stored in AI metadata.

Physical purge is deliberately not scheduled: logical expiry/recovery gates are
not proof of physical seven-/30-day deletion. Generation throttles remain
process-local/non-atomic and do not establish production/shared-worker quotas.
Final isolated verification: AI158/158 PASS11.208s
(`bf34f0b7fd384c7a9958b4513cea18ac`), Task/Review/Workspace/RBAC378/378
PASS165.639s (`d41c6561e93f4b6489e0a858d87a75de`) and full643/643 PASS215.115s
(`6bdba3440f8d46edb28df73a9b30fe03`), including concurrency/rollback. Actual
launcher and Python PID1/container exits0, owned DB/container/network cleanup,
pip/Django/model-drift/graph/full migration-chain checks pass. Read-only
development remains35 migrations/3 Users/2 Sessions/0 business rows with AI tables
absent; ai.0001 was not applied there and no .env was read. These tests establish
the approved fixture slice, not new provider/product/production approval. Stop at
OWNER REVIEW GATE; persistent migration and any next implementation need separate
authorization.

---

# HT-AI-P4-02B-R1 operational readiness — ACCEPTED SCOPE / VERIFIED 2026-10-28

The Owner authorizes read-only development inventory, source/migration audit,
protected PostgreSQL backup, isolated restore/migration rehearsal, suitable
verification and a future rollout plan. **Persistent-development apply of
ai.0001_initial remains NOT AUTHORIZED.** This is an operational approval, not
a new AI-D01–AI-D10 decision, permission grant, retention policy or live-provider
authorization. The existing bounded fixture-only decisions remain unchanged.

R1 result: **MIGRATION READINESS VERIFIED — OWNER REVIEW GATE**.

Fresh development read-only evidence identifies PostgreSQL16.14/hustlytasker_db,
original hustlytasker_postgres/container49ef93152944 and docker_postgres_data on
127.0.0.1:5432, UTF8/en_US.utf8. There are35 applied migrations,27 tables,122
indexes,121 constraints/44 FKs,3 Users/2 Sessions and0 inventoried business rows;
checked schema objects are valid/ready and AI tables/migration remain absent.

New retained custom archive:110161 bytes, SHA-256
`306e3c49d11b03da3a5e46f7ea6cf5acde2035cd418a44bfb3c09c1bb1144585`.
TOC251 lines, full read and actual restore exited0; exact protected backup path,
access limitations and evidence are in
[AI_DEVELOPMENT_MIGRATION_READINESS.md](AI_DEVELOPMENT_MIGRATION_READINESS.md).
No backup was uploaded, overwritten or deleted.

Only the owned isolated restored database for runc7060a0b55c94f41b44d5c440325d89c
received ai.0001_initial. All original row hashes, sequences, history and logical
schema were verified before apply. Historical dropped-column attribute gaps were
normalized to logical ordinals without changing column order/types/defaults.
Fifteen equivalent CHECK array-cast renderings were normalized by PostgreSQL-native
reparse on disposable temporary tables, not by weakening or omitting comparisons.
The existing restored schema remains exact across migration.

Verified isolated additions: two AI tables with15/9 columns,7 FKs,18 constraints
and14 indexes, all checked valid/ready; total29 tables/136 indexes/36 migrations.
Standard Django post_migrate adds exactly2 AI ContentTypes and8 permissions;
all old metadata and business row hashes remain intact, including3 Users and2
Sessions. Direct restored-database security/smoke72/72 PASS7.337s, Python PID1
exit0; TestCase rollback leaves AI rows0 and legacy data unchanged. Separate
fresh AI158/158 PASS12.242s (runedc9c2a3ee964c9c9843abb7aa141ad8) has
launcher/Python exits0 and owned cleanup. The preceding643 full-suite result is
historical and is not reused as a current R1 full run.

Final task-owned database/container/network cleanup exited0. At the end of R1
execution on2026-10-28, development matched its complete pre-task row hashes/
schema/sequences and had35 migrations,
0 AI migrations; original container/volume preserved. All210 runtime hashes are
unchanged. No source/model/migration/settings, private .env, credentials, existing
User/Session or development business data was changed; no provider call/cost,
frontend, Analyzer, commit/push/reset or production action occurred.

The next possible action requires the Owner's separate, explicit authorization
to apply exact ai.0001_initial on verified development after fresh gates. The
current startup script intentionally has no -Migrate mode; the readiness report
contains future command guidance only. Do not turn this rehearsal into rollout,
enable fixture/live AI or start another implementation automatically. Physical
retention purge, process-local quota limits and future provider/frontend decisions
retain their existing caveats and review gates.

Resume finalization —2026-10-29 (no new product/rollout authorization): retained
backup checksum and redacted rehearsal report were reverified, and no isolated
resource remains. R1's72/158 tests are execution evidence from28 October, not
rerun in this resume. Development schema/sequences/history remain identical,
35 migrations/0 AI,3 Users/2 Sessions/business0, but one User and one Session
row fingerprint changed after the R1 final snapshot. Cause/actor is unverified;
the resume made only READ ONLY queries and did not repair/revert those rows.
The R1 before/after preservation result remains valid for its execution window.
Future rollout still needs separate Owner approval and a fresh backup/inventory
that preserves this newer state; the retained archive must not be automatically
restored over it. See the readiness report/HANDOVER for the finalized evidence.

---

# HT-AI-P4-02B-R3 exact development rollout — ACCEPTED SCOPE / EXECUTED 2026-11-02

The Owner separately and conditionally authorizes **only `ai.0001_initial`** on
the verified HustlyTasker DEVELOPMENT PostgreSQL target after current safety
gates. This supersedes R1/R2's no-development-apply gate for that one execution;
it does not change AI-D01–AI-D10, grant feature/runtime enablement, authorize
production or approve another migration/task. Earlier decisions above retain
their historical dates and scope.

Execution evidence: original container49ef93152944/hustlytasker_postgres,
docker_postgres_data,127.0.0.1:5432,hustlytasker_db, PostgreSQL16.14. Current
pre-apply data/schema/sequences matched R2 exactly; retained protected archive
110161 bytes/SHA256 c2987ee549e85ee83536f66bd934033cdbe1aa3dd1b06efc6bf9cb6b6195fe5a
and its successful isolated restore remained applicable. Readability/TOC/full-read,
source hashes, exact AI-only plan and quiet-window observations were reverified.

`manage.py migrate ai 0001_initial --noinput` ran once through the existing venv
and repository's private loader, actual child exit0 at2026-11-02T04:07:32Z.
Post-checks show36 migrations, both empty AI tables15/9 columns,7 FKs,
18 constraints/14 indexes valid/ready. All original rows remain intact, including
3 Users/2 Sessions/business0. Only framework metadata1/2/8 and corresponding
sequence increments were added. Django checks and8 non-mutating HTTP GET smoke
requests passed; no live provider or fixture was enabled.210 runtime hashes match.

No secret values were inspected, printed or changed. No business fixture,
authenticated development mutation, new migration/source edit, production action,
commit or push occurred. R1's72/158 and full643 tests were not rerun in R3.
Physical purge and shared multi-worker quota limitations are unchanged. Proposed
HT-FE-P3-05 fixture preview/edit/confirmation UI remains **RECOMMENDED, NOT
APPROVED**; no live provider/Analyzer/onboarding task starts automatically.
See HANDOVER/readiness for evidence. **STOP AT OWNER REVIEW GATE.**

---

# HT-FE-P3-05 — Create Profile & First-Time User Onboarding — ACCEPTED SCOPE 2026-11-02

The Owner explicitly approves first-party Profile creation for an active
authenticated User, including a User with zero existing Profile memberships.
This task ID is onboarding only. **HT-AI-P4-02C** stays reserved for Generator
preview/edit/confirm UI; R3's earlier suggested HT-FE-P3-05 AI name was a
recommendation and is superseded, without rewriting the historical R3 evidence.

Approved implementation boundary:

- POST the existing /api/v1/profiles/ collection with validated name only.
  request.user supplies initial ownership; no client-supplied owner/user ID,
  membership/role/status/tenant field or unrelated authority.
- Reuse unchanged create_profile_with_owner: Profile, active OWNER membership
  and safe membership audit commit atomically. Creating a new tenant does not
  join any existing tenant and does not bypass invitation consent.
- Reuse current Profile read DTO, membership/tenant checks, SessionAuthentication
  and CSRF. Existing nonunique names/multiple Profiles remain valid; independent
  POSTs create distinct Profiles. No new global constraint or idempotency scheme.
- React zero-Profile CTAs and protected /profiles/new form select the new Profile
  through the current URL and cache conventions, then offer existing Workspace
  creation. No second selection store, automatic Workspace or Django Admin step.
- Tests may mutate only owned isolated PostgreSQL. No model/migration/AI
  change, persistent development fixture, secret inspection, commit or push.

Source is **IMPLEMENTATION COMPLETE — OWNER REVIEW GATE**. Current
targeted isolated backend40/40 PASS1.577s/full662/662 PASS245.938s, actual
launcher/Python exits0 and owned cleanup verified. Frontend426/426, typecheck/
lint/build and all six real isolated browser suites25/25 passed; every launcher/
Playwright/backend exit0 and owned cleanup verified. Final read-only development
comparison matches every starting row fingerprint/schema/sequence/history:
36 migrations/ai.0001 applied,3 Users/2 Sessions/business0/AI0. All52 model/
migration/AI and19 tested changed-file hashes are stable; no test resources remain.
These are current-task results; historical643/395/22 retain their original scope.
Manual Owner website acceptance is pending; no development UI mutation was tested.

Invitation UI, general membership onboarding/candidate API, AI/live providers,
Project, production and another migration rollout remain outside this scope.
Stop at **HT-FE-P3-05 OWNER REVIEW GATE**; no automatic follow-on implementation.

---

# HT-AI-P4-02C — fixture React UI and optional synthetic brief — ACCEPTED SCOPE 2026-11-02

Owner authorizes the existing Generator API's React preview/edit/explicit-confirm
workflow and safe additive migration-free integration. Live providers, billing,
persistent development fixture enablement, schema changes, Analyzer and another
task remain excluded. Preserve all33 dirty FE05 files and completed R3 evidence.

Source discovery found CASE B editing already implemented: confirmation accepts
the full edited payload, revalidates actor/tenant/revision/expiry and creates
Tasks through existing atomic services. No PATCH-save or ordinary Task POST
fallback is introduced; local edits are not server-saved until confirmation.

Owner separately selected the proposed optional synthetic brief extension:
maximum6000 characters, valid/nonblank Unicode without NUL, no raw brief database
storage/logging/API echo, same-key/body replay bound to the brief HMAC. Existing
scenario-only requests preserve their canonical form and idempotency behavior.
The fixture still uses server-owned scenario IDs and fixed synthetic output;
it does not analyze the entered text. UI must disclose this explicitly and must
not present it as live AI. Real customer/private-data policy remains unapproved.

Permission-checked read-only OPTIONS availability on the existing collection
is a minimal additive integration contract; no new role, endpoint or schema.
OPTIONS must not consume POST generation quota, while POST3/minute20/day stays
unchanged. No feature toggle on persistent development is authorized.
Implementation/tests are IN PROGRESS; this is approval scope, not a PASS claim.

---

# HT-AI-P4-03A — Delegated stateless fixture Analyzer scope — ACCEPTED 2026-11-02

The Owner explicitly authorizes source-backed domain/security audit and a safe
migration-free fixture backend where existing access rules, typed contracts and
isolated verification suffice. Routine bounded technical choices are delegated;
this is not approval for live/private provider egress, paid usage, schema rollout,
frontend, persistence redesign, production or broader product functionality.

The engineering choice is a stateless advisory POST for selected Review.comment
and nondeleted TaskComment.content within one authorized Task, using existing
active manager/internal-review authority, existing FeedbackAnalysis/citation
validation and the fixed offline adapter. No new role or self-review privilege;
actual Task/Deliverable/Review decisions retain all original service checks.

AiProposal/AiOperation remain Generator-specific. This no-write/no-cost fixture
slice does not require a durable analysis/idempotency ledger: repeated requests
recompute and reauthorize. That limited choice supersedes the older generic
future unsafe-AI idempotency proposal only here, not Generator confirmation or
any later live/persisted analysis. No raw feedback artifact, analysis history,
confirm/apply endpoint or domain/Audit/Notification mutation is authorized.
Existing validation bounds, process-cache attempt throttles and development/
nonproduction fixture guard are reused; no persistent flag is enabled.

The delegated technical choice is now implemented and verified as **HT-AI-P4-03A
— DESIGN AND FIXTURE BACKEND COMPLETE / OWNER REVIEW GATE**. AI215/215 PASS15.272s
(43 new Analyzer tests), full isolated719/719 PASS217.696s, actual launcher/Python
exits0 and owned cleanup verified. Development row/schema/history preservation
is exact; no schema, flag or data write. This is not blanket approval of older
AI-D01–AI-D10 proposals or live/private processing. Source/authority checks are
optimistic pre/post checks, not serializable locking/delivered-response revocation;
process-local quotas are not shared production budgets. Fixed output cites the
first selected source without semantic interpretation. No UI/history/replay/apply
implementation or next-task authorization. FE05 and P4-02C manual Owner website
acceptance remain unverified.

# Permanent pre-deployment Owner readiness gate — ACCEPTED 2026-11-02

The Owner explicitly requires a stop before any production deployment, hosting
setup that publishes the website, production database migration, public release
or externally accessible rollout. Ask exactly:

> Website HustlyTasker đã hoàn thiện đúng ý bạn chưa? Bạn có muốn chỉnh sửa giao diện, chức năng hoặc quy trình nào trước khi deploy không?

Do not deploy until the Owner explicitly confirms website readiness and
authorizes deployment. Automated test success cannot bypass this requirement.
Current task authority remains local development and isolated testing only;
there is no deployment approval. This permanent instruction is also retained
in root AGENTS.md for future sessions.

---

# HT-AI-P4-04A — Live integration readiness scope and explicit provider gate — 2026-11-08

**ACCEPTED SCOPE:** source-backed engineering audit, privacy/cost/contract design,
existing fixture compatibility verification and documentation. A safe default-off
adapter is authorized only where compatible with approved provider/architecture
decisions. The current task's section7 explicitly requires a technical proposal
and stop if no approved provider choice exists. No model requests, keys, billing,
real-content egress, unapproved schema/infrastructure or production is authorized.

**SOURCE FINDING, NOT A NEW BUSINESS DECISION:** AI-D01/D05/D09/D10 still approve
only fixture/no-network operation and zero live budget. Historical Gemini/OpenAI
recommendations are not a selected provider/model. Existing exact fixture adapter
gate, hardcoded provenance/zero usage and strict React parsers cannot truthfully
serve live output unchanged. Scoped confirmation prevents duplicate committed
Tasks but not concurrent duplicate paid dispatches; no durable budget/claim exists.

**DESIGN READY / PROVIDER IMPLEMENTATION BLOCKED:**
[current proposal](AI_ARCHITECTURE_DESIGN.md#ht-ai-p4-04a--live-provider-readiness-2026-11-08).
No runtime/adapter/settings/model/migration changes are made to bypass this gate.

**ALREADY APPROVED, NOT REOPENED:** current manager tenant authority, human preview/
edit/explicit atomic confirmation through existing Task services, idempotent
confirmation, stateless advisory Analyzer, strict hierarchy/domain validation,
no raw brief in proposal/operation/logs and no automatic Review/domain actions.

**RECOMMENDED BUT NOT APPROVED:** one shared provider port with a named stable
text model, separated minimal prompt data, strict output parsing, truthful mode/
provenance/usage, no invisible fallback, bounded I/O and default-off live config;
minimal durable dispatch/budget/provenance design before paid runtime integration.
An offline named-provider adapter slice can be the next task after provider
selection, still without live requests or activation. No extra mock feature added.

**OWNER DECISION REQUIRED:** provider/model/API and synthetic versus private-data
mode; permitted content and account terms/region/retention (including confidential
derived proposal text); explicit cost/concurrency limits and enforceable shared
accounting; proposed provenance/dispatch contract and any minimum schema scope.
No numeric live budget, provider/model, physical retention or schema is marked
accepted here. Separate approval remains required for schema rollout, live smoke,
paid/data activation and production. Existing exact predeployment gate remains.

Official documentation was checked2026-11-08 with public GET only; it does not
establish this Owner's account tier, regional retention, pricing or model quality.
No .env/credentials were inspected. Manual Owner FE05/Generator/Analyzer website
acceptance remains PENDING. Tests/preservation evidence are in HANDOVER and do
not grant provider/data/billing/production approval.

---

# HT-AI-P4-04B — OpenAI Responses offline adapter target — ACCEPTED SCOPE 2026-11-08

**OWNER-APPROVED IMPLEMENTATION TARGET:** OpenAI API, `gpt-5.4-mini`, Responses
API and strict Structured Outputs using JSON Schema where compatible with the
existing domain contracts. Execution is **offline fake/in-memory transport only**,
with real API budget USD0. This resolves P4-04A's missing provider choice only
for the adapter implementation; it does not activate billable inference or
approve private-data transmission.

The Owner delegates routine class organization/configuration/transport choices
within that boundary. Implement under the existing StructuredProvider port and
preserve FixtureAdapter, current Generator/Analyzer HTTP services, proposal and
confirmation/idempotency semantics, SessionAuthentication/CSRF and tenant RBAC.
No new provider framework, arbitrary tool execution or automatic domain mutation
is authorized. Model configuration must be server-controlled and changeable only
through a later approved configuration decision, not a browser request override.

**NOT AUTHORIZED:** real model requests/keys, billing, customer-data egress,
persistent development feature changes, models/migrations, schema rollout,
infrastructure expansion or production. A key's presence cannot auto-enable the
adapter. Missing/disabled configuration fails closed; no silent fixture fallback
may be presented as live AI. No API credential is needed or requested for tests.

**DESIGN AUTHORIZED, NOT SCHEMA APPROVAL:** a minimal truthful provenance and
shared dispatch/accounting proposal may specify candidate fields/constraints,
scoped claim uniqueness, budget reservation and unknown-completion recovery.
AiProposal/AiOperation remain unchanged. Existing atomic confirmation prevents
duplicate committed Tasks, not duplicate paid dispatch; locmem/provider rate
limits do not prove hard global spending enforcement. A future migration needs
separate review, inventory/backfill/backup/rehearsal and rollout authorization.

**LIVE ACTIVATION STILL BLOCKED:** approved private-data classes/account terms/
retention, truthful persisted/public provenance, compatible frontend contract,
enforceable shared dispatch/budget controls and separately authorized capped live
smoke are required. `store:false` is not proof of no provider retention. Manual
Owner FE05/Generator/Analyzer website acceptance remains PENDING. No deployment
is approved, and the Owner's permanent predeployment review gate remains.

Current status: **HT-AI-P4-04B — OFFLINE OPENAI ADAPTER COMPLETE / OWNER REVIEW
GATE**. Actual implementation is isolated openai_adapter.py plus its deterministic
test module under the existing provider port; no HTTP/business/React dispatch
is rewired. Fresh focused55/55 PASS0.038 seconds and apps.ai270/270 PASS13.347
seconds, both launcher/actual Python0, checks/cleanup and source/development
preservation are verified in [HANDOVER](HANDOVER.md). All245 pre-existing source
files remain byte-identical and current development retains36 migrations/
4 Users/2 Sessions with no AI rows. This evidence completes the offline slice,
not live activation, paid dispatch protection, privacy approval or manual website
acceptance. Full backend719/frontend675/browser36 remain historical, not rerun.

The latest P4-04B instruction requires this exact question before any future
public deployment, production migration, hosting publication or release:

> Website HustlyTasker đã hoàn thiện đúng ý bạn chưa? Có giao diện hoặc chức năng nào cần sửa hoặc bổ sung trước khi deploy không?

This records the current task's wording without rewriting the earlier decision
or AGENTS history. No deployment action is included or authorized now.

---

# HT-AI-P4-04C — Durable governance implementation — ACCEPTED ISOLATED SCOPE 2026-11-08

The Owner explicitly authorizes routine engineering choices for additive durable
provenance, shared dispatch deduplication, atomic budget reservation/concurrency,
unknown-outcome handling and safe usage/reconciliation, with candidate migrations
tested on isolated PostgreSQL only. This supersedes P4-04B's no-schema restriction
only within this new task. It does **not** authorize persistent development apply,
live OpenAI requests/keys/billing, customer-data transfer, production or automatic
business mutations. Existing dirty source, fixture behavior and authentication/
tenant/RBAC/confirmation rules must be preserved.

**CHOSEN WITHIN DELEGATED ENGINEERING SCOPE — OFFLINE VERIFIED:** append
AiDispatch, AiBudgetBucket and AiDispatchReservation; candidate ai.0002 contains
only CreateModel operations and no legacy data mapping/backfill. Existing
AiProposal/AiOperation/ai.0001 remain unchanged. Optional proposal references are
PROTECT and do not themselves authorize associating unrelated tenant records.

Dispatch identity is actor/Profile/Workspace/feature/execution mode/key digest;
input and full provider/model/configuration/pricing policy join keyed HMACs.
Stable lifetime GLOBAL/Profile/User bucket identities are not split by model,
policy version or date. Their limits/counters are authoritative shared database
state; policy disagreement fails closed rather than resetting or expanding a lane.
The consistent lock graph is existing tenant locks→GLOBAL/Profile/User budgets→
dispatch. No database transaction is held across fake transport execution.

The independent lifecycle is RESERVED→DISPATCHING→SUCCEEDED or OUTCOME_UNKNOWN;
RESERVED can fail before dispatch, while OUTCOME_UNKNOWN requires explicit
evidence-idempotent reconciliation. A committed dispatch marker means possible
remote execution even if a worker dies before receiving a result. Timeouts,
post-dispatch failures, unknown usage and persistence failure do not release
reserved exposure or in-flight capacity automatically. Existing Task confirmation
idempotency is not misrepresented as paid-dispatch deduplication.

Current callable implementation is gated by missing/default-false
AI_GOVERNANCE_ENABLED, explicit policy.enabled and existing fixture environment
checks; OPENAI_LIVE remains refused. Only preserved OpenAI offline adapter/fake
transport can be called. Amounts/token observations remain simulated/estimated,
billed cost remains NULL, and actual invoices are never invented. No raw brief,
feedback, focus, canonical body or reconciliation evidence is stored in accounting.
Analyzer stays stateless from the user's perspective; receipts do not save or
reconstruct analysis content, create a proposal or bypass human confirmation.

**NOT APPROVED:** development/production migration rollout; production budget
values or true billing upper bounds; live-data/retention/provider-account policy;
actual billing reconciliation; automatic physical purge/reset or a new operator
role; live HTTP/React contracts and external activation. Internal current-actor
authority can leave revoked-user holds unresolved; any operational recovery
workflow beyond this scope needs separate review. Provider monitoring/limits
remain supplementary defenses, not proof of absolute billing prevention.

Current status: **HT-AI-P4-04C — OFFLINE GOVERNANCE IMPLEMENTATION READY /
DEVELOPMENT MIGRATION PENDING**. Focused52/52 PASS15.286 seconds and full isolated
PostgreSQL826/826 PASS231.558 seconds; launcher/actual Python exits0 and checks/
owned cleanup verified. Final READ ONLY10:21:26Z development comparison exactly
preserves all29 tables' row/schema/sequence/history/cluster fingerprints, still
36 applied migrations/4 Users2 Sessions/1 Profile/membership/Workspace/Task/
3 AuditLogs/AI0. Candidate0002 remains UNAPPLIED. Evidence and initial test-fixture
corrections belong in [HANDOVER](HANDOVER.md). Passing isolated tests does not
grant rollout/live/privacy approval. Source/migration work remains default-gated;
arbitrary parent hard-delete/AdminCollector can traverse unapplied PROTECT
relations and is not covered by current authorized app-path compatibility.
Manual Owner website acceptance remains PENDING. No subsequent task starts
automatically.

The latest P4-04C instruction requires this exact question before any public
deployment, hosting publication, production database rollout or external release:

> Website HustlyTasker đã hoàn thiện đúng ý bạn chưa? Có giao diện hoặc chức năng nào cần chỉnh sửa trước khi deploy không?

This task-specific wording is recorded without rewriting prior decision history
or AGENTS. No deployment is included or authorized in P4-04C.
