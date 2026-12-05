# DATABASE_SCHEMA.md

## HT-SUBTASK-CLEANUP — Development migration complete — 05/12/2026

Ngày 05/12/2026 đã áp dụng duy nhất tasks.0008_remove_task_hierarchy trên PostgreSQL development hustlytasker_db (OID 16384). Migration history 48 → 49, plan rỗng. Trước rollout có 0 Task con tính cả Trash. Sau rollout tasks_task không còn parent_id hoặc FK, CHECK, index liên quan. Cả hai lần kiểm đếm đều có 35 bảng, 3 Task (2 hoạt động, 1 trong Trash).

Fingerprint SHA-256 trước/sau giống nhau: 11a4392757a53e7434d02cb27d5f66885bc265d58cd032a0f15314e87164826d. Đối chiếu toàn bộ hàng trên 34 bảng ngoài django_migrations, chỉ loại cột parent_id đã kiểm tra toàn NULL. Lịch sử migration được so riêng, tăng đúng một bản ghi. Django check và smoke chỉ đọc qua Django test client đạt: health 200, Task list ẩn danh 403, route subtasks không tồn tại, ORM đọc đủ 3 Task cùng Workspace/Profile. Không còn blocker rollout.

Các checkpoint dưới đây ghi nhận trạng thái tại thời điểm trước rollout.

## Schema nguồn dùng cho ERD v5 — 04/12/2026

Phần này thay thế mô tả quan hệ tự tham chiếu trong các checkpoint lịch sử bên dưới.

Bảng dưới trích từ registry Django (gồm bảng nối tự sinh của User), theo model sau migration đề xuất `tasks.0008_remove_task_hierarchy`. Cột không ghi NULL là NOT NULL. Loại là loại field Django; kích thước chuỗi và precision/scale ghi trong ngoặc. FK ghi đích và on_delete của Django. PK luôn unique. Cột cuối ghi unique ghép hoặc có điều kiện đúng theo model. Bảng framework auth/admin/sessions/migration không phải model nghiệp vụ của dự án.

Mỗi FK thường nối một dòng nguồn đến đúng một dòng đích (0..1 nếu nullable), phía ngược 0..n; FK unique hoặc OneToOne có phía ngược 0..1. Ràng buộc unique có điều kiện chỉ giới hạn tập dòng thỏa điều kiện, ví dụ assignment đang hoạt động. Không có quan hệ đệ quy Task hay bảng Project/Subtask. Profile chứa Workspace, Workspace chứa Task, Task có lịch sử assignment, bình luận và bản nộp, Review tham chiếu bản nộp. Template project URL không tạo FK.

| Model / bảng | Cột và quan hệ | Unique bổ sung |
|---|---|---|
| `accounts.User_groups`<br>`accounts_user_groups` | `id` `BigAutoField` PK<br>`user_id` `ForeignKey -> accounts_user.id (CASCADE)`<br>`group_id` `ForeignKey -> auth_group.id (CASCADE)` | `('user', 'group')` |
| `accounts.User_user_permissions`<br>`accounts_user_user_permissions` | `id` `BigAutoField` PK<br>`user_id` `ForeignKey -> accounts_user.id (CASCADE)`<br>`permission_id` `ForeignKey -> auth_permission.id (CASCADE)` | `('user', 'permission')` |
| `accounts.User`<br>`accounts_user` | `password` `CharField(128)`<br>`last_login` `DateTimeField` NULL<br>`is_superuser` `BooleanField`<br>`username` `CharField(150)` UNIQUE<br>`first_name` `CharField(150)`<br>`last_name` `CharField(150)`<br>`is_staff` `BooleanField`<br>`is_active` `BooleanField`<br>`date_joined` `DateTimeField`<br>`id` `UUIDField(32)` PK<br>`email` `CharField(254)` UNIQUE<br>`created_at` `DateTimeField`<br>`updated_at` `DateTimeField`<br>`email_verified_at` `DateTimeField` NULL<br>`verified_email_normalized` `CharField(254)` NULL | `<UniqueConstraint: fields=('verified_email_normalized',) name='uniq_verified_email_identity' condition=(AND: ('verified_email_normalized__isnull', False))>` |
| `accounts.AccountSecurityToken`<br>`accounts_accountsecuritytoken` | `id` `UUIDField(32)` PK<br>`created_at` `DateTimeField`<br>`updated_at` `DateTimeField`<br>`user_id` `ForeignKey -> accounts_user.id (CASCADE)`<br>`purpose` `CharField(20)`<br>`email_normalized` `CharField(254)`<br>`token_digest` `CharField(64)` UNIQUE<br>`password_fingerprint` `CharField(64)` NULL<br>`status` `CharField(10)`<br>`expires_at` `DateTimeField`<br>`delivery_status` `CharField(10)`<br>`delivery_attempted_at` `DateTimeField` NULL<br>`delivered_at` `DateTimeField` NULL<br>`consumed_at` `DateTimeField` NULL<br>`revoked_at` `DateTimeField` NULL<br>`expired_at` `DateTimeField` NULL<br>`replaces_id` `OneToOneField -> accounts_accountsecuritytoken.id (PROTECT)` UNIQUE NULL | `<UniqueConstraint: fields=('user', 'purpose') name='uniq_pending_user_acctok_purpose' condition=(AND: ('status', 'PENDING'))>` |
| `workspace.Profile`<br>`workspace_profile` | `id` `UUIDField(32)` PK<br>`created_at` `DateTimeField`<br>`updated_at` `DateTimeField`<br>`deleted_at` `DateTimeField` NULL<br>`deleted_by_id` `ForeignKey -> accounts_user.id (SET_NULL)` NULL<br>`purge_after` `DateTimeField` NULL<br>`name` `CharField(255)`<br>`status` `CharField(20)` | — |
| `workspace.ProfileMembership`<br>`workspace_profilemembership` | `id` `UUIDField(32)` PK<br>`created_at` `DateTimeField`<br>`updated_at` `DateTimeField`<br>`profile_id` `ForeignKey -> workspace_profile.id (PROTECT)`<br>`user_id` `ForeignKey -> accounts_user.id (PROTECT)`<br>`role` `CharField(20)`<br>`is_active` `BooleanField`<br>`joined_at` `DateTimeField` | `<UniqueConstraint: fields=('profile', 'user') name='uniq_active_profile_user' condition=(AND: ('is_active', True))>` |
| `workspace.ProfileInvitation`<br>`workspace_profileinvitation` | `id` `UUIDField(32)` PK<br>`created_at` `DateTimeField`<br>`updated_at` `DateTimeField`<br>`profile_id` `ForeignKey -> workspace_profile.id (PROTECT)`<br>`recipient_email_normalized` `CharField(254)`<br>`recipient_user_id` `ForeignKey -> accounts_user.id (PROTECT)` NULL<br>`requested_role` `CharField(20)`<br>`invited_by_membership_id` `ForeignKey -> workspace_profilemembership.id (PROTECT)`<br>`acceptance_kind` `CharField(20)`<br>`token_digest` `CharField(64)` UNIQUE NULL<br>`status` `CharField(20)`<br>`expires_at` `DateTimeField`<br>`delivery_status` `CharField(20)`<br>`delivery_attempted_at` `DateTimeField` NULL<br>`delivered_at` `DateTimeField` NULL<br>`accepted_at` `DateTimeField` NULL<br>`accepted_by_id` `ForeignKey -> accounts_user.id (PROTECT)` NULL<br>`declined_at` `DateTimeField` NULL<br>`declined_by_id` `ForeignKey -> accounts_user.id (PROTECT)` NULL<br>`revoked_at` `DateTimeField` NULL<br>`revoked_by_id` `ForeignKey -> accounts_user.id (PROTECT)` NULL<br>`expired_at` `DateTimeField` NULL<br>`replaces_id` `OneToOneField -> workspace_profileinvitation.id (PROTECT)` UNIQUE NULL | `<UniqueConstraint: fields=('profile', 'recipient_email_normalized') name='uniq_pending_profile_email' condition=(AND: ('acceptance_kind', 'EMAIL_TOKEN'), ('status', 'PENDING'))>`<br>`<UniqueConstraint: fields=('profile', 'recipient_user') name='uniq_pending_profile_user' condition=(AND: ('status', 'PENDING'), ('recipient_user__isnull', False))>` |
| `workspace.InvitationEmailAttempt`<br>`workspace_invitationemailattempt` | `id` `UUIDField(32)` PK<br>`created_at` `DateTimeField`<br>`updated_at` `DateTimeField`<br>`invitation_id` `ForeignKey -> workspace_profileinvitation.id (PROTECT)`<br>`status` `CharField(16)`<br>`finished_at` `DateTimeField` NULL | — |
| `workspace.InvitationDirectoryAccess`<br>`workspace_invitationdirectoryaccess` | `id` `UUIDField(32)` PK<br>`created_at` `DateTimeField`<br>`updated_at` `DateTimeField`<br>`user_id` `ForeignKey -> accounts_user.id (PROTECT)` | — |
| `workspace.Workspace`<br>`workspace_workspace` | `id` `UUIDField(32)` PK<br>`created_at` `DateTimeField`<br>`updated_at` `DateTimeField`<br>`deleted_at` `DateTimeField` NULL<br>`deleted_by_id` `ForeignKey -> accounts_user.id (SET_NULL)` NULL<br>`purge_after` `DateTimeField` NULL<br>`name` `CharField(255)`<br>`description` `TextField` NULL<br>`profile_id` `ForeignKey -> workspace_profile.id (PROTECT)` NULL<br>`owner_id` `ForeignKey -> accounts_user.id (PROTECT)`<br>`period` `DateField` NULL<br>`status` `CharField(20)` | `<UniqueConstraint: fields=('profile', 'period') name='uniq_profile_workspace_period' condition=(AND: ('profile__isnull', False), ('period__isnull', False))>` |
| `workspace.WorkspaceMember`<br>`workspace_workspacemember` | `id` `UUIDField(32)` PK<br>`created_at` `DateTimeField`<br>`updated_at` `DateTimeField`<br>`workspace_id` `ForeignKey -> workspace_workspace.id (CASCADE)`<br>`user_id` `ForeignKey -> accounts_user.id (CASCADE)`<br>`role` `CharField(20)`<br>`is_active` `BooleanField`<br>`joined_at` `DateTimeField` | `('workspace', 'user')` |
| `tasks.Task`<br>`tasks_task` | `id` `UUIDField(32)` PK<br>`created_at` `DateTimeField`<br>`updated_at` `DateTimeField`<br>`deleted_at` `DateTimeField` NULL<br>`deleted_by_id` `ForeignKey -> accounts_user.id (SET_NULL)` NULL<br>`purge_after` `DateTimeField` NULL<br>`workspace_id` `ForeignKey -> workspace_workspace.id (CASCADE)`<br>`title` `CharField(255)`<br>`description` `TextField` NULL<br>`status` `CharField(20)`<br>`priority` `CharField(20)`<br>`deadline` `DateTimeField` NULL<br>`estimated_hours` `DecimalField(6,2)` NULL<br>`raw_video_url` `CharField(2048)` NULL<br>`reference_video_url` `CharField(2048)` NULL<br>`template_project_url` `CharField(2048)` NULL<br>`script_url` `CharField(2048)` NULL<br>`estimated_compensation_vnd` `DecimalField(18,0)` NULL<br>`created_by_id` `ForeignKey -> accounts_user.id (PROTECT)` | — |
| `tasks.TaskAssignment`<br>`tasks_taskassignment` | `id` `UUIDField(32)` PK<br>`created_at` `DateTimeField`<br>`updated_at` `DateTimeField`<br>`task_id` `ForeignKey -> tasks_task.id (CASCADE)`<br>`user_id` `ForeignKey -> accounts_user.id (PROTECT)`<br>`is_active` `BooleanField`<br>`assigned_at` `DateTimeField` | `('task', 'user')`<br>`<UniqueConstraint: fields=('task',) name='uniq_active_task_assignment' condition=(AND: ('is_active', True))>` |
| `tasks.TaskComment`<br>`tasks_taskcomment` | `id` `UUIDField(32)` PK<br>`created_at` `DateTimeField`<br>`updated_at` `DateTimeField`<br>`task_id` `ForeignKey -> tasks_task.id (PROTECT)`<br>`user_id` `ForeignKey -> accounts_user.id (PROTECT)`<br>`content` `TextField`<br>`edited_at` `DateTimeField` NULL<br>`deleted_at` `DateTimeField` NULL | — |
| `reviews.Deliverable`<br>`reviews_deliverable` | `id` `UUIDField(32)` PK<br>`created_at` `DateTimeField`<br>`updated_at` `DateTimeField`<br>`task_id` `ForeignKey -> tasks_task.id (CASCADE)`<br>`file_url` `CharField(500)`<br>`uploaded_by_id` `ForeignKey -> accounts_user.id (PROTECT)`<br>`revision` `PositiveIntegerField` NULL<br>`status` `CharField(20)` | `<UniqueConstraint: fields=('task', 'revision') name='uniq_task_deliv_revision' condition=(AND: ('revision__isnull', False))>` |
| `reviews.Review`<br>`reviews_review` | `id` `UUIDField(32)` PK<br>`created_at` `DateTimeField`<br>`updated_at` `DateTimeField`<br>`deliverable_id` `ForeignKey -> reviews_deliverable.id (CASCADE)`<br>`reviewer_id` `ForeignKey -> accounts_user.id (PROTECT)`<br>`status` `CharField(20)`<br>`comment` `TextField` NULL<br>`compensation_snapshot_recorded` `BooleanField`<br>`compensation_snapshot_vnd` `DecimalField(18,0)` NULL | `<UniqueConstraint: fields=('deliverable',) name='uniq_deliverable_review'>` |
| `clients.Client`<br>`clients_client` | `id` `UUIDField(32)` PK<br>`created_at` `DateTimeField`<br>`updated_at` `DateTimeField`<br>`name` `CharField(255)`<br>`email` `CharField(254)` NULL<br>`company` `CharField(255)` NULL<br>`phone` `CharField(20)` NULL | — |
| `clients.ShareLink`<br>`clients_sharelink` | `id` `UUIDField(32)` PK<br>`created_at` `DateTimeField`<br>`updated_at` `DateTimeField`<br>`client_id` `ForeignKey -> clients_client.id (CASCADE)`<br>`token` `CharField(255)` UNIQUE<br>`expired_at` `DateTimeField` NULL | — |
| `finance.Invoice`<br>`finance_invoice` | `id` `UUIDField(32)` PK<br>`created_at` `DateTimeField`<br>`updated_at` `DateTimeField`<br>`client_id` `ForeignKey -> clients_client.id (CASCADE)`<br>`invoice_number` `CharField(50)` UNIQUE<br>`amount` `DecimalField(12,2)`<br>`status` `CharField(20)`<br>`due_date` `DateField` NULL<br>`paid_at` `DateTimeField` NULL | — |
| `finance.Payment`<br>`finance_payment` | `id` `UUIDField(32)` PK<br>`created_at` `DateTimeField`<br>`updated_at` `DateTimeField`<br>`invoice_id` `ForeignKey -> finance_invoice.id (CASCADE)`<br>`amount` `DecimalField(12,2)`<br>`payment_method` `CharField(50)`<br>`paid_at` `DateTimeField` | — |
| `notifications.Notification`<br>`notifications_notification` | `id` `UUIDField(32)` PK<br>`created_at` `DateTimeField`<br>`updated_at` `DateTimeField`<br>`user_id` `ForeignKey -> accounts_user.id (CASCADE)`<br>`title` `CharField(255)`<br>`message` `TextField`<br>`is_read` `BooleanField`<br>`event_type` `CharField(32)` NULL<br>`profile_id` `ForeignKey -> workspace_profile.id (PROTECT)` NULL<br>`workspace_id` `ForeignKey -> workspace_workspace.id (PROTECT)` NULL<br>`task_id` `ForeignKey -> tasks_task.id (PROTECT)` NULL<br>`event_id` `ForeignKey -> audit_auditlog.id (PROTECT)` NULL<br>`invitation_id` `ForeignKey -> workspace_profileinvitation.id (PROTECT)` NULL | `<UniqueConstraint: fields=('user', 'event') name='uniq_notif_event_user' condition=(AND: ('event__isnull', False))>` |
| `audit.AuditLog`<br>`audit_auditlog` | `id` `UUIDField(32)` PK<br>`created_at` `DateTimeField`<br>`updated_at` `DateTimeField`<br>`user_id` `ForeignKey -> accounts_user.id (SET_NULL)` NULL<br>`action` `CharField(255)`<br>`entity_name` `CharField(100)`<br>`entity_id` `UUIDField(32)` NULL<br>`metadata` `JSONField` | — |
| `ai.AiProposal`<br>`ai_aiproposal` | `id` `UUIDField(32)` PK<br>`actor_id` `ForeignKey -> accounts_user.id (PROTECT)`<br>`profile_id` `ForeignKey -> workspace_profile.id (PROTECT)`<br>`workspace_id` `ForeignKey -> workspace_workspace.id (PROTECT)`<br>`status` `CharField(12)`<br>`contract_version` `CharField(32)`<br>`revision` `PositiveIntegerField`<br>`scenario_id` `CharField(80)`<br>`payload` `JSONField` NULL<br>`created_tasks` `JSONField` NULL<br>`created_at` `DateTimeField`<br>`expires_at` `DateTimeField`<br>`payload_expires_at` `DateTimeField`<br>`confirmed_at` `DateTimeField` NULL<br>`recovery_expires_at` `DateTimeField` NULL | — |
| `ai.AiOperation`<br>`ai_aioperation` | `id` `UUIDField(32)` PK<br>`actor_id` `ForeignKey -> accounts_user.id (PROTECT)`<br>`profile_id` `ForeignKey -> workspace_profile.id (PROTECT)`<br>`workspace_id` `ForeignKey -> workspace_workspace.id (PROTECT)`<br>`operation` `CharField(8)`<br>`key_digest` `CharField(64)`<br>`body_digest` `CharField(64)`<br>`proposal_id` `ForeignKey -> ai_aiproposal.id (PROTECT)`<br>`created_at` `DateTimeField` | `<UniqueConstraint: fields=('actor', 'profile', 'workspace', 'operation', 'key_digest') name='ai_op_scope_key_unique'>`<br>`<UniqueConstraint: fields=('proposal',) name='ai_op_one_confirm_per_prop' condition=(AND: ('operation', 'CONFIRM'))>` |
| `ai.AiDispatch`<br>`ai_aidispatch` | `id` `UUIDField(32)` PK<br>`actor_id` `ForeignKey -> accounts_user.id (PROTECT)`<br>`profile_id` `ForeignKey -> workspace_profile.id (PROTECT)`<br>`workspace_id` `ForeignKey -> workspace_workspace.id (PROTECT)`<br>`proposal_id` `ForeignKey -> ai_aiproposal.id (PROTECT)` NULL<br>`feature` `CharField(32)`<br>`provider` `CharField(32)`<br>`model` `CharField(100)`<br>`execution_mode` `CharField(20)`<br>`contract_version` `CharField(32)`<br>`config_version` `CharField(64)`<br>`pricing_version` `CharField(64)`<br>`policy_digest` `CharField(64)`<br>`key_digest` `CharField(64)`<br>`body_digest` `CharField(64)`<br>`status` `CharField(24)`<br>`reserved_amount` `DecimalField(20,8)`<br>`accounted_amount` `DecimalField(20,8)` NULL<br>`estimated_cost` `DecimalField(20,8)` NULL<br>`billed_cost` `DecimalField(20,8)` NULL<br>`input_token_limit` `PositiveIntegerField`<br>`output_token_limit` `PositiveIntegerField`<br>`input_tokens` `PositiveBigIntegerField` NULL<br>`output_tokens` `PositiveBigIntegerField` NULL<br>`usage_status` `CharField(12)`<br>`claim_id` `UUIDField(32)` NULL<br>`error_code` `CharField(32)`<br>`settlement_digest` `CharField(64)`<br>`created_at` `DateTimeField`<br>`dispatched_at` `DateTimeField` NULL<br>`completed_at` `DateTimeField` NULL<br>`reconciled_at` `DateTimeField` NULL<br>`lease_expires_at` `DateTimeField` | `<UniqueConstraint: fields=('actor', 'profile', 'workspace', 'feature', 'execution_mode', 'key_digest') name='ai_disp_identity_unique'>`<br>`<UniqueConstraint: fields=('proposal',) name='ai_disp_one_per_proposal' condition=(AND: ('proposal__isnull', False))>` |
| `ai.AiBudgetBucket`<br>`ai_aibudgetbucket` | `id` `UUIDField(32)` PK<br>`scope` `CharField(8)`<br>`execution_mode` `CharField(20)`<br>`profile_id` `ForeignKey -> workspace_profile.id (PROTECT)` NULL<br>`user_id` `ForeignKey -> accounts_user.id (PROTECT)` NULL<br>`policy_version` `CharField(64)`<br>`cost_limit` `DecimalField(20,8)`<br>`reserved_amount` `DecimalField(20,8)`<br>`accounted_amount` `DecimalField(20,8)`<br>`request_limit` `PositiveBigIntegerField`<br>`concurrency_limit` `PositiveIntegerField`<br>`request_count` `PositiveBigIntegerField`<br>`active_count` `PositiveIntegerField`<br>`created_at` `DateTimeField` | `<UniqueConstraint: fields=('execution_mode',) name='ai_budget_global_unique' condition=(AND: ('scope', 'GLOBAL'))>`<br>`<UniqueConstraint: fields=('profile', 'execution_mode') name='ai_budget_profile_unique' condition=(AND: ('scope', 'PROFILE'))>`<br>`<UniqueConstraint: fields=('user', 'execution_mode') name='ai_budget_user_unique' condition=(AND: ('scope', 'USER'))>` |
| `ai.AiDispatchReservation`<br>`ai_aidispatchreservation` | `id` `UUIDField(32)` PK<br>`dispatch_id` `ForeignKey -> ai_aidispatch.id (PROTECT)`<br>`bucket_id` `ForeignKey -> ai_aibudgetbucket.id (PROTECT)`<br>`amount` `DecimalField(20,8)`<br>`status` `CharField(8)`<br>`settled_amount` `DecimalField(20,8)` NULL<br>`created_at` `DateTimeField` | `<UniqueConstraint: fields=('dispatch', 'bucket') name='ai_res_dispatch_bucket_unique'>` |
| `ai.AiVideoAnalysis`<br>`ai_aivideoanalysis` | `id` `UUIDField(32)` PK<br>`actor_id` `ForeignKey -> accounts_user.id (PROTECT)`<br>`profile_id` `ForeignKey -> workspace_profile.id (PROTECT)`<br>`workspace_id` `ForeignKey -> workspace_workspace.id (PROTECT)`<br>`proposal_id` `OneToOneField -> ai_aiproposal.id (PROTECT)` UNIQUE NULL<br>`key_digest` `CharField(64)`<br>`upload_digest` `CharField(64)`<br>`status` `CharField(12)`<br>`result` `JSONField` NULL<br>`error_code` `CharField(32)`<br>`synthesis_key_digest` `CharField(64)`<br>`synthesis_body_digest` `CharField(64)`<br>`synthesis_error_code` `CharField(32)`<br>`created_at` `DateTimeField`<br>`expires_at` `DateTimeField`<br>`scrubbed_at` `DateTimeField` NULL | `<UniqueConstraint: fields=('actor', 'profile', 'workspace', 'key_digest') name='ai_vid_scope_key_unique'>` |

**Chênh lệch với development.** Kiểm kê chỉ đọc trước thay đổi trên hustlytasker_db ghi nhận 48 migration, 3 Task (2 hoạt động, 1 trong Thùng rác), 0 Task có con, 0 dòng có parent_id và 0 AIProposal. Do không có Task con nên số assignment, deliverable, review, comment, notification và audit gắn với Task con đều bằng 0. Development còn FK tự tham chiếu `tasks_task_parent_id_ee6a2001_fk_tasks_task_id` (DEFERRABLE INITIALLY DEFERRED), CHECK `task_not_own_parent` và hai index `task_ws_parent_created_idx`, `tasks_task_parent_id_ee6a2001`. Migration 0008 khóa bảng trong transaction và dừng nếu còn parent_id khác NULL trước khi bỏ các ràng buộc, index và cột. Không backfill. Nếu phát hiện liên kết ở rollout, giữ nguyên dữ liệu, xuất sơ đồ liên kết có kiểm soát và trình Owner phương án bảo toàn trước khi chạy tiếp. Việc đảo migration chỉ dựng lại cấu trúc cột nullable. Chưa triển khai lên development. Khi rollout riêng, dừng writer phiên bản cũ trước migration để tránh code cũ cố ghi parent_id sau khi bỏ cột.

# HustlyTasker Database Design

## Video analysis schema addition — `ai.0005_video_analysis`

The migration was applied on development on 2026-11-28 after an isolated
restore rehearsal. History went from 47 to 48 and the plan is empty.
Development catalog matches rehearsal. The new table is empty and all prior
rows were preserved. `AiDispatch` accepts the new `video_analysis` feature
only for the Groq/Qwen vision origin with no proposal FK. The migration adds
`AiVideoAnalysis`, with protected actor/Profile/Workspace FKs, a scoped
unique request key, upload digest, lifecycle, expiry, an index on expiry for
rows with a result, and a guarded one-to-one existing proposal link. The TTL
scrub clears structured result JSON and records `scrubbed_at` after expiry.
The row, idempotency receipt and governance rows remain. No video or frame
bytes enter the database. Migration carries no data backfill. Reverse after
successful video writes needs its own retention and recovery review.

## HT-AI-MVP Groq governance — development rollout complete

`ai.0004_groq_governance` depends on `ai.0003_proposal_rejection`. It was
applied on 2026-11-27 as the sole migration. Development history went from
46 to 47 and its plan is empty.

| CHECK | Before 0004 | After 0004 |
|---|---|---|
| `ai_disp_origin_valid` | Fixture and OpenAI pairs | Adds `GROQ_LIVE` / `groq` |
| `ai_disp_usage_mode_valid` | `REPORTED` only in `OPENAI_LIVE` | Adds `GROQ_LIVE` to reported usage |
| `ai_budget_mode_valid` | Fixture and OpenAI modes | Adds `GROQ_LIVE` |

The Django fields have additional choices. PostgreSQL changes only the three
CHECK definitions. Catalog and legacy tests verified the other constraints,
columns, indexes, and existing rows are preserved. The unchanged
`ai_disp_no_simulated_bill` continues to require `NULL` for Groq
`billed_cost`. Groq budget buckets hold zero USD allocation while dispatches
retain published-rate estimates separately. Groq slots and quotas reuse the
existing locks, timestamps, limits and usage fields. Reversing 0004 with
Groq rows fails atomically under the old constraints. The rollout used a new
protected backup and actual isolated restore. Development matched that catalog,
and all legacy table fingerprints matched their pre-migration values. See
[HANDOVER](HANDOVER.md) for the archive and verification receipts.

## HT-AI-MVP Task estimated hours — development migration applied

Owner approved `tasks.0007_task_estimated_hours` for implementation. It depends
on `tasks.0006_soft_delete` and adds `tasks_task.estimated_hours` as nullable
`numeric(6,2)`, with `task_estimated_hours_range` allowing NULL or 0.01–1000.00.
There is no default or backfill. Existing Tasks and Tasks created manually
have NULL. Confirmation saves the selected decimal value in the Task creation
transaction. No changes to `actual_hours`, compensation, Review or assignments.
Reversing the column after rollout would discard recorded estimates and needs
a separate recovery decision. The Task 0007 rollout ended at 46 migration
records and five legacy NULL estimates. Its catalog matched the isolated rehearsal. See
[HANDOVER](HANDOVER.md) for the protected backup and verification receipts.

## HT-AI-MVP development schema — APPLIED 2026-11-21

The live integration reuses the `AiProposal` and `AiOperation` tables from
`ai.0001_initial`. The two exact applied targets are
`ai.0002_dispatch_governance` followed by `ai.0003_proposal_rejection`.
The scoped rollout went from 43 to 45 migration records and 31 to 34 tables
after a successful backup and restore rehearsal. Development preserves all
prior rows. The new governance tables are empty. See [HANDOVER](HANDOVER.md).

`0002` provides `AiDispatch`, `AiBudgetBucket` and `AiDispatchReservation`.
Dispatch links the server-resolved actor, Profile, Workspace and optional Task
proposal with protected foreign keys. Its unique key covers scope, feature,
execution mode and a key digest. It stores provider/model configuration, timestamps,
usage status, reported tokens, pricing version and estimated exposure. Budget
reservations and the live proposal link settle in the same transaction. Raw
prompts, source text, provider secrets and Analyzer results stay out of the
governance tables. The Generator stores validated draft JSON separately in
`AiProposal`. The Task estimate column is part of the separately applied
`tasks.0007_task_estimated_hours` migration described above.

`0003` adds `REJECTED` to the status choices and replaces two proposal CHECK
constraints. It adds no columns or backfill. Rejected rows require null payload,
created Tasks and confirmation/recovery timestamps. Rehearsal on populated
isolated PostgreSQL preserved both AVAILABLE drafts and CONFIRMED recovery rows,
and rejected an invalid REJECTED row with a payload. Reversing 0003 after creating
REJECTED rows requires an approved data policy before the older CHECK can be
restored. Live provider activation remains gated. See [AI MVP](AI_MVP.md).

## Trash V1 development schema — APPLIED 2026-11-20

**HT-TRASH-V1 — DEVELOPMENT MIGRATION COMPLETE — PENDING OWNER MANUAL ACCEPTANCE.**

After fresh protected backup and isolated restore/rehearsal, development applied
workspace.0006_soft_delete then tasks.0006_soft_delete, each exact-target native
exit 0. History is 43, tables remain 31 and all original rows/hash projections
are preserved. Profile/Workspace/Task each have three new nullable columns with
no database default and NULL on all legacy rows. Three validated metadata CHECKs,
three deferred User FKs and six valid/ready indexes (three partial due, three FK)
are verified; no old same-cluster schema definition changed.

Django `deleted_by` deletion policy is SET_NULL; PostgreSQL uses deferred
NO ACTION FKs, not SQL ON DELETE SET NULL. Content types/permissions remain
27/108 and AI0002/governance tables remain absent. Purge is disabled and no
deletion backfill, business fixture or scheduler was run. Exact times, backup,
all-table preservation and verification: [TRASH_V1_ROLLOUT](TRASH_V1_ROLLOUT.md).

## Historical Trash V1 schema implementation before development rollout

**HT-TRASH-V1 — IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION AND PURGE APPROVAL.**

Current source adds nullable metadata to existing Profile, Workspace and Task;
no separate Task status and no replacement tenant model is introduced.

| Field / invariant | Definition |
|---|---|
| `deleted_at` | Nullable timezone-aware datetime; only explicit deletion stamps it |
| `deleted_by` | Nullable User FK, SET_NULL, internal/read-only; tenant purge never deletes User |
| `purge_after` | Nullable datetime, exactly `deleted_at + 30days` when deleted |
| Metadata CHECK | All three NULL, or deletion/deadline non-NULL with exact720-hour interval; deleted_by may become NULL if its account is later removed separately |
| Due index | Partial `(purge_after,id)` index for rows with `deleted_at IS NOT NULL` |

New files: [workspace0006](../backend/apps/workspace/migrations/0006_soft_delete.py)
depends on workspace0005 and existing User; it changes Profile and Workspace.
[tasks0006](../backend/apps/tasks/migrations/0006_soft_delete.py) depends on
tasks0005/workspace0006 and existing User; it changes Task. Both are additive
candidate files, not development APPLIED evidence. Legacy metadata defaultsNULL;
no identity, membership, finance or deletion backfill is guessed.

Checks are `profile_trash_metadata_valid`, `workspace_trash_metadata_valid`,
`task_trash_metadata_valid`; indexes have matching `*_trash_due_idx` names.
Default managers stay unfiltered; effective deletion is applied explicitly by
normal read/mutation access scopes, including ancestor Task deletion.

Assignment/Deliverable/Review/Comment/Notification/Invitation/Audit data stays
unchanged until a permitted purge. Any Review, completed/financial history,
unexpired Invitation retention or unresolved dependency blocks physical removal.
AuditLog is never in the deletion set; global User, directory quota and unscoped
Client/Finance tables are not tenant purge targets. No ledger is added. See
[full FK disposition matrix](TRASH_V1_DESIGN.md). Focused59/59PostgreSQL checks,
including migration tests, pass on history43withoutAI0002. Corrected full backend
1,168/1,168 passes on44disposable migration records, including AI0002 only as
authorized for that test database. Final read-only development metadata has
41records, no new0006/Trash columns and no AI0002. No development schema operation
is authorized by source.

## Invitation V2 schema — controlled development migration APPLIED

**HT-ORG-INVITATION-V2 — DEVELOPMENT ROLLOUT COMPLETE — PENDING OWNER MANUAL ACCEPTANCE.**

Owner separately approved and executed the exact controlled development rollout.
Applied files are [workspace0005](../backend/apps/workspace/migrations/0005_account_invitations.py)
and [notifications0004](../backend/apps/notifications/migrations/0004_invitation_context.py).
After fresh protected backup/actual isolated restore, workspace0005 applied at
11:44:56.741107Z and notifications0004 at11:44:58.160588Z, exact guard/launcher0.
Development tables29→31/history39→41; original business and metadata hashes are
preserved, with expected content types25→27/permissions100→108 only. New quota
tables are empty; old Invitations are EMAIL_TOKEN, old Notifications have null
Invitation context. Actual legacy data contains1ACCEPTED+1REVOKED/SENT and no
PENDING rows; synthetic pending-token behavior was checked on isolated clone.
All constraints/indexes/FKs and Django/model consistency gates pass; ai.0002 and
governance tables remain absent. [Rollout evidence](ORG_INVITATION_V2_ROLLOUT.md)
records fresh inventory, full archive restore and19synthetic API/service checks.
Prior implementation62/1108backend and25browser counts below are historical,
not rerun by the database rollout. Earlier inventory sections remain historical.

### ProfileInvitation and durable quota records

| Change | Source behavior |
|---|---|
| acceptance_kind varchar(20) | EMAIL_TOKEN default for existing rows; ACCOUNT for new public API issuance; no identity/expiry guessing or recipient backfill |
| token_digest | Nullable unique digest; EMAIL_TOKEN requires non-null, ACCOUNT requires null token and non-null recipient_user |
| pinv_identity_kind_valid | Enforces the two identity kinds and their credential/account shapes |
| pinv_use_requires_sent | ACCEPTED/DECLINED legacy still requires SENT; ACCOUNT can be accepted/declined while email is QUEUED/FAILED |
| uniq_pending_profile_email | Existing name retained with EMAIL_TOKEN-only pending condition; account email snapshots cannot block another account legitimately reusing an address |
| uniq_pending_profile_user | Retained across pending account-bound records; one pending invitation per Profile/recipient User |
| pinv_recipient_inbox_idx | recipient_user,acceptance_kind,-created_at,id for personal inbox ordering |
| InvitationEmailAttempt | UUID/BaseModel timestamps,protected Invitation FK,status PENDING/SENT/FAILED,finished_at; state CHECK and invitation/created_at window index |
| InvitationDirectoryAccess | UUID/BaseModel timestamps,protected User FK and user/created_at window index; stores no search text or email |

ProfileMembership's existing unique-active Profile/User rule and history stay
unchanged. Rejoin still fails closed on ambiguous/mismatched inactive history.
Account issuance serializes identities in stable User order; accept/retry/email
use scoped row locks rather than implicitly locking joined User rows in a reverse
order. Directory search locks the actor User before recording/querying its rolling
window. Invitation reservation and aggregate/recipient locks make send/attempt
counters shared across processes. Default TTL remains7days; no new infrastructure.

### Typed Notification context

`notifications.0004_invitation_context` depends on notifications0003 and
workspace0005. It adds nullable protected `invitation` FK,PROFILE_INVITED and
rebuilds context/event CHECKs with three valid shapes:

- Historical legacy: event/Profile/Workspace/Task/Invitation/audit context all null.
- Task: one existing Task event,complete Profile/Workspace/Task/audit context,
  Invitation null; existing live tenant checks remain.
- Invitation: PROFILE_INVITED,Profile/Invitation/audit present,Workspace/Task null;
  canonical same-Profile/recipient/event proof is enforced by service/projection.

Existing user/event deduplication and User/read/created ordering stay. No fake
Task, deleted history, Task schema, AI schema or applied migration rewrite occurs.

### Development rollout and recovery constraints

The separately approved rollout completed fresh exact plans, protected backup,
real restore/migration rehearsal, writer exclusion and final preservation checks.
Neither target depends on ai.0002; never use general migrate on development.
No reverse or restore over development was attempted. Backup remains retained.

New backend reads require acceptance_kind/Invitation context columns. Both are
now present in development and the new backend started after verification. Never
restart an old writer against this schema. A model default is not a permanent DB
default for old writer INSERTs. Reverse migrations with V2 data intentionally
fail atomically rather than discard account identity/notification history; do not
automatically reverse, delete records or restore over development. Quota records
have no automatic retention purge. Their rolling checks ignore older rows, but
production storage retention needs a separately approved policy. The email
callback is not an outbox; process-crash recovery remains explicit bounded retry.

## Last verified persistent development checkpoint — historical rollout

Persistent development checkpoint: **39 applied migrations** after the
Owner-approved Review/Notification rollout on2026-11-13. The earlier R3 applied
ai.0001 and Task Brief rollout applied tasks.0005; both remain APPLIED.
reviews.0003_review_compensation_snapshot and notifications.0003_task_unassigned
are APPLIED. Source still includes ai.0002_dispatch_governance, UNAPPLIED on
development; source/development schema are not identical. Production is unverified.

## Historical HT-DB-REASSIGN-ANALYTICS-SAFE-ROLLOUT-01 — Verified development rollout

**DEVELOPMENT ROLLOUT COMPLETE — PENDING OWNER MANUAL ACCEPTANCE.**
On2026-11-13, only reviews.0003_review_compensation_snapshot06:27:28Z and
notifications.0003_task_unassigned06:27:29Z applied, each native process0 and
each final pre-apply plan exactly one candidate. Final migration history39,
both candidate plans empty, tasks.0005 APPLIED, ai.0002 UNAPPLIED. No AI governance
tables exist; no general migrate or migration-file edit occurred.

Review adds compensation_snapshot_recorded boolean NOT NULL with no permanent
DB default and compensation_snapshot_vnd nullable numeric(18,0), plus validated
review_snapshot_nonnegative and review_snapshot_recorded_pair CHECKs.
Notification's validated notif_valid_event_type now includes TASK_UNASSIGNED;
existing rows/read state/context are retained. Current development has0Reviews:
legacy false/NULL behavior is proven on isolated fixtures, not manufactured
development history. Other tables/columns/FKs/indexes and business sequences/
row hashes remain unchanged. Expected changes include the migration sequence.

Fresh protected custom backup/archive validation and actual restore/rehearsal
PASS; restored history37→39, no ai.0002. Full backend1056/1056 PASS with ai.0002
only in a separate disposable full-test database;8rollback-isolated synthetic
service checks PASS. First private CHECK-cast comparator stop remains recorded.
All development schema/model/constraints/indexes and final preservation checks0;
[PROGRESS](PROGRESS.md) and [HANDOVER](HANDOVER.md) own inventory/hash/path receipts.

Old Review INSERT remains incompatible with the new NOT NULL field; mixed old
writers are forbidden. No old project writer was found/killed and PostgreSQL
was not restarted; current backend startup/read-only smoke PASS. Review reverse
can lose snapshots; Notification reverse can fail with new event rows. Automatic
rollback/restore is never authorized. The prior blocked/preflight snapshots
below remain historical and do not undo this verified APPLIED state.


## Historical rollout stop before test-isolation approval

2026-11-13. The Owner conditionally authorizes exactly the two0003 candidates
below on the existing local development database. This is **WAITING OWNER
CLARIFICATION ON ISOLATED FULL-TEST SCOPE / ROLLOUT BLOCKED**, not
an APPLIED or version-increment claim. A fresh read-only identity/history/schema/
data baseline, full isolated regression, new complete custom-format development
backup, archive integrity and restore of that exact archive into isolated
PostgreSQL are required first. Compare restored migration history, schema,
legacy rows and constraints before rehearsing the exact two target plans there.
The earlier schema-equivalent fixture rehearsal does not replace this gate.

Fresh read-only Django preflight06:03:20Z confirms37records, exact one-candidate
plans without ai.0002, no model drift, valid constraints/indexes and absent new
Review columns. Actual development baseline29tables/5Users/2Sessions/5Tasks/
3Deliverables/0Reviews/9Notifications/42Audits differs from the historical4Task
snapshot due to independent activity; retain it.0application connections and
no8000/5173server were observed, with writer state still requiring recheck before
execution. Fresh frontend1182/1182/quality checks pass. Full backend is unrun
because its explicit AI governance migration tests need ai.0002 in disposable
test PostgreSQL; the Owner's AI-migration ban needs clarification only for that
test target. No permission is inferred for development or restored rehearsal.
No real backup, restore rehearsal or persistent migration has executed.
Final read-only06:05:25Z matches this rollout's fresh baseline across all29-table
schema/data/history properties, SHA256 both:
886193d95cb05c6cbc54ffed2e481ac97d9652452b78463b5f46d7d21bb81937.
The37existing records remain, both0003 candidates and ai.0002 are UNAPPLIED;
no process stopped or backend started. No new archive exists and no backup hash,
restored rehearsal or applied schema is claimed. Current outcome is ROLLOUT
BLOCKED — DEVELOPMENT STATE PRESERVED until the full-test scope is clarified.

Both candidate dependencies are the already-existing0002 migrations in their
own apps. Each actual plan must contain only its authorized candidate; any
ai.0002 or unexpected operation means STOP. Old backend writers must be stopped
before the NOT NULL Review column is introduced, and schema/backend/frontend
activation must remain coordinated. Reversal remains potentially lossy or
blocked by TASK_UNASSIGNED rows, so no automatic reverse/restore is permitted.

Fresh read-only inventory/preservation and scoped target plans pass above.
Actual backup path/size/SHA256, pg_restore results, execution times and
post-apply CHECK/default/history verification are NOT EXECUTED in
[HANDOVER](HANDOVER.md). ai.0002 must remain UNAPPLIED on
development and the restored rehearsal database. Persistent version0.13 and
37migration counts below describe the last verified historical checkpoint until
fresh evidence supersedes them. No real business fixtures or mutation tests run
on development; legacy false/NULL stays unknown, never guessed as0 or backfilled.

## Historical Owner preflight — unchanged0003 candidates and recovery boundaries

2026-11-13. **HT-TASK-REASSIGN-ANALYTICS-OWNER-PREFLIGHT — MIGRATION PREFLIGHT
PASS WITH COORDINATED WRITER STOP REQUIRED; DEVELOPMENT APPROVAL PENDING**.
SRS correction of unassign ASSIGNED/WORKING→PENDING is service logic and needs
no model/migration change. The two candidate files below remain unchanged.
Fresh guarded preflight158/158 PASS60.885s includes seven migration tests,
actual Python/launcher0 and cleanup0; [HANDOVER](HANDOVER.md) owns receipts.
Read-only development history37 was rebuilt as an isolated baseline with exact
matching tables/columns/constraints/indexes, followed by exact single-candidate
plans and39 final migration records. ai.0002 is guarded against even there.
Synthetic legacy fixture preservation is verified; this is **not** a development
backup/restore rehearsal. Business158, frontend1182 and guarded real browser4
tests PASS, all actual process exits0; typecheck/lint112/build0 and owned cleanup
verified. Final read-only development preservation05:43:43Z PASS: all29-table
schema/data/history properties match,37migrations retained, both candidates and
ai.0002 UNAPPLIED/tasks.0005 APPLIED,0owned resources. This result authorizes no
development apply; stop at OWNER APPROVAL GATE.
No development apply or ai.0002 is authorized.

- reviews.0003 depends only on reviews.0002_review_workflow_foundation. Its
  Boolean defaultFalse plus nullable numeric(18,0) is safe for legacy rows:
  false/NULL means unknown historical amount; true/NULL is recorded-but-unpriced;
  true/0 is a known zero. CHECKs reject negatives and false/nonnull pairs.
  No current Task price is copied into historical Reviews and no FK is changed.
- notifications.0003 depends only on notifications.0002_notification_context.
  It expands the existing event choice/CHECK without rewriting old rows,
  recipients, read state or deduplication. The new event fits varchar(32).
  The exact target plans passed against the schema-equivalent legacy state and
  contain neither ai.0002 nor unrelated migrations; current development identity,
  satisfied dependencies and drift must still be rechecked before any later apply.

Schema compatibility is not a blanket rolling-version guarantee. Older Review
code can read its original columns after additive apply, but old writers are
not compatible: compensation_snapshot_recorded is NOT NULL and the candidate
declares a model defaultFalse, not a permanent db_default. Isolated inspection
confirmed column_default=NULL after migration, and the historical0002 model
INSERT fails SQLSTATE23502 on compensation_snapshot_recorded. The failed insert
rolls back without orphan data; the new model supplies false/NULL correctly.
New Review code cannot run before the
columns exist. Older strict frontend Notification parsers do not
recognize TASK_UNASSIGNED, so serving new events to an old client may break its
feed decoding. Plan coordinated schema/backend/frontend activation, a clear
refresh policy and a controlled maintenance window; preserve Session/CSRF/RBAC.

Rollback is conditional, not an automatically safe recovery operation. Review
reverse removes both snapshot columns, permanently discarding any recorded
amounts; it does not reconstruct earlier money. Notification reverse restores
the old event CHECK, which rejected TASK_UNASSIGNED rows and failed atomically in
the isolated test while those rows existed; the applied history/new CHECK were
preserved. Isolated reversal without new-type rows succeeded. Review reverse and
reapply also proved recorded500000 becomes false/NULL: snapshot loss is real.
A successful isolated reverse before new data does not
authorize deleting events or dropping snapshots on development. Rehearse both
paths only on disposable PostgreSQL; after any real rollout failure, preserve
state and ask Owner for a separately reviewed recovery plan. No automatic reverse,
restore-over-development, --fake or migration-history SQL is permitted.

## HT-TASK-REASSIGN-ANALYTICS-V1 — Additive candidates, development UNAPPLIED

2026-11-13. Source adds two independent migration leaves. They are authorized for
candidate implementation and isolated PostgreSQL verification only. **Do not
apply them to persistent development without separate Owner rollout approval.**
Version0.13 persistent development above is unchanged; candidate source and live
schema intentionally differ. tasks.0005 stays APPLIED, ai.0002 stays UNAPPLIED.
Implementation is verified on isolated PostgreSQL, **IMPLEMENTATION COMPLETE —
PENDING DEVELOPMENT MIGRATION APPROVAL**, not a schema rollout. Final read-only
development05:24:15Z retains37migrations and no new Review snapshot columns or
Notification event CHECK application. Resume→final data/schema/history fingerprints
match; November11 independent audit activity is separately documented in
[HANDOVER](HANDOVER.md), not concealed by claiming equality to November10.

| Candidate | Dependency | Schema effect |
|---|---|---|
| reviews.0003_review_compensation_snapshot | reviews.0002_review_workflow_foundation | Add compensation_snapshot_recorded boolean defaultFalse and nullable numeric(18,0) compensation_snapshot_vnd to Review |
| notifications.0003_task_unassigned | notifications.0002_notification_context | Add TASK_UNASSIGNED event choice; replace existing notif_valid_event_type CHECK with the expanded allowed set |

Review CHECKs: review_snapshot_nonnegative permits NULL or >=0;
review_snapshot_recorded_pair requires amountNULL unless recorded=true.
Both fields are noneditable model metadata; no new client write authority or
Review API amount projection is added. Future approvals set recorded=true and
copy the current exact Task estimate atomically with approval; true/null means
unpriced at approval. Existing Reviews retain false/null, meaning unknown
historical amount. No current-price, assignment or audit-based guessed backfill,
data migration, foreign-key change, Task/Deliverable rewrite or new index is used.

The Notification migration does not rewrite recipients or old events. The
existing event+recipient deduplication, context constraints and FK policies stay
intact. TASK_UNASSIGNED uses the existing atomic audit/business consistency;
it is informational and never grants access. Source TaskAssignment's one ACTIVE
row constraint remains unchanged; assignment rows are deactivated/reactivated,
while scoped AuditLog records actor/time/from/to/reason chronology. No new
TaskAssignment table or schema is needed for unassign/transfer.

Analytics is a read-only projection over current Task/member data and canonical
approved Deliverable/Review evidence. Current responsibilities and historical
uploader credit are distinct. Exact Decimal aggregates do not turn estimates
into payroll/payment, and legacy unknown amounts are explicitly counted.
See [metric/API contract](API_DOCUMENTATION.md) and
[task definitions](TASK_REASSIGN_ANALYTICS_V1.md).

### Separate development rollout proposal — NOT EXECUTED

Before approval/execution, recheck actual container ID, Compose/database/volume,
loopback target, PostgreSQL compatibility, current migration history and schema;
inventory all tables and fingerprint existing data without printing values.
Create a new restricted local custom-format backup outside tracked source;
retain timestamp/path/size/SHA256 and actual pg_dump exit. Validate pg_restore
list/full archive read and restore to a newly owned isolated PostgreSQL target
without mounting the writable development volume. Compare restored schema,
history/counts/legacy fingerprints, then rehearse only these two targets there.
New/old-row defaults, CHECK validity, approval snapshot atomicity, notifications
and data preservation must pass before the development step can be approved.

The eventual execution must use the existing trusted private environment loader
and backend/venv Python, working directory backend. The following are **command
targets for a future approved rollout**, not commands run by this implementation:

```text
python manage.py migrate reviews 0003_review_compensation_snapshot --plan
python manage.py migrate notifications 0003_task_unassigned --plan
python manage.py migrate reviews 0003_review_compensation_snapshot --noinput
python manage.py migrate notifications 0003_task_unassigned --noinput
```

Each live plan must contain only its approved leaf and any explicitly reviewed
already-satisfied dependencies; an unexpected migration, reverse operation,
schema/history drift or ai.0002 means STOP. No general migrate, --fake or manual
history update. Coordinate only positively identified project backend processes
so schema-dependent Review ORM is not served prematurely; do not restart
PostgreSQL or unrelated services. Recheck both plans immediately before apply,
record actual exits and inspect schema/history plus unchanged legacy data after.
Only then restart one backend with the existing exclusive-port launcher and run
non-mutating smoke; business acceptance writes belong to the Owner.

No automatic rollback/restore is authorized. Reversing the Review migration drops
recorded history; reversing the Notification CHECK after TASK_UNASSIGNED rows
exist can fail. Failure requires preserving state/evidence and a separate recovery
decision, not deleting new events, editing applied migrations or guessing data.
Current tests/preservation evidence and final gate remain in [HANDOVER](HANDOVER.md).

## HT-FE-TASK-UX-REFINEMENT-01 — No schema change (2026-11-10)

The existing `Deliverable.file_url` remains **CharField(max_length=500)** /
varchar(500), not a new upload field or a conversion to URLField. New submission
and resubmission values must be trimmed nonempty HTTP(S) URLs of at most500
Unicode code points. Serializer/service validation rejects raw controls, invalid
Unicode, internal whitespace, backslashes, embedded credentials and invalid
host/port; no network fetch or media check is performed. This application input
policy supersedes the original arbitrary-text write policy without a new database
constraint, migration, backfill or rewrite of historical values. Legacy text/path
references and all revisions remain stored/readable as originally recorded.
Task locking, sequential revisions, protected actor FKs and Review constraints
below are unchanged.

`active_assignment.display_name: string | null` is a computed read-only Task API
projection, **not a database column**. The current authorized actor and assignee's
active account/Profile/Workspace access are checked in batched SQL for the
serialized page. Safe full name → safe username → generic member label is used
only for an eligible assignee; unavailable identity is null, and absent active
assignment remains a null object. No User email/UUID fallback, per-Task identity
request, new role, assignment or compensation grant is introduced. Existing
TaskAssignment rows, uniqueness, history and whole-Task pay projection remain.
Description layout and stacked UTC filters change no persisted fields or dates.

The task's actual read-only development inventory is **37 migrations, 5 Users,
2 Sessions, 3 Tasks and 2 Deliverables**, reflecting Owner activity since the
rollout snapshot below. tasks.0005 remains APPLIED, ai.0002 remains UNAPPLIED;
this task creates/applies no migration and inserts no development fixtures.
Current preservation/test evidence belongs in [HANDOVER](HANDOVER.md). The older
two-Task/zero-Deliverable rollout counts are historical.

## Historical HT-DB-TASK-BRIEF-ROLLOUT-01 — Development applied (2026-11-10)

**DEVELOPMENT MIGRATION COMPLETE — OWNER UI ACCEPTANCE PENDING.** After fresh
backup, isolated restore and targeted migration rehearsal, the Owner-authorized
`python manage.py migrate tasks 0005_task_brief --noinput` completed at
2026-11-10T13:47:38Z with exit0. The reviewed plan contained only that migration.
Development history changed36→37 records; tasks.0005 is APPLIED once, while
ai.0002_dispatch_governance remains UNAPPLIED and its three tables are absent.

Actual Task schema adds only four nullable varchar(2048) URL columns and nullable
numeric(18,0) estimated_compensation_vnd, all without permanent defaults, plus
validated CHECK task_compensation_vnd_nonnegative (NULL or >=0). Existing columns,
foreign keys, indexes and hierarchy/workflow constraints remain unchanged.
Application HTTP(S)/exact-integer validation and compensation RBAC are unchanged.

Final read-only comparison preserves all29 tables and every legacy business row:
5Users/2Sessions/2Profiles/3ProfileMemberships/3Workspaces/3WorkspaceMembers/
2Tasks/0Subtasks/2Assignments/2Invitations/2Notifications/21AuditLogs; AI rows0.
Task legacy-field fingerprints match and all five new fields are NULL on the
two existing Tasks. Expected deltas are Task schema, the one migration record
and its migration sequence advance; a full-row hash containing new NULL columns
is not expected to match the earlier Task row representation.

Actual config.settings development checks, model-drift check and empty targeted
plan PASS; read-only Task ORM successfully reads both existing Tasks. Anonymous
HTTP GET smoke9/9 PASS after normal Django
launcher/Vite startup; no login, business mutation, genuine email or AI call.
Full969 backend/1067frontend/43browser results belong to the previous RBAC task,
not tests rerun during this rollout. Backup/rehearsal/cleanup and current commands
are recorded in HANDOVER. Earlier candidate/no-apply statements below are
historical and superseded only for tasks.0005; no AI or production rollout is
authorized, and no automatic reverse migration or restore is permitted.

## HT-FE-TASK-COMPENSATION-RBAC-01 — No schema change (2026-11-10)

Field-level Task compensation authorization uses current User/ProfileMembership/
WorkspaceMember/TaskAssignment rows, without altering models, constraints or the
candidate tasks.0005 migration. Whole-Task numeric(18,0) remains exact and nullable.
Current authorized managers or effective ACTIVE assignee may read its value;
other Task readers receive NULL in the API. Metadata writes are unchanged.
Existing single ACTIVE assignment constraint/history is preserved. No new
financial table, migration or backfill was introduced by that RBAC task.
The subsequent controlled rollout above applied tasks.0005_task_brief only;
ai.0002_dispatch_governance remains pending. Current rollout evidence and the
earlier isolated regression evidence belong in HANDOVER.

## HT-FE-TASK-BRIEF-24H-VI-01 — Optional Task metadata and candidate history (2026-11-10)

**CURRENT: APPLIED DEVELOPMENT by HT-DB-TASK-BRIEF-ROLLOUT-01 above.**
`tasks.0005_task_brief` depends on tasks.0004_task_comments, adds four nullable
URLFields raw_video_url/reference_video_url/template_project_url/script_url
(max2048, blank allowed, HTTP(S) validator) and nullable estimated_compensation_vnd
DecimalField(max_digits18,decimal_places0)/numeric(18,0). A CHECK permits null or
nonnegative compensation. Maximum18 digits is an exact storage/transport bound,
not an approved financial budget. No float storage, backfill, destructive schema
operation, Task rename or hierarchy/assignment/review change.

Legacy rows receive null metadata. Model/serializer/service validation reject
unsafe URLs and raw floating compensation before coercion; database numeric
precision/nonnegative CHECK complement application validation. API money is a
canonical digit string to avoid JavaScript precision loss. Metadata audit records
field names only; no URL/pay copy. Document links use existing Task read permission;
compensation follows the narrower current field policy above. Existing manager-only
write permission remains unchanged.

The source Task model selects these columns. At the historical candidate stage,
development lacked them and updated Task routes were deliberately not exercised.
That schema blocker is resolved by the separately approved rollout above; Owner
manual UI acceptance remains pending. Do not fake history or apply unrelated
ai.0002. Historical forward/reverse candidate tests ran
only on disposable PostgreSQL; reversing later would DROP newly entered metadata
and is not a safe automatic development rollback strategy.

Historical pre-rollout READ ONLY12:34:44Z:29 tables/36 applied migrations/5 Users/2 Sessions/
3 Workspaces/3 WorkspaceMembers/2 Tasks, all row/schema/constraint/index/sequence/
history/cluster fingerprints unchanged except transient connections. tasks.0005
andai.0002 both unapplied; five candidate Task columns absent. Targeted132/full937
PostgreSQL tests PASS/actualPython0, including3 new empty/populated/reverse
rehearsals preserving hierarchy/assignment/Review history and numeric constraints.
Model/graph/migration consistency and owned cleanup pass. No metadata backfill or
persistent schema/data mutation; candidate ready for Owner rollout review only.

## HT-FE-WORKSPACE-INHERITANCE-01 — No schema change (2026-11-10)

Workspace role snapshots and current-month Invitation onboarding reuse existing
Workspace.period (canonical first-of-month, unique Profile+period), ProfileMembership
and unique(Workspace,user) WorkspaceMember. Source relation is request/audit
metadata only; destination rows are independent snapshots. No new migration,
backfill/current flag, task copy or applied-migration edit. Current month uses
existing Django UTC settings and ACTIVE target only, not latest(created_at).
No existing revoked Workspace row is automatically reactivated. Initial/read-only
development:29 tables/36 migrations; ai.0002 remains UNAPPLIED. Final11:12:55Z
READ ONLY comparison exactly matches data/schema/constraints/indexes/sequences/
history/cluster properties except transient connections. Targeted132/full905
isolated PostgreSQL tests and model/graph/full-chain consistency pass, actual
Python0. Isolated tests may apply the full candidate chain
only to disposable targets. Owner database rows must remain unchanged.

## HT-AI-P4-04C — Candidate dispatch governance schema (2026-11-08)

Status: **HT-AI-P4-04C — OFFLINE GOVERNANCE IMPLEMENTATION READY /
DEVELOPMENT MIGRATION PENDING**. The Owner authorizes
additive models/migration preparation and isolated PostgreSQL rehearsal only.
`ai.0002_dispatch_governance` is a new candidate; **persistent development apply
is NOT approved**. No applied0001 is modified, no existing row is backfilled,
and existing AiProposal/AiOperation fields, constraints and fixture semantics
remain unchanged. The original model-class prefix is SHA256-identical to its
pre-task content; only three metadata models are appended.

Source: [models](../backend/apps/ai/models.py),
[candidate migration](../backend/apps/ai/migrations/0002_dispatch_governance.py),
[migration tests](../backend/apps/ai/test_governance_migrations.py).
The candidate depends on ai.0001_initial and contains three CreateModel
operations; it does not alter/drop business tables, insert demo rows or infer
tenant/provider provenance from legacy payloads. Reverse removes only candidate
tables on the isolated rehearsal target; this is not permission to rollback
development or discard its future governance records.

| New model | Actual fields and purpose |
|---|---|
| AiDispatch | UUID; PROTECT actor/Profile/Workspace and optional proposal; feature/provider/model/execution_mode; contract/config/pricing versions and provider-policy digest; scoped key/body digests; lifecycle; reserved/accounted/estimated/billed amounts; input/output limits and nullable usage; claim/timestamps/lease; safe error and reconciliation digest. No brief, feedback, focus, generated JSON or provider-response body |
| AiBudgetBucket | UUID; GLOBAL/PROFILE/USER scope, execution mode, nullable PROTECT Profile/User matching scope, immutable policy version; cost limit, reserved/accounted exposure, request/concurrency limits and request/active counters; created_at. Stable cumulative lifetime lane with no date/model/config-version partition or automatic reset |
| AiDispatchReservation | UUID; PROTECT dispatch and bucket; immutable reserved amount; HELD/SETTLED/RELEASED with nullable settlement amount; created_at. One row per dispatch/bucket, derived by server rather than supplied bucket IDs |

Amounts use Decimal(20,8); null estimated/billed/usage values mean unknown,
not a fabricated zero. Current execution permits only OPENAI_OFFLINE and records
SIMULATED usage/estimated accounting. FIXTURE/OPENAI_LIVE enum values support
truthful schema discrimination, not runtime activation. Billed cost must remain
NULL for every nonlive mode. Schema representation does not authorize live data,
provider requests, real billed-cost reconciliation or pricing policy.

### Database constraints and application invariants

- Dispatch identity is unique on actor/Profile/Workspace/feature/execution mode/
  key digest. Provider/model/configuration changes join the body HMAC, so reusing
  a key with changed input/policy conflicts instead of creating another lane.
  Required digests are lower-case64-character hexadecimal strings.
- The three budget identities are unique GLOBAL+mode, Profile+mode and User+mode.
  Scope/nullability CHECKs prohibit ambiguous tenant/user mappings. Policy changes
  cannot create another global lane or reset counters; disagreement fails closed.
- Finite/nonnegative monetary bounds, reserved+accounted≤limit, request-count≤
  request-limit and active≤concurrency/request-count are database CHECKs. No UTC
  rollover can erase outstanding unknown holds because buckets are lifetime rows.
- Dispatch lifecycle requires the appropriate claim/timestamps/accounted state;
  SUCCEEDED requires known SIMULATED/REPORTED usage and both token counts.
  Observed token counts or estimated cost above a configured bound are not
  forbidden unconditionally: unexpected provider evidence must be representable
  as UNKNOWN, while settlement remains bounded by held exposure in this slice.
- Reservation uniqueness and lifecycle require HELD with no settlement, SETTLED
  with nonnegative settlement≤held amount, or RELEASED with explicit zero.
- PROTECT FKs prevent accidental deletion of accounting references. There is no
  purge, retention reset, automatic lease refund or new user-facing history.
- SQL FKs do not prove current membership or cross-model tenant equality. The
  service resolves current manager authority/original actor, derives the exact
  scope buckets and revalidates sources. Model clean checks cross-scope optional
  proposal/workspace relationships; they do not replace service authorization.

New callable paths are gated before candidate-table queries by missing/default-
false AI_GOVERNANCE_ENABLED, explicit policy.enabled and the existing fixture
development/nonproduction guard. Existing HTTP/React/fixture paths do not query
these tables, so an unapplied development candidate is not silently required at
startup. No flag is enabled or environment secret inspected in this task.

This compatibility statement covers the existing authorized gated application
paths, not arbitrary ORM maintenance. Until rollout, a generic hard-delete or
AdminCollector over a referenced User/Profile/Workspace/AiProposal can follow
new reverse PROTECT relations and query absent candidate tables. Such destructive
maintenance is outside this task; do not claim an unapplied schema supports every
possible ORM operation or run deletes as a workaround.

Final source verification: focused governance/migration52/52 PASS15.286 seconds,
including six candidate migration methods, and full isolated PostgreSQL826/826
PASS231.558 seconds. Launcher and actual Python exits0 for both runs, model/
migration-chain checks pass and owned test resources are removed; PG137 is
intentional disposable cleanup. Forward/reverse tests cover empty and related
legacy fixture data, constraints/indexes and preservation of original AI/business
rows. These are isolated results, not a persistent migration rollout.
Final READ ONLY comparison2026-11-08T10:21:26.5079807Z matches all29 development
tables' row fingerprints, columns/FKs/indexes/constraints, sequences, migrations
and cluster identity, excluding ephemeral connection counts. Still36 migrations,
4 Users/2 Sessions/1 Profile/membership/Workspace/Task/3 AuditLogs/AI0;
ai.0002 remains UNAPPLIED. Full evidence is in [HANDOVER](HANDOVER.md).
Rollout still needs separate Owner approval, backup and controlled rehearsal.

## HT-AI-P4-03A — stateless Feedback Analyzer, no schema change — 2026-11-02

The new Task-scoped fixture analysis reads explicitly selected Review.comment
and nondeleted TaskComment.content through current tenant/manager predicates.
It returns advisory ai.feedback.v1 JSON and a minimal source citation manifest;
it creates no analysis table, durable AI operation/proposal, audit, Notification
or business record. AiProposal/AiOperation remain Generator-only and ai.0001
is not changed or reapplied. No retention/expiry/purge schema is introduced.

Existing source relationships stay Review→Deliverable→Task→Workspace→Profile
and TaskComment→Task. Deliverable URLs, legacy Client/ShareLink and other Tasks
are not analysis sources. Deleted Comment content remains excluded even when
retained physically by the existing soft-delete policy.

Pre-task read-only development:36 migrations,29 tables,3 Users/2 Sessions,
1 Profile/1 ProfileMembership/1 Workspace/1 Task; Review/Comment/AI rows0.
No migration/model change exists; targeted AI215/215 and full719/719 PostgreSQL
tests, full isolated migration-chain/model-drift checks pass. Final read-only
development comparison at2026-11-02T06:34:34Z matches all29 table row fingerprints,
schema/FK/indexes, sequences and migration/cluster history. Existing schema/data
are unchanged; no new migration is pending from this task. Evidence and the
Owner review gate are in HANDOVER.

## HT-AI-P4-02C — fixture UI integration, no schema change — 2026-11-02

React consumes existing AiProposal/AiOperation generation, read and atomic
confirmation. Permission-checked OPTIONS metadata and Owner-approved optional
synthetic brief require no model or migration. Brief≤6000 is transient input,
bound to the request HMAC when present; it is not stored raw in either AI table.
Absent brief preserves the old canonical request/replay. Editing remains local
until the existing confirmation validates the complete edited payload.

Fresh pre-task read-only inventory:36 migrations/ai.0001 already applied,
3 Users/2 Sessions,1 Profile/1 ProfileMembership/1 Workspace/1 Task,AI rows0.
These newer business rows supersede only old inventory assumptions, not R3/FE05
historical evidence. No development fixtures or schema writes are authorized.
Final read-only preservation at2026-11-02T05:25:34Z matches29 tables' row hashes,
schema/constraints/indexes, sequences and migration/cluster identity exactly.
All45 protected source hashes remain unchanged. Isolated backend172/676 and
real browser30 checks pass with owned resources removed; no persistent write.
See HANDOVER for current run IDs, exit codes and evidence paths.

## HT-FE-P3-05 — Profile onboarding uses existing schema — 2026-11-02

The Owner-approved Create Profile API/UI requires no schema or migration.
Profile.name remains required/max255 and is not globally unique. Existing
create_profile_with_owner atomically creates the ACTIVE Profile, the current
authenticated User's active OWNER membership and safe membership AuditLog.
Existing multi-Owner/multi-Profile/tenant constraints and Workspace creation
remain unchanged. Repeated valid requests can create distinct same-named
Profiles; there is no new idempotency protocol or uniqueness constraint.

All52 model/migration/AI source hashes match the pre-task snapshot; system/model
drift/full migration chain checks passed in isolated PostgreSQL. Development
started with36 migrations/ai.0001 applied,3 Users/2 Sessions and business/AI rows0.
No migration or fixture is applied to persistent development by this task.
Final read-only preservation matches all pre-task row fingerprints, schema,
sequences and history:36 migrations/ai.0001 applied,3 Users/2 Sessions/business0/AI0.
Targeted40/full662 PostgreSQL tests passed only on isolated databases, with all
owned resources removed; no persistent schema/data write occurred. See HANDOVER.
R3's recorded schema
rollout and historical backup/restore evidence below remain intact.

## HT-AI-P4-02B-R3 — DEVELOPMENT MIGRATION SUCCESS / OWNER REVIEW — 2026-11-02

Exact `ai.0001_initial` applied once with standard Django migration, existing
venv and validated private environment loader. Native child exit0; recorded
2026-11-02T04:07:32.213869Z (11:07:32 Asia/Saigon). Migration source unchanged,
SHA256 `2fa99cfcd14334e270f178efdeaf1fd0be7381c1f20459ef5836d535651cbf55`.
No new/edited migration, model, runtime setting or business rule in R3.

Verified target: original hustlytasker_postgres/container49ef93152944,
docker_postgres_data,127.0.0.1:5432,hustlytasker_db, PostgreSQL16.14,
cluster7671936116369391654. Current pre-apply data/schema/sequences/history
matched the recoverable R2 snapshot exactly; backup remains unchanged and
reverified. Backup/restore provenance is in
[AI_DEVELOPMENT_MIGRATION_READINESS.md](AI_DEVELOPMENT_MIGRATION_READINESS.md).

| Development schema/data | Verified before → after |
|---|---|
| Migrations |35→36; only ai.0001_initial|
| Tables / indexes |27/122→29/136|
| Constraints / FKs |121/44→139/51; all valid, indexes ready|
| AI schema |AiProposal15 columns; AiOperation9;7 FKs,18 constraints,14 indexes|
| AI constraint semantics |Deferred NO ACTION FKs, lifecycle/state/revision/expiry CHECKs, scoped-key uniqueness and partial one-confirmation index; Django ORM PROTECT policy unchanged|
| Framework metadata |Only2 AI ContentTypes,8 AI default permissions and1 migration record; totals25/100/36|
| Existing records |Every old row fingerprint and schema object preserved; Users3/Sessions2/AdminLogs7/business0|
| Sequences |Only migration/ContentType/permission+1/+2/+8; all other sequences unchanged|
| AI records |Proposal0/Operation0; no fixtures or Task mutation|

Post-apply Django/model/graph/history checks, showmigrations and migrate --check
PASS with no pending plan. Eight read-only actual HTTP smoke GETs passed without
changing rows/schema/sequences. Fixture flag remains false; no live provider
exists or was called. R1 72/158 and full643 tests below are historical, not R3
reruns. SQL does not enforce cross-table tenant equality, JSON DAG or current
authorization; those remain application invariants.

Stop at OWNER REVIEW GATE. This changes only development schema/expected Django
metadata, not production or AI product completion. Physical purge/shared quota,
frontend AI and Analyzer still need separate work/approval. Older no-apply
checkpoints below are historical and must not be mistaken for current DB state.

## Historical HT-AI-P4-02B-R1 — MIGRATION READINESS VERIFIED / OWNER REVIEW — finalized2026-10-29

Execution evidence below is from2026-10-28; resume2026-10-29 did not rerun
backup/restore/tests. Read-only resume confirms unchanged development schema,
sequences and35-migration history,0 AI migrations/tables,3 Users/2 Sessions and
business rows0. One User and one Session row fingerprint changed since the R1
final snapshot; actor/cause is unverified. No data was corrected or rolled back.
The exact R1 before/after preservation proof is scoped to28 October; a fresh
backup/inventory is required before future rollout to preserve newer state.

This operational task verifies backup/restore and migration readiness; it does
**not authorize or perform ai.0001_initial on persistent development**. No model,
migration, runtime setting, workflow or AI-D business decision changed. Source
version0.12 is tested in isolation; persistent development remains0.11.

Fresh read-only source identity: PostgreSQL16.14, hustlytasker_db, original
hustlytasker_postgres/container49ef93152944, docker_postgres_data and loopback
127.0.0.1:5432; UTF8/en_US.utf8. Development has35 migration records,27 tables,
122 indexes and121 constraints including44 FKs; checked objects are valid/ready.
Users3/Sessions2 and all inventoried business rows0 were confirmed without
printing private values. There is no applied AI migration or AI table.

The new retained PostgreSQL custom archive is110161 bytes, SHA-256
`306e3c49d11b03da3a5e46f7ea6cf5acde2035cd418a44bfb3c09c1bb1144585`.
TOC251 lines, full archive read and actual isolated restore exited0. Backup path,
protected-file access limitation and the concrete future rollout plan are in
[AI_DEVELOPMENT_MIGRATION_READINESS.md](AI_DEVELOPMENT_MIGRATION_READINESS.md)
and [HANDOVER.md](HANDOVER.md). No backup was uploaded, overwritten or removed.

Only owned restore database
`ht_ai_r1_c7060a0b55c94f41b44d5c440325d89c` received standard Django
ai.0001_initial. Before apply, all legacy row SHA-256 values, migration history,
sequences and logical schema matched the development backup. Comparison accounts
for physical attribute-number gaps left by a historically dropped column:
logical column order/names/types/nullability/defaults remain exact. Fifteen CHECK
definitions were reparsed by PostgreSQL itself on disposable temporary tables to
normalize equivalent array-cast rendering; no regex relaxation, source DDL change
or omitted constraint was used. Old restored schema is then compared exactly
before/after the AI migration.

| Restored target result | Verified outcome |
|---|---|
| AI tables |AiProposal15 columns; AiOperation9 columns;29 total tables|
| AI constraints / FKs |18 constraints including7 FKs, valid; SQL FKs are deferrable NO ACTION; Django policy remains PROTECT|
| AI indexes |14 indexes, all valid/ready;136 total indexes|
| Migration history |Only ai.0001_initial added:35→36 records|
| Framework metadata |Only2 AI ContentTypes and8 default permissions added; existing rows preserved|
| Legacy data |Every old row hash retained; Users3/Sessions2 and existing business schema/data unchanged|
| Direct restored-database smoke |72/72 PASS7.337s; Python PID1/container exit0; TestCase rollback leaves both AI tables empty|

Separate fresh-cluster AI regression158/158 PASS12.242s, run
`edc9c2a3ee964c9c9843abb7aa141ad8`, verifies migration/concurrency/security on
the unchanged source; launcher/Python exits0 and owned cleanup passed. It is
distinct from the72 tests on the actual restored backup. The prior full643
suite below is historical, not rerun or claimed as a new R1 result.

Owned restore database/container/network cleanup completed with exit0. R1's
2026-10-28 final read-only development comparison preserved every row hash, schema object and
sequence;35 migrations/0 AI migrations and original container/volume remain.
All210 frozen runtime file hashes are unchanged; no .env was read or edited.
Physical AI retention purge and shared multi-worker quotas remain unimplemented;
readiness does not approve them or enable live/production/frontend/Analyzer AI.

**STOP AT OWNER REVIEW GATE.** Any persistent-development apply needs separate
explicit Owner authorization, fresh identity/inventory/backup and exact plan
verification. The normal development startup launcher has no migration mode;
future reviewed command guidance is documented separately, not executed here.

## Historical HT-AI-P4-02B source schema — IMPLEMENTATION COMPLETE / DEVELOPMENT APPLY NOT AUTHORIZED

**IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION APPROVAL / OWNER
REVIEW.** This status covers the fixture-only backend, not the overall Generator
feature: frontend AI and live provider integration remain unimplemented.

Owner approved dedicated synthetic Generator persistence only after the reviewed
design in [AI02B_SCHEMA_REVIEW.md](AI02B_SCHEMA_REVIEW.md). New source migration
[ai.0001_initial](../backend/apps/ai/migrations/0001_initial.py) creates two tables;
dependencies are the swappable User model and workspace.0004_profileinvitation.
No existing migration is edited, no Task/User/business model is changed and no
legacy tenant backfill is required. Current targeted isolated PostgreSQL AI suite
**158/158 PASS in 11.208s**, run `bf34f0b7fd384c7a9958b4513cea18ac`, includes 3
migration tests for empty/related-data forward/reverse and database constraints.
Actual launcher/Python-container exits0 and owned DB/container/network cleanup
are verified. Targeted Task/Review/Workspace/RBAC **378/378 PASS in 165.639s**,
run `d41c6561e93f4b6489e0a858d87a75de`; full isolated PostgreSQL backend
**643/643 PASS in 215.115s**, run `6bdba3440f8d46edb28df73a9b30fe03`.
Launcher exits and Python PID1 container die events independently confirm exit0;
pip check, Django checks, model drift, migration graph/full chain and owned
database/container/network cleanup PASS. Final 210 test-source hashes are stable.

Fresh development read-only inventory: PostgreSQL 16.14, 35 applied migration
records, 3 Users, 2 Sessions, 0 business rows; AI tables absent. The new migration
has not been applied on persistent development and no business fixture was made.

| Model | Fields / relationships |
|---|---|
| AiProposal | UUID PK; actor/User, Profile, Workspace FKs PROTECT; status AVAILABLE/CONFIRMED; contract_version, positive revision, scenario_id; nullable payload and created_tasks JSON; created_at/expires_at/payload_expires_at/confirmed_at/recovery_expires_at |
| AiOperation | UUID PK; actor/User, Profile, Workspace and proposal FKs PROTECT; operation GENERATE/CONFIRM; 64-char key_digest/body_digest; created_at |

AiProposal CHECKs: valid status, revision≥1, expiry after creation, payload deadline
not before preview expiry, lifecycle pairing and confirmation/recovery ordering.
AVAILABLE cannot have committed result/confirmation timestamps; CONFIRMED requires
confirmation/recovery timestamps and null payload, but permits null created_tasks
for future scrubbed tombstones. These do not replace JSON/DAG/tenant validators.

AiOperation CHECK restricts operation; UNIQUE(actor,profile,workspace,operation,
key_digest) scopes replay, and partial UNIQUE(proposal) WHERE operation=CONFIRM
prevents a second committed confirmation under a different key. Cross-record
scope matching is model/service validation, not a cross-table CHECK claim.
PROTECT describes the Django ORM deletion policy, not a SQL FK action named
PROTECT. SQL constraints do not establish the JSON shape, DAG or current RBAC.

Proposal indexes support actor/Profile/Workspace ordered history, status/payload
expiry and status/recovery expiry. Result mapping stores server Task UUIDs in JSON,
not Task FKs; deleting AI records cannot cascade into business data.

Owner synthetic limits: preview30 minutes, unconfirmed payload maximum7 days,
confirmation/recovery metadata maximum30 days. Services clear payload on confirm
and gate expired reads/recovery; no automatic physical purge exists. Physical
retention maxima are not enforced yet and must be reported as a limitation.
Minimal CONFIRMED identity/guard must never become AVAILABLE after scrub.
Generate persists only proposal/operation state and creates no Task or AuditLog.
Confirmation audits contain safe metadata only, not proposal contents, and
commit atomically with existing Task audits, created nodes and confirmation.

**Migration is not applied on persistent development or production.** Only
isolated PostgreSQL apply/reverse/schema/concurrency tests are authorized here.
The targeted and full isolated results above are current-source evidence.
Persistent rollout requires a
separate approval, fresh inventory, backup/restore rehearsal and migration plan.

## HT-DB-P1-11 development rollout — 2026-10-26 — COMPLETE / OWNER REVIEW GATE

Verified target: PostgreSQL 16.14 `hustlytasker_db`, original
`hustlytasker_postgres`, 127.0.0.1:5432, `docker_postgres_data`. Both migrations
were absent at preflight. Fresh custom archive: 104,092 bytes, SHA256
`72ae8d37df5e35ed535ddd29549bf681ee3de1bfebb703a3433f9d320a5fe4d0`,
matching host/container size/hash, 240-line TOC/full archive read and owned
isolated restore/rehearsal all PASS. Backup path is retained in HANDOVER.md.

Applied through standard Django, separately and exactly once:

| Migration | Applied at UTC | Development migration records |
|---|---|---|
| `tasks.0004_task_comments` | `2026-10-25T17:54:39.849628+00:00` | 33→34 |
| `notifications.0002_notification_context` | `2026-10-25T17:55:08.420459+00:00` | 34→35 |

Both timestamps are 2026-10-26 locally. Comment now has 8 columns, including
nullable edited_at/deleted_at with no permanent defaults, valid lifecycle
CHECKs and history index. Notification now has 12 columns, nullable context/type
without permanent defaults, valid context/type CHECKs, four new validated FKs,
feed index and partial UNIQUE(user_id,event_id) WHERE event_id IS NOT NULL.
All 44 public FKs have zero orphans; all constraints/indexes are valid/ready.
SQL FKs remain deferrable NO ACTION; PROTECT is the Django ORM deletion policy.
The 4000-character limit remains application validation on the TEXT column.

Every legacy row compares exactly with pre-apply and restored data in private
process memory, excluding only the two approved migration records and new
nullable columns. Users 3/Sessions 2, business/token/Audit rows 0 and metadata
23 content types/92 permissions/7 Admin logs are preserved. No demo data,
backfill, production action, applied-migration edit or new migration was added.
System/model-drift/graph/history/empty-plan/migrate-check/showmigrations PASS.

Development READ ONLY smoke: 67 requests plus 28 serializer-only checks PASS.
Current isolated post-rollout verification:

| Group | Result |
|---|---|
| Comment/migration | 40/40 PASS — 13.140s |
| Notification/migration | 34/34 PASS — 8.431s |
| Task/Comment/hierarchy/Review | 128/128 PASS — 41.694s |
| Authentication/security/Invitation/Workspace/RBAC/API | 253/253 PASS — 224.745s |
| Full PostgreSQL | 415/415 PASS — 259.978s |

All actual launcher/Python exits are 0; Django OK, dependency/system/model-drift/
graph/full-chain checks and owned cleanup PASS. Final integrity/exact legacy
comparison after all tests PASS; counts/schema unchanged. Owned rehearsal DB
and container dump copy removed after ownership verification, retained host
archive size/hash rechecked. No disposable test database/container/network
remains; original development container/volume and all 143 protected asset
hashes are unchanged. No blocker. Historical 415/415 below is not reused as
current proof. Do not reapply either migration. Project remains PENDING OWNER
DECISION; stop at OWNER REVIEW GATE before any new implementation.

## Historical HT-COM-P2-06 source checkpoint — 2026-10-25

Pre-rollout verification/status below is historical and superseded by
HT-DB-P1-11. The schema definitions and application boundaries remain current.

**IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION APPROVAL.**
Stop at **OWNER REVIEW GATE**.

The existing TaskComment and Notification aggregates are extended; no second
comment/event system, new application, Project/AI model or unrelated Task
hierarchy change is introduced. New migrations are isolated-test-only and
**NOT APPLIED TO PERSISTENT DEVELOPMENT/PRODUCTION**. Development remains
33 migration records, tasks.0003 and notifications.0001, with no new Comment
lifecycle or Notification context columns. Inventory is 3 Users/2 Sessions
and zero checked business/security-token/Audit rows. Earlier rollout facts
below are historical evidence, not authorization for these new migrations.

### TaskComment changes — tasks.0004_task_comments

- Reuse required Task and author User FKs, unrestricted physical text column
  and BaseModel UUID/created_at/updated_at. Change Task deletion policy to
  Django ORM PROTECT; author already uses PROTECT. SQL FK action is not claimed
  to be a SQL `PROTECT` action. Current Admin remains inspection-only.
- Add nullable `edited_at` and `deleted_at`, no defaults/backfill. New text
  writes enforce trimmed non-blank Unicode and 4,000 characters using service/
  serializer validation and MaxLengthValidator; existing oversized rows are
  preserved without a destructive DB length constraint. Legacy oversized rows
  can be soft-deleted without revalidating/trimming unchanged content.
- Add `comment_edit_after_create` and `comment_delete_after_create` CHECKs
  allowing NULL lifecycle timestamps or values at/after created_at; add
  `comment_task_created_id_idx(task_id,created_at,id)`.
- Soft deletion keeps the body internally while API returns a tombstone with
  null content. Edit audit/markers do not implement text revision history or
  automatic retention/purge. Concurrent edits serialize last-writer-wins,
  without an optimistic-version field. No hard-delete endpoint exists and
  separate successful Comment POSTs are not deduplicated by content or a
  general Idempotency-Key mechanism.

Dependency is only tasks.0003. No applied migration is rewritten and existing
Task/Deliverable/Review keys, User schema, status machine, deadline/priority and
parent completion policy are unchanged.

### Notification changes — notifications.0002_notification_context

Keep existing `user`, `title`, `message`, `is_read` and timestamps; no duplicate
read-state field. Add nullable `event_type` and nullable protected FKs to
Profile, Workspace, Task and AuditLog (`event`). Allowed types:
TASK_ASSIGNED, REVIEW_SUBMITTED, REVIEW_APPROVED,
REVIEW_CHANGES_REQUESTED and TASK_COMMENTED.

- `notif_context_complete`: all five added context/type fields are NULL for
  legacy rows, or all are present for typed events. Legacy title/message/read
  state/IDs/timestamps remain unchanged; no tenant/event mapping is guessed.
- `notif_valid_event_type`: NULL or one supported event choice.
- `uniq_notif_event_user`: partial uniqueness of `(user_id,event_id)` where
  event is non-NULL, preventing duplicate delivery of the same event/recipient.
- `notif_user_read_created_idx(user_id,is_read,created_at DESC,id)` supports
  personal read state/feed access; FK indexes remain standard Django indexes.

Dependencies are notifications.0001, tasks.0004_task_comments,
workspace.0004_profileinvitation and audit.0001. Model validation and scoped
services enforce canonical Task/Workspace/Profile equality; a normal row CHECK
does not prove cross-table tenant identity. Feed/count/read also repeat current
recipient User/membership/Workspace access and canonical context predicates,
so inaccessible or unscoped legacy rows are hidden rather than reassigned.
Restoring valid Task read access may make a retained notification visible
again with its prior is_read state; the row itself never grants that access.

Typed notifications contain constant event messages and an AuditLog event
reference, not task titles, comment text, review text or PII. Producers persist
inside the business/audit transaction; notification failure rolls back the
whole operation. Existing Profile→Workspace locks serialize supported membership
changes/event persistence; mark-read revalidates under those locks while allowing
still-readable archived contexts. No signal/outbox/worker/email side effect is
used. Detailed event recipients/API contracts are in API_DOCUMENTATION.md.

### Historical implementation verification and deployment gate

Current isolated Comment suite **40/40 PASS in 6.919s**, including CRUD,
Unicode/input, tenant/capability/CSRF, tombstones, atomic rollback, concurrent
edit/delete and migration empty/legacy oversized-row preservation. Notification
suite **34/34 PASS in 5.401s** verifies typed events/recipients, dedup, rollback,
live target access, read state and migration compatibility. Task/Comment/
hierarchy/Review regression **128/128 PASS in 22.637s**; security/Invitation/
Workspace/API regression **253/253 PASS in 165.756s**; full PostgreSQL
**415/415 PASS in 191.226s**. All five runs pass dependency/system/model-drift/
graph/full-chain checks, native launcher and Python runner exits 0, Django `OK`
and owned cleanup. Historical 341/341 results are not reused as current proof.

Final read-only development remains 33 migrations, 3 Users/2 Sessions and zero
checked Task/Comment/Notification/Profile/Workspace/token/Audit rows. Both new
migration records and lifecycle/context columns remain absent there. No test
DB/container/network remains; the original development PostgreSQL container
and volume are preserved. No persistent migration or production write occurred.
Applied migration files remain unchanged. Deployment requires separate Owner
approval with target inventory, backup/rehearsal and controlled rollout.

AI Feedback Analyzer prerequisites remain design gaps: immutable edited-text
history/citations, authorized aggregate retrieval, source invalidation and human
confirmation. No estimated-duration/AI Suggestions/Project schema is added.
Retained deleted bodies remain subject to tombstones/authorized projections;
constant notification messages are not feedback text. Project remains pending
Owner decision and persistent rollout remains a separate approval gate.

## HT-DB-P1-10 development rollout — 2026-10-25 — COMPLETE / OWNER REVIEW GATE

After fresh inventory, custom-backup validation and isolated restore/rehearsal,
exact `tasks.0003_task_hierarchy` was applied once to `hustlytasker_db` at
2026-10-25 03:43:19.588793 UTC. Development now has 33 migrations/11 Task
columns. `parent_id` is nullable UUID with no default; the self FK and
`task_not_own_parent` CHECK are validated; `task_ws_parent_created_idx` and
the FK index are valid/ready. All 40 public FKs have zero orphans and all
constraints/indexes are valid. Parent SQL FK is NO ACTION, DEFERRABLE INITIALLY
DEFERRED; PROTECT remains the Django ORM deletion policy, not a SQL action.

All legacy row values match before/after in memory; only the one migration
record was added. 3 Users/2 Sessions, 23 content types/92 permissions/7 admin logs
remain unchanged; business/security-token/Audit rows remain 0. No guessed
mapping, fixture/backfill or change to existing Task/Review keys occurred.
Backup path/size/SHA256 and rehearsal evidence are in HANDOVER.md. Current
Task 88/88 and fixture-free read-only development smoke 51 requests PASS;
16 serializer-only checks are separate from authenticated HTTP validation.
Current broader regression 253/253 (162.615s) and full PostgreSQL 341/341
(170.987s) PASS with launcher/Python exits 0, required checks and owned cleanup.
Final exact legacy-row comparison with rehearsal and retained backup digest
PASS. Rehearsal DB is removed; host backup retained. Production and other targets
remain unauthorized. No business/schema code changed in this rollout.

## HT-TASK-P2-05 additive schema — 2026-10-25

**IMPLEMENTATION COMPLETE — DEVELOPMENT MIGRATION APPLIED BY HT-DB-P1-10.**
The implementation test counts below are historical, not current rollout
regression evidence.

Added only nullable `Task.parent` → Task with PROTECT deletion and `subtasks`
reverse name; existing rows become roots (NULL), no guessed mapping/backfill.
Keep current Workspace FK, priority choices/default, nullable deadline,
assignment, Deliverable and Review relationships. Added DB CHECK
`task_not_own_parent` and index `task_ws_parent_created_idx`
(`workspace_id`, `parent_id`, `created_at`), in addition to the FK index.
Services/model validation enforce same
Workspace, acyclicity and depth3 including moved descendants; transactions
reuse Profile→Workspace locks. Cross-row graph invariants are not claimed as
raw SQL/bulk-write database constraints. Existing Task Admin stays inspection
only. Project and estimated duration are design-only, not schema changes.

New file: `tasks.0003_task_hierarchy`, depending only on tasks.0002. It adds
no Project, deadline or priority column, data migration or guessed mapping.
Applied migration files stay unchanged. Isolated migration tests **2/2 PASS**
(1.465s): empty schema plus preservation of related legacy Task/Assignment/
Deliverable/Review history, priorities, aware/null deadlines and IDs. The
shared harness also applies the complete current migration chain successfully.
Additional API tests **42/42 PASS** and hierarchy/workflow **43/43 PASS**;
Workspace/RBAC **122/122 PASS** (60.495s), full PostgreSQL **341/341 PASS**
(174.058s), including full-chain/model-drift checks and owned cleanup.
Depth0 root + depth1–3 children is the supported
maximum. A moved subtree must fit entirely within this cap.

At the historical implementation gate development was tasks.0002/32 records
with no parent column. HT-DB-P1-10 supersedes that operational state above;
do not reapply the migration or generalize development approval to production.
Every other target still requires explicit authorization and its own fresh
inventory, verified backup and isolated rehearsal.

Each node owns its workflow, assignments, Deliverables and Reviews. Parent
completion neither approves nor completes children; child changes/completion
do not alter parent state. Deadline/priority are independent per node, do not
inherit, and have no parent-date ordering or Workspace-month constraint.
No scheduler, automatic overdue transition, deadline-triggered notification
or AI write exists. HT-COM-P2-06 adds separate business-event notifications.

Status below is historical HT-DB-P1-09 rollout evidence:

Status:

Profile/Workspace lifecycle and monthly-period foundation implemented and
verified; `workspace.0003` is applied to the approved development PostgreSQL
database. Task/Deliverable/internal Review workflow hardening is implemented
through additive `tasks.0002` and `reviews.0002`, verified by the current
202-test PostgreSQL gate, and applied to the approved development database by
`HT-DB-P1-07`. The additive Profile Invitation aggregate is implemented and
`workspace.0004_profileinvitation` was applied to the approved development
database by the completed `HT-DB-P1-08` controlled rollout. HT-AUTH-P1-02
verification/recovery implementation is complete. Owner then authorized
HT-DB-P1-09, which applied exact `accounts.0002` to development after fresh
inventory, verified backup, isolated restore/rehearsal, and safety checks.
Development now has 32 migration records, 15 User columns, an empty 17-column
account-security-token table, nullable verification state, unchanged 3 Users/
2 Sessions, zero verified Users, and zero checked business/AuditLog rows.
All token/User constraints/indexes are validated and all 39 FKs have no
orphans. Current read-only CSRF smoke, dependency/system/migration checks,
security 44/44, Authentication/API 29/29, Invitation 40/40, Workspace/RBAC
140/140, Task/Review 33/33, and full PostgreSQL 286/286 (197.049s) PASS.
Final exact legacy-row comparison, checks, and disposable-resource cleanup
pass; host backup/test logs remain retained and ignored. HT-DB-P1-09 is
COMPLETE / OWNER REVIEW GATE. Earlier test
counts and inventories below are historical where explicitly dated.
Production and other persistent targets remain unauthorized. Remaining tenant
domains are approved targets not yet implemented.

Initial schema implementation phase (historical):

PHASE 1.8 - Django Models and Migration

Accuracy note:

Sections 1-12 are the historical/conceptual initial design and use logical
table labels such as `users` or `workspaces`. The implemented models do not set
`Meta.db_table`; actual PostgreSQL table names follow Django defaults, for
example `accounts_user`, `workspace_workspace`,
`workspace_workspacemember`, `tasks_task`, and corresponding
`<app_label>_<model_name>` names. Active models and migrations are
authoritative. Sections 13-14 distinguish source/development migration state
from the accepted but not-yet-implemented tenant-domain target.


---

# 1. Database Overview


## Database Technology

PostgreSQL


## ORM

Django ORM


## Primary Key Strategy

All main entities use:

UUID


## Common Fields

All business tables should inherit:

BaseModel


Common fields:

| Field | Type | Description |
|---|---|---|
| id | UUID | Primary key |
| created_at | timestamp | Creation time |
| updated_at | timestamp | Last update time |



---

# 2. Accounts Domain


Application:

apps/accounts


## User


Purpose:

Store system users.


Table:

users


Fields:


| Field | Type | Constraint | Description |
|-|-|-|-|
| id | UUID | PK | User identifier |
| email | varchar | Unique | Login email |
| username | varchar | Unique | Required public username inherited from Django `AbstractUser` |
| password | varchar | Required | Hashed password |
| first_name | varchar | Optional | First name |
| last_name | varchar | Optional | Last name |
| is_active | boolean | Default true | Account status |
| is_staff | boolean | Default false | Admin permission |
| created_at | timestamp | | Creation time |
| updated_at | timestamp | | Update time |


Relationships:


User 1 --- N Workspace (Owner)


User N --- N Workspace

through WorkspaceMember


User N --- N Task

through TaskAssignment



---

# 3. Workspace Domain


Application:

apps/workspace



# Workspace


Purpose:

Represent a working environment/team/project space.


Table:

workspaces


Fields:


| Field | Type | Constraint |
|-|-|-|
| id | UUID | PK |
| name | varchar | Required |
| description | text | Optional |
| owner_id | FK User | Required |
| created_at | timestamp | |
| updated_at | timestamp | |



Relationships:


User 1 --- N Workspace


Workspace 1 --- N WorkspaceMember


Workspace 1 --- N Task



---


# WorkspaceMember


Purpose:

Manage users belonging to workspace.


Table:

workspace_members


Fields:


| Field | Type | Constraint |
|-|-|-|
| id | UUID | PK |
| workspace_id | FK | Required |
| user_id | FK | Required |
| role | enum | Required |
| joined_at | timestamp | |



Role:


OWNER

ADMIN

MEMBER

VIEWER



Relationships:


User N --- N Workspace


through WorkspaceMember



---

# 4. Task Domain


Application:

apps/tasks



# Task


Purpose:

Store work items.


Table:

tasks


Fields:


| Field | Type | Constraint |
|-|-|-|
| id | UUID | PK |
| workspace_id | FK | Required |
| title | varchar | Required |
| description | text | Optional |
| status | enum | Required |
| priority | enum | Required |
| deadline | datetime | Optional |
| created_by | FK User (`PROTECT`) | Required |
| created_at | timestamp | |
| updated_at | timestamp | |



Status:


PENDING

ASSIGNED

WORKING

REVIEW

COMPLETED

CANCELLED



Priority:


LOW

MEDIUM

HIGH

URGENT



Relationships:


Workspace 1 --- N Task


Task N --- N User

through TaskAssignment

Current development constraints/indexes (`tasks.0002`, applied by HT-DB-P1-07):

- `task_valid_status` limits stored status to the six values above.
- `task_valid_priority` limits priority to the four values above.
- `task_ws_status_created_idx` supports scoped status/history reads.
- Supported services derive Workspace/Profile from the nested authorized path;
  a Task cannot be moved to another Workspace/Profile.
- Task completion is service-controlled and occurs only after approval of the
  latest submitted Deliverable. `CANCELLED` remains a storage choice without a
  public transition in this slice.



---


# TaskAssignment


Purpose:

Store task members.


Table:

task_assignments


Fields:


| Field | Type |
|-|-|
| id | UUID |
| task_id | FK |
| user_id | FK (`PROTECT`) |
| is_active | boolean; default true for new rows |
| assigned_at | timestamp |



Relationships:


Task N --- N User

Current development behavior (`tasks.0002`, applied by HT-DB-P1-07):

- At most one assignment per `(task, user)` remains from the initial schema.
- Partial unique constraint `uniq_active_task_assignment` permits at most one
  current active assignment for a Task.
- Migration adds `is_active` as false for every legacy row before changing the
  model default to true. It deliberately does not guess which legacy assignee
  is current.
- `task_active_assigned_idx` supports current-assignment lookup and history.



---


# TaskComment


Purpose:

Store discussion inside task.


Table:

`tasks_taskcomment` (Django model `tasks.TaskComment`).


Fields:


| Field | Type |
|-|-|
| id | UUID |
| task_id | FK |
| user_id | FK (`PROTECT`) |
| content | text |
| created_at | timestamp |
| updated_at | timestamp |
| edited_at | nullable timestamp |
| deleted_at | nullable timestamp |



Relationships:


Task 1 --- N Comment



---

# 5. Review Domain


Application:

apps/reviews



# Deliverable


Purpose:

Store submitted files/results.


Table:

deliverables


Fields:


| Field | Type |
|-|-|
| id | UUID |
| task_id | FK |
| file_url | varchar(500); historical text retained; new service submissions require validated HTTP(S) URL |
| uploaded_by | FK User (`PROTECT`) |
| revision | positive integer, nullable only for legacy/unmapped rows |
| status | enum |
| created_at | timestamp |
| updated_at | timestamp |



Status:


PENDING

SUBMITTED

APPROVED

REJECTED



Relationships:


Task 1 --- N Deliverable

Current development constraints/indexes (`reviews.0002`, applied by HT-DB-P1-07):

- `deliverable_valid_status` restricts status to the values above.
- `deliverable_revision_positive` permits `NULL` legacy revisions or values
  greater than or equal to 1.
- `uniq_task_deliv_revision` makes every non-null `(task, revision)` unique.
- `deliv_task_status_created_idx` supports revision/status history reads.
- Supported submissions allocate revisions sequentially under a Task lock;
  migration never invents revisions for existing rows.
- HT-FE-TASK-UX-REFINEMENT-01 validates only new submission/resubmission URLs in
  the serializer and service. Stored legacy text/path values are preserved on
  read; no database URL constraint, cleanup migration, fetch or upload is added.



---


# Review


Table:

reviews


Fields:


| Field | Type |
|-|-|
| id | UUID |
| deliverable_id | FK |
| reviewer_id | FK User (`PROTECT`) |
| status | enum |
| comment | text |
| created_at | timestamp |



Status:


PENDING

APPROVED

REQUEST_CHANGE



Relationships:


Deliverable 1 --- 0..1 Review

Current development constraints (`reviews.0002`, applied by HT-DB-P1-07):

- `review_valid_status` restricts status to the values above.
- `uniq_deliverable_review` enforces one internal Review record per
  Deliverable.
- The workflow service rejects self-review, stale/non-latest revision review,
  repeat review, and review outside the Task's active tenant scope.



---

# 6. Client Domain


Application:

apps/clients



# Client


Purpose:

Store external customers.


Table:

clients


Fields:


| Field | Type |
|-|-|
| id | UUID |
| name | varchar |
| email | varchar |
| company | varchar |
| phone | varchar |
| created_at | timestamp |
| updated_at | timestamp |



Relationships:


Client 1 --- N Invoice



---


# ShareLink


Purpose:

Allow external access.


Table:

share_links


Fields:


| Field | Type |
|-|-|
| id | UUID |
| client_id | FK |
| token | varchar |
| expired_at | timestamp |
| created_at | timestamp |



---

# 7. Finance Domain


Application:

apps/finance



# Invoice


Purpose:

Store billing information.


Table:

invoices


Fields:


| Field | Type |
|-|-|
| id | UUID |
| client_id | FK |
| invoice_number | varchar |
| amount | decimal |
| status | enum |
| due_date | date |
| paid_at | timestamp |
| created_at | timestamp |



Status:


DRAFT

SENT

PAID

OVERDUE

CANCELLED



Relationships:


Client 1 --- N Invoice


Invoice 1 --- N Payment



---


# Payment


Table:

payments


Fields:


| Field | Type |
|-|-|
| id | UUID |
| invoice_id | FK |
| amount | decimal |
| payment_method | varchar |
| paid_at | timestamp |



---

# 8. Notification Domain


Application:

apps/notifications



# Notification


Table:

notifications


Fields:


| Field | Type |
|-|-|
| id | UUID |
| user_id | FK |
| title | varchar |
| message | text |
| is_read | boolean |
| created_at | timestamp |



Relationships:


User 1 --- N Notification



---

# 9. Audit Log Domain


Purpose:

Track important system activities.


Table:

audit_logs


Fields:


| Field | Type |
|-|-|
| id | UUID |
| user_id | FK |
| action | varchar |
| entity_name | varchar |
| entity_id | UUID |
| metadata | JSON |
| created_at | timestamp |



Example:


User updated Task status

User deleted Workspace member



---

# 10. Entity Relationship Overview


User

|

| N:N

|

WorkspaceMember

|

|

Workspace


Workspace

|

| 1:N

|

Task


Task

|

| 1:N

|

Deliverable


Deliverable

|

| 1:N

|

Review



Task

|

| N:N

|

User

through TaskAssignment



Client

|

| 1:N

|

Invoice

|

| 1:N

|

Payment



---

# 11. Database Constraints


## Unique Constraints


User.email unique


Invoice.invoice_number unique


ShareLink.token unique



## Index Strategy


Create indexes for:


- User email
- Task status
- Task deadline
- Workspace owner
- Notification unread status


---

# 12. Future Extension


Possible future modules:


- Calendar
- Chat
- Analytics Dashboard
- Automation Workflow
- AI Assistant


Historical note: the initial schema above was reviewed before the current
Django models were created. It does not describe the accepted tenancy
foundation and remaining gaps in sections 13-14.

---

# Initial Schema Implementation Status (Historical Baseline)

The initial schema represented by the models listed below has been implemented
using Django ORM. Section 14 records the later Profile/Workspace foundation
and clearly separates it from approved target domains not yet implemented.

Completed:

- Custom User Model
- Workspace Models
- Task Models
- Review Models
- Client Models
- Finance Models
- Notification Models
- Audit Models

Migration status:

Initial migrations completed successfully.

Database:

PostgreSQL


---

# 13. Current Ownership Audit — updated 2026-10-24

This section describes the active Django source. The original sections above
document the initial schema; their “future” indexes or relationships must not
be treated as implemented unless they also exist in models/migrations.

| Entity | Current ownership path | Verified gap |
|---|---|---|
| User | Global identity | Nullable `email_verified_at` and `verified_email_normalized` now exist in approved development through accounts.0002, paired by a check/unique identity constraint; all 3 legacy Users remain unchanged and unverified. |
| AccountSecurityToken | Global User FK plus purpose, normalized-email snapshot, and reset-only password-state fingerprint | Digest-only credential aggregate with expiry, delivery, terminal/replacement metadata and password-state binding is applied development through HT-DB-P1-09; table remains empty with validated constraints/indexes. |
| Profile/ProfileMembership | Tenant root + User membership | Profile has an `ACTIVE`/`ARCHIVED` lifecycle. General Profile CRUD remains absent; invitation-driven membership onboarding is now implemented in source as described below. |
| ProfileInvitation | `profile` tenant FK plus normalized recipient-email snapshot | Additive migration `workspace.0004_profileinvitation` creates the record, constraints, indexes, protected actors, delivery state, and resend lineage. It is applied on the approved development target; no other persistent target is authorized. |
| Workspace | `profile → Profile` plus transitional `owner → User` | Profile FK remains nullable for safe transition; supported new writes require a canonical non-null monthly period, while schema nullability preserves unresolved legacy rows. Lifecycle state is implemented in source, and owner remains a transitional second ownership representation. |
| WorkspaceMember | `workspace + user` | One historical row per pair is retained; `is_active` distinguishes effective assignment from soft revocation, and validated activation requires active membership in the Workspace Profile. |
| Task | `workspace → Workspace → Profile` | Supported create/update/assignment transitions enforce an active tenant and manager capability; the creator is retained with `PROTECT`. Direct ORM/bulk writes remain outside that guarantee. |
| TaskAssignment/TaskComment | `task → workspace → profile` | Supported assignment targets an active ordinary Profile Member with effective Workspace Editor access and retains one active assignee. HT-COM-P2-06 adds scoped Comment CRUD/tombstones; tasks.0004 is applied to approved development through HT-DB-P1-11. |
| Deliverable/Review | `task → workspace → profile` | Supported submit/review paths enforce current assignee or internal manager capability, prevent self-review, and retain actor references with `PROTECT`; Client/Guest review is separate and absent. |
| Client | None | Global row cannot be tenant-filtered safely. |
| ShareLink | `client`, but Client is global | Raw token, no tenant, creator, capabilities, revoke state, or token hash. |
| Invoice/Payment | `invoice → client`, but Client is global | No tenant boundary; invoice number is globally unique. |
| Notification | Recipient User plus nullable typed Profile/Workspace/Task/AuditLog context | HT-COM-P2-06 adds current-access personal feed and event persistence. Legacy unscoped rows remain unchanged/hidden; notifications.0002 is applied to approved development through HT-DB-P1-11. |
| AuditLog | Optional User + generic entity ID | No reliable tenant path or enforced target reference. |

The schema foundation adds explicit ProfileMembership uniqueness and role
checks, membership lookup indexes, Workspace/Profile model validation, and
transactional membership services. `HT-RBAC-P1-03` now adds Profile/Workspace
scoped selectors and verified access contexts without a schema change.
`HT-API-P1-04` adds four read-only DRF endpoints and tenant permissions, also
without a schema change. `HT-WORK-P2-02` now includes the original Workspace
create/metadata-update and member-manager slice plus the approved
schema-dependent monthly-period, archive/restore, soft-revoke, and reactivation
behavior. `HT-TASK-P2-03` now adds the scoped Task/Deliverable/internal Review
service/API boundary and additive schema hardening described below.
`HT-INV-P2-04` now adds the Profile Invitation source model, migration,
transactional onboarding services, and API boundary. Cross-domain
Client/Project constraints, external review, Task soft delete, automated
Invitation retention/purge, and the broader retention/purge policy are not
implemented.

Five non-Workspace domain apps retain their existing `0001_initial.py`
migrations. Tasks and Reviews also have the additive and development-applied
`0002_task_workflow_foundation` and `0002_review_workflow_foundation`. The additive
`workspace/0002_profile_workspace_foundation.py` exists unchanged in source,
has run on disposable PostgreSQL test databases, and was applied to the
approved development database on 2026-10-19 after inventory, backup, restore
rehearsal, and plan review. Workspace `0003` is also applied on development.
`HT-DB-P1-08` restore-rehearsed and applied
`workspace.0004_profileinvitation` to that same approved development target on
2026-10-23; its empty table and catalog objects passed post-check. This does
not imply rollout authorization to another environment.


---

# 14. Approved Tenancy Architecture and Foundation Status

Architecture status: `ACCEPTED — 2026-10-16`

Foundation `workspace.0002` status:
`COMPLETE IN SOURCE; APPLIED TO DEVELOPMENT ON 2026-10-19`

RBAC/Invitation implementation status:
`HT-INV-P2-04 IMPLEMENTATION COMPLETE`

Tenant access/service status:
`HT-RBAC-P1-03 COMPLETE; NO MODEL OR MIGRATION CHANGE`

Workspace API status:
`HT-WORK-P2-02 COMPLETE; DEVELOPMENT ROLLOUT VERIFIED BY HT-DB-P1-06`

Task workflow status:
`HT-TASK-P2-03 COMPLETE; DEVELOPMENT ROLLOUT VERIFIED BY HT-DB-P1-07`

Invitation migration status:
`workspace.0004 DEVELOPMENT ROLLOUT VERIFIED BY HT-DB-P1-08`

The authoritative decisions and remaining detailed questions are in
`documentation/DECISION_LOG.md`. This section distinguishes current schema
from later approved target work.

## Aggregate target

```text
User (global identity)
  └─ ProfileMembership ── Profile (company/team tenant root)
                           ├─ Workspace (monthly operational scope)
                           │    ├─ WorkspaceMember
                           │    ├─ Task → Assignment / Comment
                           │    │         └─ Deliverable → Review
                           │    └─ Invoice → Payment
                           ├─ Client
                           │    ├─ Project ── Task references across Workspaces
                           │    └─ ClientPortalLink / account access
                           ├─ GuestReviewLink (separate credential aggregate)
                           └─ tenant AuditLog
```

Task remains owned by one Workspace. If a Task references Client or Project,
all three objects must resolve to the same Profile. A Project may span several
monthly Workspaces. Invoice belongs to one Workspace and references a Client
from the same Profile; Payment belongs to Invoice.

## Implemented now in source

| Model/change | Current implementation |
|---|---|
| `Profile` | UUID/timestamps inherited from `BaseModel`; required `name`; `status` constrained to `ACTIVE`/`ARCHIVED`, default `ACTIVE`, with a status index. Represents the company/team tenant root. |
| `ProfileMembership` | Protected Profile and User FKs; `OWNER`, `ADMIN`, `MEMBER`; `is_active`; `joined_at`; inactive history is permitted but only one active row may exist per `(profile, user)`. |
| Membership constraints | Partial unique `uniq_active_profile_user`, role check `profmem_valid_role`; indexes `profmem_user_active_idx` and `profmem_prof_active_role_idx`. |
| `ProfileInvitation` | Protected Profile and inviter-membership FKs; normalized recipient-email snapshot; optional protected recipient User; requested `ADMIN`/`MEMBER` role; unique SHA-256 token digest; five-state lifecycle; seven-day expiry; queued/sent/failed delivery metadata; protected terminal actors/timestamps; and protected one-to-one replacement lineage. Only the digest is persisted. |
| Invitation constraints/indexes | Role/status/delivery checks, terminal actor/timestamp consistency, acceptance/decline only after sent delivery, expiry after creation, delivery timestamp consistency, and partial pending uniqueness per `(profile, normalized email)` and `(profile, bound User)`. Four explicit indexes cover Profile/status/creation, recipient/status, inviter/creation, and expiry/status. |
| `Workspace.profile` | Transitional nullable protected FK. New saves require Profile; a mapped Workspace cannot be re-parented through model/admin writes; an explicit null-to-Profile mapping validates the owner and every existing Workspace member. Mapped saves lock Profile then Workspace; existing legacy null saves lock their Workspace row before validation, preventing concurrent mapping/re-parent and stale null write-back races. Null remains allowed at database level so unknown legacy rows are preserved without guessed backfill. |
| `Workspace.period` | Nullable date for migration compatibility; supported creation requires the first day of a month. A DB check permits only null or day 1, and a conditional unique constraint allows at most one non-null `(profile, period)` across active and archived rows. A non-null period is immutable through supported model/service/API paths. Null is reserved for unresolved legacy rows and is never guessed. |
| `Workspace.status` | Constrained `ACTIVE`/`ARCHIVED`, default `ACTIVE`; indexed together with Profile and period. Archived rows remain scoped/readable and continue to reserve their monthly period. |
| `Workspace.owner` | Existing transitional FK retained; deletion changed from `CASCADE` to `PROTECT`. Validated writes require that owner to be an active Profile Owner or Admin. |
| `WorkspaceMember` lifecycle/validation | `is_active` defaults true. Existing one-row-per-Workspace/User uniqueness is retained so revoke/reactivate reuse the same row. An active row validates active same-Profile membership and account; an inactive historical row remains preservable. The `(workspace, is_active, role)` index supports effective-roster lookup, and Django Admin membership mutation remains read-only. |
| Foundation services | Create Profile plus initial active Owner atomically; tenant-scope Profile membership updates before target lookup; lock Profile during role/active changes; support multiple Owners; block removal/demotion of the last usable active Owner; restrict Profile Admin to current ordinary Members; directly add only an active same-Profile member with Profile/Workspace role ceilings; translate duplicate adds to a stable conflict; write membership AuditLog events atomically. |
| Access contexts/selectors (no schema change) | Resolver-produced immutable Profile/Workspace contexts require active User and ProfileMembership; Profile/Workspace selectors fail closed across tenants; capability checks revalidate current role and reject forged/stale contexts. Existing WorkspaceMember values map `ADMIN` to Workspace Admin, `MEMBER` to Editor and `VIEWER` to read-only Viewer; legacy `OWNER` grants no capability and cannot be assigned by the service. |
| Profile lifecycle service/API | Profile Owner alone may archive/restore the Profile. Profile Admin cannot. Transitions are locked, idempotent, audited atomically, keep rows tenant-scoped/readable, and block normal child/membership writes while archived. Hard delete is not exposed. |
| Workspace write/lifecycle services/API | Profile Owner/Admin create a Workspace for a required canonical period; Profile Owner/Admin and assigned Workspace Admin may update only `name`/`description` while active. Profile Owner/Admin may archive/restore a Workspace; Workspace Admin cannot. Lifecycle is locked, idempotent, audited, readable while archived, and blocks normal metadata/member mutations. Profile, transitional owner, period, and status cannot be mass-assigned or re-parented by update input. |
| Workspace-member manager API | Profile Owner/Admin and assigned Workspace Admin may list effective assignments, direct-add or reactivate an active same-Profile member, update a supported role, and soft-revoke within their role ceiling. Revocation immediately removes effective access but retains the row; reactivation reuses it. The roster query retains actor authority in SQL, excludes inactive/legacy/ineffective assignments, emits no User PII, and mutations revalidate under locks with atomic audit. |
| Task/assignment workflow | Task remains owned by exactly one Workspace and cannot be re-parented through supported APIs. Profile Owner/Admin or Workspace Admin create/update/assign. One active assignment is enforced; eligible targets are active Profile Members with effective Workspace `MEMBER` (Editor) access. The assigned Editor alone may start. Status/priority checks and scoped lookup index are provided by `tasks.0002`. |
| Deliverable/internal Review workflow | The assigned Editor submits a URL-based, sequential positive revision from `WORKING`; Task enters `REVIEW`. A different Profile Owner/Admin or Workspace Admin may approve the latest submitted revision (Task becomes `COMPLETED`) or request changes (Task returns to `WORKING`). One Review per Deliverable, no self-review, stale/repeat protection, atomic audit, and status/revision constraints are provided. Client/Guest approval and Payroll/Payment are not coupled to this internal decision. |
| Workflow actor retention/Admin boundary | Task creator, assignee, commenter, uploader, and reviewer FKs use `PROTECT`. Task/Assignment/Comment Admin is inspection-only, and Workspace Admin hard delete is disabled to avoid the existing aggregate CASCADE path. Task soft-delete fields/services and a full retention/purge mechanism remain unimplemented. |

`Workspace.save()` and `WorkspaceMember.save()` call `full_clean()`, but bulk
updates, raw SQL, and direct ORM mutations can bypass service invariants.
In particular, database nullability intentionally preserves unresolved legacy
`Workspace.period` rows; raw/bulk/direct paths can still write null and are not
supported creation paths. Direct User deactivation can also make an Owner
account unusable without going through the owner service.
Profile/ProfileMembership are not exposed in Admin; lifecycle state and mapped
period fields are read-only in Workspace Admin as applicable; WorkspaceMember
Admin is read-only. Supported lifecycle, metadata, and membership mutations use
reviewed services. The DRF layer uses scoped access contexts/selectors, but
this remains neither a complete cross-domain authorization layer nor a
database-wide guarantee of the aggregate last-owner invariant.

## Migration and inventory evidence

- Additive migrations:
  `workspace/0002_profile_workspace_foundation.py` and, in current source,
  `workspace/0003_workspace_lifecycle_and_period.py`,
  `workspace/0004_profileinvitation.py`,
  `tasks/0002_task_workflow_foundation.py`, and
  `reviews/0002_review_workflow_foundation.py`.
- No applied `0001_initial.py` was edited.
- Read-only PostgreSQL development inventory before migration: 0 business
  rows and 3 active User rows; independently reconfirmed on 2026-10-19.
- No synthetic Profile or tenant mapping was created.
- `0002` was exercised on disposable PostgreSQL test databases, including an
  empty test schema and a populated migration fixture retaining Workspace,
  WorkspaceMember, Task, Deliverable, and Review relationships while leaving
  unknown `Workspace.profile` as null.
- `0002` was applied to the approved development database on 2026-10-19 after
  the controlled HT-DB-P1-05 gates passed. A different environment must still
  be inventoried, backed up, rehearsed as appropriate, and separately
  authorized before apply.
- `0003` first passed isolated PostgreSQL migration tests, then completed the
  Owner-approved controlled development rollout in `HT-DB-P1-06` on
  2026-10-20. Production and every other persistent target remain untouched and
  require their own explicit authorization and safety gates.
- `tasks.0002` depends on `workspace.0003`; `reviews.0002` depends on
  `tasks.0002`. After isolated rehearsal, both workflow migrations were
  explicitly applied in dependency order to the approved development database
  by `HT-DB-P1-07`. Production and all other persistent targets remain
  unauthorized and require independent safety gates.
- Current migration rehearsal preserves existing Task/Assignment/Deliverable/
  Review relations, sets every legacy assignment inactive, and leaves each
  legacy Deliverable revision null. It never selects a current assignee or
  invents a revision.
- `workspace.0004_profileinvitation` is additive: it creates only the new
  invitation table, foreign keys, checks, partial unique constraints, and
  indexes. It does not alter or backfill Profile, ProfileMembership, Workspace,
  WorkspaceMember, User, Task, Review, or other business rows.
- Owner separately authorized `HT-DB-P1-08` for development only. A fresh
  78,758-byte custom-format backup (matching SHA-256, readable 198-line TOC,
  full archive read) was restored and migrated successfully in an isolated
  rehearsal database before any persistent write; the rehearsal database was
  then removed with absence verified.
- Only `workspace.0004_profileinvitation` was applied to development at
  2026-10-23 05:09:39.628419 UTC. Development now has 31 migration records and
  an empty 22-column `workspace_profileinvitation` table. Seven named CHECKs
  and seven foreign keys are validated; two partial unique constraints and all
  16 table indexes are valid/ready; no unintended permanent database default
  was found.
- Pre/post inventory remains 3 Users, 2 sessions, and zero checked business
  rows. No synthetic tenant mapping, business fixture, deletion, or production
  access occurred. Every other persistent environment requires independent
  inventory, backup, rehearsal, review, and authorization.
- Authoritative Invitation model/service/API/migration tests pass 39/39;
  Auth/API passes 29/29; Workspace/RBAC/Task/Review passes 173/173; full
  PostgreSQL passes 241/241 at the implementation gate. Post-apply development
  system, migration-drift and `migrate --check` checks plus fixture-free smoke
  pass. Current P1-08 reruns also pass Invitation 39/39 in 62.528s, Auth/API
  29/29 in 7.475s, Workspace/RBAC/Task/Review 173/173 in 97.378s, and full
  PostgreSQL 241/241 in 167.960s; each test database was destroyed.

### HT-DB-P1-08 development rollout checkpoint — 2026-10-23

Status: `COMPLETE / OWNER REVIEW GATE`

- Target: repository-owned loopback PostgreSQL 16.14 database
  `hustlytasker_db`; no production target was contacted.
- Baseline: 30 migrations, 3 Users, 2 sessions, zero checked business rows,
  `workspace.0004` unapplied and Invitation table absent.
- Backup/restore rehearsal and exact apply passed as described above.
- Post-state: 31 migrations, an empty 22-column Invitation table, validated
  constraints/FKs, valid/ready indexes, and unchanged inventory.
- Authenticated Invitation success/mutation flows were **NOT TESTED ON
  PERSISTENT DEVELOPMENT** because it has no business fixture or usable
  authenticated session. Isolated Invitation, Auth/API, related regression and
  full-suite reruns pass at 39/39, 29/29, 173/173 and 241/241 respectively.
  **REAL EMAIL DELIVERY NOT VERIFIED**; process-local cache-throttle
  limitations remain.
- No test/rehearsal database or disposable runner remains. The container-side
  temporary archive was removed after exact verification; the Git-ignored host
  backup remains retained with unchanged size/hash. The development PostgreSQL
  service was already running at task start and remains intentionally running.

### HT-DB-P1-05 development rollout checkpoint — 2026-10-19

- Target evidence identifies the existing local Compose PostgreSQL 16.14
  service, loopback-bound on port 5432 with named volume
  `docker_postgres_data`, database `hustlytasker_db`. Production was not
  contacted.
- Before apply, `django_migrations` contained 26 rows: `workspace.0001` and the
  swappable User dependency were applied; `workspace.0002`, Profile tables,
  and `workspace_workspace.profile_id` were absent.
- Counts before migration: User 3 (all active); Workspace, WorkspaceMember,
  Task, Client, Invoice, Payment, and AuditLog 0. Profile and
  ProfileMembership were `TABLE ABSENT`, not count zero. Checked ownership
  relationships had no orphan and PostgreSQL reported no unvalidated FK.
- The existing `0002` remains additive and unchanged. With zero Workspace rows
  there is no tenant mapping or backfill to infer.
- A PostgreSQL custom-format backup is stored under the Git-ignored
  `.local_backups/HT-DB-P1-05/`. Its 66,721-byte host copy matches the
  container SHA-256, `pg_restore --list` succeeds, and a full archive stream to
  `/dev/null` exits 0. A full isolated restore rehearsal reproduced 26
  migrations, 3 Users, zero Workspaces, and the expected pre-`0002` schema;
  the temporary rehearsal database was removed.
- A process-only development runtime was used without creating `.env` or
  persisting/logging secrets. The reviewed plan matched the additive source,
  then exactly `workspace.0002_profile_workspace_foundation` was applied.
- Final state has 27 migration rows; `workspace_profile`,
  `workspace_profilemembership`, nullable `workspace_workspace.profile_id`,
  reviewed FKs/check/partial-unique constraints and indexes exist and validate.
  Counts remain 3 Users and zero Profile, ProfileMembership, Workspace,
  WorkspaceMember, Task, Client, Invoice, Payment, and AuditLog rows. There are
  zero unmapped Workspaces, orphan Workspace/Profile references, unvalidated
  constraints, test databases, or restore-rehearsal databases.

### Historical HT-WORK-P2-02 schema-free checkpoint — 2026-10-19

This checkpoint records the earlier completed slice and is **superseded for
current source behavior** by the schema-dependent checkpoint below.

- The initially authorized Workspace write/membership slice required no model
  change and created no migration. At that historical checkpoint,
  `workspace.0002_profile_workspace_foundation` was the latest Workspace
  migration in source and development, and no `0003` existed.
- At that checkpoint, `Profile` had no active/archive lifecycle field,
  `Workspace` had no archive state or canonical month/period field, and
  `WorkspaceMember` had no active/revoked state.
- Consequently, archive/restore and Workspace-member revoke/deactivate were
  unavailable in that slice. The later approved schema-dependent portion now
  implements the bounded lifecycle behavior below; it does not infer broader
  retention, purge, self-leave, or Profile-membership rejoin policy.
- Verification passed 111/111 targeted Workspace tests, 29/29
  Authentication/API Foundation regressions, and 140/140 full PostgreSQL tests,
  plus Django system and migration consistency checks.

### Historical HT-WORK-P2-02 schema-dependent source checkpoint — 2026-10-19

Status at that checkpoint: `IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION APPROVAL`

- Additive `workspace.0003_workspace_lifecycle_and_period` adds
  `Profile.status`, `Workspace.period`, `Workspace.status`, and
  `WorkspaceMember.is_active`, together with the status/period checks,
  conditional Profile/month uniqueness, and lookup indexes described above.
  It edits no applied migration and performs no guessed data mapping.
- An isolated PostgreSQL `0002 → 0003` rehearsal verified legacy defaults and
  preserved Workspace/WorkspaceMember plus Task → Deliverable → Review
  relationships. Existing Workspaces retain null period until explicitly
  reconciled; the migration does not synthesize a month.
- Profile Owner-only archive/restore, Profile Owner/Admin Workspace
  archive/restore, mandatory immutable canonical period creation, and
  Workspace-member soft-revoke/reactivation are implemented through locked,
  transactional, audited services and tenant-scoped DRF endpoints. Archived
  rows remain readable and normal writes are blocked. Hard delete is not
  exposed by the tenant API/service contract; existing platform/Admin
  destructive paths remain outside this task and require separate control.
- Verification passed `pip check`, Django system check,
  `makemigrations --check --dry-run`, 140/140 Workspace tests in 79.278s, and
  169/169 full PostgreSQL tests in 82.920s.
- The latest successful post-suite development inventory on 2026-10-19 found
  27 migrations with `workspace.0002` applied and `workspace.0003` absent;
  3 Users and zero Profile, ProfileMembership, Workspace, WorkspaceMember,
  Task, Client, Invoice, Payment, or AuditLog rows; no test database. A
  read-only check on 2026-10-20 found the existing development PostgreSQL
  container stopped; it was not started or changed. `0003` was not applied to
  development, and production was not touched.

### Historical HT-DB-P1-06 development rollout checkpoint — 2026-10-20

Status: `COMPLETE / OWNER REVIEW GATE`

- The approved target is the existing Compose-labeled PostgreSQL 16.14
  development container, database `hustlytasker_db`, loopback-bound at port
  5432 with named volume `docker_postgres_data`. Production was not contacted.
- Immediately before apply, migration history and physical schema agreed at 27
  records with `workspace.0002` applied and `workspace.0003` absent. Inventory
  was 3 active Users, 2 existing sessions, and zero checked business rows.
- A fresh ignored custom-format backup was verified by matching host/container
  SHA-256, readable 188-line TOC, and full archive read. A full restore rehearsal
  reproduced the pre-apply 27-migration/3-User state in an isolated database,
  which was then removed.
- Exact plan review contained only the 11 additive `workspace.0003` operations.
  Apply completed at 2026-10-20 07:44:40 UTC without `--fake`, reverse,
  backfill, data deletion, or guessed tenant/month mapping.
- Development now has 28 migration records. `Profile.status` and
  `Workspace.status` are non-null varchar, `Workspace.period` is nullable date,
  and `WorkspaceMember.is_active` is non-null boolean; none retains a permanent
  database default. All three CHECK constraints are validated. The conditional
  unique `(profile_id, period)` index and all three lookup indexes are valid and
  ready.
- Final inventory remains 3 active Users, 2 sessions, and zero rows across
  Profile/ProfileMembership/Workspace/WorkspaceMember, Task and related review
  records, Client/ShareLink, Invoice/Payment, Notification, and AuditLog. There
  is no invalid lifecycle/period value, duplicate Profile/month, unvalidated
  constraint, other live PostgreSQL connection, or temporary test/rehearsal
  database.
- Direct development request-stack smoke changed no data. Fixture-dependent
  role, tenant isolation, IDOR, lifecycle, membership, concurrency, and
  migration cases passed only in isolated PostgreSQL test databases: targeted
  lifecycle/schema 17/17, Workspace 140/140, auth/API 29/29, and full suite
  169/169. This evidence does not authorize another environment.

### Historical HT-TASK-P2-03 source checkpoint — 2026-10-21

Status: `IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION APPROVAL`

- `tasks.0002_task_workflow_foundation` adds the assignment lifecycle flag,
  Task status/priority checks, one-active-assignment constraint and lookup
  indexes, while changing Task creator/assignee/commenter FKs to `PROTECT`.
- `reviews.0002_review_workflow_foundation` adds nullable legacy-safe
  Deliverable revisions, revision/status constraints and index, one Review per
  Deliverable, and protected uploader/reviewer FKs.
- The migration order is `workspace.0003 -> tasks.0002 -> reviews.0002`.
  Existing assignments are intentionally inactive after migration and existing
  Deliverable revisions intentionally remain `NULL`; application-created rows
  use active assignments and positive revisions.
- Before any persistent rollout, inventory every status/priority value,
  duplicate Review per Deliverable, legacy assignment set, and revision state.
  Invalid enum values or duplicate Reviews will block constraint creation and
  require an explicit owner-reviewed reconciliation. Do not auto-delete,
  deduplicate, select a current assignee, or synthesize revisions.
- The final read-only development post-check reports 3 Users, 2 sessions, zero
  checked business/workflow rows, `workspace.0001/0002/0003`, `tasks.0001`
  only, and `reviews.0001` only. Both new migrations remain unapplied. No
  test/rehearsal database or disposable runner remains.
- Read-only `migrate --plan` succeeds and lists only additive `tasks.0002`
  followed by `reviews.0002`. No migration was applied by this task.
- Isolated PostgreSQL verification passes targeted service/API/migration
  33/33 in 7.673s, existing Authentication/API/Workspace regressions 169/169
  in 87.783s, and the final full suite 202/202 in 92.343s. Dependency, Django
  system and migration-drift checks pass, test databases are destroyed, and
  independent final code review passes.

### Historical HT-DB-P1-07 development rollout checkpoint — 2026-10-21

Status: `COMPLETE / OWNER REVIEW GATE`

- Pre-apply development had 28 migration records, 3 active Users, 2 sessions,
  and zero checked tenant/workflow rows. Migration history and physical schema
  agreed; invalid enum, duplicate assignment/Review, orphan, cross-tenant, and
  unvalidated-constraint preflight counts were all zero.
- The fresh Git-ignored custom archive under
  `.local_backups/HT-DB-P1-07/` is 75,502 bytes with SHA-256
  `4d89fe198da9a245c6ae39c466a11944a80914735c876dbeb18f546d55391f22`.
  Host/container hashes, its 192-line TOC, full archive read, and an isolated
  restore/apply rehearsal all passed.
- `tasks.0002` was applied explicitly at 2026-10-20 23:35:36 UTC, followed by
  `reviews.0002` at 23:36:12 UTC after the intermediate gate passed.
  Development now has 30 migration records. `TaskAssignment.is_active` is
  non-null boolean and `Deliverable.revision` is nullable integer; neither has
  a permanent database default.
- All five named workflow CHECK constraints and `uniq_deliverable_review` are
  validated. The three lookup indexes and three unique indexes are valid and
  ready. Actor foreign keys are validated PostgreSQL `NO ACTION` constraints;
  the `PROTECT` behavior is enforced by Django's ORM.
- Post-apply counts remain 3 active Users, 2 sessions, and zero checked
  business/workflow rows. Integrity, duplicate, orphan and schema-drift checks
  pass; no test/rehearsal database or disposable runner remains.
- Current isolated verification passes Task 33/33 in 7.998s, Auth/API 29/29 in
  7.183s, Workspace 140/140 in 77.774s, and full PostgreSQL 202/202 in 93.368s.
  Fixture-free development smoke passes without changing rows or sessions.

## Implemented account-security schema — development migration applied

`accounts.0002_accountsecuritytoken_user_email_verification` is an additive
HT-AUTH-P1-02 migration. HT-DB-P1-09 applied it to approved development at
`2026-10-24 06:30:28.634074 UTC` after verified backup and isolated restore/
apply rehearsal. It is not authorized for production or other persistent targets.
It contains no `RunPython`, guessed identity mapping, or verification backfill:
all existing Users remain unverified until they prove control of their current
email.

User additions:

| Field/constraint | Current source contract |
|---|---|
| `email_verified_at` | Nullable timestamp set only after successful current-email verification. |
| `verified_email_normalized` | Nullable normalized snapshot paired with the timestamp; `is_email_verified` is true only while it equals the normalized current `email`. |
| `acct_verified_email_pair` | Both verification fields must be null or both non-null. |
| `uniq_verified_email_identity` | At most one non-null verified normalized email identity. |

`AccountSecurityToken` additions:

| Field/group | Current source contract |
|---|---|
| Ownership/purpose | Each record belongs to one User through the current `CASCADE` FK; purpose is `EMAIL_VERIFICATION` or `PASSWORD_RESET`. |
| Credential | Only a unique 64-character SHA-256 digest is stored; raw credentials exist transiently for configured email delivery and never appear in the API/AuditLog. |
| Email binding | `email_normalized` snapshots the current uniquely resolved account email; changed or ambiguous identity fails closed. |
| Password-state binding | `password_fingerprint` is null for verification and stores a SHA-256 fingerprint of the encoded Django password state for reset. `acctok_fingerprint_by_purpose` enforces that split; no raw password is stored. |
| Lifecycle | `PENDING`, `CONSUMED`, `REVOKED`, or `EXPIRED`, with exactly matching terminal timestamp; consumption requires delivery state `SENT`. |
| Delivery | `QUEUED`, `SENT`, or `FAILED`, with consistency checks for attempt/delivery timestamps. |
| Expiry | Verification expires after 24 hours; password reset expires after one hour. `expires_at` must be later than `created_at`. |
| Rotation | Nullable protected one-to-one `replaces` lineage; a replacement must keep the same User/purpose and cannot reference itself. |
| Uniqueness/indexes | At most one pending token per `(user, purpose)`; indexes cover user/purpose/status/creation, email/purpose/status, and expiry/status. |

Service-level invariants complement the database constraints: request/confirm
lock the User and token, resend revokes the prior pending token, replay fails,
and expiration is materialized. A material normalized-email change clears the
User verification fields and revokes pending email-verification and password-
reset tokens, including an `A -> B -> A` sequence. A password change through
`User.save()` revokes pending reset credentials. Direct queryset password
updates bypass that hook but cannot reuse an old reset credential because
confirmation compares its fingerprint against the current encoded password
state using a constant-time comparison. Reset confirmation atomically consumes
the credential before `set_password()`/save; any failure rolls back the whole
transition. Password reset uses Django validators and hashing, invalidates
established sessions through Django's session auth hash, and never auto-logs in
the caller. Legacy User login remains allowed, and Profile Invitation continues
using its independent proof contract.

Current development: PostgreSQL 16.14 `hustlytasker_db`, 32 applied migrations
(`accounts.0001`/`0002` and `workspace.0001`-`0004`), unchanged 3 Users and
2 Sessions, zero checked business/AuditLog rows, zero verified Users, and zero
tokens. The 15-column User table has nullable timestamptz/varchar254
verification additions without database defaults. The 17-column token table
has nine validated CHECKs, two validated FKs and nine valid/ready indexes;
both User verification constraints are validated. Partial unique predicates/
columns were inspected. All 39 public FKs have zero orphans. Expected metadata
is 23 content types/92 permissions; 7 Admin log rows remain unchanged.

Fresh Git-ignored backup:
`.local_backups/HT-DB-P1-09/hustlytasker_dev_pre_accounts_0002_20261024T062543Z.dump`,
93,598 bytes, SHA-256
`195d7406015be1ce4d40f1b0f0f37094282abe7b82b7dd9b9c4b2c070827af49`.
Matching host/container size/hash, 223-line TOC, full archive read, and isolated
restore/rehearsal passed. Every legacy row matched before/after apply; no
identity mapping or verification backfill was performed. The host backup must
remain local/ignored. See HANDOVER for restoration context and cleanup state.

Historical HT-AUTH-P1-02 isolated verification passed account security 44/44 in
32.336s, Authentication/API/Invitation 113/113 in 99.629s,
Workspace/RBAC/Task/Review 173/173 in 93.895s, and the full suite 286/286 in
188.592s. Dependency, Django system, migration-drift, and diff checks pass.
Current HT-DB-P1-09 account security 44/44 (30.549s), Authentication/API 29/29
(7.523s), Invitation 40/40 (61.679s), Workspace/RBAC 140/140 (79.717s), and
Task/Review 33/33 (8.457s) PASS. Dependency/system/migration checks and
45-request read-only development smoke, including Task/Review boundaries, PASS.
The completed targeted runs were reused after resume with unchanged source/
schema. The unfinished full-suite gate was rerun: 286/286 PASS in 197.049s,
exit 0, with retained ignored log/exit record. Final exact legacy-row
preservation and consistency checks pass. No test/rehearsal database or runner
remains; verified host backup is retained and development remains running.
Status: `COMPLETE / OWNER REVIEW GATE`.
**REAL EMAIL DELIVERY NOT VERIFIED**; the current cache throttles are process-
local, and response-neutral password-reset requests are not timing-equalized.

## Approved target — implementation status

| Domain | Approved boundary/behavior still awaiting its own task |
|---|---|
| Invitation | Joining Profile requires accepted invitation; direct Workspace add is limited to an already-active Profile member. `ProfileInvitation`, additive `workspace.0004`, locked services, delivery abstraction, audit, and authenticated APIs are implemented and isolated-test verified. The development rollout is verified by HT-DB-P1-08; production and every other target remain unauthorized. |
| Project/Client | Client belongs to Profile; Project belongs to Client/Profile and may span Workspaces. Current models have not been migrated. |
| Finance | Invoice belongs to Workspace and same-Profile Client; Payment belongs to Invoice. Current finance schema has not been migrated and numbering/billing details remain undecided. |
| Public access | Client Portal account and secure link are supported targets; ClientPortalLink and GuestReviewLink are separate, hashed, expiring, revocable, capability-scoped principals. Replacements are absent. |
| Soft delete/retention | Soft delete remains the target default for Profile, Workspace, Client, Project, and Task; hard delete is controlled; Invoice/Payment/AuditLog are protected under the eventual retention policy; User departure must not cascade-delete business data. Bounded Profile/Workspace archive, Workspace-member soft revoke, protected workflow actor FKs, inspection-only Task Admin, and disabled Workspace Admin delete are implemented. Client/Project/Task soft delete fields, legal retention periods, purge, self-leave, and full Profile-membership rejoin policy remain undecided or unimplemented. |
| Tenant authorization | Profile Owner/Admin Workspace-content inheritance and ordinary-Member explicit assignment are approved. Profile/Workspace contexts, scoped selectors, Workspace routes and Task/Deliverable/internal Review scoping now exist with IDOR/concurrency/audit tests. General Profile CRUD/membership APIs and Client/Finance/Audit/external-review scoping remain absent. |
| Task/Review workflow | The approved internal flow is implemented in source: manager create/assign, assigned Editor execute/submit, distinct manager approve or request changes, and completion only after valid approval. HT-COM-P2-06 adds discussion/event notifications without changing that flow. Client/Guest approval, arbitrary cancellation, file storage/media handling, Task soft delete, and Payroll/Payment pricing/trigger remain separate and unimplemented. |

## Historical legacy ProfileInvitation contract — workspace0004 development schema applied

This subsection records the pre-V2 contract, beginning as approved design in
`HT-RBAC-P1-03` and reconciled to the `HT-INV-P2-04` implementation. The current
ACCOUNT source schema and pending development rollout are described at the top;
this historical subsection describes legacy token behavior
and additive migration `workspace.0004_profileinvitation`, which is applied
only to the separately authorized development target. It does not authorize
another persistent environment. A hash-only token is not authentication:
recipient actions additionally require an active authenticated account with a
uniquely matching freshly read current email and a credential accepted by the
configured email channel.

Implemented aggregate:

- required Profile FK as tenant boundary;
- normalized recipient-email snapshot and optional unambiguously bound User;
- requested Profile role with an approved grant ceiling;
- inviter and terminal actor/reason metadata subject to retention policy;
- `PENDING`, `ACCEPTED`, `DECLINED`, `EXPIRED`, `REVOKED` state;
- required expiry and a unique SHA-256 token digest; the raw token is never
  persisted, serialized, audited, or logged;
- at most one `PENDING` record for a Profile/normalized email and, when bound,
  per Profile/recipient User. A stale expired pending row is terminalized
  inside the locked service before a replacement is created;
- Profile/status/creation, recipient/status, inviter/creation, and
  expiry/status indexes; no recipient-inbox endpoint is exposed; and
- immutable terminal records, with reinvite/resend represented by a new
  credential/record rather than reusing a consumed token.

Acceptance is a transactional Profile-level operation. Under the newer approved
HT-FE-WORKSPACE-INHERITANCE-01 scope it may create an absent current ACTIVE month
MEMBER row, never restore revoked history. Lock order starts Profile → Invitation
→ relevant ProfileMembership rows; the current Workspace is locked before grant.
Constraints provide duplicate/replay defense while
the service enforces recipient binding, expiry, role ceiling, one terminal
winner, same-Profile scope, and atomic audit.

The implementation permits issuance before account registration, then requires
the eventual signed-in account to match uniquely. It reactivates exactly one
compatible inactive non-Owner ProfileMembership row, otherwise creates one or
fails closed; it never changes an active member's role. Rejoin transactionally
soft-revokes stale active WorkspaceMember rows, protected foreign keys retain
actors, and the original inviter's current authority is revalidated. The
approved TTL is 7 days; resend invalidates/rotates the prior credential;
terminal metadata is retained at least 12 months; automated purge is out of
scope.

## Foundation invariants and remaining rollout work

- Multiple active Profile Owners are permitted; service operations preserve at
  least one active Owner with transaction locking. This is intentionally not an
  at-most-one-owner constraint.
- Deactivating a ProfileMembership does not delete its WorkspaceMember history.
  Effective authorization requires both active Profile membership and
  applicable Workspace access. Invitation acceptance soft-revokes any stale
  active same-Profile WorkspaceMember rows so those assignments never revive.
  Existing rows require explicit direct-add to restore; accepted onboarding may
  create a genuinely missing current-month assignment under the approved scope.
- A selected Profile or Workspace is navigation context only, never evidence
  of authorization.
- Tenant FKs become non-null only after target-specific inventory, explicit
  reconciliation, rehearsal, and validation.
- No Workspace mapping may be inferred merely from common User ownership. No
  Client/AuditLog mapping may be guessed from unrelated records.
- Before applying `0002` outside disposable tests: inventory that database,
  back it up where data must be retained, report any existing Workspaces, and
  obtain explicit mappings for every unresolved row. The approved development
  target completed this controlled sequence on 2026-10-19; no other target is
  covered by that authorization or evidence.
- Later migrations must add Client, Project, Invoice, public-link, AuditLog,
  and soft-delete changes additively in their approved tasks.

Historical P1-03 verification on 2026-10-18 passed 51/51 targeted Workspace
model/service/migration/access tests and the then-current 80-test full suite.
After P1-04 added only the read API layer and tests, final verification passed
21/21 targeted API tests and the 101-test full PostgreSQL suite. `pip check`,
Django system check, and `makemigrations --check --dry-run` also passed. No
schema migration was created or applied to development by P1-04. The historical
schema-free HT-WORK-P2-02 slice then passed 111/111 targeted Workspace tests,
29/29 Authentication/API Foundation regressions, and 140/140 full PostgreSQL
tests. Its later schema-dependent completion passed 140/140 Workspace and
169/169 full PostgreSQL tests plus dependency, system, and migration-drift
checks. `HT-DB-P1-06` then applied `0003` to the approved development database
after backup/restore rehearsal and passed current direct smoke, 17/17 targeted,
140/140 Workspace, 29/29 auth/API, and 169/169 full PostgreSQL verification.
HT-TASK-P2-03 subsequently passed 33/33 targeted, 169/169 existing regression,
and 202/202 full PostgreSQL tests. `HT-DB-P1-07` then backed up, restore-
rehearsed and applied `tasks.0002`/`reviews.0002` to the approved development
database; current Task 33/33, Auth/API 29/29, Workspace 140/140 and full
202/202 PostgreSQL verification pass with unchanged inventory.
HT-INV-P2-04 then passed Invitation 39/39, related regression 173/173 and full
241/241 at its implementation gate. `HT-DB-P1-08` has now backed up,
restore-rehearsed and applied `workspace.0004` to development, with schema,
inventory and fixture-free smoke verified. Its current Invitation 39/39,
Auth/API 29/29, related regression 173/173 and full 241/241 reruns also pass.
Production and other persistent targets remain unauthorized and untouched.
