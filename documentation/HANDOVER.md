# HUSTLYTASKER HANDOVER

## HT-WORKSPACE-SORT — 06/12/2026

Chi tiết tổ chức và **Xem tất cả** dùng chung API danh sách Workspace. API xếp kỳ mới nhất lên đầu trước khi phân trang, đưa dữ liệu cũ chưa có kỳ xuống cuối. Workspace mới có kỳ mới nhất đứng đầu trang 1 khi truy vấn được làm mới. Kiểm thử mục tiêu trên PostgreSQL cô lập đạt 2/2. Xem `PROGRESS.md` để biết phạm vi kiểm tra.

## HT-UI-FINAL-ADJUSTMENT — 05/12/2026

Banner Tổng quan cao 224 px từ chiều rộng 1024 px và căn giữa thông điệp theo chiều dọc. Trên trang Công việc, dòng desktop cao khoảng 80–100 px, mô tả một dòng có dấu ba chấm, ngày cập nhật và người phụ trách cùng nhóm. Tên dài có thể xuống dòng. Editor chưa bắt đầu vẫn chỉ nhận phần xem trước. Ở 1920×960, có thể cần cuộn nhẹ để thấy hết footer.

## HT-TASKS-FILTER-LAYOUT — 05/12/2026

Trang Công việc hiển thị năm bộ lọc cùng hàng từ 1200 px. Hai ô ngày nằm cạnh nhau trên tablet, xếp dọc trên điện thoại và giữ lịch riêng. Hai nút ở hàng dưới, ô tìm trong trang vẫn độc lập. CSS nằm trong `frontend/src/styles.css`. Đã nghiệm thu Chromium ở 1440, 812, 768 và 375 px.

## HT-UI-CONSISTENCY — 05/12/2026

Đã chuẩn hóa vùng nội dung sau đăng nhập trong frontend/src/styles.css. Header sticky cao 66 px, cùng cột với nội dung và có khoảng chừa khi cuộn đến phần tử. Sidebar dùng nguyên quy tắc hiện có. Playwright đã kiểm tra cuộn và mở hộp thông báo ở 1920×1080 và 375×812. Mốc tiếp theo là Owner xem trực tiếp giao diện.

## HT-ANALYTICS-COMPACT — 05/12/2026

Đã gộp bộ lọc tổ chức, workspace và thời gian vào một panel. Chromium xác minh sáu thẻ chỉ số cùng hàng và nằm trọn trong viewport 1920×1080. Kiểm tra tràn ngang và axe đạt ở 375, 768, 812 và 1440 px. Có thể nghiệm thu trực tiếp tại /analytics.

## HT-LAYOUT-COMPACT — 05/12/2026

Từ 1024 px, vùng nội dung Tổ chức, Tổng quan, Thống kê, Thông báo và Thùng rác dùng padding dọc 20 px và chiều rộng tối đa 1680 px. Giảm khoảng cách ở các thẻ tổ chức, banner, biểu đồ, danh sách, trạng thái trống và phân trang theo từng trang. Thay đổi nằm ở frontend/src/styles.css và class nhận diện danh sách trong frontend/src/pages/tenants.tsx. Sidebar và breakpoint mobile giữ nguyên.

Vitest mục tiêu 59/59; typecheck, Biome, production build và git diff --check đạt. Playwright Dashboard Manager/Editor 2/2 trên môi trường cô lập qua cổng 5187 vì 5173 đang được sử dụng; đã cleanup. Ở 1920×1080 nội dung Dashboard Manager rộng 1593 px và hai panel kết thúc ở khoảng y=748 px. Mobile 390 px không tràn ngang. Bốn trang còn lại chưa được đo trực tiếp bằng Playwright.

## HT-SUBTASK-CLEANUP — Development migration complete — 05/12/2026

Ngày 05/12/2026 đã áp dụng duy nhất tasks.0008_remove_task_hierarchy trên PostgreSQL development hustlytasker_db (OID 16384). Migration history 48 → 49, plan rỗng. Trước rollout có 0 Task con tính cả Trash. Sau rollout tasks_task không còn parent_id hoặc FK, CHECK, index liên quan. Cả hai lần kiểm đếm đều có 35 bảng, 3 Task (2 hoạt động, 1 trong Trash).

Fingerprint SHA-256 trước/sau giống nhau: 11a4392757a53e7434d02cb27d5f66885bc265d58cd032a0f15314e87164826d. Đối chiếu toàn bộ hàng trên 34 bảng ngoài django_migrations, chỉ loại cột parent_id đã kiểm tra toàn NULL. Lịch sử migration được so riêng, tăng đúng một bản ghi. Django check và smoke chỉ đọc qua Django test client đạt: health 200, Task list ẩn danh 403, route subtasks không tồn tại, ORM đọc đủ 3 Task cùng Workspace/Profile. Không còn blocker rollout.

Backup custom: C:\Users\admin\AppData\Local\HustlyTasker\Backups\hustlytasker_db_before_tasks0008_20261205_085431_5db77ff2.dump (185235 byte). SHA-256: 7854f1a4873d1d71c3f2007aee663a80943e3767b8e9234db0e34b4e2cfedf6c. pg_dump và pg_restore đọc/giải mã toàn archive sang /dev/null đều exit 0. Phiên này không restore vào database.

Các checkpoint dưới đây ghi nhận trạng thái tại thời điểm trước rollout.

## HT-SUBTASK-CLEANUP — 04/12/2026

Chốt 05/12/2026: implementation và nghiệm thu cô lập đạt. Playwright 21/21 trên bốn suite, các kiểm tra backend/frontend mục tiêu và git diff --check đạt. Không còn blocker ở source. Đã bỏ quan hệ cha–con trong source. Migration tasks.0008_remove_task_hierarchy đang chờ Owner duyệt riêng cho development. SRS/HLD v5 dùng phần kiểm kê ngày 04/12 trong API_DOCUMENTATION.md và DATABASE_SCHEMA.md. Kết quả và phạm vi file ở PROGRESS.md. Các mục trước đó có nhắc tới Subtask là lịch sử.

## Final practical completion — 2026-12-04

**MVP practical completion.** Manual Task creation now works from Video review and failure states using the existing scoped Task dialog. Only brief and eligible selected evidence transfer. Targeted Vitest 101/101 and isolated Playwright 3/3 passed, including an ordinary Task POST after no evidence. Build/typecheck and lint exited 0. Development serves the current frontend, authorized Video readiness passed. Zero new provider calls. Historical synthesis live FAIL remains recorded. Owner can use the manual path immediately. [MVP handover](AI_MVP.md#final-practical-completion--2026-12-04)

## Final live acceptance — 2026-12-04

**Final result: FAIL at synthesis.** Both approved calls were spent, 0 HELD. Vision supplied one selected grounded observation. GPT-OSS added unauthorized technical requirements. The API rejected the draft and no Task was created. Isolated cleanup passed, development fingerprint matched, and the Trash scheduler returned to Ready at its original 15-minute interval. Owner Review Gate. The blocked checkpoint below is historical. [Live evidence](AI_MVP.md#final-live-acceptance--2026-12-04)

**BLOCKED before dispatch.** The development PostgreSQL container `hustlytasker_postgres` was already stopped (exit 0, 14:51:19 Vietnam time, existing volume `docker_postgres_data`). The dry read-only probe was stopped after inspection. The required current ledger and before/after development fingerprint are unavailable while the container is offline. The existing development Trash purge scheduled task is Ready, so restarting PostgreSQL can also resume due production-like data deletions on development. Confirm with the Owner before restoring that service. Decoder image pin verified. Isolated rehearsal passed and cleaned up. Actual provider calls 0, reservations 0, no live latch, usage or billing receipt. Both live quality checks are pending.

The current one-frame acceptance rehearsal passed with fake transport and isolated PostgreSQL (exit 0). [Run status and receipts](AI_MVP.md#final-live-acceptance--2026-12-04)

## Video pipeline reliability hardening — 2026-12-04

**Offline PASS, 0 provider requests.** Runtime edits are confined to `backend/apps/ai/video_vision.py` and `video_services.py`. Tests changed in `test_video_vision.py`, `test_video_quality_replay.py` and `test_video_partial_replay.py`. The first focused run passed 72/73 and exposed a synthesis prompt exceeding the eight-observation input budget. After shortening it, run `b7edf361a15d4c7c873bd39601a009c2` passed 73/73 (exit 0) across Video vision, API, partial replay, quality and quality replay. The runner removed its isolated database. Browser evidence remains the previous 3/3. Evaluation remains 100/100 Owner-reviewed. Next gate is Owner review of the single-frame live scenario. [Contract and acceptance criteria](AI_MVP.md#video-pipeline-reliability-hardening-2026-12-04)

## HT-AI-MVP — Video synthesis blocker resolution — 2026-12-04

**Offline PASS. Live acceptance stopped at Vision before synthesis.**
The historical synthesis received the Vietnamese brief intact but returned
English Task text and an unrequested bitrate, which triggered Django 502.
Only `backend/apps/ai/video_services.py` changes runtime behavior. The Video
synthesis prompt now ties both title and description to the manager's
language request and distinguishes brief requirements from approved
evidence. Its regression tests are in `test_video_partial_replay.py` and
`test_video_quality_replay.py` under `backend/apps/ai/`.

- Current checks passed: targeted PostgreSQL 55/55, isolated fake Playwright
  3/3 and keyless FFmpeg/PostgreSQL rehearsal, all exit 0. The rehearsal
  confirmed one PENDING Task with 3.25 hours, zero Assignments and no replay
  duplicate. Exact local replay of the live Vision receipt also exited 0
  after reproducing the rejection on `description`.
- Live run `f38cb67765944896a1423b6b4365d24f` used 1/2 authorized dispatches.
  Qwen F1 returned HTTP 200 with two identical 496-character descriptions,
  beyond the 240-character contract. Django returned 502 before approval;
  GPT-OSS received zero calls. Qwen reported 1,237 tokens. The closed
  latch, wrapper exit 2, ledger `RECONCILED/REPORTED` and 0 HELD are
  recorded under `.local_backups/ht-ai-video-synthesis-blocker-20261204/`.
  Isolated cleanup passed.
- The restarted development backend returned authorized Video OPTIONS 200
  with one effective frame. React login returned 200, anonymous session
  returned 403, Django system check exited 0. Development fingerprint
  matched, with 48 migrations, empty plan and 0 HELD. The local `.env`
  hash stayed unchanged. Evaluation stays 100/100 Owner-reviewed, 102/102
  settled and 0 HELD.

**Owner review.** Keep the closed run and existing evidence. The live
synthesis language and grounding checks are pending a valid Vision result.
For a purely offline check, run the same four Video modules or the isolated
Playwright Video suite listed in the evidence section. [Checks, receipts and website configuration](AI_MVP.md#video-synthesis-blocker-resolution-2026-12-04)

## HT-AI-MVP — Final acceptance and handover — 2026-12-04

**Evaluation COMPLETE. Video Vision PASS for the sampled F1. Video synthesis
live acceptance FAIL.** The offline
evaluator matched Generator relevance 1.86 and accuracy 1.90, Feedback
relevance 1.54 and accuracy 1.66. The new export is `owner-reviewed-100/`
inside the original run. All original results, receipts and ledger are
preserved, with 102/102 settled and 0 HELD. The evaluator and artifact
verification exited 0.

Development read-only readiness passed (Video enabled, one effective frame,
48 migrations, empty plan, 0 HELD, backend source current). The prior F1
isolated database was removed and its synthesis claim was consumed.
The final run `f2b0f65cf1a14166a0708f4c5044bb4e` therefore used a fresh F1
and one synthesis, both settled. The guard is sealed and cleanup passed.
The response contained exactly one Task, but the grounding guard refused
unapproved bitrate in its description (Django 502). The draft was also
in English and assumed 30 FPS. Offline replay isolated the bitrate check
(exit 0). No Task confirmation occurred in the live run. The keyless
rehearsal `a833cecb1cdb42e984113be5eceef525` passed with real FFmpeg, fake
Groq and isolated PostgreSQL, including confirmation and 3.25-hour readback.

The final source matches the 54/54 offline prompt and replay checkpoint.
Only documentation and restricted local artifacts changed here. Keep
both closed Video latches. Any future live decision belongs to the Owner.
[Final evidence and operating configuration](AI_MVP.md#final-acceptance-and-handover-2026-12-04)

## HT-AI-MVP — Historical consolidated acceptance — 2026-12-04

**Evaluation collection COMPLETE. Development Video ENABLED. Live Video FAIL
at synthesis.** The original Evaluation run closed with 100/100 text cases
and 102/102 settled dispatches including two historical Vision calls, 0 HELD.
All 90 approved scores are preserved. The ten remaining scores belong to
Owner review. The evaluator and wrapper exited 0. The three result files
are under `live-9a4346ded9d6451787ae94df0e795dd1/resume-final-010/`.
[Evaluation evidence](AI_EVALUATION_50X50_REPORT.md)

- Video was enabled after Evaluation cleanup. Authorized development
  `OPTIONS` returned 200 with one effective frame per upload and the pinned
  decoder. Django is on loopback 8000 and React/Vite is on 5173. Screens
  and role checks were exercised with isolated Playwright. Development's
  database fingerprint, 48 migrations and empty plan were preserved.
- Separate Video run `bd1974293e1146b7aaeda0d95396a5e0` used two approved
  requests. Vision remains PARTIAL. The synthetic reviewer used the verified
  yellow square and excluded the other findings. Synthesis returned four
  Tasks for `count=1` and was rejected with HTTP 502. Both calls settled,
  0 HELD, guard sealed, owned cleanup passed.
- The post-run change clarifies count and steps only in the Video synthesis
  prompt. The backend continues to reject wrong counts. The final backend
  was restarted. Source changes are `video_services.py`,
  `test_video_partial_replay.py` and `test_feedback_api.py` under `backend/apps/ai/`.
- PostgreSQL 148/148, Vitest 101/101, Playwright 3/3, and keyless one-frame
  rehearsal passed. Final prompt/replay regression passed 54/54.
  `git diff --check` passed. Review the final ten Evaluation cases and the
  remaining Video quality limits. Both live windows are closed.
  [Configuration and live receipts](AI_MVP.md#consolidated-acceptance-2026-12-04)

## HT-DASHBOARD — Wider layout — 2026-12-03

**COMPLETE in isolation.** Dashboard alone uses a 1680 px main container cap.
The attention and activity panels are equal columns on desktop. The organization
cards and four indicators keep equal widths with matching desktop column gaps.
At a 1920 px viewport the content width grew from 1288 to 1593 px and the whole
page still fits at a 960 px viewport height. Mobile keeps stacked panels and
two-by-two indicators.

- Changes are in `frontend/src/pages/overview.css`, `frontend/e2e/dashboard.spec.ts`
  and the design-system master. Tests verified Manager and Editor behavior,
  Profile detail's shared width, equal grid tracks and reflow at seven viewports.
- Vitest passed 26/26. Build including typecheck, Biome and `git diff --check`
  exited 0. Isolated Playwright passed 2/2 with axe checks and owned resource
  cleanup. Run `8b0cf49d8e1c4dd69bfe7cb45dc3b51f`.
- Development data and API behavior are unchanged. Next step is Owner visual
  review. Reproduce with `./scripts/test-frontend-integration.ps1 -Suite dashboard`
  using available loopback ports. See the
  [layout report](DASHBOARD_LAYOUT_WIDEN_REPORT.md) for measurements, commands
  and screenshot paths. The original implementation evidence follows below.

## HT-DASHBOARD — Compact workspace overview — 2026-12-03

**IMPLEMENTATION COMPLETE — VERIFIED IN ISOLATION.** React `/dashboard` uses a compact greeting and banner,
up to three organization links, four Task/notification indicators, and two
side-by-side previews for attention and activity. `GET /api/v1/dashboard/`
aggregates current, readable work for each Workspace role in SQL. The recent
organization order uses browser-local UUIDs per account and matches them against
current Profile access on every response. Activity and unread use the existing
Notifications API. Task rows open the corresponding Workspace list and status
filter, including the list action required for an Editor to start.

- Backend files are `backend/apps/tasks/dashboard.py`, `access.py`,
  `test_dashboard.py` and `backend/api/urls.py`. React uses `overview.tsx`,
  `overview.css`, `services/api/dashboard.ts`, `RecentProfileVisit.tsx`, the
  existing application layout and `NotificationHub.tsx`. The old hero styles
  were removed from `styles.css`. Test coverage also updates `overview.test.tsx`,
  `profile-create.test.tsx` and `mvp-acceptance.spec.ts`. The existing
  `test-frontend-integration.ps1` and `frontend_integration.py` implement
  `-Suite dashboard` with `e2e/dashboard.spec.ts` and synthetic fixtures.
- PostgreSQL run `595268229d9c47b5b6d8830361862e37` passed 112/112, exit 0,
  using `./scripts/test-backend.ps1 -TestLabel @('apps.tasks.test_dashboard',
  'apps.tasks.test_api','apps.tasks.test_analytics','apps.tasks.test_trash_access',
  'apps.notifications.test_notifications')`. Django system checks and migration
  drift passed. The earlier empty-recent ordering error was corrected by applying
  the default Profile sort directly. The test runner confirmed owned DB cleanup.
- `npm.cmd run test -- src/pages/overview.test.tsx src/pages/profile-create.test.tsx
  src/app src/pages/analytics.test.tsx src/services/api/analytics.test.ts
  src/pages/tasks.test.tsx` passed 146/146 (exit 0). The final focus change was
  checked with a focused 5/5 Dashboard rerun (exit 0). Biome, TypeScript and
  Vite build passed. The build emitted the existing bundle-size advisory.
- The isolated browser launcher `./scripts/test-frontend-integration.ps1` passed
  `-Suite dashboard` 2/2 (run `3a1466a1a6f9451a9a30fed01b740a28`),
  `-Suite acceptance` 1/1 (run `5317e6e60ccd42da888d92c251eb169a`) and
  `-Suite reassign-analytics` 4/4 (run `e0f0ce9b5a5d44c183ef71d262d619f9`).
  All three exited 0. The runner confirmed the isolated databases and Docker
  resources were removed. The dashboard tests verified keyboard operation,
  mixed roles, recent ordering, revoked access and the Editor's Start flow.
- At 100% zoom the panels ended at 804 CSS px for the manager and 800 for the
  Editor, measured from the top of the viewport including the application header.
  The whole document fit at 1920×1080 and at 1920×960, the smaller viewport
  used to allow room for browser chrome. At 390×844 both layouts scroll
  vertically and fit horizontally. Axe reported zero violations in its selected
  WCAG A/AA checks on both desktop and mobile for both accounts.
- The four synthetic screenshots are in the Git-ignored directory
  `.local_backups/HT-DASHBOARD/screenshots/3a1466a1a6f9451a9a30fed01b740a28/`
  (`manager-desktop.png`, `manager-mobile.png`, `editor-desktop.png`,
  `editor-mobile.png`). `git diff --check` exited 0. The next step is Owner
  review of the dashboard. Full regression was outside this verification run.
- No schema change. Test targets are isolated. Keep development, the Trash
  scheduler and the paused AI Evaluation checkpoint (90/100) in place.

## HT-ANALYTICS — Editor personal statistics — 2026-12-03

**IMPLEMENTATION COMPLETE — VERIFIED IN ISOLATION.** The existing analytics endpoints and React page now use an
Editor scope restricted to live Tasks with a current active assignment to the
authenticated User. State counts include assigned, working, review and completed.
Estimated value includes working and review only. Completed value keeps the
canonical uploader snapshot and existing approval date filter. The Editor page
uses the existing design and omits employee queries and team charts.

- Backend files are `backend/apps/tasks/analytics.py` and `analytics_views.py`.
  React files are `frontend/src/pages/analytics.tsx` and
  `frontend/src/services/api/analytics.ts`. Related tests cover analytics, Task
  start, Trash visibility and assignment. No schema changes.
- Isolated PostgreSQL run `37f6cab8798247bf80212cbeab31b3ff` passed 146/146,
  exit 0. `./scripts/test-backend.ps1` covered `test_analytics`, `test_trash_access`,
  `test_api`, `test_reassignment`, `test_compensation_rbac` and
  `test_workflow_services` in `apps.tasks`. Django checks and migration drift
  passed. Targeted Vitest passed 311/311 in 10 files. The focused Analytics
  rerun passed 36/36 after the TypeScript index fix. Both Vitest runs exited 0.
  Biome, typecheck via `npm run build`, the Vite build and `git diff --check`
  exited 0. Vite emitted its bundle-size advisory.
- `./scripts/test-frontend-integration.ps1` verified `reassign-analytics` 4/4
  (run `629e2a8ae7734722afecba85d85e98d0`) and `work-management` 7/7
  (run `0ce057dd0321437190c85018aa822916`), both exit 0. Browser checks included
  two real signed-in Editors in one Workspace, denied employee requests, the
  estimated total after clicking Start, the previous manager and Viewer scopes,
  and responsive/axe checks. Runners confirmed owned database and Docker cleanup.
- The development database did not receive test writes or migrations. Trash
  implementation and scheduler settings were outside the change. AI Evaluation
  stays paused at 90/100. This checkpoint is ready for Owner website review.
- [Task and analytics rules](TASK_REASSIGN_ANALYTICS_V1.md#editor-personal-statistics--2026-12-03)

## HT-TASK — Editor start and detail access — 2026-12-03

**IMPLEMENTATION COMPLETE — VERIFIED IN ISOLATION.** Owner approved five list fields for an Editor's current
`ASSIGNED` work. Its detail and nested APIs return `404` until Start. Django
keeps the one-active-assignment constraint and the existing locked
`ASSIGNED → WORKING` transition. When work is reassigned, the former Editor
loses the Task and the new Editor starts from the list. Management and Viewer
permissions retain their existing scope. See [Task design](TASK_REASSIGN_ANALYTICS_V1.md).

- Backend changes are in `apps/tasks/{access,permissions,views,serializers,comment_services,analytics}.py`
  and `apps/notifications/{access,serializers}.py`. React changes are in the Task
  pages and Start form, `work-management.ts`, notification links and Task-list
  styles. Related backend, Vitest and Playwright tests cover the new boundary
  and existing post-start operations.
- `./scripts/test-backend.ps1 -TestLabel @('apps.tasks','apps.reviews','apps.notifications')`
  passed 425/425 on PostgreSQL, exit 0, run `cea0da27971647c0b6acd2e103d512ec`.
  Django check and migration drift passed. Targeted `npm run test` passed 440/440
  in 12 Task, collaboration, notification and API-contract files. Biome, TypeScript
  and Vite build exited 0. Vite reported its bundle-size advisory.
- `./scripts/test-frontend-integration.ps1 -Suite` verified 27 distinct cases
  across `work-management` (7/7 with axe at four viewport sizes), `task-ux` (4/4),
  `acceptance` (1/1), `workspace-members` (4/4), `reassign-analytics` (4/4) and
  `collaboration` (6/7 in the second run, final case passed independently).
  The reassignment suite's `.last-run.json` reported `passed`. The first
  `collaboration` run had two failed synthetic logins
  because its secondary contexts used the default port 5173. Those attempts
  reached no business write. Both now use the isolated suite's `baseURL` and
  passed. One comment case reached the prior 30-second suite timeout. Run
  `ff0f8443bb9f4ce7a39406aac5440f47` after that timeout was interrupted at startup
  and cleaned using verified ownership labels. The case then passed with its
  60-second timeout in isolated run `3b1c5b73a6bd436781fb2ff8835294ca`, Playwright
  exit 0. Receipt `.local_backups/task-editor-collaboration-resume-20261203.json`.
  The backend runner confirmed test database removal. The browser launcher
  confirmed test database, container and network removal. Final Docker checks
  found no resources from these runs. `git diff --check` exited 0.
- Development business data and schema were outside all test writes. No migration
  files or scheduler settings changed. AI Evaluation remains paused at 90/100.
  Next step is optional Owner acceptance using the documented assignment and Start
  flow. [Frontend guide](FRONTEND_GUIDE.md#ht-fe-task-compensation-rbac-01--current-pay-visibility)

## HT-TRASH — Automatic purge enabled on development — 2026-12-03

**COMPLETE.** The Owner approved development Task Scheduler registration.
A fresh read-only dry-run at 16:51 ICT found 3 Tasks and 2 Workspaces in Trash,
with zero due and zero outside the reviewed due scope. The earliest deadline
was 18:11 ICT on 20/12/2026. The Git-ignored impact list is
`.local_backups/HT-TRASH-V1/automatic-purge-activation-impact-586ceec084384213ad58fa1968590179.json`.

- Task `\HustlyTasker-Trash-Purge-Development` is enabled and Ready. It uses
  an interactive local account at least privilege, `IgnoreNew`,
  `StartWhenAvailable`, a 15-minute interval and a 10-minute execution limit.
  It calls `scripts/purge-trash.ps1 -Execute` from `D:\da\HustlyTasker`.
  The launcher resolved `backend\venv\Scripts\python.exe` (Python 3.12.5)
  and the existing development configuration for `hustlytasker_db`.
- The first scheduled launch at 16:56:26 ICT exited 1 because the launcher did
  not forward Django stdout into the task's log capture. The task was paused.
  After forwarding the child process streams in `scripts/purge-trash.ps1`, a
  fresh dry-run passed and the registered task was started once at 16:58:25 ICT.
  Windows returned 0. The execute-mode receipt recorded 0 scanned, 0 eligible,
  0 purged and 0 errors. At verification the next scheduled run was 17:11:26 ICT.
  Both receipts remain in the account-restricted log at
  `.local_backups/HT-TRASH-V1/scheduler-development/run.jsonl`.
- The Django Trash list view checked existing Owner authority through a
  read-only PostgreSQL connection and returned `can_purge=true` for five
  entries before the deadline. A smoke on the running React site used that
  capability with redacted mock API data, verified the enabled button and
  irreversible confirmation, and sent zero write requests. Prior full scoped
  results (PostgreSQL 64/64, Vitest 63/63, Playwright 7/7) were not rerun.
- PostgreSQL fingerprint matched before/after
  `c05f1567a579de4ffc0f76e9eba5101c09d194652e5f69589756128cdad0af9c`.
  The database has 48 migrations and an empty plan. The `.env` hash is unchanged.
  No data was purged or restamped. Production is outside the activation.
  AI Evaluation remains paused at 90/100.

To pause future runs while leaving manual purge enabled, use
`Disable-ScheduledTask -TaskPath '\' -TaskName 'HustlyTasker-Trash-Purge-Development'`.
Check any in-flight run separately. The machine must be awake with the Windows
account signed in, on AC power and PostgreSQL reachable.
[Runtime and retention policy](TRASH_V1_DESIGN.md#development-task-scheduler)

## HT-TRASH — Retention policy corrected — 2026-12-03

**Historical implementation checkpoint.** Manual purge was enabled and
automatic registration still awaited approval at this checkpoint. An active
Profile Owner can confirm irreversible removal immediately after soft deletion.
The 30-day deadline closes restore and sets the earliest automatic purge.
Automatic purge rechecks the target and any independently deleted descendant
under the existing lock protocol and writes a system audit entry. Protected
Review, finance, Invitation, dependency and file rules are preserved.
[Current policy](TRASH_V1_DESIGN.md#current-retention-policy--owner-approved-2026-12-03)

- PostgreSQL 64/64, Vitest 63/63 and isolated real browser 7/7 passed, all
  exit 0. Django check, migration drift, lint, typecheck and production build
  also passed. Backend run `80b0af42cc8048388bf995ca04f24312` and browser run
  `955e5131e4c841e690f0b13c83c6ec57` removed their isolated databases and
  owned Docker resources. Vite build emitted a bundle-size warning.
- Read-only dry run at 16:46 ICT found 4 Trash Tasks and 2 Trash Workspaces,
  with zero currently due or eligible for automatic purge. All six passed the
  manual eligibility checks at the snapshot. Earliest deadline is 18:11 ICT
  on 20/12/2026. The Git-ignored impact snapshot
  `.local_backups/HT-TRASH-V1/automatic-purge-impact-bfa449f00fa646619b704498f54784e7.json`
  lists each UUID, deadline, affected counts and projected holds. Refresh it
  from the current data before any scheduler approval.
- The Windows Task Scheduler parser accepted the disabled 15-minute schedule.
  Preview file
  `.local_backups/HT-TRASH-V1/purge-schedule-disabled-e1b73d504f734f7c80ee03fdfa61b592.xml`.
  It runs as the logged-in local account with a 10-minute job limit and
  `IgnoreNew`. In a healthy idle schedule, the next scan starts within 15
  minutes. Delays from downtime, skipped runs, batches or holds remain possible.
  Scheduler registration and execution were outside this work.
- The official launcher restarted Django at PID 11676. Direct health, Vite
  health proxy and the Trash shell returned 200, and anonymous Trash returned
  403. The same Vite process remained running. Development has 48 migrations
  and an empty plan. The `.env` hash and read-only database fingerprint
  `61cd59d46e836664a8d67b93860d4e27731936357421affa7ddcc0f9d04a765b`
  matched before and after.

Changed implementation files are `backend/apps/trash/services.py` and the
`purge_trash.py` command, `scripts/export-trash-purge-schedule.ps1`,
`frontend/src/pages/trash.tsx` and `frontend/src/features/trash/TrashActions.tsx`.
Updated existing backend, frontend and browser tests and the Trash documentation.
No new migration, scheduler registration or real purge was performed.
Evaluation remains paused at 90/100. The next automatic rollout step requires
a fresh affected-object review and separate explicit approval.

## HT-TRASH — Final development activation — 2026-12-03

**Historical activation checkpoint.** Owner approved
setting `DJANGO_TRASH_PURGE_ENABLED=true`. This was the only change to the
Git-ignored `.env`. The old verified Django listener (PID 18704) was replaced
through `scripts/start-backend-dev.ps1` (new listener PID 21548). Django check
exited 0. Direct health, Vite health proxy and the Vite `/trash` shell returned
200. Anonymous Trash returned 403. Vite stayed on its existing listener.

- The untouched 1,973-byte configuration backup is in
  `.local_backups/HT-TRASH-FINAL-ACTIVATION/20261203T092012Z_f83acb1f302d46d4b1b4ca8894ede2fc/pre-activation.env`.
  The directory and file ACLs are limited to the current Windows account.
  Backup SHA-256 is
  `44e5dfa5d531451dc361718a649dd7ff83cfe66b90fa4110a12aa868f093c949`.
  Roll back activation by setting only the purge flag to `false` and restarting
  Django with the same launcher. Keep the backup local and private.
- Django loaded the true flag. The Trash list view was exercised with existing
  identities in memory and PostgreSQL set read-only. All five Owner-visible
  entries (two Workspaces and three Tasks) showed the 30-day gate with purge
  unavailable. Four out-of-scope Profile reads returned 404. No existing
  entry was due. The React smoke used the running Vite page with synthetic
  API responses to verify underage, non-Owner and eligible Owner button states,
  acknowledgement and exact-name confirmation. The session sent zero POSTs.
  A signed-in browser session against development data was outside this smoke.
- Development `hustlytasker_db`, system ID `7671936116369391654`, kept 48
  migrations and an empty plan. Before/after table-data SHA-256 matched
  `9b2686f7943145871fb39aead172e5d8f2843fed38111048ddc279d4c0f51b32`.
  Zero purge scheduler entries were found. No development purge, SQL writes,
  migration, production activation, source change or AI request was made.
  Evaluation stays paused at 90/100.

PostgreSQL 61/61, Vitest 63/63 and Playwright 7/7 are prior isolated results.
The activation checks did not rerun those suites. Original deliverable files
stay at their source. [Trash policy and verification](TRASH_V1_DESIGN.md)

## HT-AI-MVP Vision validation and Evaluation 50+50 — 2026-12-03

**Current checkpoint — 90/100 text cases with Owner-approved scores.**
The approval JSON matched both manifests, the dataset checksum
manifest and all 90 raw output hashes. Preserved 18 prior
scores and imported 72. Evaluator exit 0. Use the three files
under `owner-reviewed-090/` for the scored baseline, with
ChatGPT-assisted, Owner-approved provenance. Restore from the
latest archive in `resume-after-020/` for G046/F046 onward.
At 13:23 ICT on 03/12 the restored ledger had 92/102 dispatches,
0 HELD and only 4,416 rolling tokens. Zero new requests. Check
both quotas when the window reopens. Scratch cleanup passed.
At 13:30 ICT the archive, verified restore receipt and scored
exports still matched. The rolling window had yet to release
its first slot, projected after 00:24:51.209 ICT on 04/12/2026.
No dispatch occurred. Restore for live use once quota allows it.
Development Video is still off. The pinned local decoder
and Owner activation settings are recorded in the report.
[Evaluation report](AI_EVALUATION_50X50_REPORT.md)

### Historical checkpoint before importing 72 more scores

**90/100 text cases, rolling token cap.**
The continuation of run `9a4346ded9d6451787ae94df0e795dd1` added
72 settled GPT-OSS dispatches, ending at 92/102 overall. The worker
stopped before G046 with 4,416 tokens left in the rolling day and
5,120 needed. The evaluator exited 0 and the three outputs are
under `resume-after-020/`, with all 18 prior Owner scores.
The new archive restored offline with 92 dispatch IDs, one
scope, 276 SETTLED reservations and 0 HELD/unresolved. Cleanup
passed and development fingerprints matched. Resume from the
new archive after the rolling quota allows the next dispatch.
The previous batch ages out by 00:45 ICT on 04/12/2026. The
remaining IDs are G046–G050 and F046–F050. Vision stays PARTIAL.

Final-ten readiness rechecked at 12:38:52 ICT on 03/12/2026.
The latest archive restored with 92 dispatches, one scope and
0 HELD. The rolling window still had only 4,416 tokens for a
5,120-token reservation. Zero new calls. First projected
eligible slot is after 00:24:51.209 ICT on 04/12/2026. Verify
current quota before beginning G046/F046. Scratch cleanup passed.
[Evaluation report](AI_EVALUATION_50X50_REPORT.md)

### Historical checkpoint before live text continuation

**Current checkpoint — isolated API override passed, awaiting current
Groq account quota.** The API defaults to 20/day. The text-only
loopback Evaluation database can use
`DJANGO_AI_EVALUATION_API_REQUESTS_PER_DAY=102`. The shared
3/minute and Groq rolling limits are unchanged. Five focused
tests passed on isolated PostgreSQL, exit 0. The same ledger
restored with 20/102 per scope, 60 settled reservations and
0 HELD. No new dispatch occurred. The keyless evaluator
reproduced the 18 Owner-reviewed results byte-for-byte.
Resume from G010/F010 once current Groq quota is confirmed.
Read the latest report before use and preserve the single
run marker, archive and original results.
[Evaluation report](AI_EVALUATION_50X50_REPORT.md)

### Historical checkpoint before the Evaluation API override

**Owner scores exported, daily API cap reached.** Owner
confirmed the account prerequisites and approved per-process
lifetime settings of 102 for GLOBAL, PROFILE and USER on the
isolated database. Run `9a4346ded9d6451787ae94df0e795dd1` used
20/102, all settled. Vision is PARTIAL with 3/8 whole findings
usable. Generator G001–G009 and Feedback F001–F009 passed the
evaluator contract. Feedback quotes matched 13/13. All 18 scores
are exported under `owner-reviewed/` in the same run. Evaluator
exit 0. Provenance is ChatGPT-assisted, Owner-approved. A keyless
restore preserved all 20 dispatch IDs, 60 settled reservations,
zero HELD and all three counters at 20/102, with zero new requests.
The HTTP throttle sets 20/day directly and has no process setting.
Restore that same synthetic ledger after the 24-hour API
window, use only unseen cases from G010/F010, and preserve the
latch and every prior receipt. A full next window is available
at the earliest after 00:45 ICT on 04/12, subject to current
quota. Scratch resources are gone. Development's 48 migrations,
fingerprint and .env checksum matched.
Video readiness is disabled in development and passed a
read-only process-only config probe.
[Evaluation report](AI_EVALUATION_50X50_REPORT.md)

### Historical preflight before Owner confirmation

Owner approved the synthetic 50+50 dataset and the conditional live
scope. All five dataset hashes match, 100 inputs fit the existing
encoder, evaluator tests passed 4/4 and offline FFmpeg matched pinned
F2/F3. The empty-coverage evaluator exited 0. Application lifetime
limits are 60/30/20 for GLOBAL/PROFILE/USER. Use one synthetic scope
and preserve its lifetime counts. Development read-only fingerprint
covered 35 tables with 48 migrations and 0 HELD.

Keyless API rehearsal `cb12f247e5564d8b87d20b4c5fa68bb6` passed
F2, G001 and F001 with synthetic responses. Worker and cleanup
exited 0. Development postflight matched. Live is blocked pending
current account quota and model-access confirmation. No live
receipt was created. Two Vision frames and all 100 live cases remain.
Inspect case receipts and recheck quota before continuation. Keep
the earlier Text, Feedback, synthesis and persistence evidence.
Runtime source is unchanged.
[Evaluation report](AI_EVALUATION_50X50_REPORT.md)

## HT-AI-MVP Vision blocker resolution — 2026-12-02

**PARTIAL — OBSERVATION LABELS FIXED ON F1 — OWNER REVIEW.**
The historical 502 remains unexplained because its completion and
finish reason were not saved. The first new Vision-only run
`72da14b35c461cc383db8a32360ef8cb` passed validation, but all six
raw findings paired VERIFY with OBSERVED and were demoted to UNKNOWN.
The scoped change in `video_vision.py` maps visible findings to the
four categories and reserves VERIFY for UNKNOWN. The focused test
in `test_video_vision.py` verifies existing validator behavior.

The second run `180019d9d81fd332f810e021855f2515` received four
OBSERVED groups. Only the palette was clean enough to use as-is.
It misread the footer and invented a white lower region. Vision
quality remains partial. Existing guard tests passed 15/15 and
Vision tests 22/22. Two keyless rehearsals and both live probes
exited 0 and cleaned up. Both approved requests are spent,
9,216 reserved, 2,339 reported and zero HELD. Development
fingerprints matched and read-only SQL found 48 migrations.

Review the [report and receipt hashes](AI_VISION_BLOCKER_RESOLUTION_REPORT.md).
The two ledgers are closed. Feedback, Text, synthesis and persistence
evidence stays historical. Evaluation inputs remain ready, with no
batch run. No further live requests in this task.

## HT-AI-MVP targeted quality completion — 2026-12-02

**PARTIAL — FEEDBACK PASS — VISION FAIL — FEATURE FREEZE — OWNER REVIEW.**
Run `a161f9035c34ee8e42b8dd24961eef2d` is closed. Both approved Groq
slots were used, with 9,728 reserved tokens, 2,503 reported and
0 HELD. Vision returned HTTP 502 `INVALID_PROVIDER_RESPONSE` with
usage reconciled. The rejected response was not saved. Four-group
visual coverage remains unverified. Feedback with blank focus
correctly cited the subtitle and music issues. React saved one
comment only after explicit submit. Text, Video synthesis and
prior persistence evidence remain valid for the tested paths.

Source changes for this task are in `video_vision.py` and
`test_video_vision.py`. The focused PostgreSQL suite passed 21/21,
exit 0. Browser Vision exited 1 on the actual 502. Feedback,
settlement and cleanup passed, exit 0. Development was stopped
during acceptance and its disk fingerprint matched at closeout.
It was running when checked after the reset. Read-only SQL confirmed
48 migrations, 0 HELD and no unresolved dispatches.

Evaluation input preflight passed for 50 Generator and 50 Feedback
cases, including provider encoder bounds and dataset checksums. The
existing adapter preserves the raw JSON text for accepted outputs.
The dataset is still a draft for Owner review and the batch remains
unexecuted. Next step is Owner review of the saved evidence and
separate approval for any further live work. No slot remains.
[Report and receipts](AI_TARGETED_QUALITY_COMPLETION_REPORT.md)

## HT-AI-MVP final targeted live retest — 2026-12-02

**FINAL WEBSITE ACCEPTANCE FAIL — FEATURE FREEZE — OWNER REVIEW GATE.**
The approved run `0858bf8040a8b95b48af05914d734ddc` is closed. Text
retains its previous PASS. Vision returned two compound typography
findings and missed most visual content. The synthetic manager kept
one grounded item, and synthesis resolved the selected F1 criterion.
React confirm, reload and replay retained one PENDING Task with
3.25 hours. Feedback quoted both selected sources verbatim with blank
focus and ignored subtitle and audio content. Its comment step was
blocked by the content review, with no domain changes.

All three approved Groq slots settled. The run reserved 14,848 tokens
and reported 2,730, with 0 HELD. The isolated environment is gone.
Development remains at 48 migrations, empty plan and zero HELD.
Schema and business/AI fingerprints match. The full fingerprint
differs only in accounts/session rows, with one recorded login in
the snapshot window and the same row counts. The acceptance client
used only isolated login and mutation routes. Development reads,
`.env`, backup and historical evidence are documented in the
[retest report](AI_FINAL_TARGETED_RETEST_REPORT.md).

This task changed documentation only. It reused the focused 75/75
backend evidence and recorded actual browser/cleanup exit codes.
Next step is Owner review of the proposed MVP scope. Keep the
historical FAIL results and receipts. All approved slots are spent.
Evaluation 50+50 remains blocked pending the Owner dataset.

## HT-AI-MVP targeted AI quality fix — 2026-12-02

**TARGETED PROMPT FIX OFFLINE PASS — FEATURE FREEZE — OWNER REVIEW.**
Replayed both website receipts without changing content. The Groq
Feedback wire test reconstructs both source texts with blank focus.
Vision now asks for one independently verifiable claim per item.
Feedback makes selected text primary when focus is blank. Runtime
edits are limited to `video_vision.py` and `feedback_contracts.py`.
Focused changes in `test_video_vision.py` and `test_groq_integration.py`
failed against the old prompts as expected, exit 1. The updated
PostgreSQL suite passed 75/75, exit 0, using the existing launcher.
Receipt replay and encoder checks exited 0. Development fingerprint
matched at 48 migrations, 35 tables and zero HELD. Both test runs
cleaned up. Zero real calls. Website and Phase 3B historical results
retain their conclusions.

Next step is approval of the scoped Video/Feedback website manifest
in the [quality report](AI_FINAL_QUALITY_FIX_REPORT.md). The proposal
is one Qwen, up to two GPT-OSS, 14,848 reserved tokens, 6,000 TPM and
61 seconds between dispatches at Groq Free. Text retains its website
PASS. Provider quality with the revised prompts remains unverified.

## HT-AI-MVP final website acceptance — 2026-12-02

**FINAL WEBSITE ACCEPTANCE FAIL — FEATURE FREEZE — OWNER REVIEW.**
The sole approved website session `c7ed5402e72242af8398c6aecd05f6d5`
is closed with three Groq dispatches. The text draft passed. React
confirmed one PENDING Task with 3.25 hours, verified by reload, Django
readback and PostgreSQL. Idempotent replay returned the same Task.

Vision returned two selectable F1 observations containing incorrect or
unsupported claims. Removing both disabled synthesis. The synthesis
slot was unused and no video proposal was written. Feedback cited the
two selected sources verbatim but classified the input as empty because
optional focus was blank. Its content failed review. A separate browser
replay of the saved result verified draft-only transfer and one
explicitly submitted comment. Task, Review and Deliverable fingerprints
matched through that check.

Of the 19,968 tokens approved for reservation, 14,848 were reserved.
Three dispatches reported 3,077 tokens, with zero HELD, and billed cost
remains NULL. Read-only Django check and postflight exited 0.
Development stayed at 48 migrations, empty plan and matching data and
schema fingerprints. `.env`, backup and historical evidence matched.
The isolated PostgreSQL, bridge, Django/Vite and temporary fixture
credential were cleaned up. The prior Phase 3B result is still FAIL.

Only the [website report](AI_FINAL_WEBSITE_ACCEPTANCE_REPORT.md) and
its coordinating documentation were added or updated in this task.
The report lists the exit codes, screenshots and checksum-pinned
receipts. Earlier working-tree changes remain present. Next step is
Owner review of the two quality failures from the saved receipts.
This session grants no further provider dispatch. Evaluation 50+50
remains pending the Owner dataset.

## Historical HT-AI-MVP final website preparation — 2026-12-02

**FEATURE FREEZE — WEBSITE PLAN READY — AWAITING OWNER LIVE APPROVAL AND ISOLATED DB.**
The source and effective local caps match 5,120 tokens for each of Text,
Video synthesis and Feedback, and 4,608 for one Vision frame. Four
slots reserve 19,968 at 6,000 TPM, with at least 61 seconds between calls.
The decoder and synthetic clip are present. Local development config
has Video disabled and no decoder pin set. No website listeners or
owned isolated acceptance DB were found. The read-only Django and
PostgreSQL check passed with 48 migrations, empty plan and zero HELD.

This checkpoint edits documentation only. Source, the old FAIL result,
receipts, consumed latch and `.env` are preserved. No real requests,
new database or full rerun. Use the [website plan](AI_FINAL_WEBSITE_ACCEPTANCE_PLAN.md)
after the Owner approves the manifest, isolated schema-ready synthetic
DB and per-process settings. Use existing Django/Vite website routes.
The existing browser harness is fake-only evidence. Keep the earlier
synthesis-only launcher proposal historical.

## HT-AI-MVP synthesis budget and Vision replay — 2026-12-02

**SYNTHESIS INPUT BUDGET FIX PASS — REAL VISION REPLAY PASS — READY FOR SYNTHESIS LIVE REVIEW.**

The scoped fix compacts the synthesis prompt from 603 to 317 bytes
and uses the production encoder before writing synthesis claim
digests. The Generator preserves inputs after a 400 and explains how
to adjust the selection or brief. The confirmed eight-finding digest
matches the old request and now measures 4,077 with margin, down
from 4,363. The budget cap remains 4,096.

Runtime changes are in `video_services.py` and `VideoGenerator.tsx`.
Targeted tests are in `test_video_partial_replay.py` and
`task-generator.test.tsx`. Exact sanitized copies of the three Vision
receipts use Git's `-text` attribute to preserve their byte checksums.
Focused Docker PostgreSQL 86/86, Vitest 52/52, TypeScript and touched-file
Biome exited 0. The replay with fake GPT-OSS preserved the three frame
sources and confirmed one PENDING Task with 3.25 hours on readback.
The byte-exact boundary case accepted 4,096 and rejected 4,097 without
writing a claim or placing another reservation. Postflight exited 0,
with 48 development migrations, zero HELD, matching fingerprints and
historical hashes, and complete cleanup.
See `.local_backups/HT-AI-MVP-PHASE3B/synthesis-budget-20261202-b37583fc/`
and the [budget report](AI_PHASE3B_SYNTHESIS_BUDGET_FIX_REPORT.md).

Zero real requests in this follow-up. Keep every historical ledger and
latch. The existing guard has no synthesis-only execution path. The
report describes a separately reviewable replay-and-one-text approach.
The earlier optional one-shot text proposal was superseded by the
website acceptance preparation checkpoint above. Never reopen the
historical latch.

## HT-AI-MVP Phase 3B final live result — 2026-12-02

**CONTROLLED LIVE V2 FAIL — SYNTHESIS REJECTED BEFORE DISPATCH.**
The approved rebaseline pins the tested launcher and twelve receipt sets.
Focused tests passed 34/34 (exit 0), including a real HELD row on
disposable PostgreSQL. Keyless preflight exited 0. Prior run
`746256c63ad74e73a03c1c87c6d98573` qualifies as
`ABORTED_BEFORE_DISPATCH` by pinned evidence. Its existing directory and
receipts remain intact. The old approval was archived in the same stage
with identical bytes. Historical F1 settlement remains `UNVERIFIED`.

Run `c7b00b8caa804db69e5a4a8291e7916f` consumed exactly three Groq
Vision slots. All three returned HTTP 200 and reconciled 3,293 reported
tokens against 13,824 reserved. Review dropped two inaccurate F1 claims.
The selected eight observations encoded to 3,339 bytes plus a 1,024
margin, above the 4,096 input cap. Django returned 400
`INPUT_TOO_LARGE` before synthesis reserve or dispatch. The launcher
exited 1, worker 2 and bootstrap 0. No draft or Task was created.
The guard closed with `workflow_failed`. Keep this consumed latch.

Read-only postflight exited 0, with 48 migrations, empty plan, zero HELD
and matching development, `.env`, backup and 367 historical file hashes.
No test workers or Docker resources remain. The preflight script and its
focused test are the only code changes. Raw receipts and offline repro
are documented in the [Phase 3B report](AI_PHASE3B_CONTROLLED_LIVE_ACCEPTANCE_REPORT.md).

Stop this phase. The next safe step for separate review is an offline
selection byte-budget check before synthesis authorization, using the
saved receipt and unchanged cap. The offline three-observation comparison
encoded with coverage of all three frames. It used no database
connection and made zero requests. Never rerun this live latch.

## Historical Phase 3B launcher fix — 2026-12-02

**LAUNCHER FIX PASS — LIVE EXECUTION PATH REHEARSED — AWAITING OWNER APPROVAL.**
The new regression reproduced the exact typed conversion error against
the old launcher, exit 1. The updated suite passed 19/19, exit 0. The only
script changes are in `scripts/run-ai-video-multiframe-live-v2.ps1` and its
test. The receipt and disposable PostgreSQL port use distinct variable
names. Only the intentionally shared `ErrorActionPreference` overlaps
the dot-sourced launcher scope.

New launcher SHA-256
`12b66f0915c0852abbc2649fb39dc15cc7a6648baf18e33c501f4cdb68f0ac95`.
The patched launcher refused stale-hash receipts before bootstrap, exit 1
as expected. All 11 required fake scenarios then passed with the new
hash. Run `87eb3aead76e4d9f9575b50d461fab1c` passed shared receipt
validation, isolated PostgreSQL bootstrap, and four fake Django dispatches
with real FFmpeg, exit 0/0/0. One Task retained 3.25 hours on readback
and replay. No real requests, key injection or live latch. Cleanup and
read-only Django checks passed with 48 migrations, an empty plan and a
matching fingerprint. The historical evidence (206 files), backup and
`.env` hashes matched. Historical F1 settlement remains `UNVERIFIED`.
[Report and checksums](AI_PHASE3B_CONTROLLED_LIVE_ACCEPTANCE_REPORT.md)

The safe offline launcher reproduction command from this checkpoint was
`powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\scripts\run-ai-video-multiframe-live-v2.ps1 -Mode Fake -Scenario success -VerifyLiveReceipts`.
The final execution section records the subsequent rebaseline and result.

## Historical Phase 3B live execution before launcher fix — 2026-12-02

**BLOCKED BEFORE DISPATCH — 0 PROVIDER REQUESTS.** Owner approved one
window. Final keyless preflight passed, then the unchanged launcher
stopped with exit 1 in run `746256c63ad74e73a03c1c87c6d98573`.
The live-only receipt reader assigns a JSON object to `$check` in the
same scope as the dot-sourced `[switch]$Check`. A targeted reproduction
confirmed the same conversion error, exit 0. The run stopped before
worker key loading, PostgreSQL provisioning or latch creation.

Read-only postflight exited 0. Development fingerprint matched, with
48 migrations, 35 tables and an empty plan. Environment, backup and
27 historical file hashes matched. Cleanup passed with zero owned test
Docker resources and workers. All four provider slots remain unsent.
The attempt only updated documentation and local evidence.
[Run report and evidence paths](AI_PHASE3B_CONTROLLED_LIVE_ACCEPTANCE_REPORT.md)

The attempt ended at Owner Review Gate. The later scoped offline fix and
remaining preflight work are recorded in the current checkpoint.

## Historical Phase 3B exception closeout — 2026-12-02

**HISTORICAL EXCEPTION ACCEPTED — CONTROLLED LIVE V2 PREFLIGHT PASS — READY FOR OWNER LIVE APPROVAL.**
The Owner approved case C solely for F1 in `8ce902fea95946be96de706105b1ee09`.
The separate record retains one historical request, 4,608 reserved
tokens and `UNVERIFIED` transaction settlement. Record SHA-256
`a0566e6ad1de0d22cee9fc1b3258156233c14d2fa68a26362a8ecafaa3b35c46`.

The keyless PowerShell preflight matches the exact record and original
checksums, verifies cleanup and rejects active holds and other unresolved
video runs. Focused tests passed 15/15, including a real HELD row in a
disposable PostgreSQL fixture with networking disabled. Preflight and
preservation checks exited 0. There are 48 development migrations, 0
HELD, unchanged fingerprints, 27 preserved historical files and 13
preserved rehearsal receipt/ledger pairs. The guard, runner and launcher
pins still match. Zero real requests and no v2 live latch.

This checkpoint ended at Owner Review Gate. The subsequent approved
attempt is recorded in the current execution checkpoint. The manifest
remains pinned.
[Closeout and test receipts](AI_PHASE3B_HISTORICAL_USAGE_RECONCILIATION.md) ·
[Owner record](AI_PHASE3B_HISTORICAL_F1_EXCEPTION.json)

## Historical Phase 3B usage investigation — 2026-12-02

**HISTORICAL RECONCILIATION BLOCKED — OWNER DECISION REQUIRED.**
Read-only investigation confirms case C for
`8ce902fea95946be96de706105b1ee09`. The old F1 was sent at
`2026-11-28T06:01:29.838159Z`, reportedly used 908 input and 355 output
tokens, and had a 4,608-token reservation. The exact one-shot SQLite
attempt is sealed. The disposable tmpfs PostgreSQL cluster and its bridge
are gone. Development has zero held or uncertain dispatch reservations
and matches the earlier 48-migration fingerprint. No settlement digest
or PostgreSQL dispatch/reservation UUID is preserved for the old F1.

The remaining Owner decision is whether to require original settlement
evidence or accept a separate case-C historical record with a conservative
4,608-token attribution. No transaction settlement was written. The
implementation, `.env`, backup and 27 historical file hashes match.
The v2 live latch is unused and real requests remain at zero. Resume only
at Owner Review Gate. [Investigation](AI_PHASE3B_HISTORICAL_USAGE_RECONCILIATION.md)

## HT-AI-MVP Phase 3B controlled live v2 preflight — 2026-12-02

**BLOCKED BEFORE DISPATCH — 0 REAL REQUESTS.** The Owner approved the
single Free-tier window and confirmed model access and quota. All five
artifact hashes and the 13 rehearsal receipt/ledger pairs matched.
The historical F1 dispatch in `8ce902fea95946be96de706105b1ee09` has a
sealed failed guard and raw 908/355 usage counts, but the old adapter
rejected usage with HTTP 502. Its retained evidence does not establish
application settlement. Later runs have separate settlement records.
This leaves the prior-dispatch preflight condition unmet.

No Phase 3B live Run ID, latch, reservation, worker or model output was
created. Development remains at 48 migrations, 35 tables, empty plan
and identical before/after fingerprints. `.env`, backup and 27 historic
files matched checksums. The blocked preflight pair is under
`.local_backups/HT-AI-MVP-PHASE3B/video-phase3b-preflight-08115af33ede40aab8989495b4ff8027/`.
At Owner Review Gate, obtain settlement evidence for the historical slot
before considering the live window. Preserve the verified code and do not
open another latch. Phase 3C and evaluation await their own gates.
[Phase 3B report](AI_PHASE3B_CONTROLLED_LIVE_ACCEPTANCE_REPORT.md)

## HT-AI-MVP controlled live guard v2 — 2026-12-02

**PHASE 3A FINAL OFFLINE QA PASS — CONTROLLED LIVE V2 READY — AWAITING OWNER APPROVAL.**
At entry `main` was at `8fda401` with 42 existing worktree paths to keep.
The Phase 3A application baseline remains 1,320 Django, 1,338 Vitest and
91 selected Playwright cases. The new scope is the isolated acceptance
guard, runner, launcher and their tests.

Read-only baseline `video-phase3-guard-v2-before-e9759935ec664be793326ef4b95995a6`
confirmed 48 migrations, 35 tables, empty plan and no drift. The latch and
receipt fingerprints and source manifest are under
`.local_backups/HT-AI-MVP-VIDEO-MULTIFRAME-V2-QA/`. Guard tests passed
38/38 including 15 legacy single-frame tests, with keyless Docker and
network disabled. The new launcher made zero real provider requests.

The new launcher is `scripts/run-ai-video-multiframe-live-v2.ps1`. It uses
a private ignored stage and separate per-run rehearsal latches. The host
runner uses a disposable loopback PostgreSQL bridge with Python egress
checks. The FFmpeg decoder uses no network. During rehearsal the virtual
clock covers Django field defaults, governance, the DRF attempt throttle
and the dispatch guard. Launcher tests passed 17/17. The final 13/13
end-to-end scenarios all have launcher/bootstrap/worker exit 0 and
include settled partial results, all-empty/no synthesis, terminal stops
and historical replay. The full case used 4 fake dispatches, 18,944
reserved tokens and Task readback of 3.25 hours. The final matrix sent
38 fake attempts in total.

The evidence is in
`.local_backups/HT-AI-MVP-VIDEO-MULTIFRAME-V2-QA/matrix-4dd1e8f3630f4addb2b502b31523440a/results.json`
and `preservation-after.json` in the QA directory. Read-only post-check
matched development at 48 migrations with an empty plan, unchanged
`.env`, unchanged history fingerprints (27 files) and zero remaining
test resources. The v2 live latch path is unused. Preserve all receipts.
The next step is a separate Owner approval against current hashes,
Groq Free tier, model access, available quota and zero concurrent usage,
then only the approved controlled window. Evaluation awaits Owner data.
[v2 report](AI_PHASE3_CONTROLLED_LIVE_V2_REPORT.md) ·
[Live plan](AI_PHASE3_LIVE_ACCEPTANCE_PLAN.md)

## Historical Phase 3A application QA and initial live blocker — 2026-12-02

**PHASE 3A BLOCKED — CONTROLLED LIVE PREFLIGHT V2.**
On `main` at `8fda401`, keep the existing Phase 1/2 changes, the Phase 3A
reports and the standalone evaluation label validator fix. The retained
full Django run `0856643e04d845a2bafbdd519f21684a` passed 1,320 tests, and
Vitest passed 1,338 tests. TypeScript, Biome and build passed. The original
browser run recorded 14 modes and 52 passing tests with owned cleanup.
Do not repeat completed suites on the same source.

The resume batch added 39 passing browser tests. Invitation V2 and Trash
initially stopped on exact selectors for old Vietnamese labels. Updated
one expected string in each of `frontend/e2e/invitation-v2.spec.ts` and
`frontend/e2e/trash.spec.ts`. The same exact-match assertions, timeouts
and permissions apply. Targeted reruns passed 7/7 and 6/6. Total browser
coverage is 91/91 across 23 modes. One Trash case that calls purge is
excluded from the browser selection. The final launcher, Chromium and
Django exits are 0. Biome, TypeScript and build were rerun after the
selector changes and passed. See `browser-verified-results.json` and
the logs in `.local_backups/HT-AI-MVP-PHASE3A-BROWSER-RESUME-20261202/`.

The read-only development snapshot `video-phase3-after-36f78b54297e4e16898c450b65d80be7`
matches the initial and resume fingerprints. Development has 48 migrations,
35 tables, an empty plan and no model drift. `.env` is ignored, untracked
and unchanged. Groq key presence only was verified. Final cleanup found
zero owned containers, networks, volumes, test workers, decoder directories
or HTTP listeners on the checked ports. The external backup matched its
recorded size and checksum. See `final-preservation.json` in the resume batch.

The old one-shot guard denies the current synthesis v2 before dispatch.
The proof used a keyless container, fake transport and zero attempts. The
legacy guard tests record six failure entries from outdated empty-frame
expectations. Keep the prior latch and approvals closed. A separate v2
guard and launcher rehearsal and Owner authorization would be needed for
any live run. The Owner's evaluation dataset remains unavailable. See
[Phase 3A report](AI_PHASE3_FINAL_QA_REPORT.md) and
[live plan](AI_PHASE3_LIVE_ACCEPTANCE_PLAN.md).

## HT-AI-MVP website integration, Phase 2 — 2026-12-01

**PHASE 2 OFFLINE INTEGRATION PASS — READY FOR FINAL QA AND CONTROLLED LIVE ACCEPTANCE.** Owner approved Phase 2
implementation and offline testing. Started from `main` / `8fda401` with
the 29 Phase 1 worktree files present. Keep that work and all older
receipts. Preflight matched development PostgreSQL 16.14, 48 migrations,
35 tables and an empty plan. The existing `.env` hash matched Phase 1.
The read-only check forced live off. Do not start the normal development
launcher for these tests.

Video `OPTIONS` exposes the per-upload ceiling separately from the
configured frame cap. Feedback transfers edited actions into the current
Task's existing comment composer. The user sends a normal comment as a
separate action. Runner v2 rehearses three frames on isolated PostgreSQL
with fake egress. At 6,000 TPM a normal website upload can reserve only
one frame in a fresh rolling window.

All 11 v2 FFmpeg/PostgreSQL rehearsals passed with fake transport, including
loss of F1/F2/F3, all-empty, all-malformed and terminal usage/timeout/429.
Focused Django PostgreSQL ran 51 and 108 passing tests. Vitest ran 51 and
275 passing tests. Chromium suites with axe passed 4/4, 3/3 and 6/6. The
early mobile navigation wait and test-only TypeScript errors were fixed;
final builds and tests passed. Feedback browser evidence shows that moving
text sends nothing and the explicit send writes one TaskComment plus its
normal AuditLog and Notification. The scoped Task and Review stayed unchanged.

PostgreSQL read-only fingerprints match at 48 migrations with plan `[]`.
The `.env` fingerprint matches, video is off by default, and the ordinary
backend was idle. Test containers, networks, volumes, decoder temp files
and loopback ports were verified clean. Keep the 34 modified files and
two untracked reports on `main` / `8fda401`. See the Phase 2 report for the
exact commands, receipts, workspace changes and scope-specific caveats.
Phase 3 can start after Owner review of the one-frame website limit. Run
the Phase 3 QA scope first, then obtain separate authorization and verify
Free-tier model access and quota before any guarded live window. Phase 2
sent zero provider requests and did not run Owner web acceptance or evaluation.
[Phase 2 evidence](AI_PHASE2_WEBSITE_INTEGRATION_REPORT.md)

## HT-AI-MVP Video AI Core, phase 1 — 2026-12-01

**PHASE 1 OFFLINE PASS — OWNER REVIEW BEFORE PHASE 2.** The starting and
ending HEAD is `8fda401` on `main`. The worktree started clean. The latest historical live window
sent one Qwen call and failed on a matching empty `observations` array.
The approved phase uses fake transport exclusively. Keep all earlier
latches and receipts. No new live window belongs to this phase.

Phase 1 treats successful empty frames as accounted no-evidence results
and distinguishes them from malformed responses and terminal failures.
The video-only synthesis v2 wire contract resolves completion criteria
from manager-selected, server-owned references. Missing evidence and
discarded blank observations have separate frame states/warnings. Qwen HEX
guesses are omitted. Synthesis still requires reviewed direct evidence.
Runtime changes are localized to the video path and its existing UI. The
existing database JSON result can persist the new evidence distinction.
Keep the current model pair and 6,000 TPM. The full AI app suite passed 471
tests on isolated PostgreSQL. The two focused runs passed 102 and 110 tests.
The scoped frontend suite passed 49 tests and Chromium passed all three
with axe. Django check, migration drift, Biome and build passed. The broad
Vitest run had three wait failures outside Video at default concurrency.
With two workers and the same assertions, all 1,333 tests passed.

All three FFmpeg runs with fake transport passed, including `empty-first`
with a mixed blank row and `empty-all`. The read-only snapshots match at
48 migrations and a clean plan. Own test database, network, ports and
decoder temp cleanup passed. The existing `.env` hash is unchanged and
that file already has live configured on. Port 8000 was idle and the
read-only check forced live off. Worktree changes cover the scoped runtime,
tests, scripts and documentation listed in the report. Groq/OpenAI live,
Owner website acceptance, and evaluation were not run. Before Phase 2,
rehearse a new v2 controlled runner using fake egress and obtain separate
Owner approval and Free tier/model/quota confirmation. The next live run
must score content against synthetic ground truth. [Phase 1 report](AI_PHASE1_VIDEO_CORE_REPORT.md)

## HT-AI-MVP first-frame recovery resume — 2026-11-30

**OFFLINE VERIFIED — AWAITING OWNER APPROVAL FOR A NEW LIVE WINDOW.**

The first-frame recovery source and focused test results below were already
in place at resume. The retained paced fake-partial run
`08ca32b4cd084dba8286e994f541cbd0` exited 0 with cleanup PASS. It rejected
the recorded F1 empty array, retained F2/F3, required partial consent,
reserved 18,944 tokens across four fake attempts and confirmed/replayed one
flat Task at 3.25 hours with zero assignments. Its runner, guard and launcher
hashes match the current files. The paced full fake run
`9d9b70214dc94583864c86cbbf0d264f` exited 0 with cleanup PASS. All three
frames and one synthesis validated, with 18,944 tokens reserved and
dispatch gaps of 61.306, 61.242 and 61.299 seconds. Confirmation and replay
left one Task with 3.25 hours. Both fake receipts use the same runner,
guard, launcher and input hashes. No runtime edits were needed at resume.

The shared concurrent confirmation regression passed 1/1, exit 0, on a
disposable PostgreSQL cluster `87bacab74d19406db6c272bac21d4f03`. Two
requests with the same idempotency key committed one Task batch. Django
check, migration graph/model drift and owned cleanup passed.

Current development stayed at 48 migrations. The runner's before/after
fingerprint matched `1f6000a432c111039c242625a4372be650b6a6b2449c4cedd0d8de0e032b7e96`.
Some business data already differed at resume from the November 28 snapshot.
The migration history, columns, constraints, indexes and sequences matched
both snapshots. The resumed fake runner observed no change to development
data or schema. Its temporary database, network and decoder jobs were removed.

The previous real window `7ae4325771774a63a9c7211945afedd5` remains closed
after one rejected F1 request. The new stage has no live latch or Owner
approval, so this resume has sent zero real requests. Preserve both fake
receipts and all older evidence. Fresh approval must confirm Free tier,
both models, current quota and no concurrent Groq calls. Write the approval
once as `owner-frame-retest-approval.json`, using the validation fields in
`.local_backups/HT-AI-MVP-VIDEO-FRAME-RETEST/run.ps1`. Run that launcher
with `-Scenario live` once, with 3 Qwen plus 1 synthesis, 18,944 tokens,
6,000 TPM, 61 seconds minimum between requests and 0 USD. The launcher
claims `frame-retest-live-once.json`. At the review gate compare selected
observations with the synthetic ground truth and require separate consent
if the result is partial. Website video remains off. The SMTP and earlier
Groq-key risks remain open.

## HT-AI-MVP first-frame failure recovery — 2026-11-28

The previous live window returned an empty F1 observation array with HTTP
200. The existing validator correctly rejected it, but the service stopped
before F2/F3.
This change preserves local rejection of empty/blank content and carries an
internal classification only for those errors after matching frame identity.
The service can advance to the next frame only after governance commits the
failed call as reconciled with valid reported usage. Other failure classes
retain the previous stop behavior.

Successful frames can be noncontiguous. Partial results retain their original
first-failure field and optionally list all recorded failures. The manager
still needs a direct selected observation and explicit partial consent. The
prompt asks for a few concrete observations and allows the model to state an
honest limitation. Neither validation nor the schema has been relaxed.

Changed surfaces are the AI video service, adapter, governance and prompt,
the video client/review, and the isolated replay runner and fixtures. No
change to `.env`, development or the 48-migration graph is in scope. The
previous live latch and receipts stay closed and intact. Any new live test
requires a separate Owner approval after offline verification.

The current frontend passed 43/43 focused Vitest checks, lint, TypeScript
and Vite build. Isolated Playwright run `d7cbfd4466434858899c23812b5683ea`
passed 2/2 with cleanup. It replayed the recorded empty F1, preserved F2 and
F3 across reload with F1's safe error, rejected synthesis before consent,
and confirmed/replayed one Task with 3.25 hours. Its F2 used the recorded
verify-only content and its successful F3 was a synthetic fixture. Guard
tests passed 29/29. The focused PostgreSQL backend suite passed 81/81,
including F1/F2/F3 failures, all-failed, consent, quota and clock-independent
ledger safety, provenance, rollback and idempotent 3.25-hour confirmation.
A fresh read-only preflight verified 48 migrations, an empty plan and the
unchanged development fingerprint. Two paced fake runner gates are still
in progress on the final runtime source.

## HT-AI-MVP final video live retest — 2026-11-28

**LIVE RETEST FAIL — F1 RETURNED NO OBSERVATIONS.**
Both paced fake proofs in the checkpoint below match the current guard,
runner, launcher, application inputs and pinned clip hashes. Both had four
fake dispatches, a zero exit code and successful cleanup. The read-only
development preflight exited 0. PostgreSQL still has 48 migrations, an
empty plan and fingerprint `97f2a2d41b439bdf2ef7b64dc5fd470b83126384683fef4d827bfeb0ddcd14af`.
Groq key presence and the prior window latches were verified. The Owner
confirmed Free tier, both model permissions, current quota for all four
reserved attempts and no concurrent calls. The new live latch is bound to
run `7ae4325771774a63a9c7211945afedd5` and is closed. No runtime source,
configuration or schema changes were made for this retest.

The single Qwen request received Groq HTTP 200 in 481 ms. It correctly
returned the F1 ID and timestamp, with an empty `observations` array. It
provided no evidence of the visible MỞ ĐẦU text, teal background, gold
underline or right-side square. The wire schema requires the array and
defines item shape. Django's semantic validator requires at least one
item and returned HTTP 502 `INVALID_PROVIDER_RESPONSE`. Zero valid frames
meant no partial result or manager review. F2, F3 and GPT-OSS were not
dispatched, and there was no proposal, confirmation or Task readback.
Partial recovery and 3.25-hour replay therefore remain offline proofs.

The only attempt was reconciled with 886 input and 21 completion tokens
(907 total), reserving 4,608 tokens. The recorded reference estimate was
0.00079280 USD. Free-tier usage accounted for 0 USD locally, with billed
cost unknown (`NULL`). The guard sealed `workflow_failed`. The wrapper
exited 1, Django worker exited 2 and cleanup passed. Development still has
48 migrations and the same fingerprint. The temporary database, container,
network, decoder jobs and live worker are gone. Prior latches, receipts and
`.env` were preserved. Video on the development website remains off.

The receipt directory is `.local_backups/HT-AI-MVP-VIDEO-PARTIAL-RETEST/live-7ae4325771774a63a9c7211945afedd5/`.
The window is spent. Keep its latch and stop at Owner Review. The existing
[local one-frame configuration](AI_MVP.md#live-single-frame-retest-result)
is a reference only and this run does not establish website acceptance.

## HT-AI-MVP video partial result resilience and final retest — 2026-11-28

**OFFLINE VERIFIED — AWAITING OWNER APPROVAL FOR THE NEW GROQ LIVE WINDOW.**

The previous window stopped on F3. The published strict schema allowed an
empty string and the application correctly rejected it. The prompt now
requires concrete, nonempty Vietnamese findings and separates observable
details from intent, motion and editing inferences. Groq documents strict
Qwen support and a JSON Schema subset. Its public documentation does not
confirm `minLength` for this model and route, so the strict wire schema
keeps the existing portable shape and the local validator remains mandatory.

The existing `ai.0005` JSON result stores a reviewable subset without a
schema change. API `PARTIAL` exposes only validated frames/findings and
bounded metadata for the failed frame. The UI shows the count and reason
and requires explicit consent and an observed finding before it sends a
partial synthesis. Unknown findings stay outside the required brief.
The text generator is available when the video has insufficient evidence.

The three synthetic completions are retained as an offline fixture. Focused
backend verification passed 53/53 with PostgreSQL, Django check and the
unchanged 48-migration graph. Frontend Vitest passed 41/41, Biome and Vite
build/typecheck passed. Playwright passed 2/2 in isolated PostgreSQL with
fake transport. It verified coverage, reload, keyboard consent, axe at 375px
for the partial flow, one Task at 3.25 hours and idempotent confirm. The
shared and multi-frame dispatch guards passed 26/26 offline checks.

Paced capture replay `79787dead7f0430f93ab8aabca412663` passed with a
`PARTIAL` worker outcome. It returned upload 201 with two of three frames,
refused synthesis without consent (400), then synthesized and confirmed
one 3.25-hour Task (201 + idempotent replay). The four fake attempts reserved
18,944 tokens, including the rejected F3. All three dispatch gaps exceeded
61 seconds. Cleanup and development fingerprint preservation passed.
The matching full runner `7f05708255c446f4ac6915267437e32a` also exited 0
with all three frames and one synthesis, 18,944 tokens reserved, and
cleaned all isolated resources. Both result receipts use the same source,
guard and launcher hashes. No real request was sent by either run.

The independent read-only preflight exited 0. `hustlytasker_db` has 48
migrations, a clean plan and fingerprint
`97f2a2d41b439bdf2ef7b64dc5fd470b83126384683fef4d827bfeb0ddcd14af`.
Groq key presence, video off, and the earlier latches were verified. The
legacy SMTP and Groq key risks remain open.

Changed surfaces are `backend/apps/ai/{video_services,video_vision,governance}.py`,
the video contract and review UI, the targeted replay/guard/browser fixtures
and the related documentation. The separate live latch remains unclaimed.
After fresh Owner approval, capture the boolean Free-tier, model and quota
confirmation in an exclusive `owner-partial-retest-approval.json` using the
launcher validation fields. The limit is three Qwen plus one GPT-OSS, up to
18,944 tokens, 6,000 TPM, at least 61 seconds between dispatches and 0 USD.
Run the ignored launcher `.local_backups/HT-AI-MVP-VIDEO-PARTIAL-RETEST/run.ps1`
with `-Scenario live` once. Preserve the two fake proofs and older receipts.
Review `review-ready.json` against synthetic ground truth when it appears.
Approve only unchanged observed rows, with explicit partial consent if needed.
No provider request has been sent in this task.

## HT-AI-MVP final multi-frame live acceptance — 2026-11-28

**HT-AI-MVP — FINAL MULTI-FRAME LIVE ACCEPTANCE STOPPED — F3 CONTENT VALIDATION FAILED.**
Run `2ee48f2b4e054709ba973c0d94e80629` dispatched three Qwen requests.
F1 and F2 passed response validation. F2 classified all its findings
`VERIFY/UNKNOWN`. F3 gave an empty description with Groq HTTP 200. Django
returned 502 (`INVALID_PROVIDER_RESPONSE`) and the guard sealed the window.
Manager review, GPT-OSS and live confirm were not reached. Preserve this
latch and all private receipts. No further dispatch belongs to this window.

The three-frame quality-guard checkpoint is the baseline for this window.
Current read-only preflight passed on PostgreSQL 16.14 `hustlytasker_db`
with 48 migrations, an empty plan, and a matching data/schema fingerprint
`97f2a2d41b439bdf2ef7b64dc5fd470b83126384683fef4d827bfeb0ddcd14af`.
The key is present in the ignored, untracked `.env`. Video is disabled on
the development website. The existing text-live configuration remains as
configured and no development backend process was running during preflight.
The private hashes of both past video live windows match their checkpoints.

This task adds an acceptance-only runner and dispatch guard under `scripts/`.
The launcher and isolated receipts live in the ignored
`.local_backups/HT-AI-MVP-VIDEO-MULTIFRAME-LIVE/` directory. No application
runtime, settings or migration files were changed by this window.
Owner confirmed Free tier, both models, sufficient quota and no concurrent
Groq use for this window. The dispatch guard passed 9/9 focused offline tests.
Paced fake run `369a48a1bb524e7db7117bb6b5df354e` passed with four fake
dispatches and 18,944 tokens reserved. It confirmed 3.25 hours and verified
development preservation, private receipt ACLs and cleanup. The fake run
used zero real provider requests. The 3.25-hour readback and idempotent
replay passed with the isolated fake transport only.

The live wrapper exited 1, the Django worker exited 2, and cleanup passed.
The independent post-check exited 0. Development still has 48 migrations,
an empty plan and the same fingerprint. The database, private configuration
and prior artifacts were preserved. The isolated PostgreSQL container,
bridge, decoder resources and worker are gone. Website video remains off.
The SMTP and prior Groq key risks remain open. Owner review is required
before remediation or a new live window.

[Window and review rules](AI_MVP.md#final-multi-frame-live-acceptance)

## HT-AI-MVP video analysis quality guard — 2026-11-28

**HT-AI-MVP — VIDEO ANALYSIS QUALITY GUARD COMPLETE — PENDING FINAL MULTI-FRAME LIVE ACCEPTANCE.** Owner accepts the prior Groq
technical retest and requests stricter grounding. The approved work is
limited to the video Vision and synthesis path, the existing review UI,
and a three-frame offline acceptance runner. The isolated replay fixture
contains only synthetic Qwen and GPT-OSS completion content from the
previous ACL-restricted receipts.

Vision now downgrades unsupported one-frame claims. Synthesis uses
unchanged selected observations, explicit manager approvals, manager
requirements and decoder metadata. Its mandatory output guard rejects
the recorded unsupported motion and frame-rate requirements. The video
review groups are implemented with explicit opt-in for techniques.
Focused backend passed 36/36 and the full app AI suite passed 431/431
on the final source. Frontend passed 1,322/1,322, typecheck, lint and Vite
build. Isolated Playwright passed 1/1 with axe and no horizontal overflow
at 375, 768, 1440 and 812 × 375 landscape.

Final fake run `6c236f5d2e70481c80f13f746232c203` used the pinned clip
and real FFmpeg. Three individual strict JPEG vision requests consumed
4,608 reserved tokens each at F1 0 ms, F2 3,000 ms and F3 4,800 ms.
One synthesis reserved 5,120. Total reservation was 18,944 at the unchanged
6,000 TPM limit. Gaps were 61.125, 61.141 and 61.172 seconds. Analysis,
synthesis and confirm returned 201. Replay kept one Task at 3.25 hours
with no assignment. The isolated worker, container, network and temporary
media were cleaned. The runner supports fake transport in this task.
The actual-provider window and latch need separate Owner approval.

The development baseline is PostgreSQL 16.14, 48 applied migrations, no
pending plan and video disabled. The complete fingerprint and hashes of
both historical live windows and `.env` matched in read-only before/after
checks. No migration or provider call occurred on development. The
current task sent zero real provider requests. The SMTP and previously
identified Groq key risks remain open.
[Quality guard and next gate](AI_MVP.md#video-grounding-guard-and-management-review)

## HT-AI-MVP controlled Groq video retest — 2026-11-28

**TECHNICAL RETEST PASSED — OUTPUT GROUNDING INCOMPLETE — OWNER REVIEW.**
Owner confirmed Free tier, both model permissions, fresh quota and no
concurrent Groq use. Run `245cf0f2086242b2b887e8cc45f32a1a` claimed its
own one-shot latch and sent exactly one F1 Qwen call and one GPT-OSS call,
62.661 seconds apart. Both returned Groq HTTP 200 and passed strict schema
and application checks. Django returned HTTP 201 for analysis, proposal
and confirmation. No Task existed before confirm. One flat Task was read
back with 3.25 hours, deadline `2026-12-10T03:30:00Z`, and no assignments
or children. Idempotent replay kept one Task and two dispatches.

- Qwen F1 (0 ms) took 1,093 ms and reported 908 input and 303 completion
  tokens, total 1,211. The shared and model rolling quotas both retained the
  full 4,608-token reservation. GPT-OSS took 1,688 ms and reported 726
  input and 512 completion, total 1,238, with 23 reasoning tokens already
  included in completion. The text preflight verified capacity for 5,120
  reserved tokens. Neither receipt reported cached count. Reference
  estimates total 0.00235450 USD. Both billed amounts are null.
- Qwen recognized the white bold title, underline, right-hand yellow square
  and subtitle correctly. The monospace subtitle claim is wrong and the
  background is teal. One still cannot support its vertical motion claim.
  GPT-OSS kept the F1 layout, requested six seconds, straight cuts and 640
  × 360 MP4, but promoted the unsupported motion into a required six-second
  background movement and introduced 30 fps without a source requirement.
  The technical path passed and the proposal needs an Owner grounding
  review before acceptance. Wider scene and motion quality was not tested.
- Pre-validation output and complete reported usage for both synthetic
  completions are in restricted files under
  `.local_backups/HT-AI-MVP-VIDEO-RETEST/live-245cf0f2086242b2b887e8cc45f32a1a/`.
  The prior live hashes match and the new latch is closed. New harness
  checks passed 15/15 and all four fake runner cases passed on identical
  input hashes. Production runtime matches the previously verified
  1,273-test checkpoint. That suite was not repeated.
- PostgreSQL development 16.14 still has 48 migrations and an empty plan.
  Its data and catalog fingerprint and `.env` matched before and after.
  Website video remains off. The isolated worker exited, and owned
  container, network and decoder temporary directory counts are zero.
  The next gate is review of the grounding issue. This run provides no
  authority for a new live call or website rollout.
  [Details and website configuration](AI_MVP.md#live-single-frame-retest-result).

## HT-AI-MVP Groq Vision token accounting fix — 2026-11-28

**HT-AI-MVP — GROQ VISION TOKEN ACCOUNTING FIXED — PENDING CONTROLLED LIVE RETEST.** The prior live receipt
and guard confirm a single pinned JPEG and the reported 908 prompt and
355 completion tokens. The receipt does not preserve the response content,
original total, or cached count. The reason for the report differing from
Groq's documented image allowance is unconfirmed.

The vision adapter and governance no longer reject a structurally valid
positive prompt count solely for falling below 2,048. The adapter logs the
numeric discrepancy. Both rolling quotas retain the full dispatch reservation
for such a vision row. Stored reported counts and the reference estimate use
the original provider counts. The existing over-limit and malformed-report
paths are intact. No schema, quota settings or `.env` change is needed.

Focused video tests passed 20/20 and Groq text/OpenAI passed 71/71 on
isolated PostgreSQL. The new retest guard passed 12/12 and all four
fake runner scenarios passed, including the full real-decoder/Django path
with 908/355 usage, a 61.575-second dispatch interval and a confirmed
Task with 3.25 estimated hours. Failure scenarios consumed one fake
attempt each. The retest uses a separate exclusive latch and allows one
F1 dispatch and one synthesis. Its live Owner approval and latch are absent.

Development was checked read-only before and after. It has 48 migrations,
an empty plan, no model drift and website video disabled. The row/catalog
fingerprint stayed `97f2a2d41b439bdf2ef7b64dc5fd470b83126384683fef4d827bfeb0ddcd14af`.
The private configuration and four historical live artifacts matched their
before/after SHA-256 checks. No live dispatch occurred. Full backend suite
`a5698c077e3c49278ebdb634105b7c1b` passed 1,273/1,273 in 473.463 seconds
with launcher exit 0. The isolated suite applied all 48 migrations and
removed its owned test database. See the
[retest requirements](AI_MVP.md#controlled-retest-after-the-usage-fix).

## HT-AI-MVP controlled video acceptance — 2026-11-28

**STOPPED — ONE GROQ REQUEST — VISION USAGE RESPONSE REJECTED.**
Owner confirmed Free tier, both model permissions, quota for one frame and
one synthesis spaced at least 61 seconds apart, and no concurrent calls.
Preflight verified PostgreSQL 16.14, development system ID
`7671936116369391654`, 48 migrations, an empty plan, no model drift,
the ignored local Groq key and the pinned FFmpeg/ffprobe 7.1.5 image.

- **Offline.** `scripts/ai_video_acceptance_guard.py` and
  `scripts/ai_video_acceptance_runner.py` add a one-run acceptance harness.
  The guard tests passed 10/10. Four end-to-end rehearsals through Django,
  the real decoder and an isolated PostgreSQL cluster all exited 0 with
  the same code hashes. Fake timeout, 429 and malformed responses consumed
  one attempt each and locked further dispatch. Fake success verified the
  61-second interval, a draft with no Task, and a single confirmed Task
  with a 3.25-hour estimate after reload and no assignment or subtask.
- **Real.** Run `8ce902fea95946be96de706105b1ee09` sent one JPEG of frame
  F1 at 0 ms from the pinned synthetic clip to Groq
  `qwen/qwen3.8-27b` with strict Structured Outputs. Groq returned HTTP 200
  in 1,247 ms with 908 prompt tokens and 355 completion tokens, with no
  reported reasoning-token field. The 908 value is incompatible with the
  app's 2,048-token reporting floor for one image, enforced by both the
  vision adapter and governance. Django returned 502
  `INVALID_PROVIDER_RESPONSE`. The adapter checks usage before validating
  the generated content. The receipt carries no accepted observations
  for ground-truth review. F2 and F3 were outside the approved two-request
  plan. GPT-OSS synthesis, live confirmation and live estimate persistence
  were not reached. The worker exited 2 and the wrapper exited 1.
- **Preservation.** Development history stayed at 48 and the SHA-256 of
  the complete row and catalog fingerprint stayed
  `97f2a2d41b439bdf2ef7b64dc5fd470b83126384683fef4d827bfeb0ddcd14af`
  before dispatch and after cleanup. The test worker exited, the owned
  isolated container and network were removed, and no new decoder temp
  directory remained. Development Django remains stopped. Local `.env`
  was not changed. Actual billing is unverified. The SMTP risk and rotation
  of any previously exposed Groq key remain open.
- **Next gate.** The immutable launch marker, guard ledger and reports are
  retained under `.local_backups/HT-AI-MVP-VIDEO-LIVE/`. The guard sealed
  the session as `provider_attempt_failed`. Keep the video flag off for
  normal website use pending review of provider-reported usage versus
  conservative reservation. Any further live attempt needs new Owner
  approval and a new isolated window after offline regression.
  [Acceptance details](AI_MVP.md#controlled-video-acceptance-result)

## HT-AI-MVP video analysis development rollout — 2026-11-28

**HT-AI-MVP — VIDEO ANALYSIS DEVELOPMENT ROLLOUT COMPLETE — PENDING CONTROLLED LIVE ACCEPTANCE.**
Owner authorized this rollout for `ai.0005_video_analysis` only. The root
working tree was already dirty on `main` at `bbab10a`. The rollout updated
documentation and ignored evidence. Runtime source, migration files and
`.env` were preserved.

- **Recovery.** Windows logged bug check `0x1CA` before Docker reconciled the
  container as stopped with exit 255. This matches Docker's restoration path
  when there is no recorded exit status. The trigger for the Windows hang is
  unconfirmed. The existing `hustlytasker_postgres` container
  (`49ef931529445071…`) is running with `docker_postgres_data` on
  `127.0.0.1:5432`. SQL verified PostgreSQL 16.14, `hustlytasker_db`,
  system ID `7671936116369391654` and no other connections during the gates.
  [Windows watchdog](https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/bug-check-0x1ca--synthetic-watchdog-timeout) ·
  [Docker restore logic](https://github.com/moby/moby/blob/master/daemon/daemon.go#L3050-L3072)
- **Backup.** New ACL-restricted custom archive, 172,322 bytes, outside Git at
  `D:\da\HustlyTaskerBackups\HT-AI-MVP-VIDEO-ROLLOUT\20261128T053845Z_ffb6e6afb237479fb9840941debbfec3\hustlytasker_development_20261128T053845Z.dump`.
  SHA-256 `6B369530458A49988C80BAF8E38FBD111AF5FAAC961881F0BCD90F522F7206F7`.
  Dump, archive list, full archive read and actual restore each exited 0.
  The dedicated, unexposed internal rehearsal cluster had system ID
  `7713092654501130286` and used no development volume. Its history and
  34 table fingerprints matched before applying the candidate.
- **Migration.** Rehearsal and development each applied only
  `ai.0005_video_analysis`, 47 → 48. The development parent dependency was
  already applied. Global and target plans were verified before apply. The
  final plan is empty. Django system check and model drift checks passed.
  Development matches the rehearsal catalog with 35 tables, 220 constraints
  and 176 indexes. The new `ai_aivideoanalysis` table contains zero rows.
- **Preservation.** All 34 legacy tables retained their prior rows and shared
  fingerprint `f3706735789963ef7089966396c26aed848ad4885b019ebed7b5a4bbc37028cd`.
  Django added one migration receipt, one content type and four model
  permissions. Sample unchanged counts were 5 users, 4 sessions, 2 profiles,
  3 workspaces, 5 tasks, 5 assignments, 3 deliverables, 3 invitations,
  12 notifications, 53 audit entries, 3 AI dispatch records and 0 proposals.
- **Verification and cleanup.** Fresh isolated AI/Trash regression 460/460,
  launcher exit 0. Development preflight/apply/read-only smoke and the
  synthetic decoder check exited 0. Rehearsal and regression containers and
  networks were removed. The pinned decoder image and the backup were retained.
  Receipts, fingerprints, clip and ground truth are under the ignored
  `.local_backups/HT-AI-MVP-VIDEO-ROLLOUT/` directory.
- **Runtime and continuation.** Local `.env` has text live enabled and the
  Groq key present. Ordinary Django is stopped. The verification processes
  received no provider keys and ran with live, video and purge disabled.
  The video flag and decoder image remain unset in `.env`. This rollout had
  zero provider dispatches. After separate authorization, confirm actual
  Groq Free model access and quota, verify a one-shot video dispatch guard on
  an isolated fixture, and follow the [live acceptance checklist](AI_MVP.md#controlled-video-acceptance-pending-owner-approval).
  The previously noted SMTP risk and rotation of any historically exposed
  Groq credential remain open.

## HT-AI-MVP video analysis implementation — 2026-11-28

**Historical implementation checkpoint.** Owner approved creating
`ai.0005_video_analysis`, the 24-hour analysis access window and isolated
implementation. Development migration and provider calls still require
separate approval. The previous Vietnamese UX and Feedback Analyzer work is
preserved. The Groq key field in tracked `.env.example` is blanked under this
approval. `.env` and Git history were left intact. Rotation remains pending
if the prior value was genuine. The SMTP risk remains open.

Source includes the scoped video lifecycle, explicit share consent, bounded
network-disabled FFmpeg decoder, Groq strict vision, shared and model-specific
quota checks, expired-result scrub and the video-to-existing-draft UI.
The original vision/governance/migration suite passed 50/50 on owned
PostgreSQL. A generated extra dependency on `workspace.0006` broke the
historical Trash migration matrix. The candidate now depends only on `ai.0004`,
whose ancestors already provide the required actor and tenant tables. Final
AI and Trash regression passed 460/460, including the full 48-migration chain,
legacy preservation, migrations in both directions on the owned database,
TTL, CSRF, tenant isolation, concurrent replays, provider failures and draft
recovery. Django check, model drift and pip integrity passed. The stderr test
summary reports `OK`. The detached Windows capture left its child process exit
field null. The test log and observed teardown provide the independent result.

Final frontend Vitest passed 1,322/1,322, and Biome, TypeScript and Vite build
passed. Vite reports the existing bundle-size warning. Fresh isolated Chrome
passed video 1/1 and Feedback 6/6. Video verified consent and upload, reload,
editable and nullable selection, exact frame timestamps, responsive/axe,
proposal creation and readback of an explicitly approved 3.25-hour Task.
Feedback retained keyboard selection of 20 eligible comments across two pages.
Launcher aggregate exit 0 and isolated teardown were verified. Local evidence
is in `frontend-final.json`, `browser-resume-receipt.json`, and the backend and
quality logs under the verification stage.

Decoder unit tests passed 8/8. Actual FFmpeg 7.1.5 synthetic MP4/MOV/WebM checks
passed with timestamps 0, 2,000 and 3,200 ms on a four-second fixture, including
typed too-long, corrupt and timeout failures and cleanup. Native Windows
executables were unavailable. The pinned local image binaries passed checksum
and version checks. No real provider, SMTP, scheduler, purge or evaluation ran.

The last development SQL snapshot verified 47 migrations and 34 tables in
`hustlytasker_db` PostgreSQL 16.14. The same container and named volume were
identified on resume, but the container was stopped (`Exited (255)`). This work
left it stopped. A current SQL fingerprint comparison was unavailable, and
there were no development writes or migrations. Confirm a fresh read-only
inventory when the existing service is available before proposing rollout.

Current source files are the video API/service/media/vision, migration,
governance, expired-payload command, decoder Dockerfile, Generator UI/API/CSS,
tests/isolated launchers and related documentation. The stage for final test
logs and development receipts is
`.local_backups/HT-AI-MVP-VIDEO-IMPLEMENTATION/verification/`. Stop at Owner
review for the separate development migration and live acceptance approvals.
See [setup and rollout](AI_MVP.md#decoder-setup-and-rollout-gate).

## Historical HT-AI-MVP video reference and Vietnamese UX (2026-11-28)

**PARTIAL — VIDEO DESIGN PENDING OWNER SCHEMA APPROVAL.** Source
checkpoint `main` at `bbab10a` in
`.local_backups/HT-AI-MVP-VIDEO-20261128/source-checkpoint.json` records the
six pre-existing edits. The tracked `.env.example` is fingerprinted only and
preserved. An existing Groq-key-shaped value was detected in that file. Its
validity was not tested and its value was not copied. Treat the credential as
potentially exposed. The earlier SMTP risk also remains open.

The independent changes add Feedback Analyzer bulk selection across eligible
comment pages, a count and cancellation, and safe rejection of inputs above
source or provider limits. Selected pages stay in the scoped redaction-aware
cache while selected, including with production `gcTime: 0`. Localized UI
labels preserve server enums and user/source text. Generator and Analytics
reuse controlled Vietnamese date inputs. Two native month controls can still
use the browser's locale. Vietnamese prompts preserve verbatim evidence and
existing schema validation. Real language quality with the new prompts is pending.

Full isolated PostgreSQL ran 1,243/1,243 before final fixture-copy edits.
Final `apps.ai` passed 395/395. Both runs and their Django/system/model-drift
checks exited 0. Full frontend passed 1,315/1,315 on the final code. Biome,
TypeScript and Vite build exited 0. Isolated Playwright passed Analytics 4/4,
fake Groq MVP 3/3, fixture Generator 4/4 and final Feedback Analyzer 6/6.
The final Analyzer browser selected 20 eligible comments across two pages
with the keyboard, excluded the deleted row and sent exactly the selected IDs
after explicit submit. Clearing selection removed the result. Four viewport
axe/keyboard checks passed. Browser and runner exits were 0 and isolated
resources were removed. Local receipts are under
`.local_backups/HT-AI-MVP-VIDEO-REFERENCE-UX/verification/` and
`.local_backups/HT-AI-MVP-VIDEO-20261128/`.

Development was read-only. PostgreSQL 16.14 `hustlytasker_db`, system ID
`7671936116369391654`, still has 47 migrations and 34 tables. Data, sequence,
catalog and history hash matched at
`696b1e9f17130a3bd5a38b06014ff4dc197de3cab53f4ed5e41afb54b32a353d`.
No migration, real provider call, SMTP, purge, scheduler or batch evaluation
ran. The implementation did not edit `.env` or the existing `.env.example`.

Video remains at the [proposed governance and result-storage design](AI_MVP.md#video-reference-design-pending-schema-approval).
Approve distinct vision dispatch provenance and the result recovery/retention
choice before authorizing video code or schema work. Verify decoder isolation,
FFmpeg availability and nonproduction fake tests before a separate live gate.

## HT-AI-MVP resumed Groq controlled live acceptance — 2026-11-27

**HT-AI-MVP — GROQ CONTROLLED LIVE ACCEPTANCE PASSED — READY FOR OWNER WEB ACCEPTANCE AND EVALUATION.**

The prior window's receipts and latches verified zero provider dispatches and
were preserved. The resumed runner fixes the Django 6 `MAILERS` guard and
observes HTTPS methods without replacing the underlying class. Three fresh
loopback PostgreSQL clones passed success, timeout and provider 429 rehearsal
with zero real sends and exit 0 each. The rehearsals exercised both Django
routes, exact request hashes, third-attempt denial, no resend after failure,
and cleanup. The Owner confirmed Free tier and available quota. The pre-live
host check found zero concurrent workers, TLS connections or test resources.

The separate latched live window `82a3376dac654aca8e5b0e62dd5ff54e` used only
Groq `openai/gpt-oss-120b`. It sent exactly two synthetic requests, one per
feature, with a 61-second wait between them. Both Groq responses were HTTP
200 with Structured Outputs and both passed Django's strict validation.

| Feature | Groq / Django HTTP | API latency | Prompt / completion / reasoning | Reference USD |
|---|---|---:|---|---:|
| Smart Task Generator | 200 / 201 | 1,110 ms | 436 / 220 / 39 | 0.00019740 |
| Feedback Analyzer | 200 / 200 | 2,125 ms | 607 / 723 / 48 | 0.00052485 |

Generator proposed one flat Task for a 60-second product video with HIGH
priority, 5 hours and no deadline. No Task was created by generation. An
explicit isolated confirm returned HTTP 201 and stored the edited 3.25 hours
without an assignment. Task detail returned 3.25 on HTTP 200. Analyzer
grounded the three issues (subtitle delay, loud music and blurred logo) in
verbatim source S1 quotes and left Task, Review and Deliverable data unchanged.
The English assumptions and suggested 8–12 second subtitle timing are
human-review items. The source does not establish that replacement timing.

Worker and launcher exited 0. Governance reported two `SUCCEEDED` dispatches
with `REPORTED` usage. Completion counts include reasoning. Reference cost
total is USD 0.00072225. Groq Free was Owner-confirmed, with zero local budget
accounting and `billed_cost=NULL` on both rows. The account invoice was not
verified. No retries, fallback, extra sends, SMTP or batch evaluation ran.

Read-only development before/after checks matched PostgreSQL 16.14
`hustlytasker_db`, system ID `7671936116369391654`, 34 tables, 47 migrations,
empty plan and data/schema/history SHA-256
`54a2d83903087959435d0a2de93af78b0c9e531efbca15f580e403185c809bf2`.
Django check and migration consistency passed. Development live and Trash
purge stayed off. The ignored, untracked root `.env` stayed unchanged.
Cleanup left zero acceptance containers, networks, listeners or workers.
SMTP credential exposure remains an unresolved security risk.

Ignored evidence is in `.local_backups/HT-AI-MVP-GROQ-LIVE-RESUME/`.
See `runner-live-b18db219964645deb19f9b7b44444fa6/worker-result.json` for both
synthetic responses and `wrapper-result.json` alongside it for exit codes and
cleanup. `development-before-receipt.json`, `development-after-receipt.json`
and `concurrent-processes-after.json` record the preservation checks.
Tracked modifications are limited to the five existing affected documentation
files. Next gate is Owner web acceptance using [Owner setup](AI_MVP.md#owner-setup)
and separate approval of the evaluation dataset and execution.

## Historical HT-AI-MVP Groq controlled live acceptance — 2026-11-27

**HT-AI-MVP — GROQ CONTROLLED LIVE ACCEPTANCE STOPPED — 0 PROVIDER REQUESTS.**
Owner approved up to one synthetic
provider request per feature, two total, on Groq Free. Owner confirmed the
Free tier, quota for 2 requests and 10,240 tokens in the day, at least 1
request and 5,120 tokens per minute, and no concurrent calls on that account.
No credential value was emitted. The Groq key is present in the Git-ignored,
untracked root `.env`. Development live and Trash purge are off.

Read-only development identity and consistency passed on PostgreSQL 16.14
`hustlytasker_db` (system ID `7671936116369391654`). History is 47, plan
empty and release fingerprint
`54a2d83903087959435d0a2de93af78b0c9e531efbca15f580e403185c809bf2`.
The fresh Django fake guard passed 4/4 on a separate schema-only isolate,
covering exact inputs, one slot per feature, cross-Profile concurrency,
timeout and rate-limit handling. The isolate was removed. No Django migration
ran. Receipts and the ignored setup are in `.local_backups/HT-AI-MVP-GROQ-LIVE/`.

The first launch stopped during Docker provisioning before Django started.
Docker did not publish a port on the internal network. The live provisioning
used a dedicated bridge with one SCRAM-protected loopback port after repair.
The next scoped worker stopped before any provider dispatch because its
configuration guard accessed `settings.EMAIL_BACKEND` on Django 6 while
`MAILERS` is configured. The keyless diagnosis reproduced that precise
`AttributeError`. The ignored worker now checks
`MAILERS["default"]["BACKEND"]`. A keyless offline check confirmed that it
passed the mailer guard and stopped at the intentionally invalid database
settings. The launch records and latches were retained. The worker was not
relaunched after that failure.

Generator and Analyzer reached no provider, so there is no live output,
HTTP outcome, latency, token usage, validation or confirmation to report.
The Free tier and sufficient account quota are Owner-confirmed. The public
rate limit documentation is reference material. Actual billing was not
queried. No evaluation ran.

The scoped child disabled live and exited. Both temporary live-provisioning
clusters and the fake clone were removed. Docker, loopback port and process
checks found no residual live resources. Read-only development after-check
matched the full preflight fingerprint, 47 applied migrations and empty plan.
Live and Trash purge stay off. No database migration, SMTP or scheduler ran.
The `.env`, backups and application runtime remain unchanged. SMTP risk is
still open. The next live window requires separate Owner approval. Rehearse
the corrected runner keyless before that window.

## HT-AI-MVP Groq governance development rollout — 2026-11-27

**HT-AI-MVP — GROQ DEVELOPMENT ROLLOUT COMPLETE — PENDING CONTROLLED LIVE ACCEPTANCE.**
Owner authorized only `ai.0004_groq_governance` on local development after
these gates. Development PostgreSQL 16.14 `hustlytasker_db`, system ID
`7671936116369391654`, uses container `hustlytasker_postgres` (`49ef93152944`)
and volume `docker_postgres_data` at `127.0.0.1:5432`. The exact plan had
only AI 0004. The reviewed SQL drops and re-adds the three approved CHECKs.

The protected custom archive is at
`D:\da\HustlyTaskerBackups\HT-AI-MVP-GROQ-ROLLOUT\20261127T113201Z_fe44fa4ef4024acab3d375c2fb4813bd\hustlytasker_development_20261127T113201Z.dump`.
It contains 170,249 bytes with SHA-256
`4FBB97C5A5540C8E534D1837C4D71736E02F69FB347999DD2D41D543F7AEED4D`.
Archive list, full read and actual restore exited 0. The isolated PostgreSQL
system `7712812604519288878` matched the 34-table inventory. Applying only
AI 0004 on that restore reached 47 migrations, an empty plan and the exact
expected CHECK changes, with legacy fingerprints and read-only smoke passing.
Fresh isolated `apps.ai` regression passed 394/394, exit 0, run
`11fd4d52900946d2b106077e246ca5f3`, including all 8 migration tests, Groq
quota and billing guards, and fake Groq and OpenAI flows. Verified removal
of both rehearsal and regression Docker resources.

The final development preflight matched the original inventory, DDL and
backup SHA-256. Django applied exactly AI 0004 with exit 0, moving the
history from 46 to 47 and leaving an empty plan. Catalog matches rehearsal.
Only `ai_disp_origin_valid`, `ai_disp_usage_mode_valid` and
`ai_budget_mode_valid` expanded. All 208 constraints remain validated and
169 indexes remain valid and unchanged. The verified fingerprint of legacy
rows across 34 tables is
`c63dd7d53f8ff1613f597bda520530b4d8d68d2f07508ee7858e51dc6912c83f`.
Five users, three sessions, five Tasks, three Deliverables, three Invitations,
12 Notifications and 51 AuditLogs were preserved. AI tables remain empty.
Migration history gained one row and its sequence advanced once.

Django checks, model drift, migration consistency and 45/45 read-only
GET/OPTIONS assertions passed on development. The smoke invoked routed
Django handlers with in-memory authentication in a PostgreSQL read-only
transaction. It verified AI disabled responses and tenant denials.

Evidence is Git-ignored in `.local_backups/HT-AI-MVP-GROQ-ROLLOUT/`.
Pre-existing source changes are preserved. The configured provider/model are
Groq/`openai/gpt-oss-120b`, Groq key is missing and live stays off. The root
`.env` is ignored and untracked, and was not modified. There were no real
provider calls, SMTP, purge or scheduler operations. SMTP exposure remains
unresolved. The next gate needs Owner approval for two synthetic calls on a
fresh isolated environment, private key setup and verified Free tier/quota.
See [AI_MVP](AI_MVP.md#owner-setup).

## Historical HT-AI-MVP Groq schema and provider integration — 2026-11-27

**HT-AI-MVP — GROQ FREE INTEGRATION COMPLETE — PENDING DEVELOPMENT MIGRATION AND LIVE ACCEPTANCE.** Owner approved the
implementation of the three-CHECK extension and wiring both features to
Groq. Rollout to development and any real Groq request remain separate gates.
The prior external source checkpoint SHA-256 matches its saved receipt.

New migration `ai.0004_groq_governance` passed PostgreSQL 8/8 with legacy rows,
exact catalog comparison and safe reversal scenarios. Runtime selector and
adapter 30/30 passed. The launcher passed 17/17. Full frontend passed
1,308/1,308 and Chromium passed 3/3 with fake Groq and 3/3 with fake OpenAI.
Isolated API tests proved Groq accounting, 429/timeout, RBAC and controlled
claim races through actual Django routes. The first focused run identified
the mixed ORM aggregate types and old fixture assumptions. After correction,
the focused routes passed 22/22. Final full PostgreSQL regression passed
1,242/1,242 in 459.064 s, exit 0, run `386bb1ad65fe40288c00b88c926ef46b`.
Django checks, model drift, TypeScript, Biome and Vite build passed. Vite
reported its bundle size warning. Owned test DBs were removed and Docker label
queries found no residual test containers or networks. Browser run IDs
`a01eb53f9d414fe78618dbe8e58949f1` (Groq) and
`08230aa21e164941bd877796fbf88c07` (OpenAI) both exited 0.

The current source adds Groq governance, config, transport wiring, API
projection and React provider wording. Dirty files include these changes,
new migration/tests and the existing checkpoint documents. Development
read-only verification passed with PostgreSQL 16.14, system ID
`7671936116369391654`, 46 applied migrations and only `ai.0004_groq_governance`
pending. Zero proposals, dispatches and budget buckets. Live and Trash purge
are off. SMTP exposure remains unresolved. See [AI_MVP](AI_MVP.md#owner-setup)
for the root `.env` and startup commands.

Next safe step requires Owner approval for the conditional development
rollout. Repeat read-only preflight, make a protected backup and rehearse on a
fresh restored PostgreSQL before applying only AI 0004. A separately approved
controlled acceptance window uses two synthetic requests in an isolated
environment with Free tier verified in the Console.

## Historical HT-AI-MVP Groq Free offline adapter — 2026-11-27

**PARTIAL — GROQ GOVERNANCE SCHEMA PENDING OWNER APPROVAL.** Owner selected
Groq Free and `openai/gpt-oss-120b` for the thesis with a USD 0 API budget.
The OpenAI adapter remains available for future use under separate approval.
See [AI_MVP](AI_MVP.md#groq-free-provider-integration) for the proposed
selector, quota, schema, and two-request acceptance design.

Intake `main` at `3c0e92d414c6938f85eb78e4ec8b6950c04a883f` had five modified
documents (`AI_MVP`, `HANDOVER`, `PROGRESS`, `PROJECT_ROADMAP`, and
`REQUIREMENT_STATUS`) and no untracked files. Before editing, an ACL-protected
source checkpoint verified the archive catalog, CRC, individual SHA-256s and
current working-tree bytes. It contains 581 files, including all five dirty
documents, plus a manifest. `.env*`, Git history, database files, local artifacts,
reference materials, and an optional slide generator with an unverified contact
literal were excluded. The receipt is in the ignored `.local_backups/HT-AI-MVP-GROQ/`.

- Archive `D:\da\HustlyTaskerBackups\SOURCE-CHECKPOINTS\HT-AI-MVP-GROQ_20261127T105315Z_9ba67ecc4fd1498f9e2560216e8f07cf\HustlyTasker_source.zip`
- Size 2,698,435 bytes, SHA-256 `f6d491591d6b4765ccca05d19534e03e56400b427e58bcd01f508a4e95a44d07`, verification exit 0.

Fresh read-only checks matched PostgreSQL development 16.14
`hustlytasker_db`, system ID `7671936116369391654`, and 46 applied migrations.
Django system check, model drift check and empty migration plan passed. Live,
fixture and Trash purge were off. The schema allows only OpenAI or fixture
provenance. Three validated CHECK constraints require a narrowly scoped change
to store Groq with separate usage and budget records. No migration or development
write was authorized or run. The read-only post-check matched the cluster and
the migration count. Proposal count, live dispatches and live budget buckets
remained at zero. The unresolved SMTP exposure remains a known risk.

Added `backend/apps/ai/groq_adapter.py` and `test_groq_adapter.py` for the
standalone Chat Completions wire path and transport. Adapter unit checks 17/17
passed (exit 0). The Git-ignored one-shot proof passed 8/8 (exit 0) with exactly
the two pinned synthetic payloads. This is fake-only evidence for the adapter
and local guard, pending live binding. Frontend 1,305/1,305 and Chromium
AI MVP 3/3 with fake OpenAI passed (exit 0), including the edited estimate,
draft rejection and grounded feedback. Typecheck, lint and build passed. The
browser's isolated PostgreSQL and Docker resources were removed. The build
reported a chunk size warning. Focused Groq/OpenAI regression passed 79/79.
Final full PostgreSQL backend run `2f3cf92a6c9a4a03abe9af812f93acf0` passed
1,219/1,219 in 426.194 s, including the 17 added tests. Both backend launchers
exited 0. Their database cleanup completed and Docker label checks confirmed
no remaining containers or networks from the test runs. `git diff --check`
passed. Changed files are the two adapter and test files, plus `AI_MVP`,
`HANDOVER`, `PROGRESS`, `PROJECT_ROADMAP`, `REQUIREMENT_STATUS`, and `CHANGELOG`.

The next schema step needs Owner approval to create a migration and verify it
on isolated PostgreSQL. Development rollout and any synthetic live request
each have their own Owner gate. No evaluation batch ran.

## Historical HT-AI-MVP OpenAI controlled live provider preflight — 2026-11-27

**HT-AI-MVP — LIVE PREFLIGHT COMPLETE — AWAITING OWNER API BILLING AND REQUEST APPROVAL.**
Intake `main` at `3c0e92d` was clean. Fresh read-only Django and SQL checks
verified PostgreSQL 16.14 `hustlytasker_db`, system ID `7671936116369391654`,
container `49ef93152944` and volume `docker_postgres_data`. All 46 migrations
are applied, including Task 0007 and AI 0002/0003. Plan empty, system check
and model drift PASS. There are 0 live dispatches, 0 live budget buckets and
0 proposals on development. Development port 5432 is local and app/Vite
ports 8000/5173 had no listeners. Local settings check reported model
`gpt-5.4-mini`, timeout 30 seconds, 32,768/2,048 default tokens, shared
global/profile/user quotas 60/30/20 and caps USD 1.00/0.50/0.25. Live, fixture
and Trash purge were off. Key status only: NOT_CONFIGURED. No key values
were extracted or passed to Django.

OpenAI public docs were checked on 2026-11-27 for model availability,
Responses Structured Outputs and standard rates. The exact Owner-supplied
synthetic manifest, isolated config and billing/key steps are in [AI_MVP](AI_MVP.md#controlled-live-smoke-proposal--exactly-two-provider-requests).
The real encoder's local input checks were 3,154 (Generator) and 3,881
(Analyzer), including 1,024 for framing, under the proposed 4,096 allowance.
Output ceiling is 1,024. USD 0.01536 is the estimated reservation for two
dispatches at the checked rates. The proposed USD 0.02 cap is local.

The synchronous transport makes a single POST, without automatic retry or
fallback. Scoped idempotency and the durable dispatch claim prevent a repeat
with the same key. `AiDispatch` and budget/reservation rows record settlement
and usage. The smoke never confirms or rejects a proposal. Business AuditLog
events for confirm/reject are outside this run. Shared quotas can restrict
the total to two. Different keys in one feature can still consume both slots.
An offline fake-only guard proof passed 8/8 (exit 0), testing pinned payloads,
one durable slot per feature, duplicates, restart/concurrency, timeout, 429,
refusal and truncated output. The proof has no real transport capability.
The approved runner still needs an exact isolated live binding and a final
fake-only regression before opening provider egress.

Schema-only rehearsal `1c85ebd2eadf4da2bd7decd4d6a45147` passed exit 0. The
internal/tmpfs PostgreSQL system `7712798462246199342` had 34 tables and the
same 46 `django_migrations` records. The other 33 tables were empty. Django
plan was empty. Live was off. No migrations ran. Development history matched
before/after. The disposable database, containers and network were removed.
Two earlier probe attempts were cleaned after local SQL/PowerShell receipt
errors. Final sanitized evidence is Git-ignored under
`.local_backups/HT-AI-MVP-LIVE-PREFLIGHT/`.

No provider request, SMTP, evaluation batch, scheduler or purge ran. `.env`
was unchanged. SMTP exposure remains unresolved. Current tracked changes
are documentation only. Next step is explicit Owner confirmation of API
billing, privately configured key, the two requests and budget. Before live,
verify the one-shot binding on a fresh isolate with synthetic records, then
record statuses/usage and prove live stays off at the end.

## HT-AI-MVP Task estimated hours development rollout — 2026-11-21

**HT-AI-MVP — TASK SCHEMA ROLLOUT COMPLETE — PENDING CONTROLLED LIVE TEST APPROVAL.**
Owner authorized only `tasks.0007_task_estimated_hours`. Fresh preflight verified
`hustlytasker_db`, PostgreSQL 16.14, SQL system ID `7671936116369391654`, container
`49ef93152944` (`hustlytasker_postgres`), mounted volume `docker_postgres_data` and
loopback `127.0.0.1:5432`. There were 45 applied migrations through `ai.0003`,
34 tables, 5 Tasks and no estimate column. There were no competing sessions.
The targeted and complete plans each contained only Task 0007. Previously
applied AI migration checksums matched the prior rollout receipts.

The fresh ACL-restricted custom archive is at
`D:\da\HustlyTaskerBackups\HT-AI-MVP-TASK-SCHEMA\20261121T083213Z_dc0e5259acc14355b5839f727ae4b79d\hustlytasker_development_20261121T083213Z.dump`.
It contains 170,024 bytes, SHA-256
`B4C9E091F351BA4B7D07F4FF0E91C98F11BCD659562568A5C92C0BEEF52A669F`.
Archive listing, full read and actual restore exited 0. The restore used a
temporary PostgreSQL 16.14 on internal Docker networking and tmpfs, system ID
`7710539762299641902`, with no workspace `.env` or published port. Restore
matched legacy data and logical schema. PostgreSQL verified 25 equivalent
enum-array cast representations and a dropped attribute slot in the source
content-type table explained its differing physical column numbers. Rehearsal
applied only Task 0007, passed read-only smoke and preserved five NULL estimates.

Normal targeted Django migration on development exited 0. History went 45 → 46
and the complete plan is empty. Schema matched rehearsal: `numeric(6,2)` nullable
with no default, and validated `task_estimated_hours_range` allowing NULL or
0.01–1000.00. Constraints 207 → 208. All 169 indexes remain valid and unchanged.
No backfill or business row changes. All 34 tables' legacy data matched, with
the expected history entry and migration sequence advancement. Fingerprint
`56d6b456b715fb4b98c199cfa8ac77caeafb165d7869a70d6084f1571733550c`.
Task 5, assignment 5, deliverable 3, Review 0, Invitation 3, Notification 12
and AuditLog 51 are unchanged, including the underlying Trash metadata. All
five legacy Tasks have NULL hours.

Django checks, model-drift and migration consistency checks passed read-only.
Development and rehearsal each passed 45 in-process GET/OPTIONS checks in a
PostgreSQL READ ONLY transaction. They included list/detail of four visible
legacy Tasks, three cross-tenant denials, Invitation V2, Trash, Analytics,
Deliverables with nested Review fields, and AI routes with generation off.
No auth sessions, proposals or business rows were created by smoke.

Broad isolated regression `e357fb557ed54931a0e492c56d21348a` discovered 823 cases
with Python/launcher exit 0. Redirected stderr did not retain Django's final
summary, so no skip count is asserted. Focused run
`b451e2fbabbb4c08a3ff950490c74359` passed 47/47 with no skips and exit 0. Both
used 46 isolated migrations. Test and rehearsal containers and networks were
removed with ownership verification. Backup hash still matches. Evidence is
Git-ignored under `.local_backups/HT-AI-MVP-TASK-SCHEMA/` and the two test run
directories. This rollout changed documentation only, with existing source
changes preserved at Git HEAD `60a8f65`.

PostgreSQL is running. Ports 8000 and 5173 had no listeners before or after.
AI live and Trash purge remain off, no local OpenAI key is present and no
scheduler, SMTP or provider operation ran. SMTP exposure remains outstanding.
Next gate is Owner approval of the two synthetic requests, data policy and
budget, then private key configuration and local startup with official scripts.

## Historical HT-AI-MVP estimated hours implementation — 2026-11-21

**HT-AI-MVP — ESTIMATED HOURS IMPLEMENTED — PENDING DEVELOPMENT MIGRATION APPROVAL.**

The Owner approved the schema implementation. Development rollout and real
provider use require separate authorization. Read-only Django preflight on
`hustlytasker_db`, PostgreSQL 16.14, system ID `7671936116369391654`, verified
45 applied migrations, 5 Tasks and no `estimated_hours` column. AI migrations
0002 and 0003 are already recorded. The complete and targeted plans both
show exactly `tasks.0007_task_estimated_hours`, depending on `tasks.0006_soft_delete`.
Collected SQL adds only a nullable `numeric(6,2)` column and a range CHECK.
No migration ran against development.

The Generator preview sends the edited hours as an exact decimal string or
null. JSON numbers from older clients are decoded exactly. Confirmation
validates before writing, calls the existing Task service inside the transaction
and includes canonical hours in the scoped replay digest. Older matching
confirmation receipts still recover their Task IDs, subject to input validation.
Task list/detail return a fixed decimal string or null. The receipt and Task
Detail show the stored value via the scoped read API. The manual write contract
and Task workflow remain unchanged.

Focused backend 47/47 PASS with 46 isolated migration records, Python and
launcher exit 0. Chromium 3/3 PASS with fake transport. The UI test changes
the proposed 2 hours to 3.25, verifies Task list/detail and reload, rejects
overprecision and exercises rejection and advisory feedback. Axe and responsive
checks passed for four viewports. Frontend unit/contract 1,305/1,305, typecheck,
Biome and build passed. A focused readiness run passed 7/7. The initial full
run exposed two historical Trash migration tests that mistakenly selected the
latest Task leaf. They now pin the exact Trash targets before restoring the
current graph in test cleanup. Focused Trash migration tests passed 2/2.
Final full isolated regression passed 1,202/1,202 in 416.369 seconds, Python
and launcher exit 0, run `adab384caccd4090b676dc72518783d0`. Django checks,
model drift checks and all 46 isolated migration records passed. Browser,
full and focused test databases and owned Docker resources were cleaned up.
The final development inventory still showed 45 migrations, 5 Tasks and no
estimate column. The original SMTP exposure remains an outstanding risk.
No live call, SMTP operation, purge, or scheduler change.

Changed source: `backend/apps/tasks/{models,estimates,serializers,services}.py`,
`backend/apps/ai/{api,durable_services,live_generator,live_runtime,validation}.py`,
the new Task 0007 migration, `frontend/src/pages/{task-generator,tasks}.tsx`,
the estimated-hours frontend helper and `frontend/src/services/api/{ai,work-management}.ts`.
Regression changes cover the Task API and migration, live Generator and
readiness, the historical Trash migration, the frontend decimal contract and
the `ai-mvp` browser suite.

The Owner rollout gate is separate from implementation approval. Re-identify
development, take a fresh backup and rehearse an isolated restore. Validate
the exact plan immediately before running Django with target
`tasks 0007_task_estimated_hours`. Keep live disabled until separate provider,
synthetic data and budget approval.

## Historical HT-AI-MVP estimate gap and final readiness — 2026-11-21

**ESTIMATE PERSISTENCE BLOCKED — TASK SCHEMA GAP.** Read-only PostgreSQL
inventory on the verified development system ID `7671936116369391654` found
45 migration records, both AI migrations applied, 5 Tasks and no proposals.
The Task table, current Django model and manual creation contract have no
estimate-hours field. The UI shows advisory hours and sends them in the
confirmation payload. Backend validates and removes them before `create_task`.
See [schema proposal and controlled live smoke](AI_MVP.md). The proposed
decimal field and migration have not been created. SMTP remains an outstanding
risk, live AI is off and the currently loaded local configuration has no key.

The two persistence tests require the proposed schema and an editable field.
The new backend test verifies that invalid hours leave Task, AuditLog and
confirmation receipt unchanged and that explicit null can confirm. The browser
test now asserts estimates travel in the confirmation payload and verifies
terminal rejection after reload. Runtime implementation and migrations were
left unchanged. This checkpoint touched `test_live_generator.py`,
`frontend/e2e/ai-mvp.spec.ts`, `AI_MVP.md`, `PROGRESS.md` and this handover.

- Isolated `apps.ai`/`apps.tasks` regression 713/713 PASS (exit 0, run
  `360004fa80c04889aaca2ac93cd9ea82`). The new test ran separately 1/1 PASS
  (exit 0, run `7804220c280d4845abf9620329fce5f4`). Both complete isolated
  migration chains had 45 records. Django/graph/drift and resource cleanup passed.
- Frontend unit/contract 1,302/1,302 PASS. Typecheck, Biome and build exited 0.
  Vite reported its existing bundle size advisory.
- Isolated Chromium 3/3 PASS with fake transport (run
  `4e69389a80764cbead51f5bd138ec956`). It verified Task confirmation/reload,
  terminal reject/reload and grounded advisory analysis. Keyboard/focus,
  responsive 375/768/1440 and landscape, and scoped axe checks passed.
  Playwright, isolated backend and launcher exited 0 and cleanup was verified.
- Offline evaluation harness tests 3/3 PASS. Both synthetic requests fit the
  proposed local encoder bound. No data file from the Owner or real evaluation
  outputs were supplied. MAE remains unavailable outside eligible paired cases.

Next gate: Owner reviews the nullable estimate design and separately approves
two synthetic live requests, data policy and cost if desired. The documentation
contains a two-request cap and USD 0.02 proposed local budget. No development
writes, SMTP operations, Trash scheduling or actual provider calls occurred.

## HT-AI-MVP development rollout completed — 2026-11-21

**HT-AI-MVP — DEVELOPMENT MIGRATION COMPLETE — PENDING LIVE PROVIDER ACCEPTANCE.**
Owner deferred remediation of the outstanding SMTP exposure risk for this
rollout. Credential validity and revocation remain unverified. See
[Known Security Risks](AI_MVP.md#known-security-risks). The rollout left `.env`
untouched and performed no SMTP operations or actual OpenAI calls. The local
live AI and purge flags were checked off. The Trash scheduler was not started.

Development was stopped at intake. The same `hustlytasker_postgres` container
(`49ef93152944`), volume `docker_postgres_data`, bind `127.0.0.1:5432`, database
`hustlytasker_db`, PostgreSQL 16.14 and SQL system ID `7671936116369391654`
were verified. PostgreSQL is running and the web backend was left stopped.
No other sessions were present at the final preflight. The complete Django
plan and the targeted plan both contained `ai.0002_dispatch_governance` then
`ai.0003_proposal_rejection`. The normal targeted Django migrate exited 0.

The protected 147,092-byte custom archive is at
`D:\da\HustlyTaskerBackups\HT-AI-MVP-ROLLOUT\20261121T074222Z_a3ccafba875a41749408621499be46b4\hustlytasker_development_20261121T074222Z.dump`.
SHA-256 `D1FC6603EB39EB2D90913F6890A6D0C66C8986CB4EA557018CE73E82A4A611E8`.
Archive list, full decoding and actual isolated restore each exited 0. The
rehearsal database `ht_ai_a3ccafba875a41749408621499be46b4` had system ID
`7710526913799958574` on a private Docker network with tmpfs and no published
ports. Restore preserved the logical schema and legacy data. Comparison
accounted for a verified dropped-attribute slot in `django_content_type` and
the equivalent enum-array cast spellings PostgreSQL re-deparses on restore.
Rehearsal applied the same two targets and matched the development catalog
delta. Its owned container and network were removed and the archive retained.

Development tables 31 → 34 and migration history 43 → 45. The three new
governance tables are empty. `AiProposal` and `AiOperation` remain empty.
The two proposal CHECKs match the rehearsal, all 207 constraints are valid
and all 169 indexes are valid/ready. Django checks and migration consistency
passed. Existing rows are unchanged: 5 Users, 3 Sessions, 2 Profiles, 3
Workspaces, 5 Tasks, 5 assignments, 3 Deliverables, 0 Reviews, 3 Invitations,
12 Notifications and 51 AuditLogs. Only 2 migration records, 3 content types
and their 12 default permissions were added. Legacy fingerprint before/after:
`a2e947961b52802c9c165d2e04fb91bed7a24e4f3f1677bfb9a9b8cf2aa2377d`.

Separate isolated regression `5663ee9c063840baad331d02dd1c064f` passed
817/817 with Python and launcher exits 0, no skips, and owned cleanup. It
covered the fake AI paths, populated legacy migration tests, Task, Review,
Trash, Invitation V2 and invitation Notifications. Evidence is Git-ignored
under `.local_backups/HT-AI-MVP-ROLLOUT/`. Existing source changes and Git
HEAD `60a8f65` were preserved. This rollout modified documentation only.

Next gate is separate Owner authorization of live provider, budget and data
policy. `estimated_hours` is still draft-only and its persistence requirement
needs resolution before final AI acceptance. Paid evaluation remains pending.

## Historical HT-AI-MVP rollout stop — 2026-11-21

**ROLLOUT BLOCKED — DEVELOPMENT PRESERVED.** Owner conditionally approved
only `ai.0002_dispatch_governance` followed by `ai.0003_proposal_rejection`.
The SMTP credential gate is unresolved. `.env.example:36` contains a blank
`DJANGO_SMTP_PASSWORD` in the working tree. Commit `2c421f1` introduced a
value matching an app-password pattern and `HEAD` still contains it. The
check reported only the path, line, commit and presence. Validity and
revocation have not been verified. Owner must confirm the value was synthetic
or revoke and rotate it if genuine. The task did not open `.env`, contact
SMTP, change credentials or rewrite history.

Git is `main` at `60a8f65` with the previously dirty AI MVP working tree
preserved. Docker metadata matched the historical development container
`49ef93152944` (`hustlytasker_postgres`, Compose service `postgres`), volume
`docker_postgres_data`, and mapping `127.0.0.1:5432`. The container is exited.
The task did not start it. Live PostgreSQL version, SQL identity, migration
history, schema, row counts and planner output have not been rechecked. The
43 applied migration records and 16.14 version are historical evidence only.

Static migration review confirmed `ai.0001` → `ai.0002` → `ai.0003`.
`0002` creates dispatch, budget-bucket and reservation tables. `0003` replaces
two proposal CHECKs, retains the legacy AVAILABLE and CONFIRMED predicates,
and adds REJECTED. The source has no backfill. Each migration is atomic on
PostgreSQL. A failure in `0003` can leave `0002` applied and must be recorded
without automatic reversal. `estimated_hours` is dropped before Task creation.
No fresh backup, rehearsal, SQL apply, suite run or provider call was made.

Resume after the SMTP gate is cleared. Re-identify the existing PostgreSQL
instance, take a read-only baseline and require an exact two-migration plan.
Create a fresh protected custom archive outside the repository, restore it in
isolation and verify all legacy data. Standard Django post-migrate signals may
append the three new model content types and their default permissions. Compare
the exact added identities and unchanged legacy rows during rehearsal. Run
targeted AI, Invitation V2, Task, Review and Trash regression before rollout.
Apply only the approved AI chain after all gates pass. Live activation, paid
evaluation and Trash purge/scheduler remain outside the approval.

## Historical HT-AI-MVP implementation verification — 2026-11-21

**HT-AI-MVP — IMPLEMENTATION COMPLETE — PENDING OWNER LIVE PROVIDER / MIGRATION APPROVAL.**

Start from Git `main` at `60a8f65` (clean at intake). Smart Task Generator and Feedback Analyzer already had
fixture APIs and React flows. This slice adds the live Responses API transport
and explicit runtime gate, activates shared dispatch governance only in live
mode and adds rejection for durable flat drafts. See [AI_MVP](AI_MVP.md).

The development container was found stopped and left stopped. Its SQL inventory
was not re-queried. Historical development evidence below records 43 migrations
with `ai.0002` unapplied. The live path requires
`ai.0002` and new `ai.0003_proposal_rejection`, a backend API key and explicit
live enablement. No live provider charge or development migration is authorized
in this task. Trash soft-delete/restore manual acceptance is Owner-reported.

Working changes cover `backend/apps/ai`, AI configuration in `backend/config`,
the existing frontend AI screens and API client, `.env.example`, `scripts/`
and the affected documentation. The environment template now leaves the SMTP
password blank. If the value previously tracked there was genuine, revoke it
and update private configuration separately. The existing `.env` was untouched.

### Verification in this checkpoint

- Full isolated PostgreSQL backend suite passed 1,195/1,195 (exit 0,
  run `5dd4b89522c8488782aa26d5ecade5fa`). History had 45 migrations including
  `ai.0002`/`ai.0003`. `pip check`, Django checks and migration drift checks
  passed. After a decimal formatting fix, the provider/governance suite passed
  28/28 (exit 0). The populated 0002→0003 migration verification passed.
- Frontend unit/contract suite passed 1,302/1,302 across 38 files (exit 0).
  Typecheck, Biome and production build passed. Vite emitted a bundle size
  advisory. Backend harness unit tests passed 19/19 and PowerShell launcher
  tests passed 16/16.
- Isolated Playwright passed 2/2 after allowing the UUID idempotency header on
  the exact task-scoped Analyzer POST route. The initial run exposed this
  client-side failure before Django received the request. The final run
  `f44c9a9db6d047de932532c37fdcd387` used a fake outbound transport, real Django
  and PostgreSQL, and verified focus, keyboard, preview and saved state at
  widths 375/768/1440 and 812 landscape. Axe found no violations under the
  selected WCAG tags. Playwright, isolated backend and launcher exited 0.
  Cleanup of the owned isolated database, containers and networks completed.
  Eight screenshots are Git-ignored under `.local_backups/HT-AI-MVP/screenshots/`.
- Offline evaluation tests passed 3/3 (exit 0). The two Owner-prepared 50-case
  datasets were not found in the accessible project or attachments. No live
  model calls, evaluation scores or measured cost/latency are available.

### Safe continuation

Wait for Owner authorization of the exact development migration sequence.
First re-identify the database, create a fresh protected backup and rehearse the
two migrations in isolation. Live use separately needs an approved provider
project, data policy and cost cap. Store `OPENAI_API_KEY` in the ignored local
file used by the launcher and enable live mode only after both gates. Test a
bounded synthetic case per feature before accepting real data or running the
Owner datasets. See [AI_MVP](AI_MVP.md). Trash purge and scheduler remain off.

## Current rollout — 2026-11-20 — HT-TRASH-V1

**HT-TRASH-V1 — DEVELOPMENT MIGRATION COMPLETE — PENDING OWNER MANUAL ACCEPTANCE.**
Owner conditionally authorized exactly workspace.0006_soft_delete then
tasks.0006_soft_delete. Both actually applied after fresh identity/planner/source/
backup/restore/writer gates. PURGE EXECUTION AND SCHEDULER REGISTRATION/ENABLEMENT
REMAIN FORBIDDEN. Do not start another task or follow a generic migrate suggestion.
See [rollout evidence and manual checklist](TRASH_V1_ROLLOUT.md) and
[retention/FK design](TRASH_V1_DESIGN.md). Prior implementation evidence below is historical.

### Fresh baseline and migration result

Docker29.8.2/PostgreSQL16.14; same hustlytasker_postgres container
49ef9315294450710e2c71eefb1559993c821aff94531e79541d9811534ebbbe,
docker_postgres_data volume,127.0.0.1:5432,hustlytasker_db,config.settings development.
Database system ID7671936116369391654 verified before/after each stage. Approximately
140GBfree disk vs10.9MB database; dump/restore tools also16.14.

Read-only baseline31tables/41migrations, both candidates absent/no Trash columns.
Exact workspace plan contained one candidate; tasks plan contained workspace0006
then tasks0006 only. No destructive/data/backfill operation, new table, default or
AI dependency. Source hashes checked before every apply; standard Django migrate
was called with one exact app/migration target each time, never fake/unscoped.

Actual development application times:

- workspace.0006_soft_delete:2026-11-20 10:47:47.315037UTC (17:47:47 Vietnam),native0.
- tasks.0006_soft_delete:2026-11-20 10:48:00.223314UTC (17:48:00 Vietnam),native0.

Final31tables/43migrations. Only these two history rows were added; every original
history row remains exact. ai.0002_dispatch_governance is UNAPPLIED and governance
tables remain absent. The one pending-AI Django startup warning is expected;
DO NOT execute its generic migrate recommendation.

Nine new nullable/no-default columns: deleted_at/deleted_by_id/purge_after on
Profile/Workspace/Task. All pre-existing records have all three NULL. Three CHECKs,
three validated deferred User FKs, three partial due indexes and three FK indexes
are valid/ready; old schema/index/constraint definitions remain exact on development.
Django SET_NULL is ORM deletion policy; actual PostgreSQL FK is deferred NO ACTION.
No original object was placed in Trash. Archive/status/membership flags unchanged.

| Data | Before | After startup/GET verification |
|---|---:|---:|
| Users / Sessions |5 /3|5 /3|
| Profiles / ProfileMemberships |2 /3|2 /3|
| Workspaces / WorkspaceMembers |3 /3|3 /3|
| Tasks / TaskAssignments |5 /5|5 /5|
| Deliverables / Reviews / Comments |3 /0 /1|3 /0 /1|
| Invitations / Notifications / AuditLogs |3 /12 /48|3 /12 /48|
| Security tokens / AI proposals / AI operations |1 /0 /0|1 /0 /0|
| Invitation directory events / email attempts |4 /1|4 /1|
| Content types / auth permissions |27 /108|27 /108|

Every original table row hash matches, including Task fields/financial values,
Review schema, Invitation identity/delivery, notifications and audit history. There
are0actual Review rows; synthetic historical Review protection is test evidence,
not a claimed nonempty development Review migration. All original sequences stay
exact except the expected+2 migration sequence. Aggregate original-row SHA256,
before=after across31tables:
`130EE97AF4E63A2D6CD9AE6A4F73A48C84FBFBE5E68205E3BF4B30C699D06CA5`.
Projection excludes only the new Trash fields; two new migration rows are accounted
for separately. No PII/session/token/password values were logged.

### New retained backup and actual rehearsal

Outside-repository custom archive,141777bytes, ACL restricted to Owner/SYSTEM/Admins:
`D:/da/HustlyTaskerBackups/HT-TRASH-V1-ROLLOUT/20261120T104345Z_9cc7157fd3764eed96955ab59a60fad5/hustlytasker_development_20261120T104345Z.dump`

SHA256 `45EA1FDD1F7736502D21279EF93A6D1C0F5226A0A60D62B4748D8D75FE4A5F37`.
Custom signature, dump exit, pg_restore--list, full archive read and actual restore
all PASS0. Rehash before each development apply and at final verification matches;
backup is retained, not overwritten/uploaded/deleted. Older backups untouched.

Rehearsal DB ht_trash_9cc7157fd3764eed96955ab59a60fad5 used a distinct cluster,
internal labelled network,tmpfs,no named volume/no published port; backup readonly,
backend/scripts/gate readonly, no Owner.env mounted. Restored41migration history,
all row hashes and logical schema preserved; exact two targets produced43 records,
expected schema/NULL defaults/constraints/indexes and no AI0002. Tools/PG/network
resources were ownership-checked and removed; final run-label queries found0.

pg_restore changed deparsed representation of19old enum-array CHECK expressions.
Every variation was verified as the same literal array after varchar/text casts
by PostgreSQL READ ONLY equality, with the rest of each boolean expression exact.
No development constraint was normalized/edited. An initial simplistic string
comparison could not recognize the cast/parenthesis form; stronger proofs are in
restored-check-equivalence-verified.json, while the earlier diagnostic is retained.
No actual dump/restore/migration failure occurred. An initial direct PowerShell
helper import was execution-policy blocked; corrected explicit process-only
ExecutionPolicy Bypass (official launcher convention) completed safe validation.
Neither invalid initial output was treated as proof of success.

### Startup and checks actually run in this rollout

Initial8000/5173 listeners absent; fresh writer gate stopped0processes and verified
8000free. PostgreSQL/other Python/Node were not stopped. Official hidden backend
launcher29320 and Vite launcher35128 now serve loopback8000/5173; Vite was newly
started because none existed, without npm ci. HTTP smoke verified the unique new
backend listener and a run marker in its log. Reuse these services, do not start
another server on the same ports.

- Fresh isolated PostgreSQL Trash/security/migration tests59/59 PASS11.389s;
  actual Python0/launcher0,43test migration records,AI0002 absent. Run
  ce5f5325074c425a967a2ddbb8506582 owned DB/resources cleaned. Purge/restore race/
  rollback/retention cases ran only on synthetic disposable test data.
- Django check, makemigrations--check--dry-run, exact target plans and current
  graph/history/schema consistency PASS0 on development with read-only checks.
  Remaining leaf plan is only deliberately pending AI0002, not an error to fix.
-27actual HTTP GET checks directDjango and Viteproxy PASS0: health/CSRF, anonymous
  auth/tenant/Trash boundaries and expected method restrictions; no mutation.
-46existing-Owner handler GET projections PASS0 in one REPEATABLE READ READ ONLY
  transaction: current Profile/Workspace/Task can_delete, nested Deliverable/Review,
  Comment, InvitationV2, Notification, Trash and4Analytics GETs. Full original data/
  schema fingerprints before/after match. These use force_authenticate; no password
  login, new Session or actual HTTP-session authentication claim. Positive candidate
  directory GET is intentionally skipped because it records quota events.
- Final post-startup read-only gate/fingerprint checks PASS0, backup rehash PASS,
  purge processes0/registered purge tasks0, disabled XML remains unregistered.

Full1168backend/frontend1295/browser44 below are implementation-checkpoint results,
not rerun during this rollout; runtime source has not changed. No real email,
paid/live AI, development fixture, soft-delete/restore/purge smoke, production
operation, automatic rollback or restore-over-development occurred.

### Source preservation, purge controls and Owner continuation

Fresh source baseline861files:0missing,0runtime changes; all35migration files
(including both now-applied candidates and still-unapplied AI0002) retain hashes.
Git remains main at31f0af932a9ffaf3e578115d63faa4a776e75175. Only related documentation
changed/new rollout record; all pre-existing dirty/untracked work is preserved.
No commit/push/reset/revert/clean. Local.env was loaded privately through the
existing loader, never edited; required names present, actual purgeflagFalse.

No purge command was run on development or the restored real-data rehearsal.
No scheduler was registered, enabled or executed. Actual final Windows queries
found0purge processes/0matching tasks. XML Settings.Enabled=false; an enabled
trigger inside an unregistered disabled export does not schedule execution.
TRASH_PURGE_ENABLED remainsFalse; manual permanent delete stays disabled.

Evidence is Git-ignored at `.local_backups/HT-TRASH-V1-ROLLOUT/`: baseline snapshots,
backup/process/restore receipts, staged apply/post reports, readonly-smoke JSON,
http-smoke-result.json, final-state.json, final-data-fingerprint.json and
final-source-preservation.json. No secrets or raw response bodies are in reports.

No rollout blocker remains. Open http://127.0.0.1:5173 and Ctrl+F5, then use Owner-
chosen TEST Task/Workspace/Profile for manual soft-delete/Trash/restore acceptance.
Verify hidden active rows, retained child data/independent deletion/revoked rights,
parent-first restore and720-hour deadline. Such manual data changes are real
development data and remain Owner-controlled. Do NOT test permanent deletion or
run purge in this first acceptance. Keep scheduler disabled. No further feature,
migration or public deployment is authorized by this handover.

## Historical implementation checkpoint — 2026-11-20 — HT-TRASH-V1

**HT-TRASH-V1 — IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION AND PURGE APPROVAL.**
Stop at OWNER REVIEW GATE. No development migration, real-data purge or scheduler
enablement is authorized. Latest resume attachment7a79508c governs this checkpoint;
it permits AI0002 only in disposable tests if needed, never on development.
Owner approved conditional V1 retention without a financial ledger. Read the
[design and FK impact matrix](TRASH_V1_DESIGN.md) before preparing any rollout.

### Recovery and completed behavior

The existing partial implementation was audited and completed, not rebuilt.
Profile/Workspace/Task now have nullable deleted_at, deleted_by and purge_after,
with exact30day CHECKs and partial due indexes. Archive and Task status stay
separate. Deleting a parent makes descendants unavailable through central live
scopes; only explicit deletions are stamped/listed. Restore clears the target's
own metadata within30days, requires an available parent and never reactivates
memberships/assignments or independently deleted children. No status cascade.

Trash API is authenticated SessionAuthentication + CSRF:

- `GET /api/v1/trash/`: object_type/search/profile_id/page, fixed20/page.
- `POST /api/v1/trash/{task|workspace|profile}/{uuid}/{delete|restore|purge}/`.
- Delete/restore accept strict empty JSON; purge requires literal confirm:true,
  plus exact confirmation_name for Profile/Workspace. Delete200; restore/purge204.
- Profile delete/restore: current Profile Owner. Workspace: current Profile
  Owner/Admin. Task: those managers or effective Workspace ADMIN. Manual purge:
  Profile Owner only. All mutations revalidate current scope/role under locks.
- Ordinary DTOs add read-only can_delete. Profile/Workspace mutation serializers
  now pass request context, matching current GET capabilities after creation.

Before physical purge, plan the exact aggregate and FK closure. ANY Review,
completed/financial history, pending or retained Invitation metadata (at least12
calendar months), pending email attempt, unresolved AI references, unknown/outside
FKs and separately deleted children whose deadlines have not elapsed block purge.
Blocked rows remain retained with reasons and may be retried;30days is eligibility,
not unconditional deletion. AuditLog is preserved and receives metadata-only atomic
events. Explicit scoped deletion plus immediate FK checks rolls back on failure;
no forced CASCADE, User deletion, global quota cleanup or financial ledger.
Operational analytics omit effectively deleted Tasks; authorized retained financial
approval totals remain, without deleted Task details or cross-tenant grants.

React provides global /trash near the sidebar end, reachable after deleting the
last Profile; type filters, bounded search, pagination, deleter/deadline/impact,
restore and conditional purge dialogs. Confirmed mutations cancel/reset private
cache; revoked/expired scope fails closed. C1 search validation, page reset after
row removal, native-dialog focus/Escape and persistent-heading focus are tested.
UI UX Pro Max was applied via actual focused UX/React searches, shared teal/neutral
tokens and existing components. No new UI dependency or design-system replacement.

Management command purge_trash defaults to dry-run. Execution requires the Python
setting TRASH_PURGE_ENABLED (defaultfalse), loaded from DJANGO_TRASH_PURGE_ENABLED.
The loader clears inherited purge flags. Command emits sanitized counters/blocker
codes, safe concurrent no-op counts and nonzero unexpected failures. Blocked old
rows do not starve later eligible rows. scripts/purge-trash.ps1 is the later local
wrapper; it was NOT run on development. export-trash-purge-schedule.ps1 exported
only disabled XML (daily03:00 local, StartWhenAvailable, IgnoreNew). No job was
registered/enabled/executed. Machine off/logged out cannot provide continuous purge.

### Actual final verification in this resume

| Check | Actual result | Process evidence |
|---|---|---|
| Focused Trash/migrations/access |59/59 PASS,11.085s|Python0/launcher0,43 migrations,AI0002 absent|
| Corrected API/RBAC/Trash contracts |141/141 PASS,19.911s|Python0/launcher0,43 migrations,AI0002 absent|
| Full isolated PostgreSQL |1168/1168 PASS,448.046s;0fail/error/skip|Python0/launcher0,44 migrations including test-onlyAI0002|
| Harness / PowerShell launcher guards |19/19 and16/16 PASS|native0|
| Full frontend |1295/1295 PASS,38files|npm0|
| Focused frontend Trash / Members |59/59 and37/37 PASS|subsets of frontend suite,exit0|
| TypeScript / Biome / production build |PASS|all exit0,final post-spec checks included|
| Real isolated browser,8suites |44/44 unique cases PASS|Playwright/launcher/backend0;owned cleanup|
| Source/migration preservation and whitespace |PASS|834baseline files,0missing;33old migrations unchanged;diffcheck0|

Browser counts: Trash7 (final51.1s), Task/Start7, Collaboration7, Workspace Members4
(final44.5s), Organization Members4, InvitationV2 7, Task Stability4, Reassignment/
Analytics4. Trash was repeated after final code; its7cases are counted once.
Four sizes375×812/768×1024/1440×900/812×375 verify no overflow and axe0, keyboard/
focus and native confirmations. Root inspected actual375/1440 Trash PNGs. Synthetic
fixture setup is separate from business actions performed through React. These
are automated isolated results, not manual Owner/development website acceptance.

Pip check, Django check, makemigrations--check--dry-run and actual full migration
chain/history consistency passed in the isolated runners. Full run:
f271462fa432479ca4bc5c3166caee1b; corrected contracts4db5ada7fd8043eab6144066603279b6;
final Trash955b607b33c645b28daa9990d459586f; final Workspace5bd0f12ebe2b4589bbb6643f39ae9bf1.
Raw stdout/stderr/process and child-exit receipts remain Git-ignored under
`.local_backups/HT-TRASH-V1/`, including resume-final-full-BackendFull-* and
resume-final-browser-*. Containers/networks/databases were ownership-checked and
removed; final labeled-container/network queries returned0resources. PostgreSQL
137 in Docker die receipts is intentional disposable-container cleanup, not the
Python test exit. No test/rehearsal database was development.

Intermediate failures are retained, not hidden: CLI flag string-splat exit2;
stale precomputed migration plan caught before business tests (AI0002 only in
an authorized disposable DB);54focused with1TEMP-FK fixture error; initial full
1167/17failures including missing additive fieldsets and actual serializer context
bug; TypeScript tuple error and outdated frontend/sidebar expectations. Corrected
141/full1168 and frontend1295 supersede them. Initial Trash browser1failed/6not-run
used a wrong page=1 listener. Initial Workspace1failed/3not-run used the obsolete
pre-V2 email-create UI. Its fixture/spec now seeds an explicit pre-cutover legacy
invitation; registration/acceptance and Workspace grant/update/revoke still use
real UI and all security assertions remain. No Invitation runtime policy changed.
The Members unit test settles the existing initial300ms debounce before paging;
the underlying initial-debounce timing behavior is an out-of-scope observation.

### Development/source preservation and exact continuation

Fresh read-only identity/history/schema checks at09:50 and10:10:07UTC confirm
PostgreSQL16.14, hustlytasker_db, the same hustlytasker_postgres container,
docker_postgres_data volume and127.0.0.1:5432:41migrations; workspace0006/tasks0006
and ai.0002 UNAPPLIED;0Trash columns. Final transaction_read_only=on receipt:
`.local_backups/HT-TRASH-V1/resume-final-development-readonly-state.json`.
No fresh row-count/fingerprint snapshot is claimed; the inventory below is historical.
No development data/schema mutation, fixture, purge, backup change, .env read/edit,
SMTP/provider call, scheduler enable, commit/push/reset/clean or deployment occurred.
Do not start the new Trash-aware persistent backend before approved migration.

Git remains main at31f0af932a9ffaf3e578115d63faa4a776e75175. All834baseline files remain;
33pre-existing migrations (including applied V2 and unapplied AI0002) retain hashes.
No dependency, AI app, User schema or SRS/HLD Word change. Earlier dirty Task/
Analytics/Invitation/frontend work is preserved. Task delta:52existing files plus
27new files; exact paths are in resume-final-source-audit.json/resume-source-review.json.
Main groups: common/deletion.py; new apps/trash; workspace/tasks models/access/
serializers/services and capability response tests; deletion-aware analytics/
Invitation/Notification gates; React Trash/navigation/actions/cache; isolated
harness/fixtures and disabled scheduler scripts;13affected documentation files.

Only new migrations are workspace.0006_soft_delete and tasks.0006_soft_delete;
tasks0006 depends on workspace0006. Both were exercised on isolated PostgreSQL,
including historical-null preservation, constraints/indexes and reversibility.
No new migration belongs to apps/trash itself. Do not apply AI0002 or a general
unscoped migrate during a future rollout. Build retains its676.15kB chunk advisory.

No implementation blocker remains. Development migration, real-data purge,
scheduler activation and manual Owner UI acceptance are separate PENDING gates.
Next safe step is Owner source/design review, then a separately authorized scoped
backup/restore-rehearsal/migration rollout for these two migrations. Approve purge
policy/execution and scheduling separately; keep disabled until then. After rollout,
manual UI acceptance can verify soft-delete/restore, independent child deletion,
revocation, history holds and financial totals using Owner-chosen development data.
Do not start another feature/task, purge records or deploy automatically.

## Current verified rollout — 2026-11-13 — HT-ORG-INVITATION-V2

**DEVELOPMENT ROLLOUT COMPLETE — PENDING OWNER MANUAL ACCEPTANCE.**
Owner attachment7575b212 authorized exactly workspace0005 and notifications0004
after fresh identity/planner/backup/restore/security/writer gates. Both targets
actually applied: workspace.0005_account_invitations at11:44:56UTC, then
notifications.0004_invitation_context at11:44:58UTC (18:44:56/58 Vietnam), native
launcher/guard exits0. No general migrate, fake/manual history, AI migration,
automatic reverse/restore, business fixtures, real email or production deployment.
Stop at OWNER MANUAL ACCEPTANCE; no adjacent feature/rollout is authorized.

### Fresh development identity, history and preservation

PostgreSQL16.14; Docker29.8.2; same hustlytasker_postgres container
49ef9315294450710e2c71eefb1559993c821aff94531e79541d9811534ebbbe;
docker_postgres_data volume,127.0.0.1:5432,hustlytasker_db,config.settings
development. Initial29tables/39migrations → final31tables/41migrations.
workspace0005 and notifications0004 APPLIED; tasks0005 remains APPLIED;
ai.0002_dispatch_governance remains UNAPPLIED and governance tables are absent.
The new backend's one-pending-AI startup warning is expected. Do not follow its
generic unscoped migrate recommendation.

| Existing data | Before | After |
|---|---:|---:|
| Users / Sessions |5 /2|5 /2|
| Profiles / ProfileMemberships |2 /3|2 /3|
| Workspaces / WorkspaceMembers |3 /3|3 /3|
| Tasks / TaskAssignments |5 /5|5 /5|
| Deliverables / Reviews / Comments |3 /0 /1|3 /0 /1|
| Invitations / Notifications / AuditLogs |2 /9 /42|2 /9 /42|
| AccountSecurityTokens / AiProposal / AiOperation |1 /0 /0|1 /0 /0|

All original business-table row SHA256 fingerprints match, not only counts.
Invitation projection excludes only the new acceptance_kind column; all old
rows are EMAIL_TOKEN, retaining every old field/digest/identity/expiry/status.
Both are SENT: oneACCEPTED, oneREVOKED; there are0realPENDING invitations, so
no actual pending-user acceptance was performed or claimed. Task Notification
projection excludes only new invitation_id; all oldrows haveNULL and are unchanged.
No Profile/Workspace membership/access was granted or revoked by rollout.

Only expected framework metadata changed: django_migrations+2,
django_content_type25→27,auth_permission100→108 (two new quota models/four
permissions each); every original metadata row hash remains. New
InvitationDirectoryAccess/InvitationEmailAttempt tables are empty. All constraints
validated/indexesvalid+ready; existing development column/constraint/index/sequence
metadata stays exact outside the explicitly approved delta. New FK/identity/
context/uniqueness checks were also exercised on isolated synthetic data.

### Backup and isolated restore evidence

Protected outside-repo archive, retained for Owner review:
D:/da/HustlyTaskerBackups/HT-ORG-INVITATION-V2-ROLLOUT/20261113T114057Z_0a7b46be366643fa9f3a52526991b82c/hustlytasker_development_20261113T114057Z.dump

Size132398bytes; SHA256:
`6CB6EB961DF83DA3C819CCD143A17F3C2CFC0FE32379E27216C2ECD43F05ADDC`.
ACL restricted to current Owner/SYSTEM/Administrators; customPGDMP magic,
pg_restore--list,full archive read and actual restore exits0. No upload or
backup overwrite/delete. Backup hash checked before rehearsal retry and rollout.

First isolated restore succeeded but a private verifier rejected physical
django_content_type attnum gaps (app_label3→2,model4→3) removed by pg_dump.
All other column metadata/logical order matched. Verifier now compares logical
ordinal order across clusters; same development cluster retains strict physical
checks. An earlier read-only gate also needed explicit JSONB-string decoding.
These were controlled private-verifier corrections, not product/schema/data
faults. Original failed receipts are retained; development remained untouched
until corrected backup/restore/scoped rehearsal gates passed.

Final rehearsal cluster/run665321a7ed2b4cadaefd13180017b034 differs from development,
uses internal Docker network,tmpfs storage,no ports,no development-volume mount,
read-only backup/source mounts. Restored data/history preserved, both exact targets
applied,AI0002absent,post-migration schema/model/preservation checksPASS. A separate
`ht_inv2_665321a7ed2b4cadaefd13180017b034_smoke` clone ran19/19synthetic security/API/
service groupsPASS,process0: safe directory/page20/role/tenant/CSRF,Web persistence
after fake SMTP failure,own zeroProfile inbox/notice,read independent ofaccept,
same-recordretry/3attemptcap,accept/replay/revokedmembership/currentmonth-only,
decline,synthetic pre-cutover legacytoken,DBconstraints and original-row hashes.
Four locmem messages only;0realmail/AIcalls. No browser E2E result is claimed
for this rollout. Both attempts' exact owned containers/networks/clones removed;
backup retained. Do not clean the intentional local backend/Vite services.

### Startup and fresh read-only smoke

Writer gate found0old backend processes and port8000free, so no process needed
termination. Fresh pre-apply data/planner/identity/hash gates passed; each target
was checked again immediately before its own standard Django migrate call.

New backend started via existing scripts/start-backend-dev.ps1 (hidden background
launcher PID10520), Vite via npm dev (launcherPID25832), loopback8000/5173. A unique
new backend listener and log marker were verified. No .env edit/credential reset;
existing safe loader supplied local values privately, without printing secrets.
No startup migration/fixtures or automatic login. The backend runs--noreload.

Actual new verification: Django check/makemigrations--check--dry-run PASS;
25/25HTTP GET checks directDjango+Viteproxy PASS (health/CSRF200,appropriate
anonymous boundaries403/loginGET405,includingcandidate/inbox/detail/notification).
These25checks are HTTP smoke, NOT the historical25Playwright tests. Separately,
five authenticated handler GET projections200 used an existing legitimate Owner
under PostgreSQL READ ONLY with APIRequestFactory/force_authenticate, creating
no session and proving no live-HTTP/password-login behavior. Final post-startup
fingerprints remain unchanged and quota tables remain empty.

IMPORTANT: successful authorized directoryGET intentionally writes durable quota.
It was NOT called on persistentdevelopment in a read-only rollout. Positive
directory/schema/role behavior is verified on the isolated clone; development
anonymous denial is verified over HTTP. Authenticated real-browser directory,
recipient decisions and genuine SMTP receipt remain Owner manual acceptance.
No credentials/session cookie were extracted to bypass that boundary.

### Source/docs, limitations and exact next step

Git main/HEAD31f0af932a9ffaf3e578115d63faa4a776e75175 preserved; all initial dirty
files remain. Rollout baseline833source files; runtime/models/migrations/settings
are frozen, with only rollout documentation/private ignored helpers changing.
Final audit:833baseline files retained,0runtime changes,33migration file hashes
unchanged;206relative links in16affected documents resolve,git diff--check exit0.
Evidence .local_backups/HT-ORG-INVITATION-V2-ROLLOUT/ has source/hash/process/SQL
plans,backup/restore/cleanup,fingerprint,schema,HTTP and startup receipts.
[ORG_INVITATION_V2_ROLLOUT](ORG_INVITATION_V2_ROLLOUT.md) owns detailed gates and
manual acceptance checklist. Prior1108backend/1236frontend/25browser results below
belong to implementation and were NOT rerun or relabeled as rollout tests.

REAL EMAIL DELIVERY NOT VERIFIED IN THIS ROLLOUT. SENT means transport accepted,
not inboxreceipt; on_commit is not durableoutbox,crash may require bounded explicit
retry. Production quota-history retention remains separate. No liveAI or
production readiness/deployment is claimed; reverse with ACCOUNT data may fail
and would require separate recovery approval,never automatic deletion/restore.

Owner next: openhttp://127.0.0.1:5173,hardreload,login with existing testaccounts,
chooseorganization→members→registered-account picker→role→send; login recipient,
checkownnotice/inbox,markreadthenaccept/decline;checkcurrent-month access/noTask
assignment;retryFAILED on sameID if needed;checklegacyexistinghistory. Manual
actions create real development data and may send real configured SMTP email;
Owner chooses recipient/cleanup. No automated mutation was done on development.
Servers are already running: do not launch duplicates. Do not applyAI0002 or
start another task. Stop at OWNER REVIEW/MANUAL ACCEPTANCE GATE.

## Historical implementation verification — 2026-11-13 — HT-ORG-INVITATION-V2

**IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION APPROVAL.**
Owner D01–D07 are APPROVED by attachment3600fd19-6b5c-4700-9553-f199ff75b200.
Backend, React, additive migration files and isolated verification are complete.
No development migration, data change, .env access/change, real email, live AI,
commit/push or deployment was performed. Stop at OWNER REVIEW GATE; this is not
approval to restart pending-schema code or run migrations on development.

### DONE — actual implementation

- New create accepts only recipient_user_id/requested_role from an authenticated,
  CSRF-protected manager. Owner can invite ADMIN/MEMBER; Admin only MEMBER.
  Directory access uses current Profile authority, never staff status alone.
  Active accounts only; safe name/username, optional coarse masked-email fallback,
  ambiguous labels disabled, no full email/phone/verification/other-Profile data.
- Directory is server-searched, fixed20/page, max100-character validated search,
  ~300ms React debounce, stable pagination and User/Profile/search/page query keys.
  Invalid control/NUL/surrogate input returns400, not500. PostgreSQL durable
  counters enforce30searches/user/minute,30invites/inviter/24h,5/recipient-account/
  24h and3emailattempts/Invitation/24h including initial. TTL remains7days.
- ACCOUNT Invitation + audit + typed Web Notification commit atomically, before
  SMTP. Own recipient inbox/detail/ID decisions work with zero Profiles. Strict
  Notification branches preserve existing Task context; read is not accept.
- Accept revalidates account, inviter, Profile, role and rejoin policy under locks.
  D01 keeps current-month MEMBER Workspace grant AFTER valid accept, inherited
  ADMIN and stale Workspace soft-revocation on rejoin. No revoked Workspace row
  reactivation, historical Workspace grant or Task assignment. Replay adds no
  membership/audit and cannot restore revoked access. Ambiguous rejoin fails closed.
- ACCOUNT identity is bound to User, not snapshot email. Current active User/
  current email are rechecked for send/retry. Email has no token/code/autoaccept.
  SMTP failure records FAILED while Web create returns201; same-record bounded
  retry preserves role/expiry/notification/read-state. No automatic worker/outbox.
- Legacy rows default EMAIL_TOKEN, retain digest/identity/expiry/history and old
  accept/decline until actual expiry. Public new email/code issuance and legacy
  resend are rejected; compatibility route remains direct and unpromoted.
- React account picker, pending management, /invitations inbox/detail and typed
  Notification actions use existing API/client/cache/dialog primitives. Explicit
  accept/decline confirmation; server-confirmed state, no optimistic access grant
  or automatic tenant switch. Logout/session-expiry clear private cache.

### Schema files — NOT applied to development

1. workspace.0005_account_invitations: acceptance_kind, conditional legacy token/
   SENT/identity constraints, recipient inbox index, durable directory/email-attempt
   models; account-specific pending uniqueness retains existing User constraint.
2. notifications.0004_invitation_context: protected Invitation FK, PROFILE_INVITED,
   three strict context branches; depends on workspace.0005 and the pre-existing
   notifications.0003_task_unassigned.

All31pre-existing migration file hashes remain unchanged, including ai.0002.
Migration tests preserve legacy fixtures and verify constraints, full chain and
reverse failure atomically when new ACCOUNT/notification data is incompatible.
Rollback is not automatic recovery; never remove real rows to force a reverse.

### Current tests — actually run on final runtime source

| Check | Result | Exit/cleanup evidence |
|---|---|---|
| Focused Invitation/Notification/migration/delivery backend |62/62 PASS,23.148s|Python0,launcher0,owned resources removed|
| Full isolated PostgreSQL backend |1108/1108 PASS,398.807s,0FAIL/ERROR/SKIP|Actual backend child0,launcher0,DB/resources removed|
| pip check / Django check / model drift / migration graph/full chain |PASS|Shared isolated backend runner0|
| Frontend unit/contract |1236/1236 PASS,36files,39.54s|Process0|
| TypeScript / Biome / production build |PASS|Process0;final E2E typecheck/lint0|
| Invitation V2 real isolated browser |7/7 PASS,52.8s|Playwright/launcher/backend0|
| Members real isolated browser |4/4 PASS,40.2s|Playwright/launcher/backend0|
| Fake-mail delivery-failure browser |2/2 PASS,16.0s|Playwright/launcher/backend0|
| Workspace inheritance browser |4/4 PASS,28.8s|Playwright/launcher/backend0|
| Task reassignment/analytics browser |4/4 PASS,35.0s|Playwright/launcher/backend0|
| Task stability browser |4/4 PASS,20.4s|Playwright/launcher/backend0|

Final browser total25/25 across6suites, all owned disposable DBs/resources removed.
375/768/1440/812x375, axe, radio keyboard selection, native dialog/focus-return,
large server search/pagination, fake SMTP failure/retry, wrong-user/CSRF/tenant,
legacy compatibility and zero-Profile recipient flows were actually exercised.
UI UX Pro Max full local skill/master and offline search/pagination, loading,
React cleanup/debounce guidance were applied; teal/neutral/shared tokens retained.

Initial failures are retained as evidence, not hidden: backend361 batch had3
invalid-search subcase errors (fixed DRF error mapping; corrected62 and full1108
passed); first V2browser had a label-selector mismatch (corrected7/7); first
Members3/4 encountered Chrome's native search Escape clearing the input before
dialog cancel. A standalone Chrome receipt proved this behavior; test now focuses
the existing Close button before Escape and retains all close/focus assertions.
No production UI behavior or security assertion was weakened for that fix.

Raw stdout/stderr/process/child receipts and screenshots are Git-ignored under
.local_backups/HT-ORG-INVITATION-V2-IMPLEMENTATION/. Full backend run ID
9ddf8dcf0ccf4228811be68c0f350d85; backend child0. PostgreSQL cleanup exit137
means intentional owned-container termination, not failed Python tests.
Browser modes keep ai.0002 UNAPPLIED; full disposable backend regression may
include it under prior explicit authorization. Neither mode loads Owner .env.

### Source and development preservation

Git main/HEAD31f0af932a9ffaf3e578115d63faa4a776e75175 retained. Initial64dirty paths
were preserved; pre-existing Task reassignment/analytics work remains uncommitted.
The817-file pre-implementation baseline has0missing files;31existing migration
hashes unchanged. V2 changes are limited to workspace/notifications backend,
members/notification/frontend integration and related tests/docs/harness modes.
Detailed changed/new paths: final-source-preservation.json in ignored evidence.
Final documentation audit:affected-document relative links resolve;
git diff --check exit0, and all16new files pass whitespace checks. Cleanup receipts
confirm no containers/networks remain for the test run IDs created by this task.

Metadata-only Docker inspect confirms the same running development container
49ef9315294450710e2c71eefb1559993c821aff94531e79541d9811534ebbbe,
hustlytasker_postgres, docker_postgres_data and loopback5432. This task made0
development SQL connections and0development mutations. There is NO fresh SQL
row-count/fingerprint or migration-history read in V2;39migrations/5Users/2Sessions
below are prior-rollout history. No independent current inventory is claimed.
No new V2 migration was executed on development; ai.0002 was not applied there.

### Limitations and next safe step

REAL EMAIL DELIVERY NOT VERIFIED IN THIS TASK. Mail tests use fake/locmem transport;
SENT means backend acceptance, not inbox receipt. on_commit is not a durable queue:
process crash may leave QUEUED/reserved attempt. Explicit capped retry is provided;
no automatic dispatcher is promised. Durable quota rows need a separately approved
retention/maintenance policy before production scale. Build has a nonfatal >500kB
chunk advisory. No manual Owner browser/deployment/live provider result is claimed.

Only remaining gate: separately approved controlled development rollout with fresh
identity/legacy-data checks, backup+restore rehearsal, exact plans for workspace0005
then notification0004, coordinated backend stop/start and post-migration integrity/
non-mutating smoke. Do not run general migrate or ai.0002 on development. New code
requires the new columns; do not restart persistent pending-schema backend as if
runtime were already compatible. After rollout Owner can manually accept the UI.
No automatic rollout, deployment, AI, Project or adjacent implementation follows.

## Historical design checkpoint — 2026-11-13 — HT-ORG-INVITATION-V2

**DESIGN READY — PENDING OWNER DECISIONS. IMPLEMENTATION NOT STARTED.**
The Owner supplied an account-based organization invitation specification with
an explicit no-source/no-migration/no-development-DB/no-real-email boundary.
The original sections1–9 are preserved in [ORG_INVITATION_V2.md](ORG_INVITATION_V2.md);
sections10–14 record actual source audit, proposed contracts/schema/UI, BR/E
traceability, migration compatibility and seven pending decisions. Do not begin
runtime implementation or create/apply migrations from this document alone.

Initial Git main/HEAD31f0af932a9ffaf3e578115d63faa4a776e75175,63pre-existing dirty
paths. All existing runtime, tests and applied/untracked migrations must remain.
This task reads source only; no database connection/inventory, `.env` read, mail
send, AI call, process restart, test fixture or runtime/settings edit was made.
Previous rollout facts/tests below are historical, not V2 verification.

Already present: five Invitation statuses, three separate delivery states,
recipient_user FK, pending-account uniqueness, Owner→ADMIN/MEMBER and
Admin→MEMBER ceiling, atomic accept, inviter authority revalidation and active
membership uniqueness. Missing: registered-account directory, recipient inbox,
ID-bound decisions and invitation Notification target/authorization.
Current DB/service requires SENT plus token/email for accept/decline; Task-only
Notification requires full Workspace/Task context and current membership. V2
cannot be implemented solely as React controls or an extra enum.

Important BR09 conflict: current accept auto-grants MEMBER current-month Workspace
membership under the separately approved inheritance policy. Proposed ACCOUNT V2
omits that grant, retains stale Workspace-access soft-revocation on rejoin and
does not change inherited ADMIN governance. Owner must confirm legacy/cutover
scope before code. Keep legacy credentials/history; do not activate all old
pending invitations by ID or backfill account identity by guessing email.

Other pending choices: safe account disambiguator (username can contain contact
data; no avatar field), inactive rejoin/replay, typed Notification schema,
email recovery/destination after email change and durable search/retry quotas.
Email failure must not invalidate Web invitation in V2; current post-commit503
and legacy resend-rotation behavior cannot be reused unchanged for ACCOUNT.
An on_commit callback is not a durable queue; no outbox/worker is approved yet.

Full local UI UX Pro Max skill/master were read; offline UX search/pagination,
loading-button and React cleanup/debounce searches ran exit0. Rejected native
haptic output; retained teal/neutral/shared native dialogs and explicit decisions.
No UI/browser/axe result is claimed. Existing Invitation and UI tests were read,
not rerun; V2 test coverage is a future isolated test plan in the design document.

Only seven documentation files are affected: ORG_INVITATION_V2, HANDOVER,
PROGRESS, PROJECT_ROADMAP, REQUIREMENT_STATUS, CHANGELOG and DECISION_LOG.
Private source/spec preservation receipts are ignored under
.local_backups/HT-ORG-INVITATION-V2/. Verification:817existing files retained,
790non-document files unchanged; only6existing documents plus1new spec changed.
Git main/HEAD unchanged,64dirty paths =63preserved +new spec. Owner spec content
preserved (Markdown paragraph/trailing-space formatting only). All86local links
in the7affected documents resolve; git diff --check exit0. The new untracked
document has0trailing-whitespace lines; native no-index comparison against
/dev/null returns1 for file differences without whitespace errors, not a test
failure. No runtime test result is claimed. API_DOCUMENTATION, DATABASE_SCHEMA
and RBAC remain actual-runtime descriptions; the proposed contract is separated.

Next safe step: Owner reviews INV2-D01–D07, especially BR09/legacy compatibility,
directory privacy, Notification/Invitation constraints and delivery recovery.
Only a separately approved implementation may change code/models or prepare
migrations; persistent development rollout still requires its own authorization.
No real email/provider/deployment is authorized. Stop at OWNER REVIEW GATE.

## Verified previous rollout — 2026-11-13 — HT-DB-REASSIGN-ANALYTICS-SAFE-ROLLOUT-01

**DEVELOPMENT ROLLOUT COMPLETE — PENDING OWNER MANUAL ACCEPTANCE.**
Owner explicitly approved ai.0002 ONLY in the disposable full-regression test DB.
The two separately approved development candidates were executed after full
regression, fresh backup, actual archive restore, scoped rehearsal and fresh
identity/plan/data/source gates. No additional migration or public deployment is
authorized. Stop at Owner manual UI acceptance; do not start another task.

Actual development execution (UTC): reviews.0003_review_compensation_snapshot
06:27:28, notifications.0003_task_unassigned06:27:29, both native exit0. Each plan
contained only its own candidate, with existing dependencies. Final history39
(previous37), all prior migration records preserved. tasks.0005 remains APPLIED;
ai.0002_dispatch_governance remains UNAPPLIED, and no governance tables exist.
Django startup's one-pending-AI warning is EXPECTED. Do not follow its generic
unscoped migrate suggestion. No migration source was edited and no fake/manual
migration history/rollback/restore was used on development.

Three distinct database contexts:

| Context | Database | PostgreSQL cluster ID | AI0002 |
| --- | --- | --- | --- |
| Persistent development | hustlytasker_db | 7671936116369391654 | UNAPPLIED |
| Disposable full regression | test_hustlytasker_56fab597b4a5414fa0dc916e05da894a | 7707536011302096936 | Applied only here; observed history40 during suite |
| Accepted actual archive rehearsal | ht_reassign_b2175cbfd7b64337b1b1ed360d8910e8 | 7707538505807134766 | UNAPPLIED, history37→39 |

The test cluster used shared harness tmpfs, internal network, no published ports
or development mounts, source read-only. Test-only AI permission does not extend
to rehearsal or development. Rehearsal restored the actual new custom archive,
not a schema-equivalent fixture. Its separate clone
ht_reassign_ddf51abb61764f92adbb1f60e6f68f89 ran8 synthetic service checks with outer
rollback: new Review writer, WORKING transfer→ASSIGNED, history, old/new events,
approval500000 snapshot/COMPLETED, protected completed state, and both open-state
unassign→PENDING paths. This was not UI/browser or development mutation testing.

Backup retained outside repository and cleanup paths:
D:\da\HustlyTaskerBackups\HT-DB-REASSIGN-ANALYTICS-SAFE-ROLLOUT-01\20261113T062311Z_45ed96efc82d4a1181574796900b20c4\hustlytasker_development_20261113T062311Z.dump
Size131888bytes; SHA256:
3489FBBA02C05734BF95422CDD300D90A2734B5BFE22657E6B98F8C2E17F68E8.
Protected ACL permits only current Owner SID, SYSTEM and Administrators. pg_dump,
archive list, full archive read and actual restore exit0. Checksum unchanged at
final verification. First rehearsal comparison STOP was a private verifier false
positive: per-item varchar→text vs whole-array varchar[]→text[] rendering. No
application/migration change was needed. A strict whole-expression grammar with
exact old5/new6 event enums was validated offline with1positive/8negative cases;
the second actual archive restore passed all gates. Original attempt evidence
is retained; no failed condition was silently counted PASS.

Final READ ONLY post-startup preservation06:30:00Z confirms original development
container49ef9315294450710e2c71eefb1559993c821aff94531e79541d9811534ebbbe,
docker_postgres_data,127.0.0.1:5432,PG16.14. All29tables retained. Inventory before
and after:5Users/2Sessions/2Profiles/3ProfileMemberships/3Workspaces/3WorkspaceMembers/
2Invitations/5Tasks/5TaskAssignments/3Deliverables/0Reviews/9Notifications/42AuditLogs/
1Comment/1AccountSecurityToken/0AIProposal/0AIOperation. All legacy row fingerprints
and business sequences match, including all old migration rows. Expected changes
are exactly2Review columns,2validatedReview CHECKs, Notification event CHECK enum,
2migration records and its sequence37→39. All existing FK/constraints/indexes are
valid/ready. Review snapshot bool is NOT NULL/defaultNone; amount numeric(18,0)
nullable/nonnegative. Legacy False/NULL means unknown, not0. Actual development
has0Review rows; synthetic/migration tests cover legacy snapshot behavior.

Fresh full backend shared suite1056/1056 PASS,0fail/error/skip,323.323s; actual
Python process0 and PowerShell launcher0. pip check, Django check and model/graph
consistency PASS. PostgreSQL disposable container exit137 was deliberate forced
cleanup after the passing Python process, not test failure. Owned test DB removal
and zero remaining owned test/rehearsal containers/networks verified. Test history
40 was captured during execution, not falsely described as final teardown history.
Earlier in this same rollout, with unchanged runtime hashes: frontend1182/1182
across34files PASS46.46s/npm0, Biome112files0, typecheck/build0 (Vite15.99s,
639.43kB advisory). Browser4/4 belongs to prior OWNER-PREFLIGHT, not a new browser
run in this rollout. No full browser regression or manual Owner login was run here.

No old project backend/listener or other DB connection existed immediately before
migration;0processes killed and PostgreSQL was not restarted. New backend started
through scripts/start-backend-dev.ps1, Django6.1.2, --noreload, one loopback8000
listener. Vite6.4.5 was started only because5173 was free, ready on loopback.
19actual HTTP GET checks PASS through Django and Vite proxy: health/CSRF bootstrap,
authenticated-only boundaries, method restriction and HTML. Unique health marker
in new-backend log plus single listener proves responses came from new server.
Separate read-only force-authenticated existing-Owner handler checks passed for
2Profile analytics summaries/2employee lists/1employee detail/3Workspaces/
5Task details/5Deliverable lists/notification feeds and unread counts. This is
APIRequestFactory verification, not authenticated browser/manual acceptance;
no Session or business row was created. Native Django check/model drift and scoped
post-plans PASS; candidate plans empty and only AI migration remains pending.

Git remains main/HEAD31f0af932a9ffaf3e578115d63faa4a776e75175 with all63pre-existing
dirty paths preserved. All817existing tracked/new files remain;790non-document
file hashes unchanged. This rollout changed only10affected documents plus ignored
private evidence/helpers. No runtime/model/migration/.env/SMTP/AI/RBAC policy edit,
no commit/push/reset/clean/deploy, no real mail or live provider call.
Evidence: .local_backups/HT-DB-REASSIGN-ANALYTICS-SAFE-ROLLOUT-01/ including
full-backend-result.json, full-test-isolation.json, backup.json,
rehearsal-attempt-2/, execution-safety-gates.json, development-*-execution.json,
http-smoke-result.json, development-after-startup-preservation-process.json and
final-cleanup-and-backup.json. Do not delete the retained backup before acceptance.

Owner next: open http://127.0.0.1:5173/, refresh, log in and verify unassign
ASSIGNED/WORKING→PENDING, transferWORKING→ASSIGNED with correct recipient,
REVIEW/COMPLETED denial, Task detail/list/analytics without duplicate compensation,
old/new assignment notifications, MEMBER/VIEWER/manager boundaries and retained
history/snapshot. These manual mutations affect real development data; Owner
chooses records. No new development fixtures were created by automation. Await
Owner feedback; do not automatically migrate AI or begin another task.

## Historical resume checkpoints — 2026-11-13 — superseded by verified rollout below/above

**Verified checkpoint 06:26Z:** full shared regression1056/1056 PASS323.323s,
0fail/error/skip; actual Python and launcher0. Test resources removed; development
unchanged at pre-backup inventory. New protected custom backup131888bytes SHA256
3489FBBA02C05734BF95422CDD300D90A2734B5BFE22657E6B98F8C2E17F68E8 is retained at
D:\da\HustlyTaskerBackups\HT-DB-REASSIGN-ANALYTICS-SAFE-ROLLOUT-01\20261113T062311Z_45ed96efc82d4a1181574796900b20c4\hustlytasker_development_20261113T062311Z.dump.
List/full read/actual restore exit0. First rehearsal comparison stopped due a
private comparator false positive (per-element vs whole-array text casts), with
no runtime/migration change. Original evidence retained. Strict full-expression
grammar plus exact5→6 enum comparison was verified offline against1positive and
8negative cases. A second actual restore of the same unmodified archive into a
new isolated cluster passed all preservation checks and both scoped migrations.
Accepted rehearsal DB ht_reassign_b2175cbfd7b64337b1b1ed360d8910e8, cluster
7707538505807134766, history37→39, noAI0002. Eight synthetic service checks passed
in a separate clone with outer rollback; no mail/provider calls. Owned rehearsal
containers/networks removed; backup retained. Evidence in rehearsal-attempt-2/.

Next safe action: execute-approved.ps1 revalidates source, backup, old-writer
absence, unchanged development and exact per-candidate plans, then applies only
the two approved leaves. No development migration has occurred at this checkpoint.
Post schema/data checks and official new-backend startup are still pending.

**HT-DB-REASSIGN-ANALYTICS-SAFE-ROLLOUT-01 — IN PROGRESS.** The Owner now explicitly
permits ai.0002_dispatch_governance ONLY in the disposable full-backend-test
PostgreSQL database. The scope conflict in the historical checkpoint below is
resolved. This does not permit that migration on development or restore rehearsal.
Do not ask again for this exception or the already authorized two-candidate rollout.

Shared full regression is running. Observed resource run
d2c66c0fef184c15b12216589c48d174 uses PostgreSQL tmpfs without published ports or
development mounts, an internal network and read-only source. Its database is
test_hustlytasker_56fab597b4a5414fa0dc916e05da894a, in a different PostgreSQL cluster
from development. A read-only observation during tests recorded 40 migrations,
including the two candidates and ai.0002. This is not yet a final test result.
Development still has 37 migrations and ai.0002 absent at this observation.

Next: capture actual full-suite counts/exits and owned cleanup; verify development
preservation. Only on PASS create the fresh protected custom backup, restore that
actual archive into a separate disposable cluster, rehearse only the two approved
candidates, compare data/schema, then execute the guarded development rollout and
startup checks. No fresh backup/rehearsal/development migration has occurred yet.
Any failed required gate stops rollout without automatic rollback or restore.
Evidence remains in the ignored task directory. Preserve all existing source,
secrets, AI settings and the Owner manual acceptance gate.

## Historical blocked checkpoint — 2026-11-13 — superseded by explicit test exception and rollout

**ROLLOUT BLOCKED — DEVELOPMENT STATE PRESERVED.** Owner conditionally authorizes
reviews.0003_review_compensation_snapshot and notifications.0003_task_unassigned
on local development AFTER every gate. Do not ask for that same authorization
again. No development migration, backup or restore has been executed in this task.

The remaining scope conflict requires Owner clarification: the prompt requires
FULL backend regression before rollout and also prohibits applying AI migrations.
The full suite includes apps.ai.test_governance and test_governance_migrations;
the latter explicitly migrates ai.0002 (e.g. test at line77). A full PASS cannot
be claimed while secretly excluding those tests. One asynchronous question is
pending: permit ai.0002 ONLY on the disposable full-regression test database,
while forbidding it on development and the restored rehearsal database, OR keep
the absolute test ban and stop. No answer has been received; elapsed time is not
approval. Do not run the full suite until this is resolved. There is no credential
blocker or new need to approve the two already-authorized candidate migrations.

Completed independent checks: source/SRS/locking/history/analytics audit PASS;
both candidates match their preflight hashes. Fresh frontend1182/1182 across34
files PASS46.46s/npm0; Biome112files0; typecheck/build0, Vite15.99s and639.43kB
chunk advisory. Local launcher ValidateOnly PASS with values hidden. Actual
Django/config.settings READ ONLY plan06:03:20Z PASS: exact37history, each plan
contains only its own candidate, dependencies present, no model drift, all
existing constraints/indexes valid, no candidate columns/new event or AI schema.
The private django_gate.py supports readonly preflight/post/GET smoke only.

Fresh development baseline: original container49ef9315…/docker_postgres_data,
127.0.0.1:5432/hustlytasker_db/PG16.14,29tables/37migrations/5Users/2Sessions/
5Tasks/3Deliverables/0Reviews/9Notifications/42AuditLogs/0AIrows. The newer Task/
Audit counts supersede prior snapshots; no cause or actor is inferred. No owned
backend/Vite process or8000/5173 listener was found, and app connections were0.
No process was killed and PostgreSQL was not restarted. READ ONLY final check
06:05:25Z matches every before/after snapshot property except connections;
canonical SHA256 both886193d95cb05c6cbc54ffed2e481ac97d9652452b78463b5f46d7d21bb81937.
tasks.0005 remains APPLIED; both candidate leaves and ai.0002 remain UNAPPLIED.

Evidence is ignored under .local_backups/HT-DB-REASSIGN-ANALYTICS-SAFE-ROLLOUT-01/.
main/HEAD31f0af932a9ffaf3e578115d63faa4a776e75175 and all63dirty paths are retained.
No runtime/migration source, .env, credentials, business data, mail/provider or
production change. Backup location design is a new timestamp/GUID ACL-protected
child under existing D:\da\HustlyTaskerBackups\; NO archive exists for this task
yet, so no checksum or restore success is claimed. Do not run earlier Task Brief
rollout scripts unchanged: their target/migration/compare rules differ.

Exact continuation after clarification: if isolated full-test AI migration is
explicitly permitted, run the shared full backend harness and record actual
Python/launcher exits. Only after full PASS continue fresh restricted custom
backup, list/full-read/checksum, actual archive restore to unpublished owned
PostgreSQL, exact two-target rehearsal/data preservation, old-writer exclusion,
fresh live target plans and guarded development execution. Keep ai.0002 absent
from both development and rehearsal. If a gate fails, stop without automatic
rollback or restore. Final new-backend startup/GET smoke and Owner UI acceptance
follow only a successful rollout; do not claim completion or start another task.

## Historical preflight — 2026-11-13 — HT-TASK-REASSIGN-ANALYTICS-OWNER-PREFLIGHT


**BUSINESS RULE PASS — MIGRATION PREFLIGHT PASS WITH CONDITIONS.**
**STOP: OWNER APPROVAL GATE — DEVELOPMENT MIGRATIONS STILL NOT AUTHORIZED.**
Owner explicitly supplies SRS V3§4.2.1: unassign ASSIGNED/WORKING→PENDING,
transfer WORKING→ASSIGNED, ordinary REVIEW/COMPLETED mutations denied. No SRSV3
file was found in the repository; the Owner's current excerpt is the authority.
The previous implementation AND its tests really preserved status, so the old
report was consistent with code but the code was inconsistent with this rule.
The earlier preserve-status decision below is historical and SUPERSEDED.

Fixed existing unassign service through _save_task_status(PENDING), with actual
before/after audit status and the same atomic assignment/audit/notification
transaction, CAS and current RBAC. Twenty-six reassignment tests include both
reset paths, preserved submission/review/assignment history, failed-audit/send
rollback and concurrent winner states. Transfer and protected-state policy stay.
Only confirmation copy, two state-specific component cases and the browser
unassign assertion change in frontend; no layout, stack, schema or migration edit.
UI UX Pro Max/master were reused; actual offline confirmation/consequences search
supports truthful action consequences, existing native dialog and pending guards.

Fresh guarded isolated PostgreSQL158/158 PASS60.885s, run
cd7a89a5764b4403b9847984160474ea; actual Python and launcher exit0, owned cleanup0.
pip/Django/model consistency checks PASS. Private runner reuses existing test
image/Compose/cluster ownership and cleanup guards, rebuilding the exact actual
37-migration development baseline. Its tables/columns/constraints/indexes match
the read-only development snapshot, then each candidate plan contains exactly
its own leaf. Final isolated history39 includes the two candidates and excludes
ai.0002. Every migration execution is guarded against that forbidden migration,
including test cleanup. This is schema-equivalent rehearsal with synthetic
legacy fixtures, NOT a restore of a new development backup.

Seven migration cases inside158 verify legacyFalse/NULL, true/NULL vs exact0,
numeric(18,0), nullability and validated CHECKs, original data retention, scoped
plans and conditional reversal. Old Review readers work; old writer INSERT is
proven to fail SQLSTATE23502 on compensation_snapshot_recorded (NOT NULL with
no permanent DB default). Current writer succeeds. Review reversal loses saved
snapshot value; reapply cannot recover it. Notification reversal succeeds before
new event rows, but with TASK_UNASSIGNED it fails atomically while data, expanded
CHECK and applied history remain. These are expected negative tests, not hidden
migration failures. Neither migration source/dependency was edited.

Fresh frontend1182/1182 across34 files PASS46.81s/npm0; final Biome112files exit0.
Real Chromium/isolated PostgreSQL reassign/analytics4/4 PASS47.7s, run
e8cbb590088b42dfba66b8b568d7025e, launcher/Playwright/backend0 with owned database
and resource removal. The updated UI confirms PENDING and the actual mutation
returns PENDING; four-size reflow/axe/keyboard checks remain in this suite.
Private browser entrypoint also refuses ai.0002 during setup; no source runtime
settings or shared harness were edited. Build/typecheck exit0, Vite10.33s,
chunk639.43kB advisory. No failed/skipped final tests in this preflight.

Final development READ ONLY verification2026-11-13T05:43:43Z confirms original
container/volume/loopback/PG16.14. All29-table schema/data/history/index/sequence/
cluster properties match before/after except transient connections; SHA256 both:
6bf61a2742683fbd8dfa18ab36051611c060165e6e942c1b82b2c6b085efd639.
Retained37migrations/5Users/2Sessions/2Profiles/3ProfileMemberships/3Workspaces/
3WorkspaceMembers/2Invitations/4Tasks/38AuditLogs/0AIrows. tasks.0005 APPLIED;
reviews.0003, notifications.0003 and ai.0002 all UNAPPLIED. No live data or schema
was changed, no fixture inserted or mail/provider called. Read-only postscan
finds0owned containers/networks for both test runs; only development PostgreSQL
remains. No backup/restore or automatic rollback was performed on development.

All logs, process receipts, guarded runners and read-only snapshots are ignored
under .local_backups/HT-TASK-REASSIGN-ANALYTICS-OWNER-PREFLIGHT/. All817existing
tracked/new files remain and the63dirty paths are retained. Comparison to prior
V1 tested manifests isolates exactly7source changes: tasks/services.py,
test_reassignment.py, test_analytics_migrations.py, notifications migration tests,
TaskAssignment.tsx/test and reassign-analytics.spec.ts. No unexpected source
change; migration files match their original hashes. Thirteen affected documents
include the SRS correction and compatibility gate; historical decisions/results
are labeled superseded/historical rather than silently rewritten.

RESULT: initial business FAIL was an implementation defect, now corrected/tested
PASS. Forward migration/schema/legacy-data checks PASS on the isolated exact
baseline. **Old Review writers after migration FAIL**; coordinated activation
with every old backend writer stopped is mandatory. Reverse Review loses saved
snapshots and reverse Notification with new events fails; automatic/lossless
rollback is NOT safe or authorized. No candidate migration code was changed to
hide these risks. The Owner must review those maintenance/recovery conditions
before separately authorizing a fresh backup, isolated restore/rehearsal and
targeted development rollout. Neither this preflight nor earlier V1 completion
grants development apply, general migrate, ai.0002, deploy or a next task.

Not rerun: full backend1051 and other8browser regression suites; their prior
results below are historical, not this correction's evidence. The focused158
cover Task/Review, analytics, pay/RBAC, notification and migration regressions.
No manual development UI acceptance was performed.

Final hygiene:13affected documents/124local Markdown targets and git diff --check
PASS/exit0. The two candidate migration SHA256 values match the prior tested
source; both model/migration files are unchanged by this correction. Current
HEAD31f0af932a9ffaf3e578115d63faa4a776e75175 and63pre-existing dirty paths remain.
The source comparison retains all817files with no unexpected modifications;
tested-source.json records the corrected7source/test files and unchanged2migration
files. Stop here; no development apply or next implementation starts.

## Historical completed implementation — 2026-11-13 — HT-TASK-REASSIGN-ANALYTICS-V1


**IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION APPROVAL.**
**STOP: OWNER REVIEW GATE.** Do not rebuild completed code or start another task.
main/HEAD31f0af932a9ffaf3e578115d63faa4a776e75175 is unchanged. The initial task
baseline was clean; the resume preserved all task changes. No commit/push/reset.

Backend source hashes match the frozen candidate. The interrupted corrected run
was recovered: actual Python1051/1051 PASS356.196s/exit0, original launcher exit
unavailable; owned2containers/1network cleanup exit0 is separately retained.
Fresh full1051/1051 PASS373.676s, run e4d6c2a8e4c445e4ab407cd546726842, both
launcher and actual Python0. pip/Django/model/graph/full isolated chain PASS;
owned cleanup completed (intentional PostgreSQL stop137 is not Python failure).
Frontend final34files1181/1181 PASS51.84s; focused6files279/279 PASS37.61s;
typecheck0, Biome112files0, build0/24.76s, chunk639.38kB advisory. Runtime22-file
manifest is frontend-tested-source.json. Independent review found no blocking bug. Dashboard
snapshot_at is a live reporting timestamp, not repeatable-read across widgets;
concurrent business writes may temporarily change figures between queries.

Read-only development identity/schema/history still match the original target:
29tables/37migrations/5Users/2Sessions/4Tasks, tasks.0005APPLIED, ai.0002UNAPPLIED.
Original Nov10 data fingerprint differs due to dated Nov11 activity BEFORE this
resume: workspace.updated, verification requested/confirmed, login/session and
notification read metadata. Audit35→38 and account-security-token0→1(CONSUMED).
No actor identity is inferred or printed. Do not restore/revert those changes.
Original snapshot is retained; development-resume-before.json and sanitized
resume-external-activity-metadata.json are the new resume comparison evidence.
No persistent migration, fixture, live mail/AI request or credential edit.

New real Chrome/Playwright suite4/4 PASS35.8s, run
fa00a904077b4cd49b9e9c148c7d66eb. Launcher/Playwright/backend0, owned DB/resources
removed. UI transfer A→B→unassign→assignA refreshes current counts/money without
moving historical uploader/snapshot credit; API negative checks remain labeled
as such. Manager/SELF/Viewer payloads, notifications, HCM dates and exact large
integer amounts are verified. Four sizes375/768/1440/812×375, reduced motion,
keyboard/native-dialog focus and axe0 PASS. Root viewed375/1440 analytics and
375dialog PNGs; mobile mutations are NOT separately claimed (mutation journey
ran desktop1440). Initial browser attempta9f82f38… failed1/skipped3 because exact
getByLabel did not resolve a wrapped select. Only new-spec selectors changed to
accessible combobox role/name; assertions retained, failed logs/context preserved.
Standalone spec Biome/TS using the project's ESNext/Bundler resolution PASS;
earlier commands from the wrong cwd/module mode failed and changed no config.

### Final isolated browser regressions

All eight affected suites completed37/37 PASS; with the new4-case suite the final
result is **41/41 across9 passing suites,0failed/0skipped**. Every launcher,
Playwright child and isolated backend returned0, with owned database removal and
resource cleanup verified. These are real React UI + Django/PostgreSQL tests,
not mock frontend tests or manual Owner acceptance. No live provider/email call.

| Suite | PASS | Run ID |
|---|---:|---|
| Reassign/analytics |4|fa00a904077b4cd49b9e9c148c7d66eb|
| Workspace/Task/Start |7|dec9feeb22254d368e5e4e164d4f901e|
| Task brief/pay |4|d5f068121cd045ae9bb7621258077af6|
| Task UX/revisions |4|8648736781034917a7bf4849aa6c2faa|
| Workspace members |4|3e7727288b394d7d8f648a00629cae84|
| Collaboration |7|0f4b845b5f7b4f6291d3d441d10d0c3e|
| Full business acceptance |1|aa4e119624a64b28bbc32e2fa74dd7d5|
| Task stability |4|99317cc2ad1e4c2ab62be55f4864b9be|
| Auth/CSRF/tenant |6|70aebdf9a1cf49d2b303cfe814d2c946|

Final application typecheck and Biome112files were rerun after the new browser
selector adjustment; both exit0 (release-check receipts). The runtime build and
1181 unit/contract results remain valid against unchanged tested runtime hashes.
Initial backend fixture failure, missing interrupted-launcher receipt, initial
browser1failed/3notrun and initial frontend/tool-invocation errors remain retained;
they are not represented as final passing attempts or silently removed.

### Development preservation and schema gate

Final guarded READ ONLY check2026-11-13T05:24:15Z verifies original container
49ef9315294450710e2c71eefb1559993c821aff94531e79541d9811534ebbbe, volume
docker_postgres_data, loopback127.0.0.1:5432/hustlytasker_db/PG16.14. Every
29-table schema/data/history/index/sequence/cluster property matches the resume
snapshot except transient connections. Canonical SHA256 before=after:
6bf61a2742683fbd8dfa18ab36051611c060165e6e942c1b82b2c6b085efd639.

Inventory retained:37migrations/5Users/2Sessions/2Profiles/3ProfileMemberships/
3Workspaces/3WorkspaceMembers/2Invitations/4Tasks/4TaskAssignments/3Deliverables/
0Reviews/38AuditLogs/8Notifications/1consumedAccountSecurityToken/0AIrows.
tasks.0005 remains APPLIED; ai.0002 and both new candidate migrations remain
UNAPPLIED. Review snapshot columns are absent; old Notification event CHECK is
validated and has no TASK_UNASSIGNED. No development fixture, mutation, migration,
rollback/restore, credential edit, real email/AI call or production action.

Cleanup audit05:24:17Z finds **0 owned containers/networks remaining** across
4backend runs and10browser attempts (including the failed attempt and separately
recovered interrupted run). Persistent PostgreSQL/container/volume is untouched.
No persistent Django/Vite server was started by this task. A prior private Vite
pause probe found0 project processes to stop. Do not infer old historical server
availability or restart new Review ORM code against the unapplied schema.

### Source, contracts and remaining limitations

Source preservation verifies796original Git-tree files, unchanged branch/HEAD,
no missing/unexpected paths and frozen backend20/frontend22/browser+harness8
hashes. There are63approved modified/new paths: backend20, frontend runtime/unit22,
browser+harness8 and affected documentation13. The complete path list is in the
final ignored source receipt; the durable entry points are:

- Backend: tasks/services.py, serializers.py, views.py, urls.py; new analytics.py,
  analytics_serializers.py, analytics_views.py, analytics_urls.py and three focused
  test modules; api/urls.py; reviews/models.py plus its new0003 migration;
  notifications/models.py, services.py, content.py, migration test and new0003.
- Frontend: pages/analytics.tsx/css/tests, features/analytics/AnalyticsCharts.tsx,
  features/tasks/TaskAssignment.tsx/css/tests; TaskForms, Task Detail,
  useWorkContext, TaskCollaboration, App/routes/sidebar; analytics transport/test
  and fixtures, work-management/collaboration/client DTOs and contract tests.
- Browser/harness: reassign-analytics.spec.ts, five existing selector updates,
  frontend_integration.py and test-frontend-integration.ps1. All new fixtures are
  independent synthetic tenants in ownership-checked isolated PostgreSQL.
- Documentation: this HANDOVER, TASK_REASSIGN_ANALYTICS_V1, PROGRESS, ROADMAP,
  REQUIREMENT_STATUS, CHANGELOG, API_DOCUMENTATION, DATABASE_SCHEMA, RBAC_DESIGN,
  DECISION_LOG, PROJECT_CONTEXT, FRONTEND_GUIDE and existing design-system MASTER.

New read-only Task hints can_assign/can_unassign never grant authority. Existing
POST assign gains optional reason and expected assignment ID/timestamp pair;
new POST unassign requires that pair. Three GET analytics endpoints provide
summary, paginated employees and employee-related Tasks. See
[API contracts](API_DOCUMENTATION.md) and [metric definitions](TASK_REASSIGN_ANALYTICS_V1.md).

Legacy accepted compensation remains unknown until trustworthy evidence exists;
no backfill from today's price. Current Task/Workspace visibility and existing
pay eligibility still apply to historical money. All-Workspace ordinary members
get SELF, not combined management totals. Roster search remains current-page
display-label search under the existing identity-disclosure policy. Multi-query
dashboard consistency, build chunk advisory and Owner manual acceptance remain
explicit limitations; no payroll/payment or production-readiness claim.

UI UX Pro Max was read/applied using the real .agents path (.agent absent),
focused offline chart/confirmation/table/React searches, existing teal/neutral
tokens and accessible native controls. No UI/chart dependency or new design system.

**Exact next action:** Owner reviews this implementation and separately approves
a controlled rollout of reviews.0003_review_compensation_snapshot plus
notifications.0003_task_unassigned. Fresh backup, full archive read, isolated
restore/rehearsal, exact scoped migration plans and preserved data evidence are
mandatory before any development apply. [DATABASE_SCHEMA](DATABASE_SCHEMA.md)
records that proposed sequence and rollback limitations. Do not run general
migrate, apply ai.0002, automatically reverse/drop snapshots or restore over
development. After approved rollout, Owner performs the
[manual UI checklist](TASK_REASSIGN_ANALYTICS_V1.md); no AI/Project/next task starts.

Final hygiene/source check2026-11-13T05:26Z: main/HEAD unchanged,796originals
present,63allowed dirty/new paths only; all50backend/frontend/browser+harness
tested file hashes match. After documentation sync,13affected documents and
114local Markdown targets validate; git diff --check exits0. No remaining
implementation blocker; candidate migration approval and later Owner UI
acceptance are the next gates. All evidence is retained in ignored
.local_backups/HT-TASK-REASSIGN-ANALYTICS-V1/; no backup or private record is
committed or uploaded.

## Historical implementation checkpoint — 2026-11-10 — HT-TASK-REASSIGN-ANALYTICS-V1

**IN PROGRESS — REASSIGNMENT AND ANALYTICS IMPLEMENTATION.** Read current
documentation/TASK_REASSIGN_ANALYTICS_V1.md for reviewed workflow, historical
money gap, metric definitions, scope and additive schema candidates. Owner
authorizes candidate code/isolated tests, NEVER development migration or AI0002.

Fresh source baseline main/31f0af932a9ffaf3e578115d63faa4a776e75175, clean Git
status: Owner committed the earlier work between tasks. No agent commit/reset.
Git tree/status/HEAD and guarded read-only development snapshot saved under
ignored .local_backups/HT-TASK-REASSIGN-ANALYTICS-V1/. Actual37migrations/
29tables/5Users/2Sessions/4Tasks/3Deliverables/0Reviews/35Audits; this includes
Owner activity after the previous3Deliverable count was still2. No data values
or secrets printed. tasks.0005APPLIED/ai.0002UNAPPLIED, no persistent writes.

Audits DONE: existing atomic assign/reassign and one-active constraint; missing
unassign/old-worker notification; immutable Review.created_at/uploader attribution
available, historical approved compensation missing. New Review snapshot candidate
will capture future approvals, leave legacy unknown (no inferred backfill).
Unassign preserves status; reassignment keeps existingASSIGNED semantics;
REVIEW/COMPLETED/CANCELLED blocked. CAS pair protects new confirmed UI from ABA.

Three implementation owners: reassign_backend owns Task services/API/capabilities,
notification candidate/events and tests, plus atomic approval snapshot hook;
analytics_backend owns Review model/candidate, new analytics modules/tests;
analytics_frontend owns sidebar/routes/analyticsUI/API/forms/cache/tests.
Root owns shared integration harness/e2e, orchestration, evidence and docs.
.agent is absent; actual .agents/skills/ui-ux-pro-max fully read and offline
chart/confirmation/React searches executed. Existing master/tokens reused.

NEXT: finish coordinated contracts/source, targeted isolated PostgreSQL and
frontend tests, real browser analytics/reassign coverage and appropriate full
regressions; verify migrations/model state and development preservation, update
docs and STOP OWNER REVIEW. Do not restart persistent backend onto candidate
schema or claim new features work on development before separate rollout approval.
No .env edit, live mail/AI, deploy or business fixtures on development.

BACKEND CHECKPOINT: first targeted152/152 PASS27.488s, run
b8b0965ab21e4175ab17e3a7693d779c; launcher/actualPython0, pip/system/model/graph/
full isolated chain/cleanupPASS. Independent security review fixed and tested
stale Profile-manager authorization and SELF uploader attribution. First full
1051 run1be462f06f7d432e96980177bc392974 finished1050pass/1failure, actualPython1:
test_only_latest_approved_revision_counts had shared frozen timezone.now, equal
Deliverable.created_at values and randomUUIDtie ordering. Runtime canonical
latest(created_at,id) was correct; ONLY the fixture now gives the later revision
NOW+1microsecond, preserving all rejection/unknown-money assertions. Failed-run
logs/hashes retained. Corrected full run is in progress; do not claim fullPASS.
Backend24reassignment+29analytics+2migration cases added; two new candidate leaves
reviews.0003_review_compensation_snapshot and notifications.0003_task_unassigned
are isolated-only. No dependency on AI0002. Root sharedharness and5existingE2E
selector updates are in progress; independentanalytics fixture has5created-cohort
Tasks/2approvalevents with one legacyunknown and one immutable700000snapshot.
Frontend source/tests are still in progress, including current-role cache cleanup
and immediate verifiedDTO name updates. NewE2E authored by analytics_backend;
root will run browser only after isolated suites are ready and ownedVite is free.

---

## Historical checkpoint — 2026-11-10 — HT-FE-TASK-ASSIGNEE-NAME-FIX-01

**IMPLEMENTATION COMPLETE — OWNER REVIEW GATE.** The real development blocker
was an old Django --noreload server answering requests, not a missing username
fallback or DTO mapping. No Task/User/serializer/React/RBAC/schema change.

Root-cause evidence: read-only diagnostic15:27:51Z sends an anonymous health GET
with a unique marker. It appears only in the old rollout server log, not the UX
server log. Both positively identified project server families had bound8000:
the old process started13:49:17Z, before display_name source14:34:17Z; the second
started15:05:08Z. Windows reusable socket binding allowed overlap. The prior
health-only verification did not prove the new serializer was serving traffic.
Current source always emits display_name; the exact visible fallback requires a
missing/defensive-invalid name with a valid membership. Blank first/last names
already use safe username, while a forbidden/unavailable identity yields NULL
and a different label. API client preserves the field, assignment invalidates
the existing detail/list scope and no persisted Task cache was found.

Fix: scripts/start-backend-dev.ps1 adds an exclusive loopback socket probe for
Run mode only, rejecting an occupied port BEFORE private configuration loading.
It does not kill processes, change credentials/security settings or run migrations.
scripts/test-backend-dev.ps1 adds two occupied/free-port tests. No other runtime
code changed. Both old project runserver families were identity/timestamp/parent
checked, then stopped; PostgreSQL and unrelated services were untouched. One
fresh server now serves8000. Actual occupied-port launcher invocation returned
the expected refusal exit1 before reading an intentionally missing environment
file. This is a successful negative test, not a startup success.

Fresh backend startup succeeded. The first combined connectivity helper exited1
because Vite5173 was absent, retaining its failure receipt; direct backend200 and
fresh-log marker were already correct. After checking5173 was free, the existing
Vite command was started. Final15:33:42Z direct/proxied health and frontend200,
both unique marked GETs in the new backend log, zero in old logs and exactly one
project backend family PASS/exit0. Private process/log receipts remain ignored.

Read-only actual Task GET handlers were invoked in-process with existing
legitimate Profile Owner actors:4/4 current Tasks returned200, display_name
present and matching the assigned account, list/detail DTO identical. All four
currently have full names; username-only coverage uses isolated fixtures. This
is NOT an authenticated HTTP/browser test or Owner-session access. No session
was created/read, no names/UUIDs/cookies/credentials/business values printed.
No connected browser was available; Owner's manual reload is still pending.

Fresh verification:

| Check | Result |
|---|---|
| Isolated PostgreSQL name/legacy/pay security |59/59 PASS,7.134s; run48609ea908cf4acb9ef4becd4d2bb257; launcher and actual Python exit0 |
| Frontend Task/DTO/cache focused |122/122 PASS,13.72s; npm/Vitest exit0 |
| PowerShell launcher guard |15/15 PASS, exit0, including two new socket tests |
| Quality | Typecheck, Biome101files, Django system check and isolated dependency/model/graph/full-chain checks PASS/exit0 |
| Not rerun | Full996 backend, full frontend, browser regressions and production build; no Django/React business code changed |

Coverage includes full name, username-only, unassigned, reassignment/refetch,
current tenant membership, revoked/inactive identity, no N+1 and compensation
redaction. Frontend markup/design was not changed. UI reviewer read the full
UI UX Pro Max/master and ran a focused offline React cleanup search; existing
name/cache patterns are retained. No design system or UI scope expansion.

Development preservation PASS15:34:40Z: original container49ef9315…/volume
docker_postgres_data/loopback5432/hustlytasker_db/PG16.14 confirmed. All29-table
schema/data/history/index/sequence/cluster properties match before/after except
transient connections. Canonical SHA256 both sides:
f7cc0f1af9e0438d5302d3b20a8e4b8b8545cd9ce5bf0a823b2e32569957a5f1.
37migrations/5Users/2Sessions/2Profiles/3ProfileMemberships/3Workspaces/
3WorkspaceMembers/4Tasks/2Invitations/34AuditLogs and0AIProposal/AIOperation
retained. The4Tasks/34Audits are this task's initial snapshot, newer Owner
activity than the historical3Tasks/28Audits. tasks.0005 stays APPLIED;
ai.0002 stays UNAPPLIED and governance tables absent. No development mutation,
fixture, migration, email/AI call or production action. Read-only diagnostics use
the existing private loader without exposing/changing environment values.

Initial main/HEAD2c421f19ad0e48f1bc639cfb3743f2079d54f5c1 with71dirty/untracked
paths retained;624 project-file hashes/diff/status saved under ignored
.local_backups/HT-FE-TASK-ASSIGNEE-NAME-FIX-01/. Only the two launcher/test scripts
and six affected documents are changed by this task. No missing/unexpected source
change; previous name/pay/Task/Workspace/Invitation/AI code and migrations remain
untouched. Owned-resource audit confirms0containers/networks left by the one
isolated run. No commit/push/reset/clean/deploy.
Final verification15:37:03Z:624originals present, no unexpected changes, both
tested script hashes match, all71pre-existing dirty paths retained;73paths now
dirty including the two launcher files. Six affected documents/35local Markdown
targets and git diff --check PASS/exit0.

**STOP: HT-FE-TASK-ASSIGNEE-NAME-FIX-01 — OWNER REVIEW GATE.** Existing backend
8000 and Vite5173 are available locally. Owner should Ctrl+F5 at
http://127.0.0.1:5173 and reopen the existing assigned Task. Verify the assignee
name matches the account; Network Task GET should contain
active_assignment.display_name. Use the existing launcher after stopping its own
backend when later code changes; --noreload does not reload source. Never run
general migrate or apply ai.0002 to fix a display issue. No next task starts.

---

## Historical checkpoint — 2026-11-10 — HT-FE-TASK-UX-REFINEMENT-01

**IMPLEMENTATION COMPLETE — OWNER REVIEW GATE.**
All four Owner-requested refinements are implemented and verified. No new model,
schema or migration is needed. Do not apply any migration or start another task.

### Source and behavior

- **Task description:** Task-only desktop card height24rem, fixed heading and
  named native section with keyboard focus/internal vertical scroll. Long tokens
  wrap; no database truncation. Adjacent facts retain their own height. Mobile
  stacks cards and uses natural height for short content, capped at24rem for long
  content. Native section/fieldset and one documented element-local Biome
  tabindex exception preserve keyboard scrolling; no global rule is disabled.
- **Product link:** existing Deliverable.file_url/CharField500 and scoped submit
  service are reused. New submissions/resubmissions require one HTTP(S) URL at
  serializer and service boundaries. No upload, download, preview or availability
  fetch. Legacy text/path/unsafe-protocol values remain readable as inert text;
  safe links retain each revision's URL and open with noopener/noreferrer.
  Unknown request outcomes retain the draft, direct users to product history and
  never trigger automatic resubmission. Review/revision/audit/notification
  transactions and all capabilities remain authoritative on the server.
- **Deadline filters:** from/to UTC dates share one stacked fieldset, with clear
  Apply/Clear actions. Existing query parameters, UTC semantics and validation
  are unchanged; editable deadlines retain Vietnamese local24h controls.
- **Assignee:** additive read-only active_assignment.display_name uses current
  actor tenant scope and active assignee account/membership/read access. A batch
  lookup avoids N+1 and per-Task roster requests. Safe full name→safe username→
  generic label; unavailable identity is NULL, no assignment stays null. React
  shows readable availability states and replaces old names after reassignment.
  This read projection never grants execution, review, edit or compensation
  authority. The one ACTIVE assignee invariant and exact-pay privacy are intact.

UI UX Pro Max full skill/master and focused offline UX/React searches were
applied to keyboard order, bounded scroll, long-token wrapping, native grouping,
pending/error recovery and existing teal/neutral tokens. No design reset,
dependency, SessionAuthentication/CSRF/RBAC or workflow change.

### Tests executed in this task

| Check | Fresh result / actual process evidence |
|---|---|
| Targeted PostgreSQL |191/191 PASS,28.751s; run b99a318935324b408aaca92ef63fa440 |
| Full PostgreSQL |996/996 PASS,352.202s; run1ff20d8a31ac4a53acc1fc88e6890b3f |
| Backend prerequisites | pip check, Django check, model drift, migration graph/full isolated chain PASS |
| Focused frontend | Collaboration150/150; Task layout/API122/122 PASS |
| Final full frontend |1123/1123 PASS,46.96s after final semantic markup changes |
| Quality | Typecheck, final Biome101files and production build18.45s PASS; chunk599.02kB advisory remains |
| Local development checks | Existing venv Django check/model drift/read-only ORM3Tasks+2Deliverables PASS |

Backend launcher/Python and frontend npm/Vitest processes returned exit0.
First lint3errors/1warning were corrected with native semantics/class-based CSS
and the narrow scroll-focus exception; initial failure receipts are retained.
The earlier full1123 run is not double-counted.27 new backend cases cover URL,
legacy revisions, workflow/IDOR, identity freshness, query growth and pay privacy.
Final diff hygiene removed one extra blank EOF line in each of two existing
browser specs. A private before/after manifest proves only trailing newlines
changed; tested assertions/tokens are identical. Original tested hashes are kept
in tested-source-before-eof-cleanup.json rather than overwritten as evidence.

Real Chromium/Playwright on isolated PostgreSQL: **37/37 PASS across8 suites**.
Every launcher, Playwright and isolated backend process returned exit0.

| Suite | Cases | Run ID |
|---|---:|---|
| New Task UX |4| bfb16025b9d64c1e8b59de8fb8165602 |
| Collaboration |7|77cb9316492e41028ecd461cbff8f411 |
| Full business acceptance |1| ec5ed5baf9ee4e1ba7c58264a88f07a4 |
| Workspace/Task/Start |7| b36b76ceaf204cfbaea31341d6f87e03 |
| Task Brief/compensation |4| c916b1482cc145d2b2c5a926e715319e |
| Workspace Members |4|03b2042949be4b61a072222dbf740380 |
| Task stability |4| b71ddf8d5d234cdd992f8e7652e27a90 |
| Auth/CSRF/tenant |6| f8e36156e7884bc9baccab3eca89e343 |

The new suite covers26k description/1500-character unbroken token, fixed heading,
PageDown/End/focus, short/long geometry, exact UTC filter parameters, real UI
assignment/reassignment, Editor Start, invalid URL denial, URLv1→Request Changes
→URLv2→Approve and Viewer read-only/payNULL in Network+DOM. Business actions use
the UI; fixtures and denied API checks are distinguished in the spec. No external
URL fetches occurred. Responsive375/768/1440/812x375 and axe0 passed. Current
375/1440 screenshots were visually inspected for wrapping, bounded content and
independent cards. This is automated isolated evidence; Owner manual acceptance
on persistent development is still pending.

### Development and source preservation

READ ONLY before/after snapshots match at15:05:20Z/22:05:20Vietnam. Original
container49ef9315…/docker_postgres_data/127.0.0.1:5432/hustlytasker_db/PG16.14
verified. All29-table data/schema/history/index/sequence/cluster properties match
except transient connections. Canonical SHA256 both sides:
00737860727e7f6843f5795d73e22b617d834069c67b789dd205d6c3ec16d4a4.
Counts remain37migrations,5Users,2Sessions,2Profiles,3ProfileMemberships,
3Workspaces,3WorkspaceMembers,3Tasks,3Assignments,2Invitations,2Deliverables,
0Reviews,5Notifications,28AuditLogs and0AIProposal/AIOperation.
These initial counts include Owner activity after the historical rollout's
2Tasks/0Deliverables; do not replace them with old reports. tasks.0005 remains
APPLIED with five brief columns; ai.0002 remains UNAPPLIED and its three tables
absent. No persistent business mutation, migration, email or AI call occurred.

Local Django8000 and Vite5173 were started using existing launchers after isolated
tests released their ports; no existing listener needed stopping. Nine anonymous
GET-only direct/proxy health/CSRF/session/tenant checks passed15:05:10Z. No real
login/cookie values were retained. The existing loader consumed local environment
values privately for authorized startup; no .env values or credentials were
printed/edited. Authenticated new behavior was tested only on isolated fixtures.

Initial branchmain/HEAD2c421f19ad0e48f1bc639cfb3743f2079d54f5c1 and59pre-existing
dirty/untracked paths retained.618 original files were checked; no missing or
unexpected changes, and all22 tested source hashes match. Final working tree has
71dirty/untracked paths including previous work. No model/applied migration,
AI/SMTP/Workspace domain, settings, credential, lockfile or unrelated source was
changed by this task. Docker label audit confirms0remaining owned resources
across2backend and8browser runs. Development servers intentionally remain local.

Task-specific files: backend Task access/serializer/service plus new
tasks/presentation.py, reviews/validation.py and tasks/test_ux_refinement.py;
frontend Task pages/styles/work-management DTO, collaboration actions/panel/API
and their tests; e2e/task-ux.spec.ts, collaboration/mvp selector updates and the
two shared browser harness files. The isolated legacy fixture now creates a valid
new submission before explicitly restoring historical unsafe text for read-only
compatibility assertions; no runtime validation is bypassed on development.
13 affected documents were synchronized. Private logs, exit receipts, hashes,
screenshots and manifests are Git-ignored under
.local_backups/HT-FE-TASK-UX-REFINEMENT-01/. No commit/push/deploy.
Final document check confirms all13 task checkpoints,87 local Markdown targets
and git diff --check PASS/exit0. Models and migration files still match the
initial working tree, including pre-existing uncommitted Task brief work.

### Exact safe continuation

**STOP: HT-FE-TASK-UX-REFINEMENT-01 — OWNER REVIEW GATE.** Open
http://127.0.0.1:5173, reload and log in with the Owner's own account. Review a long
description/keyboard scroll and neighboring card; stacked UTC filters; current
Editor name after assignment; authorized URL submission→changes→resubmission→
approval, revision links and Viewer compensation redaction. The Owner decides
whether to create real development acceptance records; no automated fixtures
were inserted. No migration candidate awaits approval for this task. Do not run
general migrate, apply ai.0002, start a feature or publish the website.

---

## Historical checkpoint — 2026-11-10 — HT-DB-TASK-BRIEF-ROLLOUT-01

**DEVELOPMENT MIGRATION COMPLETE — OWNER UI ACCEPTANCE PENDING.** Owner explicitly
authorizes backup/isolated restore rehearsal and ONLY targeted tasks.0005 rollout
after safety gates. This supersedes the previous migration-approval wait only;
compensation RBAC and all other business decisions remain unchanged. ai.0002,
production, data deletion, fixtures, live email/AI and public deploy remain forbidden.

Preflight READ ONLY PASS13:32:37Z: main/2c421f1 with59 pre-existing dirty/untracked
paths preserved;618 project source hashes/status/diff saved in ignored
.local_backups/HT-DB-TASK-BRIEF-ROLLOUT-01/. Actual config.settings/development
via existing environment loader/Windows venv, local secrets never printed.
Original container49ef9315…/docker_postgres_data/127.0.0.1:5432/hustlytasker_db,
Docker29.8.2/PG16.14/tools16.14 verified.29tables/36migrations/5Users/2Sessions/
2Profiles/3ProfileMemberships/3Workspaces/3WorkspaceMembers/2Tasks/0Subtasks/
2Assignments/2Invitations/21AuditLogs,0Deliverables/Reviews. DB10,509,335bytes,
D:118GB/C:68GB free;0 other DB connections and no repository backend discovered.
Both candidates UNAPPLIED; five Task columns/CHECK absent. Django check/model
drift/graph PASS. Exact plan is tasks.0005 only; no AI dependency. Actual SQL is
5 nullable ADD COLUMN plus one nonnegative CHECK in an atomic migration, no
backfill/default/drop/rename/FK/index change. Independent audit agrees.

Historical pre-execution plan: fresh custom backup OUTSIDE repository with restricted ACL; archive/full
read and isolated restore checks; same settings targeted migration rehearsal;
compare legacy Task fingerprint excluding five new fields and all other tables.
Only after all gates PASS, verify owned backend processes/listeners, stop only
owned runserver if needed, recheck live DB and targeted plan, execute exactly once,
post-verify expected schema/history delta and preserved business data, restart
existing launcher and nonmutating HTTP/ORM checks. No automatic rollback/restore.
Historical tests below were not rerun in this rollout task. Update this checkpoint
after rehearsal and execution; never infer approval for ai.0002 or production.

REHEARSAL CHECKPOINT: custom backup126,444bytes with SHA256
77C2DB34B6AB89F4BDE7E65B25B69C67C5B1378981F5B7B9B58891F01700AB7C
at D:/da/HustlyTaskerBackups/HT-DB-TASK-BRIEF-ROLLOUT-01/
20261110T134015Z_13690e70102440b48376c269c8f2d460/
hustlytasker_development_20261110T134015Z.dump. Outside repository, restricted
current-user/System/Administrators ACL verified; backup retained, never uploaded.
Archive list/full read/SQL restore exit0. First internal-network target could not
publish host loopback; helper connection failed BEFORE migration. Evidence kept
in attempt-1-internal-network, owned resources removed, no development write.
Continuation reused immutable backup on authenticated loopback-only temporary
bridge target ht_task_brief_1959509daf3a487da2d4db1f059533a3. Actual settings/
venv isolated preflight, targeted migration and postchecks exit0.29tables retained,
36→37history exactlyTask0005, all legacy business hashes/Task legacy fingerprint
match and five new Task fieldsNULL; indexes/FKs unchanged, CHECKexact/validated.
Logical ordinals normalized and17 differing CHECKrenderings reparsed by PostgreSQL
TEMP tables only on isolated DB. Restore used no-owner/no-privileges: schema/data
recoverability verified, global role/ACL recovery not rehearsed. Both target
containers/networks removed; backup remains. ai.0002 unapplied in rehearsal.
ROLLOUT EXECUTED13:47:38Z /20:47:38Vietnam: immediate identity/data/zero-other-
connections/targeted-plan gate PASS. No running repository backend was found, no
existing process needed stopping. Ran exactly
`manage.py migrate tasks 0005_task_brief --noinput` with the existing Windows
venv/config.settings/development loader, actual child exit0. Only tasks.0005 was
recorded,36→37 migrations. ai.0002 remains UNAPPLIED and three governance tables
absent. No general migrate/fake/syncdb/manual history edit/rollback/restore.

POSTVERIFICATION:29tables unchanged; Task now has four nullable varchar(2048)
URL columns and nullable numeric(18,0), all with no default. One exact validated
NULL-or-nonnegative CHECK added, existing constraints/FKs/indexes valid and
unchanged. Only expected Task schema/full-row representation, one migration row
and its IDsequence advance differ. Canonical Task legacy hashes match exactly,
all5newfieldsNULL on2oldTasks. Every other business/schema/data/sequence hash
matches. Counts unchanged:5Users,2Sessions,2Profiles,3ProfileMemberships,
3Workspaces,3WorkspaceMembers,2Tasks,0Subtasks,2Assignments,2Invitations,
2Notifications,21AuditLogs;0Deliverables/Reviews/Clients/Invoices/Payments/
AccountSecurityTokens/AIProposal/AIOperation.100authpermissions/25contenttypes/
7adminlogs unchanged. Post_migrate created no extra auth/contenttype rows.

Actual Django check/model drift/targeted migration plan PASS, targetTask plan
empty; the only pending leaf is ai.0002, so do NOT interpret a generic pending
migration warning as approval to run it. Updated Task ORM read2rows in READ ONLY,
no data values printed. Backend started with scripts/start-backend-dev.ps1 and
Vite existing npmdev at127.0.0.1:8000/5173. Anonymous HTTP GET smoke9/9 PASS
13:49:20Z: direct/proxiedhealth200,CSRFbootstrap200,me403,profiles/tasks403,
frontend200; no500. No login/sessioncreation, fixtures, mutationAPI, real email
or AI call. Final snapshot after smoke confirms the same expected delta and
preserved data. Local backend/frontend intentionally remain available for Owner;
launcher PIDs37432/33512 recorded in local-servers.json, not public hosting.

CURRENT TASK VALIDATION: preflight/archive list/full read/restore/portable schema
comparison/targeted rehearsal/targeted development/postchecks/HTTP smoke allPASS,
actual migration/verify process exits0. First isolated connection failure is
preserved honestly above; it did not execute a migration or affect development.
No runtime source changed; prior969backend/1067frontend/43browser suites below
are HISTORICAL, not rerun here. No live/manual authenticated website acceptance,
production/remoteCI/SMTP/AI verification is claimed. Restore rehearsed schema/data
with --no-owner/--no-privileges, not cluster-global roles or grants. Backup remains
restricted outsideGit and must not be deleted before Owner acceptance.

FILES IN THIS ROLLOUT: documentation only—HANDOVER,FRONTEND_GUIDE,DATABASE_SCHEMA,
API_DOCUMENTATION,RBAC_DESIGN,PROGRESS,PROJECT_ROADMAP,REQUIREMENT_STATUS,CHANGELOG,
PROJECT_CONTEXT,DECISION_LOG. Private ignored scripts/evidence in this task folder;
backup outside repository. Preserve initial59dirty paths/main/2c421f1. No code,
applied/candidate migration, SMTP/AI settings, User/Session/business mutation,
Git commit/push/reset/clean/revert or production deployment.

EXACT NEXT STEP: STOP at OWNER UI ACCEPTANCE. Open http://127.0.0.1:5173 and
manually authenticate a legitimate manager; Create→Detail→Edit optional4URLs,
500000VND and18:30 deadline, assign eligible MEMBER, verify assignee read-only
pay and unrelatedMEMBER/VIEWER NULL in Network+hiddenUI. Ordinary Subtask UI is
absent; existing relations are retained. See FRONTEND_GUIDE for full12step flow.
Any records Owner creates during acceptance are REAL development data; only Owner
decides whether to create or clean them. Do not create demo rows automatically.
No automatic AI migration, next feature, reverse migration, restore or public
deployment. Any recovery requires separate Owner approval; reversing Task0005
would discard future entered metadata. Mandatory public approval gate unchanged.

FINAL EVIDENCE13:57:33Z:618 original project files retained, no unexpected source
change; exactly11 affected docs updated,84local Markdown paths valid,
git diff --check0. Same main/2c421f1 and59dirty path/status entries preserved.
Backup size/SHA256/ACL reverified, retained outside repository.0 remaining
resources across both rehearsal runs; local Django/Vite/direct+proxiedhealth
still200. Final-verification.json and final Git status are saved in ignored
rollout evidence. All work complete for this scope; Owner UI acceptance remains.

---

## Historical checkpoint — 2026-11-10 — HT-FE-TASK-COMPENSATION-RBAC-01

**IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION APPROVAL.** Stop at
HT-FE-TASK-COMPENSATION-RBAC-01 OWNER REVIEW GATE. The current Owner
supersedes the earlier broad compensation-read policy: only current authorized
Profile Owner/Admin, Workspace Admin/manager or the valid current Task assignee
may receive expected compensation. Ordinary unassigned MEMBER/VIEWER is redacted.
Task metadata writes remain manager-only; no new Editor authority. The previous
brief candidate, deadline/URLs, Workspace inheritance and other dirty work remain.

Initial main/2c421f19ad0e48f1bc639cfb3743f2079d54f5c1 has56 modified/untracked
paths. Initial hashes/status/diff and READ ONLY development snapshot are retained
under ignored .local_backups/HT-FE-TASK-COMPENSATION-RBAC-01/. No .env read,
development mutation, SMTP/provider call or migration. tasks.0005 and ai.0002
remain outside approved rollout scope. Historical tests below are not current
task results.

DONE: source-backed scope/API audit; all actual Task DTO routes use the common
TaskReadSerializer. Deliverable/Review/Comment/Notification and AI routes expose
references or separate payloads, not Task compensation. TaskAssignment permits
one ACTIVE assignee plus history; assign_task rejects Viewer. Preserve that
domain invariant rather than implementing multiple active assignees.

IMPLEMENTED: shared backend compensation projection and focused security tests;
frontend privacy copy/redaction/cache tests; real isolated browser Network/DOM
checks, broader regressions, final preservation and affected documentation.
Chosen response contract is
canonical exact digit STRING for authorized values, NULL for unauthorized or
unset values. Archived contexts retain existing authorized read-only semantics;
no archived mutation is enabled. Existing same-Profile access must still pass.

VERIFIED IMPLEMENTATION CHECKPOINT: backend access.py/serializers.py now enforce
the live batched field projection, and TaskAdmin excludes this field entirely
from global inspection forms. No model/migration/service change.32new security
tests include populated Deliverable/Review/former-assignee Notification responses,
forged/stale context, live revocation/Viewer downgrade, precision/null and constant
list-query count2versus14rows. React changes are privacy copy plus tests; existing
NULL rendering/normalization/auth cleanup already provide the required behavior.
12 source hashes frozen in tested-source.json;617 original project files are
present, no unexpected changes. Prior dirty code/migrations/AI/SMTP are retained.

Current final targeted164/164 PASS23.863s, run4d1fa79c804d4022a6353d55e9061ea6,
and full PostgreSQL969/969 PASS346.625s, run439368b5fb5743fdb57e87258c737b5b.
Actual Python and launcher exits0; pip/system/model drift/graph/full isolated
chain/owned DB removal PASS. Early targeted161/161 PASS27.935s predates3added
security cases, not counted again. Focused frontend159/159 PASS20.19s; final
full1067/1067 PASS42.25s; TypeScript/Biome100files/build9.12s exits0. Build chunk
597.49kB remains advisory. Initial typecheck failed on unchecked new test indexing;
test assertion optional-chain corrected, no runtime workaround. Initial full
frontend1066PASS/1FAIL was existing unchanged WorkspaceActions immediate-error
focus assertion; unchanged file alone21/21 then unchanged full1067/1067 passed.
Retain all attempts, do not claim this unrelated timing issue was fixed.

Real Brief4/4 PASS45.9s, runa1ec1249352d4d55add1095019cc25cf, actual launcher/
Playwright/backend0 and owned cleanup. Includes UI create/assign/reassign, Owner/
assignee/member/Viewer real Network detail/list redaction, same-user focus refresh
removes prior visible pay, edit/CSRF/IDOR, URLs/deadline/drafts/legacy children,
four-size375/768/1440/812x375 axe0/keyboard/reflow. Mobile375/desktop1440 current
form screenshots were visually inspected, including readable privacy helper and
exact large pay. PNGs remain under the existing Brief suite's ignored screenshot
directory with this runID; current wrapper receipts are in this task's folder.
Broader real isolated regressions all PASS below, no active test process remains.
No development Task API or Owner website acceptance is claimed.

| Current real browser regression | Cases | Run ID |
|---|---|---|
| Work management |7/7 PASS |81db323bceee4306920b27449ecffc7d |
| Full Task/Deliverable/Review acceptance |1/1 PASS |66108a98a9b24c2089a096bc595fe836 |
| Collaboration |7/7 PASS |be4ed2b5ccda41d3b4015593f0f1bb8a |
| Task stability |4/4 PASS |2385c5e862db4037aa8ad020d2015e80 |
| Workspace Members |4/4 PASS |96bcd6a725aa4d53bffac9aa4a332cf7 |
| Organization Members |4/4 PASS |2c54907b2b754cdea503f19c0de241b5 |
| Workspace inheritance |4/4 PASS |3876b16258254197b820c458271bc567 |
| Fake delivery failure/resend |2/2 PASS |7cb076bba24c4b40a12b03b9d5f21921 |
| Auth/CSRF/tenant |6/6 PASS |fe582a9be40445e7976b4584b976cc78 |

Regression39 plus current Brief4 =43/43 across10suites. Every launcher/
Playwright/backend exit0 and owned cleanup confirmed. Final ownership audit:
0 remaining containers/networks across3 backend and10browser runs. Test fixture
mutations only on disposable PostgreSQL; email fake only, provider/live AI absent.
No separate live/development/manual/remoteCI/production verification was run.

READ ONLY preservation at2026-11-10T13:17:12Z: original container49ef9315…,
docker_postgres_data/127.0.0.1:5432/hustlytasker_db/PG16.14 verified. All29-table
data, columns, constraints/indexes/sequences, migration history and cluster
properties exactly match before, excluding transient connections. Aggregate
SHA256 before=after:
`1196f6243a2e8482ecad996b33321dc5a24ab43ffb2c83380c58f42338f65f54`.
36migrations/5Users/2Sessions/2Profiles/3ProfileMemberships/3Workspaces/
3WorkspaceMembers/2Invitations/2Tasks/21AuditLogs, AIProposal/Operation0 retained.
tasks.0005 and ai.0002 remain UNAPPLIED; five Task columns/three AI governance
tables absent. No development restart/ORM/migrate/fake/reset/fixtures/restore/
credential/SMTP/AI config change, no .env read, external mail or provider request.

FILES IN THIS TASK (24paths; previous56dirty paths preserved, final59dirty paths):
backend5: apps/tasks/access.py,admin.py,serializers.py,test_task_brief.py,
new test_compensation_rbac.py. Frontend6: src/features/tasks/TaskForms.tsx,
TaskForms.test.tsx,task-brief.ts; src/pages/tasks.tsx,tasks.test.tsx;
src/services/api/work-management.test.ts. Browser1: e2e/task-brief.spec.ts.
Documentation12: HANDOVER,PROGRESS,PROJECT_ROADMAP,REQUIREMENT_STATUS,CHANGELOG,
API_DOCUMENTATION,RBAC_DESIGN,DATABASE_SCHEMA,FRONTEND_GUIDE,PROJECT_CONTEXT,
DECISION_LOG,design-system/hustlytasker/MASTER. All12 current source hashes
match the tested freeze;617 baseline project files remain, no unexpected changes.
Full local UIUX skill/master and offline focused React cleanup search applied;
no new dependency/design system or auth/cache architecture. Whitespace/local
Markdown path verification passes, evidence retained privately. No Git commit,
push/reset/clean/stash/revert/deploy. Existing applied/candidate migrations,
Task model/services, Workspace inheritance, Gmail config and AI code unchanged.

REMAINING: no implementation blocker. Known unchanged Workspace focus-test timing
failure and597.49kB build advisory are recorded above; no unrelated fix claimed.
No multiple-ACTIVE-assignee feature was added: existing invariant permits only1.
No realtime erasure of earlier authorized browser data is promised; future GETs
revalidate SQL, new NULL replaces cache, current forbidden response hides details,
logout/session/tenant boundaries clear private context under existing policies.

EXACT NEXT STEP: STOP for Owner review of this correction, then a separately
approved controlled tasks.0005 rollout with fresh inventory/backup/restore
rehearsal. ai.0002 is not part of that rollout. Do not run development Task ORM/
routes or claim website acceptance before tasks.0005: columns remain absent.
After that approval/rollout, Owner can create a paid Task as manager, assign a
legitimate MEMBER, inspect assignee read-only pay and unassigned MEMBER/VIEWER
NULL Network/hidden DOM, then reassign and verify former-assignee refresh clears
pay; forbidden PATCH remains denied. No automatic next task or public deploy.

---

## Historical checkpoint — 2026-11-10 — HT-FE-TASK-BRIEF-24H-VI-01 OWNER MIGRATION REVIEW GATE

**CANDIDATE IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION APPROVAL.** Owner authorizes
Task editing brief metadata, Vietnamese/24h deadline UI, ordinary Subtask UI
removal, isolated implementation/migration tests only. No persistent development
migration/fixtures, SMTP/Invitation/inheritance changes, external send/AI or deploy.

Preserve initial30 dirty/untracked inheritance paths on main/
2c421f19ad0e48f1bc639cfb3743f2079d54f5c1.778 original hashes and initial diff/status
saved under ignored .local_backups/HT-FE-TASK-BRIEF-24H-VI-01/. These are prior work,
not disposable changes. At initial audit Task files had no brief/pay fields; TaskAssignment
permits one ACTIVE assignee plus historical rows. Managers edit metadata; current
Task read scope includes Workspace Viewer and other authorized members, who will
also read expected compensation. No new narrower financial RBAC is invented.

SOURCE-BACKED SCHEMA PLAN (within Owner's approved candidate scope): add nullable
raw_video_url/reference_video_url/template_project_url/script_url, HTTP(S)-only,
max2048 characters; clear/omitted optional values remain null. estimated_compensation_vnd
is nullable exact Decimal(18,0)/numeric(18,0), nonnegative CHECK, maximum18 decimal
digits as a technical storage bound, not a payroll/budget rule. API represents
money as canonical decimal DIGIT STRING/null, accepts strict integer/digit input,
rejects floats/bools/exponents/negative/overflow. React never converts money to
Number/float; grouped Vietnamese display retains exact value. Candidate tasks.0005
follows existing0004; only AddField/check, no data backfill or hierarchy removal.
Legacy fields/AI plan contracts unchanged and omitted new fields default null.

ROLLOUT LIMITATION: new Task columns require an independently approved development
migration before starting the updated backend against development or claiming
development Create/Edit/Detail E2E. Ordinary ORM reads would otherwise select
missing columns. Do not hide this with fake migrations or silently apply schema.
Complete/review candidate and isolated tests first, then STOP for rollout approval.
ai.0002_dispatch_governance remains UNAPPLIED in development.

Read-only baseline: same original container49ef9315…/docker_postgres_data/
127.0.0.1:5432/hustlytasker_db,PG16.14/Engine29.8.2;29 tables/36 migrations,
5 Users/2 Sessions/2 Profiles/3 Workspaces/3 WorkspaceMembers/2 Invitations/
2 Tasks. This is newer Owner activity than the previous2-Workspace snapshot.
Private before fingerprint saved; no data values or secrets printed, no .env read.

DONE: backend candidate/model/service/serializer and tests; frontend optional
metadata/strict exact-money DTO/UI + remove ordinary hierarchy controls while
retaining every Task/list/direct detail and backend/API/AI hierarchy; independent
controlled Vietnamese date/calendar+24h minute helper/component. Existing browser
local→UTC deadline policy retained, UTC filters stay UTC. No new dependency/theme;
full UIUX skill/master read by frontend agents and focused offline searches run.
Root owns preservation, browser/harness/test launchers and docs.31 current-task
source hashes are frozen; initial30 dirty inheritance files remain preserved.
Independent review confirms no extra Task scalar-field N+1, money Number coercion,
Task permission change or legacy AI helper change. Legacy helper bodies match HEAD;
new minute helpers are used only for ordinary Task forms/list/detail/filter UI.

ACTUAL CURRENT CHECKS: targeted PostgreSQL132/132 PASS20.268s (run
be892512f7234ba6935148754b64beef), launcher/actual Python0; pip/system/model drift/
graph/full isolated migration-chain and owned DB cleanup PASS. Includes29new brief
tests+3new migration cases. Focused Task frontend164/164 PASS16.22s and final
deadline37/37 PASS7.32s (final full suite also includes strengthened label tests).
Final full PostgreSQL937/937 PASS317.404s,
runfae7c8175a144193be0a86e242f50b1e, launcher/actual Python0 with all harness
checks and owned DB removal. Final frontend1047/1047 PASS42.77s; final TypeScript/
Biome100files/build20.37s exit0,597.46kB chunk advisory. Real final Task brief4/4
PASS33.5s, rune6d3984b769740f28a4e1b97bc25cb94, launcher/Playwright/backend0,
owned removal confirmed. English browser locale + Asia/Ho_Chi_Minh verifies
18:30→11:30Z→18:30,00:00/23:59/clear, exact9007199254740993VND, editor/Viewer
read/deny-edit, link attrs/no external fetch, legacy child preservation, four-size
axe0/reflow, open calendar/keyboard/Escape/focus. Root inspected final mobile calendar
and desktop resource/pay screenshots; full-size originals avoid scaled preview
ambiguity. A verified mobile month-selector clipping issue was fixed by a small
<=639px one-column month/year layout. No JS/backend behavior changed; final full
frontend/build/Brief browser reran after that CSS fix. Typecheck/other ten browser
regressions share the identical JS/backend hashes; their tested behaviors remain
unchanged. Earlier successful Brief run9c53e928…4/4 PASS32.7s is kept, not added
again to final case counts. All checks are now finished, no active test process.

| Real isolated Chromium regression | Cases | Actual summary/run |
|---|---|---|
| Work management/legacy hierarchy API |7/7 PASS |1.7m;19cc727615ef495ca4f002a964662910 |
| Full Task→Deliverable→Review acceptance |1/1 PASS |39.9s;6e624d8e9774494e91d12c0c15a3bd66 |
| Collaboration |7/7 PASS |1.4m;35c412f47f384af28d2f3aa1889b135c |
| AI Generator fixture/confirmation |4/4 PASS |41.1s;2acfac7abc094fcfb082643fc0b61d26 |
| Task stability/session draft |4/4 PASS |23.1s;26b7d8644a5c4203b9158eadbc59632c |
| Workspace Members |4/4 PASS |38.1s;48406c97053241ea9fbbb22466de70e5 |
| Organization Members |4/4 PASS |46.6s;50ed111344ba457fb73fcf9ab552fa8e |
| Workspace inheritance |4/4 PASS |33.0s;5d12cf3fbadb41a18a63aa22a8a90393 |
| Fake mail failure/resend |2/2 PASS |11.6s;bed624949dc34b19afbf90714eebc476 |
| Auth/session/CSRF/tenant |6/6 PASS |46.2s;e81331ee91414ebd86811b03b508ea44 |

Regression subtotal43/43 plus final Brief4/4 =47/47 across11 suites. Every actual
launcher/Playwright/isolated backend exit0, owned DB/resources removed. Fixtures
only exist on fresh owned PostgreSQL, fake locmem only; no live provider/mail.
Positive business mutations use React; API calls are fixture/readback/security
negative checks, and obsolete UI-create-child tests now verify absence plus
unchanged historical backend child data, not a fabricated UI Subtask journey.
All receipts/failed attempts retained under unique tags; no unrun PASS claim.

Earlier failures are preserved with unique attempt tags, not reported as PASS:
initial deadline37 had36 PASS/1 FAIL because abbreviated table header lacked full
Vietnamese accessible name; fixed runtime aria-label with assertion retained.
Initial real browser runaca0909de6e04a078eba971a30b1700b1 FAIL/3 NOT RUN because
month label included option text. Added exact accessible month/year labels,
strengthened unit assertions; no relaxed browser assertions. Initial full
frontend1047 had1038 PASS/9 FAIL, all old session-stability selectors expecting
old priority/datetime-local input. Adapted test driver to actual new controls and
added URL/pay draft/privacy checks while preserving same-node/request/cache/403
assertions. No AuthProvider/product workaround. Second frontend had1046 PASS/
1FAIL and focused175 had174PASS/1FAIL because global'Mức ưu tiên' matched both
filter and reopened modal. Scoped the SAME blank/MEDIUM assertions to that modal;
final full1047/1047 PASS, no runtime change. All original attempt logs/receipts
remain. No functional implementation blocker remains; rollout approval is still
required and not implied by these isolated results.

PRESERVATION at2026-11-10T12:34:44Z: READ ONLY comparison exactly matches all29
development tables' data/columns/constraints/indexes/sequences/history/cluster
properties except transient connections. Original container/volume/loopback and
36 migrations/5 Users/2 Sessions/2 Profiles/3 memberships/3 Workspaces/3 WorkspaceMembers/
2 Invitations/2 Tasks/21 AuditLogs retained; AI0. tasks.0005 andai.0002 UNAPPLIED,
new five Task columns and three AI governance tables absent. No development
restart/migrate/fake/reset/restore/fixtures/User/Session mutation, no SMTP/env/key/
AI/settings change or external send/call. Ownership audit0 resources across
2backend+13browser runs (including failed/superseded Brief attempts).

### Files changed in this task

Backend8 (backend/apps/tasks/): models.py,serializers.py,services.py,test_api.py;
new brief.py,migrations/0005_task_brief.py,test_task_brief.py,test_brief_migrations.py.
Frontend17 (frontend/src/): features/tasks/TaskForms.tsx,TaskForms.test.tsx;
new TaskDeadlineInput.tsx,TaskDeadlineInput.css,TaskDeadlineInput.test.tsx,
task-deadline.ts,task-deadline.test.ts,task-brief.ts,task-brief.test.ts;
pages/tasks.tsx,tasks.test.tsx,tenants.tsx(one copyline); services/api/client.ts,
work-management.ts,work-management.test.ts; app/session-stability.test.tsx; styles.css.
Browser/harness6: new frontend/e2e/task-brief.spec.ts,task-deadline.ts;
adapted work-management.spec.ts,mvp-acceptance.spec.ts,task-stability.spec.ts;
scripts/test-frontend-integration.ps1 (new suite only, previous inheritance intact).
Documentation12: HANDOVER,PROGRESS,PROJECT_ROADMAP,REQUIREMENT_STATUS,CHANGELOG,
FRONTEND_GUIDE,API_DOCUMENTATION,DATABASE_SCHEMA,RBAC_DESIGN,DECISION_LOG,
PROJECT_CONTEXT,design-system/hustlytasker/MASTER.43 task files; initial30dirty
paths preserved,778 originals,31 frozen code hashes; no unrelated changes.
Shared prior-dirty files are extended deliberately; prior Workspace domain/
Invitation/AI/auth services/models/applied migrations and independent tests stay
unchanged. See source-preservation-result.json and regression receipts. No commit,
push/reset/clean/stash/revert/deploy, dependency or new provider/frontend framework.
Final preservation check:778 original files present,0 unexpected changes, all31
frozen source hashes match. Documentation12files/85local Markdown paths valid;
git diff --check exit0. No missing-link/whitespace blocker.

### Exact safe continuation / Owner decision

STOP at HT-FE-TASK-BRIEF-24H-VI-01 OWNER MIGRATION REVIEW GATE. Candidate is fully
verified in isolation; development rollout and direct website acceptance NOT DONE.
Owner must approve a separate controlled tasks.0005 rollout with fresh target
inventory/backup/restore rehearsal before restarting updated backend. Targeted
future commands are `python manage.py migrate tasks 0005_task_brief --plan` then,
only after that approval/safety gate, the same target without --plan. Never run
untargeted migrate or apply ai.0002 here. No automatic rollback; reversing this
candidate later discards entered brief metadata. No live SMTP/AI test or deploy.

After approved rollout: legitimate Owner/Admin/Workspace Manager Create→Edit→
Detail, verify resource links/exact VND and18:30 local time; assign eligible
Editor and verify read/execute while metadata Create/Edit stays denied. Authorized
At this historical checkpoint Viewer also read pay; that visibility policy is
now superseded by HT-FE-TASK-COMPENSATION-RBAC-01 at the top of this file. Existing
children read as regular Tasks, no hierarchy UI; separate AI proposal preview
still keeps explicit hierarchy and legacy precision to avoid silently changing
AI contracts. Backend/API cleanup of Subtasks, wider AI/Workspace localization,
remote CI, genuine Gmail/manual production verification remain outside this task.
Current build chunk597.46kB advisory is recorded, not a deployment-ready claim.
Do not repeat completed checks/start the rollout or another task autonomously.
Mandatory public/production Owner approval question in AGENTS remains unchanged.

---

## Historical checkpoint — 2026-11-10 — HT-FE-WORKSPACE-INHERITANCE-01 OWNER REVIEW GATE

**IMPLEMENTATION COMPLETE — OWNER REVIEW GATE.** Owner approves
Workspace role snapshots on creation, confirmed initial MEMBER selection and
current-month MEMBER onboarding only after successful Profile invitation accept.
This supersedes older no-auto-join statements only within that approved scope.
No development mutation/migration, real email, provider call or deployment.
Owner reports Gmail SMTP now works; preserve that configuration without reading
`.env`, sending mail or treating the previous delivery blocker as current evidence.

Initial main/2c421f19ad0e48f1bc639cfb3743f2079d54f5c1 is CLEAN;772 original
file hashes are preserved under ignored `.local_backups/HT-FE-WORKSPACE-INHERITANCE-01/`.
Current read-only development baseline: original container49ef9315…,
docker_postgres_data,127.0.0.1:5432,hustlytasker_db,PG16.14/Engine29.8.2;
29 tables/36 migrations/5 Users/2 Sessions/2 Profiles/3 ProfileMemberships/
2 Workspaces/2 WorkspaceMembers/2 Invitations/2 Tasks/19 AuditLogs.
`ai.0002_dispatch_governance` remains UNAPPLIED. Full private data/schema/history
snapshot is saved as development-before.json; do not dump its payload.

DONE: actual Workspace.period is canonical first-of-month with unique
(Profile,period); existing Django timezone is UTC. Exact current month can be
resolved reliably, without latest(created_at), a current pointer or migration.
Only Profile Owner/Admin create Workspaces. They already inherit governance;
ordinary Profile Members need active direct ADMIN/MEMBER/VIEWER assignments.
Services serialize same-Profile writes using Profile-first locks. Invitation
accept currently creates/reactivates a compatible Profile membership and revokes
stale Workspace access; its email delivery path is unchanged.

DONE: backend optional source_workspace_id / initial_profile_membership_ids
on existing POST; manager-only paginated read-only workspace-inheritance preview;
atomic snapshot grants through existing add service; current ACTIVE month grant
after accept only when no current assignment history exists (never reactivate a
revoked row). Compatible Profile rejoin is allowed by the approved create/activate
wording, but never restores an existing current Workspace assignment. No login
hook or background grants. Explicit source selection may use a readable archived
Workspace because it is only a snapshot read; current autojoin target must ACTIVE.

Frontend reuses existing Workspace create modal/design tokens, explicit source
pagination and server preview, and first-Workspace confirmed MEMBER selections.
No automatic source inference, tasks copied, new permission system or source row
mutation. Backend/frontend/browser agents own separate code files; root owns
inventory, retained test launchers, review and docs. Full UIUX skill/master read;
frontend agent ran focused form-selection and React async cleanup searches offline.

IMPLEMENTATION AND VERIFICATION DONE:19 code/test/harness hashes frozen
in tested-source.json. Backend adds32 new tests including3 concurrency; frontend
adds47 contract/component cases; browser adds4 real isolated cases. Independent
source review found no concrete privilege/transaction defect. Final focused
frontend68/68 PASS13.28s across3 actual files; TypeScript/Biome91files exit0.
Final full frontend955/955 PASS35.94s; build9.17s exit0 (584.59kB existing chunk
advisory). Targeted PostgreSQL132/132 PASS126.544s, launcher/actual Python0;
dependency/Django/model drift/graph/isolated full chain and owned DB cleanup PASS.
Full PostgreSQL905/905 PASS319.254s, launcher/actual Python0 (run
d5867f1b3807497c8fd1a305ddb3919e); same dependency/system/model-drift/graph/full
isolated migration-chain checks and owned DB removal PASS. Targeted run is
f80391630c644af6b68428470fd53029. PG137 events are intentional disposable cleanup,
not the independently recorded Python exit0. Isolated migration-chain checks do
not imply applying ai.0002 to persistent development.

| Final real Chromium suite | Result | Run |
|---|---|---|
| Inheritance/first Workspace/current acceptance |4/4 PASS29.6s |7ce6184a11e843fe8ae986271fb5fe46 |
| Workspace Members |4/4 PASS31.3s |7158e46632474911bdb8ccf37fb9beb2 |
| Organization Members |4/4 PASS40.7s |bb2fefa649434d049169764bf727e344 |
| Fake failure/explicit resend |2/2 PASS10.8s |84989852df8444888744c8ca22374447 |
| Task stability |4/4 PASS19.6s |7efee421f6704307bb6cfe720bdb1b9b |
| Auth/session/CSRF/tenant |6/6 PASS36.9s |a6b8bde8e84041aaa3f77634252c4b45 |

Final browser aggregate24/24; every launcher/Playwright/backend0 and owned DB/
resource removal confirmed. Positives use actual React interactions/Django/PG;
API is only fixture-independent readback/security negatives. Invitation transport
is locmem, not genuine Gmail. Four-size375/768/1440/812x375 reduced-motion/axe
WCAG2/2.1 AA0, reflow, keyboard/native-dialog Escape/focus PASS. Root inspected
mobile/desktop scrolled role-preview PNGs in ignored screenshots/7ce6184….
First successful inheritance run292bf98da7cf410a96cb8ec02549b1eb4/4 PASS43.3s
is retained separately; artifact-only rerun scrolls the preview into screenshots
instead of capturing form top. Runtime stayed unchanged. Other collaboration/AI
browser suites, remote CI, live mail and Owner manual website writes were NOT run.
Root private run-check.ps1 retains actual launcher/process receipts; backend
child exit codes are independently obtained from Docker die events.

Earlier failures are never called PASS: backend132
methods ran104.340s with2 errors in one subtest method, caused only by uppercase
synthetic recipient-email fixture (False/True) violating existing normalized
identity rules. Fixed fixture `.strip().casefold()`; runtime policy unchanged.
First browser exited before readiness because fixture tried active Workspace
membership after already-inactive Profile membership. Fixed seed order to create
valid rows then simulate Profile revocation; no model invariant weakened.
Initial typecheck exit2 test-only TS errors fixed; UI19 already passed before final
request-identity guard. Final68/68 covers that final guard. Private unprivileged
initial Docker/script diagnostics denied pipe/execution policy; approved isolated
launcher uses explicit -ExecutionPolicy Bypass and permitted Docker access.
Initial full frontend955 had954 PASS/1 FAIL: old standalone Workspace-page fixture
lacked the now-required actual AuthProvider. Test now uses real provider plus
authenticated guard and synthetic me response, preserving403/hide-create assertion.
No runtime patch was needed; final955/955 and typecheck/lint pass. Initial failed
frontend raw logs/process receipt remain as attempt-1-Frontend.*. Earlier failed
backend/browser/typecheck raw files were superseded by reruns (the initial copy
loop did not preserve them); their exact returned tool results/run IDs and causes
are transparently transcribed in attempt-1-summary.json, not fabricated raw logs.
A private
hash-check helper initially wrapped JSON arrays incorrectly; corrected only its
array handling, then independently verified all frozen hashes. No source drift.

PRESERVATION VERIFIED at2026-11-10T11:12:55Z: READ ONLY after snapshot exactly
matches all29 tables' data/schema/constraints/indexes/sequences/history and
cluster properties, excluding transient connections. Same original identity,
36 migrations/5 Users/2 Sessions and Owner business rows retained; AI0,
ai.0002 UNAPPLIED/three tables absent. No development service restart, credential
read/change, fixtures, SMTP send/config change, rollback or migration. Final
ownership-label audit finds0 containers/networks across3 backend+8 browser runs,
including failed attempts.772 original files preserved,0 unexpected/missing files,
all19 frozen hashes stable. Models/migrations/settings/AI/AuthProvider/README/
AGENTS and existing mail-delivery implementation are unchanged.

### Files changed in this task

Backend6: apps/workspace/services.py, invitation_services.py, serializers.py,
views.py, urls.py, new test_workspace_inheritance.py (all under backend/).
Frontend10: features/workspaces/WorkspaceCreate.tsx, new WorkspaceMembershipSetup.tsx
and WorkspaceInheritance.test.tsx; services/api/work-management.ts, client.ts,
new workspace-inheritance.ts and workspace-inheritance.test.ts; pages/tenants.tsx,
pages/tasks.test.tsx (auth fixture only), styles.css (all under frontend/src/).
Browser/harness3: new frontend/e2e/workspace-inheritance.spec.ts,
scripts/frontend_integration.py, scripts/test-frontend-integration.ps1.
Documentation11: HANDOVER,PROGRESS,PROJECT_ROADMAP,REQUIREMENT_STATUS,CHANGELOG,
FRONTEND_GUIDE,API_DOCUMENTATION,RBAC_DESIGN,DATABASE_SCHEMA,DECISION_LOG,
PROJECT_CONTEXT. No new model/migration/dependency/design system.
Private evidence includes before/after snapshots, source manifests, process/child
receipts, retained attempts, screenshot PNGs, cleanup and documentation checks;
never dump private fingerprint payloads.30 total task files, no unrelated changes.
Final documentation check:11 affected files,84 local Markdown paths valid,
git diff --check exit0. No whitespace/link blocker remains.

### Exact safe continuation

No implementation blocker or remaining automated check in approved scope. Owner
manual acceptance and genuine Gmail delivery are not claimed. Build chunk584.59kB
is an advisory, no unrelated bundling rewrite. Owner uses existing local startup,
then create Workspace → explicit source → verify roles/exclusions → submit once →
open existing Members section. Source Task/roles remain unchanged; first Workspace
requires selected MEMBER confirmation. Invitation autojoin uses current UTC month,
not local browser month or latest creation. Existing revoked current rows require
intentional direct-add; Profile managers retain their inherited authority.
No commit/push/reset/clean/deploy, live AI/provider or ai.0002 rollout authorized.
**STOP: HT-FE-WORKSPACE-INHERITANCE-01 — OWNER REVIEW GATE.** Do not repeat completed
checks or start another task without a new Owner instruction. Mandatory public/
production approval gate in AGENTS remains intact.

---

## Historical checkpoint — 2026-11-09 — HT-FE-INVITATION-DELIVERY-FIX-01 OWNER REVIEW GATE

**APPLICATION FIX VERIFIED — REAL EMAIL CONFIGURATION PENDING OWNER.**
Investigation and safe UI fixes are verified. Genuine delivery remains blocked
by Owner SMTP/provider configuration and separate real-send authorization.
Do not call this genuine-email completion or silently enable simulated delivery.

Owner reports real development POST Profile invitations503/generic delivery
unavailable and no visible row. Preserve initial CLEAN main/0f71ce502377c032c84fd4adc067370ff9b0e4c9;
770 originals hashed in ignored .local_backups/HT-FE-INVITATION-DELIVERY-FIX-01/.
No persistent development write/migration, AI flag/call, real external mail,
credential change, commit/push or deployment authorized.

ROOT CAUSE VERIFIED: existing .env loader + existing venv Django settings
preflight reports development, mailer_kind console, credential-email preflight
false; SMTP host/username/password absent. Only presence/classification was
emitted, no .env values. An initial unprivileged venv run exited103; permitted
read-only elevated diagnostic exited0 with no stderr/network/send. Template
inspection earlier printed prefilled .env.example values once; do not repeat
that raw read or claim all template output was sanitized. Credentials unchanged.
Console/dummy/filebased are intentionally rejected by common/email_delivery.py
to prevent credential-token logs/false delivery. create_profile_invitation checks
this inside atomic BEFORE token/Invitation/audit creation. Do not weaken guard
or silently use locmem to pretend genuine email works.

READ-ONLY DEVELOPMENT: same original container/volume/loopback/database identity
verified; current baseline29 tables/36 migrations/5 Users/2 Sessions/2 Profiles/
2 ProfileMemberships/1 Workspace/1 Task/4 AuditLogs. Invitations0 and invitation
audits0 (no PENDING/FAILED hidden); ai.0002 unapplied. This is newer Owner data,
not the previous4-User/1-Profile checkpoint. Snapshot/aggregated Invitation states
stored privately as development-before.json / invitation-inventory.json.
Existing development-named logs were scanned for the static error marker only;
no matching stored marker found, Owner interactive terminal log not accessible.
No persistent POST replay was attempted. Source+actual settings preflight+empty
Invitation/audit inventory identify pre-insert failure rather than postcommit.

POSTCOMMIT PATH IS DIFFERENT: configured transport failure after transaction
on_commit keeps PENDING+delivery FAILED and audit, then returns generic503.
Backend/frontend lists do not filter delivery FAILED. Existing pending create
conflicts409; resend rotates ID/token and revokes old row, no automatic retry.
No backend runtime defect found; real SMTP setup requires Owner configuration.

IMPLEMENTED AND VERIFIED:
- New test_invitation_delivery_api.py10 real-commit/fake transport tests cover
  preflight/postcommit503, list visibility/duplicate/resend and auth/CSRF. Backend
  Invitation suite48/48 PASS60.654s, launcher/actual Python0 independently recorded;
  pip/Django/model drift/isolated full-chain/owned cleanup PASS. Backend runtime
  settings/common sender/services/views unchanged; no full backend rerun needed.
- OrganizationMembers.tsx/test fix explicit mutation page reset
  to1 (new/replacement/FAILED rows otherwise offpage), persistent truthful resend
  error notice and configuration-aware503 recovery without hiding commit doubt.
  Normal refetch must preserve current page/form; no new API/RBAC/schema.
- Existing frontend_integration.py/test-frontend-integration.ps1
  + new invitation-delivery-failure.spec.ts. Dedicated test-only serve mode uses
  ownership-checked locmem fail-once for synthetic recipient, never SMTP/development.
- Seven source/config/test files frozen in tested-source.json, including only
  clarifying comments in .env.example; every original assignment/value matches
  HEAD (template-preservation.json). Private .env/settings/credentials unchanged.
  Final component32/32
  PASS15.69s; typecheck/Biome86files/build8.73s exit0. Earlier focused150 run had
 145 PASS/5 FAIL because pagination helper retained a detached Page1 nav after
  loading Page2; fixed test-only by reacquiring live navigation, with all row/
  draft/no-retry/error assertions retained. attempt-1 logs remain, not PASS.
- Root owns diagnostics, runners and documentation. Full skill/master previously
  read; actual offline UIUX error-recovery/feedback/accessibility search applied.

### Final actual test evidence

| Check | Actual result |
|---|---|
| Invitation PostgreSQL |48/48 PASS60.654s; run1c7bbea18b8f4eb8bd4923e5a055eb3d; launcher/actual Python0, dependency/Django/drift/isolated full chain and owned DB cleanup PASS |
| Final component |32/32 PASS15.69s |
| Full frontend (one run) |908/908 PASS34.53s,26 files, launcher0 |
| Final quality | TypeScript/Biome86files/build exit0, build8.73s; existing575.80kB chunk advisory retained |
| Real fake-delivery browser |2/2 PASS11.6s, run7e208697293644eda647ebe746731131; real HTTP503 commit/FAILED/reload/duplicate409 and UI resend200/new ID/fake SENT/replay409 |
| Existing Profile Members |4/4 PASS43.7s, run50f59422dc2244dcaa4606a9db587747 |
| Existing Workspace access |4/4 PASS36.4s, run5fbbaa8a162f43d390477bb4a2ccd6fa |
| Existing Task stability |4/4 PASS22.6s, run82a615665d004214b7f5a3fe4eccc488 |
| Existing Auth/CSRF/tenant |6/6 PASS44.9s, run1b315509f1414b0baa71463e81039907 |
| Browser exit/cleanup |20/20 final cases, every launcher/Playwright/backend0; owned DB/resources removed |

New browser positives use real React/Django/isolated PostgreSQL and private
locmem fail-once transport, not mocked HTTP. It allows exactly one expected
Invitation503 while other500s still fail. It never contacts SMTP or proves
mailbox delivery. First failure-browser attempt had1 PASS/1 FAIL due test-only
resend201 expectation; actual source/docs say200. Corrected exact assertion,
kept all rotation/FAILED/duplicate/replay/no-auto-retry checks and retained logs.
The initial focused150 run's5 stale-nav failures described above are also kept.
No failed attempt is reported as PASS. Other browser suites and full backend
were not rerun; prior863/902/18 remain historical. Backend application runtime
is unchanged, so48 targeted real-commit/security regressions are proportional.

### Final preservation and changed files

At2026-11-09T09:15:53Z final READ ONLY snapshot exactly matches all original
29-table data/schema/constraints/indexes/sequences/history/cluster properties,
excluding transient connections.36 migrations/5 Users/2 Sessions/2 Profiles/
2 memberships/1 Workspace/Task/4 AuditLogs retained. WorkspaceMember/Invitation/
AI0, invitation audit0. ai.0002 remains UNAPPLIED and its three tables absent.
Same original container/volume/loopback verified; no development service restart,
fixture, rollback, schema or credentials change.0 owned containers/networks
remain across the backend and all6browser attempts (7groups total).
770-file comparison:0 missing/unexpected changes, all7 final hashes stable;
backend runtime/models/migrations/AuthProvider/Workspace/AI/AGENTS/README preserved.
All template assignments unchanged; .env.example comments alone explain the
console guard. Private .env was read only through the approved loader into
process memory for presence/preflight checks, not modified or echoed.

Task changes13 files:7 source/config/test and6 docs. Existing:
.env.example (comments only); frontend/src/features/members/OrganizationMembers.tsx
and OrganizationMembers.test.tsx; scripts/frontend_integration.py and
scripts/test-frontend-integration.ps1. New: backend/apps/workspace/test_invitation_delivery_api.py
and frontend/e2e/invitation-delivery-failure.spec.ts. Docs: HANDOVER,FRONTEND_GUIDE,
PROGRESS,CHANGELOG,PROJECT_ROADMAP,REQUIREMENT_STATUS. No source settings/common
mailer/services/views/filters or API contracts changed. Ignored evidence directory
contains sanitized settings/presence/log-review, aggregate Invitation inventory,
before/after snapshots, template/hash proofs, process receipts and cleanup.
Final local-link/whitespace checks are recorded in documentation-check-result.json.

### Exact safe continuation / Owner input

Real SMTP remains UNCONFIGURED/UNVERIFIED. Owner must select an approved SMTP
service/relay, privately fill the exact variables in FRONTEND_GUIDE and restart
the existing --noreload backend. ValidateOnly/Check verify syntax/Django only,
not SMTP auth or delivery. Never paste passwords here or change unrelated Django/
PostgreSQL credentials. No paid service/account/key was created or selected.
Before any genuine delivery test, get explicit Owner authorization naming the
intended recipient/send. Only then manually create a new invitation (current
development has none), or resend a future persisted pending row after checking
history. Check SMTP acceptance and actual recipient mailbox separately.
Until that configuration/authorization arrives, do not repeat the development
POST, send mail, bypass the guard or claim the503 is gone. Application work in
this scope is finished; no further autonomous task/rollout is authorized.
**STOP: HT-FE-INVITATION-DELIVERY-FIX-01 — OWNER REVIEW GATE.**

---

## Historical checkpoint — 2026-11-09 — HT-FE-WORKSPACE-MEMBERS-01 OWNER REVIEW GATE

**IMPLEMENTATION COMPLETE — OWNER REVIEW GATE.** No implementation blocker in
this approved scope. Owner manual website acceptance and real email remain
unverified; no next task, migration rollout or deployment has started.

Owner authorizes minimal Workspace access/member React integration and any
essential migration-free API gap only. Initial repository is CLEAN on main,
HEAD c835904d4dca1b75299e0b07b9317c044e05c699 (Owner committed prior work).
765 original file hashes/status are Git-ignored under
.local_backups/HT-FE-WORKSPACE-MEMBERS-01/. No commit/reset/stash/credentials,
development writes/migrations, AI flag/provider, or deployment authorized.
ai.0002 must remain UNAPPLIED. Preserve Members-01 and Task stability completion.

AUDIT DONE — source-backed matrix shared before code:
- Real WorkspaceMember(User FK, unique workspace+user), ADMIN/MEMBER(Editor)/
  VIEWER; legacy OWNER fails closed. Profile Owner/Admin inherit all same-Profile
  Workspace read/management without explicit rows. Profile MEMBER needs an active
  supported WorkspaceMember; no automatic grant on Profile acceptance/create.
- Profile Owner/Admin assign/manage all3 Workspace roles. Workspace ADMIN only
  MEMBER/VIEWER and cannot update/revoke existing ADMIN. No invented last-WS-Admin
  rule or target-Profile-Owner protection; removing an explicit manager row does
  not remove inherited Profile authority. Archived managers may read, not mutate.
- Existing GET/POST members + PATCH/DELETE members/{membership_id} are reused.
  POST target_profile_membership_id/role =>201 new,200 reactivate,409 duplicate;
  PATCH role=>200, DELETE soft revoke=>204. Current services lock/revalidate/audit.
- Tasks only assign active Profile MEMBER + Workspace MEMBER; actual current
  assignment/state still required for execution. Revoke/downgrade preserves
  Task/TaskAssignment/Deliverable/Review/status; regrant can make old active
  assignments effective again. No auto-unassignment is claimed or added.

IMPLEMENTED AND VERIFIED:
- Backend workspace access/serializers/views/urls, new test_workspace_access_api.py
  (24 tests) and additive expected DTO fields in workspace/test_write_api.py and
  tasks/test_identity_api.py. New GET member-candidates and GET members capability envelope;
  no models/migrations/services changes. Active same-Profile candidate identity,
  no active WS row, sanitized labels and role ceilings; archived candidates empty.
- Extended WorkspaceMembers.tsx + new34 tests reuse the inline section,
  native dialogs, User/Profile/Workspace scope, nonoptimistic grant/role/revoke.
- New workspace-access.ts +67 tests reuse the existing transport/CSRF. Tenant
  page adds a discoverable #workspace-members anchor and current User scope;
  safe static role/target errors, new isolated runner suite and4-case real E2E.
  No second API client, route/store or invitation-by-email workflow.
- Root read full skill/master and executed offline UX confirmation/success search
  and React async-cleanup searches via existing dependency image. Existing
  tokens/keyboard/dialog patterns retained. Native fieldset action grouping and
  one small CSS reset preserve existing spacing without a new theme.
  No new design system, SDK or infrastructure. Local Python PATH absence is
  bypassed with existing isolated Python image, not venv installation/recreation.

READ-ONLY DEVELOPMENT BASELINE: original container49ef9315..., volume
docker_postgres_data,127.0.0.1:5432,hustlytasker_db,PG16.14/Engine29.8.2 verified.
29 tables/36 migrations/4 Users/2 Sessions/1 Profile/membership/Workspace/Task/
3 AuditLogs; WorkspaceMember0,Invitation0,AI0; ai.0002 unapplied. Snapshot stored
as development-before.json; never print its row hashes/whole payload.

### Actual verification and retained earlier attempts

| Check | Actual current-task evidence |
|---|---|
| Backend targeted |95/95 PASS9.634s, run78fe5a21db67485b929f1c2b46b5d075 |
| Full isolated backend (once) |863/863 PASS294.428s, run748db0386bde47ac99acb1dea2aeb720 |
| Backend safety/checks | Both launcher/actual Python0 independently recorded; pip/Django/model drift/graph/full isolated chain and owned DB removal PASS. PG137 is intentional disposable-container cleanup |
| New frontend API |67/67 PASS3.76s, mocked DTO/transport checks, launcher0 |
| Final Workspace UI |34/34 PASS12.40s, includes final semantic markup, launcher0 |
| Broader frontend (once) |902/902 PASS51.11s,26 files, launcher0; before final semantic-only fieldset/CSS reset. No mutation handler/business logic changed afterward |
| Final quality | TypeScript/Biome85 files/build exit0, build8.58s; existing575.27kB chunk advisory remains, no unrelated bundle refactor |
| Workspace real Chromium |4/4 PASS39.1s, runab941585c1e94477ae8d1d951e04a374, first run |
| Profile Members regression |4/4 PASS46.3s, runcfcf1c4def564696af6ca5a9c3446dd8 |
| Task stability regression |4/4 PASS20.3s, run9a56ad93957241c3b627f408c2e89b85 |
| Auth/CSRF/tenant foundation |6/6 PASS45.3s, runf5ccc4c5d8ee402fa07076269b4d6e9e |
| Browser exits/cleanup |18/18 actual Chromium cases, each launcher/Playwright/backend0 and owned DB/resources removed |
| Responsive/accessibility |375/768/1440/812x375 keyboard/focus/reflow/reduced-motion/axe PASS;375/1440 screenshots visually inspected |

Full frontend source hashes and exact two-file semantic follow-up are retained
as frontend-full-source.json / frontend-semantic-followup.json. Final34, quality
and all18 browser tests verify that last markup; broad902 is not misrepresented
as running again on an identical final hash. All16 final source hashes match
tested-source.json; backend7 matches backend-tested-source.json.

Initial backend72-discovery attempt failed on test import/required Task fixture
and additive response-envelope expectation; fixed test-only. Initial focused
frontend179 ran173 PASS/6 FAIL: corrected tests assert absence of private data
rather than disabled-query metadata, and wait for actual batched DOM/effects.
All hidden-state/abort/stale-submit assertions remain. Initial quality fixes
remove invalid Testing Library exact options, make error-focus dependencies real
and use native fieldset grouping/CSS reset. No suppressions or policy weakening.
attempt-1/attempt-2/before-semantic logs remain; no failed attempt is called PASS.

The new browser journey performs real React invitation/registration/acceptance,
Workspace Editor grant, Task create/assign/Start, Viewer/Editor update and revoke.
Read-back/negative authorization probes alone use direct API. Locmem code
extraction is private test-only and in memory; no external email/provider calls.
Revoke removes stale recipient content/returns404 while Task/assignment remain.
Same-node grant/Task forms survive real focus/visibility refresh. Other old
collaboration/work-management/AI browser suites were not rerun; their prior
results stay historical, while full current backend/frontend regressions pass.

### Final preservation and files changed

At2026-11-09T08:17:28Z the READ ONLY development snapshot exactly matches every
original29-table data/schema/constraint/index/sequence/history/cluster property,
excluding transient connections.36 migrations/4 Users/2 Sessions/1 Profile/
membership/Workspace/Task/3 AuditLogs retained; WorkspaceMember/Invitation/AI0.
ai.0002 remains UNAPPLIED with its three tables absent. Original container,
volume and loopback binding verified; no services/volumes restarted or deleted.
All seven isolated backend attempts/browser runs have0 owned containers/networks.
765-file comparison has0 missing/unexpected changes;16 frozen code hashes match.
AI/models/migrations/services/AuthProvider/AGENTS/README and other source preserved.
No .env/credentials read, persistent fixture, AI flag/call, commit or push.

Task changes26 files:16 code/test and10 affected docs. Existing backend:
apps/workspace/{access,serializers,views,urls,test_write_api}.py and
apps/tasks/test_identity_api.py; new apps/workspace/test_workspace_access_api.py.
Existing frontend: src/features/workspaces/WorkspaceMembers.tsx,
src/pages/tenants.tsx,src/services/api/client.ts,src/styles.css. New frontend:
src/features/workspaces/WorkspaceMembers.test.tsx; src/services/api/workspace-access.ts
and workspace-access.test.ts; e2e/workspace-members.spec.ts. Existing runner:
scripts/test-frontend-integration.ps1 (suite mapping only; no new fixture setup).
Docs: HANDOVER,PROGRESS,PROJECT_ROADMAP,REQUIREMENT_STATUS,CHANGELOG,
API_DOCUMENTATION,RBAC_DESIGN,FRONTEND_GUIDE,PROJECT_CONTEXT,FRONTEND_MVP_ACCEPTANCE.
Ignored evidence holds all receipts, snapshots/hashes, cleanup and final link/
whitespace verification. No new database schema documentation is needed.

### Limits and exact next step

REAL EMAIL DELIVERY NOT VERIFIED; invitation tests use locmem. Profile role/
remove, recipient inbox/preview, live AI, production and remote CI are not newly
implemented/verified. Broader frontend semantic-follow-up distinction above is
intentional; no extra full-suite repeat was needed for two markup-only files.
Manual Owner website acceptance remains PENDING. Existing process-local throttle
and large bundle limits remain; no production-ready claim.

Owner next follows the Workspace section in FRONTEND_GUIDE: invite/explicit
Profile accept, open intended Workspace, grant Editor, assign/Start, confirm
Viewer update/revoke and verify access/history. Those real development writes
were NOT performed by the agent. No code work remains in this approved task.
Suggested later priority is Owner acceptance then separately scoped Profile
membership role/remove governance/API/UI; do not invent those contracts here.
Await a new Owner instruction. Do not rerun unchanged tests/start another task
or apply ai.0002. **STOP: HT-FE-WORKSPACE-MEMBERS-01 — OWNER REVIEW GATE.**

---

## Historical checkpoint — 2026-11-08 — HT-FE-MEMBERS-01 OWNER REVIEW GATE

**IMPLEMENTATION COMPLETE — OWNER REVIEW GATE.** Manual Owner website acceptance
and real email delivery remain unverified. No next task or rollout has started.

Owner authorizes React organization Members/Invitation integration and a minimal
migration-free additive API only if needed. Preserve all existing dirty work on
main/32ccad220bee20540ba7a0e0f6f532250139d48c. Initial757 file hashes/status are
Git-ignored in .local_backups/HT-FE-MEMBERS-01/. Original development identity/
volume/loopback verified; read-only baseline29 tables/36 migrations/4 Users/
2 Sessions/1 Profile/membership/Workspace/Task/3 AuditLogs/0 Invitations or AI.
No .env/credential or development write. ai.0002 remains UNAPPLIED; no AI04D,
new schema/migration, provider flag/call or deployment authorized.

AUDIT DONE: existing Invitation list/create/detail/resend/revoke/accept/decline
are real, session+CSRF protected, role/tenant/recipient checked. No Profile roster
API, recipient inbox/preview or Profile membership role/remove API existed.
Profile Owner can invite ADMIN/MEMBER; Profile Admin only MEMBER; no OWNER invite.
Workspace Admin is not Profile governance. Recipient must be the current active,
unique normalized email identity and possess a sent/unexpired secret; global
email verification is independent, not required for current accept/decline.
Accept additionally revalidates original inviter authority; decline does not.

IMPLEMENTED AND VERIFIED:
- Backend4 source files add GET/HEAD/OPTIONS /api/v1/profiles/{id}/members/,
  sanitized paginated same-Profile membership roster and current invitation
  capability envelope. Existing Owner/Admin management authority reused;
  ordinary Member403, outsider404, archived readonly. No membership write/newrole.
  New test_profile_members_api.py13 tests; no model/migration/AI changes.
- New members.ts/test strict DTOs and User/Profile cache keys; API75/75 PASS3.36s
  (fresh), not a whole frontend/backend PASS. Invalid route keys are opaque;
  HTTP helpers still validate IDs. Token never enters a key/cache/storage/URL.
- OrganizationMembers.tsx/test adds roster/history, invitation form, explicit
  revoke confirmation and resend for PENDING/EXPIRED. Backend flags/role ceilings,
  truthful QUEUED/SENT/FAILED delivery, normal-refetch draft preservation,
  scope/user aborts, CSRF recovery and real permission-loss handling.
- New pages/members.tsx/test provides protected /invitations/respond manual
  masked-token form, explicit accept/confirmed decline and generic409. Profile
  pages expose Members/response links; login/signup carry only the fixed response
  path, never a token, and registration still does not auto-login. Query/fragment
  credentials are not ingested. Existing stable AuthProvider remains unchanged.
- Pagination gains an optional accessible label, client gains two static safe
  field messages. Existing test runner gains members suite; private locmem-only
  mailbox bridge adds invitation purpose for fixed synthetic acceptance identity.
  New real browser spec4/4 PASS38.6s; captures token only in Node memory and never
  external mail. No real email delivery claim.

VERIFIED CHECKPOINT: targeted backend51/51 PASS56.587s; full isolated PostgreSQL
839/839 PASS245.158s (one run), dependency/Django/drift/graph/full-chain/cleanup
checks PASS. Both launchers0; full Python child0 independently recorded. The
targeted child's Docker exit event was not retained; do not infer independent
child-exit proof from its successful launcher/51-test summary. Final frontend
801/801 PASS23.61s; focused142/142 PASS13.73s, API75/75 PASS. Typecheck/Biome/build
exit0. Members Chromium4/4 PASS38.6s and Task stability4/4 PASS20.9s; respective
runs ff576a67eb2a483397844103d1eb18c8 / 3c516c63055f4dc8a47238b1120fd5c9.
Each browser launcher/Playwright/backend0 with owned database/resources removed.
Members375/768/1440/812x375 reflow/keyboard/axe PASS;375/1440 PNGs inspected.
Full UI skill/master read and focused offline confirmation/async-cleanup searches
applied. No new style/tokens. Independent read-only security review found no
material defect. Historical689/21/826 are not current results.

Foundation6/6 PASS36.0s, run07e121e66e6d4fd4a55542c2706761d5, completes14/14
current real-browser tests; launcher/Playwright/backend0 with owned DB removal.
Only deliberate negative probes/read-back use direct API calls; management,
registration/login, accept/decline/resend/revoke use real React interactions.
Invitation codes are extracted only in memory from the private locmem test bridge.
No external mail/provider or persistent development write is involved.

### Final evidence and preservation

- Ignored .local_backups/HT-FE-MEMBERS-01 holds per-check stdout/stderr and
  retained-process exit receipts; Backend-child-exits.json independently records
  full backend Python0. PostgreSQL137 is intentional isolated cleanup, not a
  Django test failure. The targeted child's independent event is unavailable.
- First targeted frontend run140/142 failed only on two inaccurate split-label
  assertions; corrected to actual scoped role/status text and pending-until-server
  semantics. Initial lint2 errors/3 warnings fixed with semantic focus Button,
  equivalent NUL validation and explicit test guards. No policy/assertion
  suppression. attempt-1-Targeted / attempt-1-Lint evidence remains retained.
- Final full839 run includes all13 new roster tests, Authentication/Invitation,
  Workspace/RBAC/Task/Review and existing AI regressions. pip check, Django check,
  makemigrations --check --dry-run and isolated graph/full-chain checks pass.
  Development migrate --check is not claimed: candidate ai.0002 is intentionally
  pending and was applied only by the isolated test migration chain.
- At14:48:54Z the final READ ONLY snapshot exactly matches all original29-table
  row fingerprints/schema/constraints/indexes/sequences/history/cluster properties,
  excluding transient connections.36 migrations/4 Users/2 Sessions/1 Profile/
  membership/Workspace/Task/3 AuditLogs retained; WorkspaceMember0, Invitation0,
  AI0. ai.0002 unapplied and its three tables absent. Same original container,
  docker_postgres_data and127.0.0.1:5432 verified. See preservation-result.json.
- Original757-file comparison:0 deleted/missing,0 unexpected changes; only12
  existing code files+10 affected docs intentionally changed,8 new code/test
  files. All20 tested source hashes match; AI/model/migration/AuthProvider,
  AGENTS/README and all other pre-existing work unchanged by this task.
- Cleanup-result.json verifies0 labelled containers/networks across both backend
  and all three browser runs. No development service/volume was restarted or
  deleted. No .env/credential/AI flag read/change, live call, commit or push.
- Documentation consistency/local links and git diff --check are checked at final
  handoff; the actual validation receipt is documentation-check-result.json.

### Files changed by this task

Existing backend: apps/workspace/{access,serializers,views,urls}.py only.
New backend: apps/workspace/test_profile_members_api.py (13 tests).
Existing frontend: src/app/App.tsx; src/pages/{auth,account-security,tenants}.tsx;
src/services/api/client.ts; src/components/ui.tsx. New frontend:
src/services/api/members.ts + members.test.ts;
src/features/members/OrganizationMembers.tsx + OrganizationMembers.test.tsx;
src/pages/members.tsx + members.test.tsx; e2e/members.spec.ts.
Existing test infrastructure: scripts/frontend_integration.py and
scripts/test-frontend-integration.ps1. No package/dependency or design-token change.
Docs: HANDOVER,PROGRESS,PROJECT_ROADMAP,REQUIREMENT_STATUS,CHANGELOG,
API_DOCUMENTATION,RBAC_DESIGN,FRONTEND_GUIDE,PROJECT_CONTEXT,FRONTEND_MVP_ACCEPTANCE.
Other dirty/untracked files in git status were already present; do not revert them.

### Remaining limits and exact continuation

**REAL EMAIL DELIVERY NOT VERIFIED.** Current email contains an opaque code,
not an application link. No recipient inbox/token-preview or Profile role/remove
API exists. Missing safe mail configuration returns503 before creation;
post-commit delivery failure can return503 with a PENDING/delivery FAILED record.
SENT means backend acceptance, not mailbox receipt. No automatic retries or
delivery setup was added. Process-local DRF throttles are not a multi-worker
production guarantee; existing durable invitation quotas remain unchanged.
Profile MEMBER acceptance adds no Workspace membership; Owner/Admin authority
over child Workspaces still follows the existing approved RBAC. No generalized
Workspace direct-add/candidate UI was implemented. Existing large bundle warning
remains, with no unrelated split/refactor. No production readiness is claimed.

No implementation blocker remains in this approved scope. Owner next reviews
the manual steps in FRONTEND_GUIDE (Members section): open selected Profile,
inspect roster/allowed roles, invite an intended recipient only with configured
mail, recipient signs in using that email and explicitly enters/responds to code.
These real website writes were not performed by the agent. Recommended later
frontend priority is separately scoped Workspace membership candidate/management
integration, not AI04D/ai.0002 rollout. Await a new Owner instruction; do not rerun
unchanged tests or start another task automatically.

**STOP: HT-FE-MEMBERS-01 — OWNER REVIEW GATE.**

---

## Historical checkpoint — 2026-11-08 — HT-FE-STABILITY-01 OWNER REVIEW GATE

**IMPLEMENTATION COMPLETE — OWNER REVIEW GATE.** The reproduced source of
periodic UI flicker/Task-create dismissal is fixed and verified on final source.
Owner manual website acceptance is still PENDING. No deployment, AI04D,
development migration, provider activation or next task has started.

### Root cause, correction and security boundary

- Before fix: focus/visibility/60-second auth polling set checking/user:null;
  ProtectedRoute replaced the Outlet with SessionState. This unmounted local
  TaskCreate/TaskForm state even when /me returned the same User. Pre-fix real
  React route tests fail on the lost node/input. No route navigation or full
  reload is needed; StrictMode/HMR/button types are not the demonstrated cause.
- Routine pending/successful same-User checks preserve the mounted subtree and
  draft. Successful routine checks explicitly refresh active authority/data
  queries, preserving the revocation checks formerly incidental to remounting.
  A protected403 identity probe does not invalidate the denied query again.
- Initial/recovery checks still block. Confirmed different User/failure hides
  private content and cancels/clears cache; User-keyed Outlet also resets local
  drafts for same-tenant identity changes. Actual lost tenant authority removes
  the form; automatic polling does not interrupt checking/logout states.
- Login-required redirect now explains that unsent input is not saved. /me
  network/server failure retains existing fail-closed unavailable/recovery
  handling; no persistent draft recovery is promised. No localStorage autosave,
  new auth provider, CSRF/RBAC bypass or form/page redesign.
- Full UI UX Pro Max skill/master read; actual offline loading-flicker UX and
  React stable-key searches inform stable layout/focus/identity boundaries.
  Existing teal/neutral tokens, labels and native dialogs are unchanged.

### Fresh verification on final source

| Check | Actual result |
|---|---|
| Focused regression |147/147 PASS19.97s; final full suite below also covers the subsequent test-only focus-effect synchronization |
| Final frontend unit/contract |689/689 PASS27.24s,21 files; includes14 new auth/route cases vs675 baseline |
| TypeScript/Biome/build | All exit0; Biome74 files, Vite build6.51s. Advisory main chunk532.26kB remains; no unrelated bundle refactor |
| Real Chromium task-stability |4/4 PASS19.9s, runac6e04be1fb74ac4bb497a3e20785fe4 |
| Real Auth/CSRF/tenant foundation |6/6 PASS35.6s, runff1a14ff2d7546aea76c63723202b59c |
| Real Workspace/Task/Start |7/7 PASS58.6s, run876d739e9ae94869a40f5c0f0b33673d |
| Real fixture Generator |4/4 PASS32.4s, run77372f5f5bcb415bb5ff1503c8f5cdd9 |
| Browser aggregate / exit proof |21/21 PASS; each launcher, Playwright and isolated backend exit0; owned database removal confirmed |
| Cleanup | All five task browser attempts/runs have0 owned containers/networks; temporary HMR module removed without changing existing source |
| Responsive/accessibility |375/768/1440/812×375, keyboard/focus/Escape return, reflow and zero axe violations; actual HMR update without navigation/remount;375/1440 PNGs visually inspected |
| Documentation/source checks | Seven affected documents synchronized,40 local Markdown file paths valid, git diff --check exit0; all eight tested source hashes unchanged |

Browser scheduling forwards actual unchanged Django GET/POST responses. One
intentional network abort occurs BEFORE the first POST reaches Django; retry
uses real CSRF/server201 and increases Task count by exactly1 while pending
prevents duplicate submission. Real session expiry uses the ownership-checked
isolated helper. No persistent-development writes or manual Owner login occurred.
Timer60s is exercised with Playwright clock, not claimed as a real60s wall wait.
The HMR test changes only a new self-accepted module under ignored
frontend/playwright-report; it does not prove arbitrary application-boundary
edits/full reload preserve local state. No HMR cause for the original bug is claimed.

Failed attempts remain in ignored evidence: auth RED6fail/15pass21; route RED3
expected dismissal failures plus1 scheduled-observer fixture error/3passes7.
First after-fix focused145 had140passes/5 fixture errors; a later147 run had
146passes/1 immediate focus-effect assertion race. Unobserved hook cache entries
auto-collected with gcTime0 were corrected to test explicit auth clearing,
RTL-only role option types were corrected, and focus assertions now wait for
their post-commit effect while retaining the same requirement. First browser
run247d999... had3/4 PASS then timed out capturing a full-page modal screenshot
after genuine HMR/initialaxe succeeded; compositor cause unproven. Bounded
viewport capture with unchanged assertions passed all four on rerun. No test
assertion/security policy was weakened. Earlier687/pre-synchronization689 runs
are not substituted for the final689 result above.

### Development, source and exact continuation

Read-only pre/post snapshots match all29-table data/schema/FK/index/sequence/
migration/cluster fingerprints at13:51:43Z (20:51:43 Vietnam), connections excluded.
Original container49ef93152944/docker_postgres_data/127.0.0.1:5432,
hustlytasker_db/PG16.14 remains36 migrations/4 Users/2 Sessions/1 Profile/
membership/Workspace/Task/3 AuditLogs/AI0. ai.0002 is UNAPPLIED, its three tables
absent. No .env/secret, persistent flag, schema or data change. Existing isolated
fixtures/bootstrap run only in owned disposable PostgreSQL.

Branch main/32ccad220bee20540ba7a0e0f6f532250139d48c preserved. Initial755 file
hashes/status, final8 tested source hashes, current receipts/logs/screenshots,
cleanup-proof and development/source preservation proofs are Git-ignored under
.local_backups/HT-FE-STABILITY-01/. Backend/AI/config/migrations and all unrelated
source are byte-identical to start; no reset/revert/stash/commit/push.

Changed code/tests/scripts: AuthProvider.tsx/AuthProvider.test.tsx,
app/App.tsx, pages/auth.tsx, features/tasks/TaskForms.test.tsx,
new app/session-stability.test.tsx, new e2e/task-stability.spec.ts and
scripts/test-frontend-integration.ps1 (dedicated suite/artifact mapping only).
Docs: HANDOVER, FRONTEND_GUIDE, PROGRESS, CHANGELOG, PROJECT_ROADMAP,
REQUIREMENT_STATUS and PROJECT_CONTEXT. No API/schema/design-master change.

Commands executed sequentially:

```powershell
npm.cmd --prefix frontend test
npm.cmd --prefix frontend run typecheck
npm.cmd --prefix frontend run lint
npm.cmd --prefix frontend run build
.\scripts\test-frontend-integration.ps1 -Suite task-stability
.\scripts\test-frontend-integration.ps1 -Suite foundation
.\scripts\test-frontend-integration.ps1 -Suite work-management
.\scripts\test-frontend-integration.ps1 -Suite ai-generator
```

Full backend826 and other browser suites are historical/not rerun for unchanged
backend. No live provider, production or manual development verification is claimed.

No implementation blocker remains for this verified cause. Owner's next safe
action is manual website review: open Create Task, type values, leave beyond60s,
switch tabs/focus and return; verify Cancel and normal server-confirmed save.
Use existing local startup in FRONTEND_GUIDE; do not migrate or seed to test.
Network/identity failure, explicit context navigation and full reload are not
durable draft recovery.04C remains OFFLINE GOVERNANCE IMPLEMENTATION READY /
DEVELOPMENT MIGRATION PENDING; any rollout/live task needs separate approval.
**STOP: HT-FE-STABILITY-01 — OWNER REVIEW GATE.**

---

## Historical checkpoint — 2026-11-08 — HT-FE-STABILITY-01 IN PROGRESS

Owner authorizes targeted investigation/fix of UI flicker and Task-create draft
loss, with isolated browser mutations only. Preserve prior dirty work and the
completed04C offline governance/candidate ai.0002 UNAPPLIED; no AI/backend/
migration/.env/production changes. main/32ccad220bee20540ba7a0e0f6f532250139d48c.
Initial755 tracked/untracked file hashes and status are ignored under
.local_backups/HT-FE-STABILITY-01/. Development target/container/volume/loopback
verified before read-only inventory; no mutation or credential output.

REPRODUCED in real-component tests before runtime edits: AuthProvider.revalidate
cleared user/status to checking on focus/visibility/60-second polling; ProtectedRoute
replaced the whole Outlet with SessionState. TaskCreate/TaskForm unmounted and
lost local input even though /me then returned the same User. No navigation or
HMR is necessary. main.tsx already disables TanStack focus refetch; Task-list
loading is below the create header, stable tenant keys and Dialog/button types
are not the positive-refetch cause. HMR/full-reload cause is not yet demonstrated.

RED evidence: auth6failed/15passed21; real-route3 expected dismissal failures
plus1 modal-background assertion error/3passes7. After minimal runtime changes,
focused145 has140passes/5 fixture-assertion errors: four unobserved hook-cache
entries were auto-collected by gcTime0; one link query ignored modal background
inertness. Fixtures are being corrected without weakening draft/security checks.
No final PASS yet. Root handles all runners; do not duplicate clusters.

Implemented, pending final verification: routine authenticated checks keep the
subtree mounted, initial/recovery checks still block, identity change/failure
clears private cache; authenticated Outlet keyed by User prevents same-tenant
draft carryover. Automatic checks do not interrupt checking/logout. Existing
login page explains login-required/unsaved form state. No localStorage draft.
Native form/layout/teal tokens unchanged. Full skill read; actual offline searches
loading flicker UX (stable layout/focus) and React stable keys guide the fix.

Currently changed: AuthProvider.tsx/AuthProvider.test.tsx, App.tsx, pages/auth.tsx,
new app/session-stability.test.tsx and launcher task-stability suite mapping.
Browser agent owns new e2e/task-stability.spec.ts, still being authored; it must
use isolated fixture DB, real API responses, labeled network scheduling/fault
injection and an owned ignored module for actual Vite HMR (never rewrite an
existing source file). No runtime AI/backend edit. Root owns docs and test runs.

Latest verified checkpoint: final frontend689/689 PASS27.24s,21 files; TypeScript,
Biome74 files and build6.51s exit0. Focused147/147 PASS19.97s preceded a small
test-only focus-effect wait correction, then the final full suite above covers
it. An earlier unobserved cache GC/assertion fixture and RTL role exact option
were corrected, no security assertions removed. One existing focus assertion
was synchronized with its post-commit effect (not a production form change).

To preserve authority refresh previously incidental to remounting, routine
same-user /me success explicitly invalidates active queries; Forbidden probes
do not. Two new tests verify lost Profile access removes the draft without
logging out a valid User, and a Task403 probe does not create a refetch loop.
Runtime/test/script source8 files is frozen in tested-source.json. Build retains
the advisory532.26kB main chunk warning; no unrelated bundle refactor.

Browser first run247d999c92b441deb2778e1848c5e9d5:3/4 PASS (real query/focus/
visibility/60s continuity, injected pre-backend network failure→real201 retry,
actual session expiry). HMR4th received a genuine update and passed initial
draft/axe checks, then full-page screenshot hung90s after fonts loaded. No PNG
was written; exact Chromium cause unknown. Actual Playwright/launcher1, backend0,
owned cleanup confirmed. Screenshot-only capture changed to viewport/animations
disabled/caret hidden/5s timeout, with same-document/draft checks retained.

Current browser runner session10228 is RUNNING isolated task-stability,
foundation, work-management and ai-generator suites sequentially, no parallel
clusters. Do not launch a duplicate. Next safe step: inspect its actual result,
fix only demonstrated issues, collect exit/cleanup/screenshots, final source and
read-only development preservation and finish docs. No further full backend test
run is needed for unchanged backend/AI source. Stop at HT-FE-STABILITY-01 OWNER
REVIEW GATE; no deployment or04D.

---

## Historical checkpoint — 2026-11-08 — HT-AI-P4-04C OWNER REVIEW GATE

**OFFLINE GOVERNANCE IMPLEMENTATION READY / DEVELOPMENT MIGRATION PENDING.**
Owner-approved additive candidate schema and offline governance are implemented
and verified. No persistent development migration, live transport/key/billing,
data egress, frontend change or production action is authorized or performed.
Manual Owner website acceptance remains pending. No next task has started.

### DONE — actual implementation

- Source-backed audit distinguishes confirmation idempotency from pre-transport
  dispatch deduplication. Old fixture Generate/Confirm and stateless Analyzer
  remain unchanged; their successful atomic confirmation is not a paid-call lock.
- `backend/apps/ai/models.py` appends AiDispatch, AiBudgetBucket and
  AiDispatchReservation. Candidate `ai.0002_dispatch_governance` contains three
  CreateModel operations only; no old-table alteration, data backfill or inferred
  tenant/provenance mapping. Old models and applied ai.0001 remain byte-equivalent.
- New `governance.py` implements reserve/get/begin/fail-before-dispatch/unknown/
  reconciliation and Generator/Analyzer offline execution wrappers. Three stable
  lifetime GLOBAL/Profile/User buckets atomically enforce shared cost exposure,
  request count and in-flight limits across features. No daily rollover or reset.
- Lock order: existing tenant manager context → GLOBAL/Profile/User buckets →
  dispatch/reservations. One RESERVED→DISPATCHING claim commits before fake
  transport; a concurrent equivalent request receives the durable receipt without
  another invocation. No database transaction remains open across transport.
- Scoped idempotency binds actor/Profile/Workspace/feature/mode; keyed body and
  policy fingerprints bind actual input/provider/model/config/rates/token bounds.
  Changed input/config conflicts. Key rotation supports Django fallback secrets.
  No raw brief/feedback/provider response is saved in the new accounting tables.
- Pre-dispatch failure releases cost/inflight, retaining request count. Timeout,
  crash, bad usage/output or post-dispatch persistence failure retains holds as
  OUTCOME_UNKNOWN, or DISPATCHING if writing UNKNOWN itself fails. No automatic
  retry, timeout refund or transition back to RESERVED. Explicit simulated
  reconciliation is original-actor/current-authority scoped and idempotent.
- Fake provenance stays generated_by_ai:false; simulated usage/estimated debit
  is distinct from actual billed_cost (NULL). Existing adapter is unchanged.
  Analyzer reuses actual selected Review/Comment authorization and source
  revalidation, remains advisory, and creates no user-facing history/domain rows.

### Fresh checks — final frozen source

Commands executed through the existing shared runner (isolated PostgreSQL):

```powershell
.\scripts\test-backend.ps1 -TestLabel apps.ai.test_governance,apps.ai.test_governance_migrations
.\scripts\test-backend.ps1
```

| Check | Actual result / evidence |
|---|---|
| Focused services/concurrency/migrations | 52/52 PASS,15.286s;46 service tests including two real independent-connection races and6 migration tests; run b9026ca5aa714cf0a7d8ea45c38ae42b |
| Full PostgreSQL regression | 826/826 PASS,231.558s; run13acfbc5330d42c4bccb5dd9423bc7e7, completed10:18:52Z; includes existing fixture/confirmation/adapter/tenant/auth and business regressions |
| Process exits | Final focused and full launcher0 and actual Python0 independently verified by Docker die events; PostgreSQL137 is intentional owned-container cleanup after tests |
| Dependency/Django/schema checks | pip check, system check, model drift/graph/history and full isolated migration chain PASS; empty/legacy-related forward/reverse and constraint/index/FK tests included |
| Cleanup | Owned test databases removed; all six task-run containers/networks remaining0; no persistent volume selected |
| Source preservation |247 originals checked:246 exact; only intended models.py append differs, old model prefix hash matches. All five final tested files unchanged after full run |
| Documentation |12 affected documents synchronized;157 local Markdown file paths checked,0 broken; git diff --check exit0 |

Evidence is Git-ignored under `.local_backups/HT-AI-P4-04C/`:
Focused/Full stdout+stderr logs, process receipts, child-exits/cleanup-proof JSON,
source-before/tested-source/source-proof and development-before/after/
preservation-proof JSON. No raw rows or secrets appear in these reports.

Earlier failures are retained, not presented as passing runs: first focused52
failed with45 setup/negative-fixture errors (duplicate blank User emails and
overlength invalid enum); a second focused run had47 passes/5 setup errors
(TaskComment test used author instead of the actual user FK). Only synthetic
fixtures were corrected; no assertion, production User policy or runtime logic
was weakened. Bounded reruns2/2 and5/5 passed before the final52/826 runs above.
Historical04B55/270 and earlier frontend/browser counts below are not new runs.
Frontend/browser, live billing/provider and persistent-development write flows
were not tested in04C. No new HTTP integration or live quality claim is made.

### Development / Git preservation

Branch main, HEAD32ccad220bee20540ba7a0e0f6f532250139d48c; all earlier dirty and
untracked work retained. No reset/revert/stash/commit/push. Original development
container49ef93152944, volume docker_postgres_data, loopback127.0.0.1:5432,
database hustlytasker_db, PostgreSQL16.14/Engine29.8.2 independently identified.
Read-only snapshots09:53:41Z→10:21:26Z match all29 tables' row fingerprints,
columns/FKs/CHECKs/indexes/sequences/migration history/system identity; ephemeral
connections excluded. Still36 migrations,4 Users,2 Sessions,1 Profile,
1 ProfileMembership,1 Workspace,1 Task,3 AuditLogs and0 Review/Comment/AI rows.
`ai.0001_initial` remains applied; candidate0002 is UNAPPLIED and its three
tables absent. No .env/credential read, persistent flag or data/schema write.

### Pending / limitations / exact safe continuation

- Governance is disabled before new-table queries unless literal
  AI_GOVERNANCE_ENABLED plus trusted enabled GovernancePolicy plus existing
  nonproduction fixture guard pass. The setting is not added to settings.py or
  the environment loader; enabled settings in tests do not enable development.
  OPENAI_LIVE is always rejected, even if a key exists externally.
- Provenance modes/fields for future live usage are staged schema, not live
  functionality. Configured token exposure/rates are simulation assumptions,
  not proven bounds on real model billing. Reconciliation evidence is a trusted
  caller's simulated assertion, not independently verified provider billing.
- No result text is retained/recovered on duplicate calls, no proposal linking
  is wired, no shared-ledger HTTP endpoint or React DTO is introduced. Existing
  fixture routes remain unchanged. No auto fallback or user-facing analysis
  history is added.
- Lifetime counters have no operator reset/window/purge workflow. Unknown holds
  stay indefinitely; revoked actors cannot reconcile. Any future operator role,
  price/window administration or real billing evidence needs separate review.
- Authorized current HTTP/fixture/startup paths do not touch candidate tables.
  Generic ORM hard-delete/AdminCollector maintenance may follow new PROTECT
  relations and requires the candidate schema; do not perform it on development
  before rollout. No hard delete is authorized or claimed compatible here.
- Current code files: models.py, governance.py, migrations/0002_dispatch_governance.py,
  test_governance.py, test_governance_migrations.py. Docs changed: HANDOVER,
  AI_ARCHITECTURE_DESIGN, AI_PERSISTENCE_REVIEW, DATABASE_SCHEMA, API_DOCUMENTATION,
  DECISION_LOG, FEEDBACK_ANALYZER_FOUNDATION, PROGRESS, PROJECT_ROADMAP,
  REQUIREMENT_STATUS, CHANGELOG and PROJECT_CONTEXT.
- Next proposed task: separately authorize controlled ai.0002 development
  migration readiness, fresh inventory/backup and isolated restore rehearsal.
  Read this checkpoint and candidate migration first; do not regenerate or apply
  it automatically. Actual rollout requires its own Owner approval after safety
  evidence. Live HTTP/proposal integration, data/privacy, billing monitoring and
  bounded live smoke each remain separately gated. Project remains pending.

**STOP: HT-AI-P4-04C — OWNER REVIEW GATE.**

---

## Historical checkpoint — 2026-11-08 — HT-AI-P4-04B OFFLINE OPENAI ADAPTER COMPLETE / OWNER REVIEW GATE

Owner approves actual OpenAI adapter code for gpt-5.4-mini + Responses API +
strict Structured Outputs, OFFLINE FAKE TRANSPORT ONLY. This supersedes04A's
provider-selection blocker for this implementation target only. No live request,
key, billing, data egress, schema, persistent flag or production is authorized.
Manual Owner website acceptance and live provenance/accounting/data gates remain.

Read AGENTS/current instructions, source/provider/contracts/validation, current
Generator brief/confirm and stateless Analyzer, fixture guards and prior docs.
Existing main/32ccad220bee20540ba7a0e0f6f532250139d48c dirty work is preserved.
245 original source hashes/status are ignored in .local_backups/HT-AI-P4-04B/.
Actual read-only preflight09:23:04Z confirms PG16.14/Engine29.8.2, original
container49ef93152944/docker_postgres_data/loopback5432,hustlytasker_db,
36 migrations/29 tables/4 Users/2 Sessions/1 Profile/membership/Workspace/Task/
3 AuditLogs/AI0. No .env/credential or development data/flag write.

Official OpenAI model page and Structured Outputs documentation fetchedNov8
confirm the exact target supports Responses/strict output. API-reference HTML
was too large and Markdown content is unsupported by the web tool; use the
official guide/approved reference schema, not an invented Chat Completions DTO.
No provider request or API key lookup is part of documentation retrieval.

DONE: new openai_adapter.py and focused test_openai_adapter.py. Actual
boundary: existing StructuredProvider.generate→explicit enabled offline config→
injected in-memory transport only→bounded Responses envelope→existing domain
parser→ProviderResult marked openai_offline/offline_simulated, unknown monetary
cost. No SDK/network implementation/default transport, env loading or HTTP route
wiring. Current Generator/Analyzer fixture services and React contracts stay.
Default-disabled config, tools empty, nonstreaming/store:false, bounded tokens/
timeouts/bytes, static errors/refusal/incomplete handling and no automatic retry.
RequestControl cancellation is cooperative, never a refund/billing guarantee.

OpenAIConfig(enabled=False,model='gpt-5.4-mini',timeout_seconds=30.0,
max_output_tokens=4096,max_response_bytes=131072) is code-owned, not a settings
flag. Validated caps: timeout≤120s/tokens≤32768/envelope≤1MiB; outbound≤64KiB and
existing domain response≤64KiB. Explicit enabled and trusted transport.offline
literally True are required. Missing/invalid config fails without dispatch.
No key/header/env/SDK/network implementation exists, so no key is requested.
Response must be completed, no contradictory error/incomplete fields, allowed
model and exactly one assistant text message; tools/refusal/bad JSON and invalid
domain fields/graphs/dates/citations are denied. Existing pure parsers are reused.
Generator/Analyzer minimal projections never emit internal tenant/source IDs.
Analyzer's zero-UUID actor slot is only local pure-validator correlation, never
an identity/authorization grant. Future Django wiring must authorize/revalidate.

Upstream401/403 map PROVIDER_UNAVAILABLE, preserving caller RBAC distinction;
429→RATE_LIMITED, timeout→PROVIDER_TIMEOUT, refusal→AI_REFUSED, malformed or
incomplete→INVALID_PROVIDER_RESPONSE, cooperative cancel→CANCELLED. Raw errors
are suppressed, no retry/fallback. Fake token counts are validated and labelled
offline_simulated, monetary cost remains None; no actual inference is claimed.

### Current verification and preservation

Focused adapter **55/55 PASS0.038 seconds**, run34e57d879f494390bac559ab92d54142.
Final apps.ai **270/270 PASS13.347 seconds** (55 new +215 existing),
runa4ea8e5170b04d059576f881633e3166. No failures/errors/skips in these runs.
Both launcher and actual Python container exits0 independently verified by
retained receipts/Docker die events; PG137 is deliberate disposable cleanup.
pip check/Django check/model drift/graph/history/full isolated migration chain
and owned DB removal PASS;0 run-owned containers/networks remain. Evidence:
Focused/AiTargeted stdout/stderr/process receipts and child-exit-events.json in
.local_backups/HT-AI-P4-04B/. The frozen two-file hashes still match.

Tests exercise request/response schemas, config/errors/deadlines/cancellation,
no-network/no-DB/no-domain guards, privacy/canaries, fixture compatibility and
existing authorization/confirmation/idempotency/rollback. No real model, provider
timeout, account/billing or semantic quality result is claimed. Historical215
took16.523 seconds (~16.5s), not16,523 seconds; comma notation caused ambiguity.
Full backend719/frontend675/browser36 and frontend type/lint/build are historical
and not rerun: all245 original runtime/test/config files are byte-identical and
the new adapter is not wired into application/React. No duplicate heavy runner.

Final READ ONLY snapshot2026-11-08T09:31:40.7320302Z matches preflight exactly:
all29 tables' row fingerprints, schema/columns/FKs/constraints/indexes, sequences,
migrations and cluster identity (ephemeral connections excluded). Still36
migrations/4 Users/2 Sessions/1 Profile/membership/Workspace/Task/3 AuditLogs,
Review/Comment/AiProposal/AiOperation0. Original container/volume unchanged;
ai.0001 already applied, untouched. Proof: ignored preservation-proof.json.
No business fixtures, .env read, credentials, live/fixture flag, schema/data write,
commit/push/reset/clean/stash or next task. Final git diff --check exits0 and136
local Markdown paths across affected documents resolve with0 broken links.

Code changed: NEW backend/apps/ai/openai_adapter.py and test_openai_adapter.py
only. Independent source/security review found no concrete blocker; input config
overflow and contradictory completed/error envelope were hardened before tests.
Documentation: AI_ARCHITECTURE_DESIGN, AI_PERSISTENCE_REVIEW,
FEEDBACK_ANALYZER_FOUNDATION, API_DOCUMENTATION, DECISION_LOG, PROGRESS,
PROJECT_ROADMAP, REQUIREMENT_STATUS, CHANGELOG, PROJECT_CONTEXT and HANDOVER.
Future exact provenance/dispatch/budget schema is PROPOSED only; no model or
migration is created. Analyzer remains stateless, Generator fixture persistence
and confirmation unchanged. Store:false is not Zero Data Retention; synchronous
cooperative cancellation does not prove stopped billing or preempt arbitrary
trusted callback code. There is no production HTTP transport or spending ledger.

NEXT: STOP AT04B OWNER REVIEW GATE. Recommended separate next task is Live
Provenance & Shared Dispatch/Accounting Contract/Schema Review, then separately
approved implementation/isolated validation before paid wiring. Live data/terms,
cost controls, capped live smoke, migration rollout and production each remain
gated. Manual Owner website acceptance stays PENDING. Latest task-specific
predeployment question is recorded in DECISION_LOG; no deployment authorized.

---

## Historical checkpoint — 2026-11-08 — HT-AI-P4-04A DESIGN READY / PROVIDER IMPLEMENTATION BLOCKED

Active task: Live AI Integration Readiness & Secure Provider Foundation. The
Owner permits a safe default-off adapter only if approved provider/architecture
choices allow it. Task section7 explicitly says proposal+stop if no provider
choice is approved. Source/DECISION_LOG audit confirms only fixture approval;
Gemini/OpenAI/model/data mode/live budget/provenance accounting remain pending.
No adapter/SDK/runtime/models/migrations/settings/frontend/provider call is added.
This status is not PROVIDER FOUNDATION READY or a live-AI PASS.

Preserve all existing dirty FE05/02C/03A/03C work on
main/32ccad220bee20540ba7a0e0f6f532250139d48c. Initial245 source hashes and Git
status are ignored in .local_backups/HT-AI-P4-04A/. The current readiness proposal
is [AI_ARCHITECTURE_DESIGN](AI_ARCHITECTURE_DESIGN.md#ht-ai-p4-04a--live-provider-readiness-2026-11-08),
including all15 engineering questions, compatibility/privacy/cost gaps and exact
next approval scope. Historical reports below are preserved, not reused as new tests.

### DONE — source audit and design

- Existing StructuredProvider.generate/request/result/control port is reusable,
  but only FixtureAdapter exists; application orchestration rejects other adapter
  types, Generator constructs it directly, and backend/React require synthetic
  mode/false provenance/zero usage. No approved live selector exists.
- Optional validated brief actually reaches ProviderRequest when supplied;
  only absence uses scenario text. The fixture ignores semantic content. Raw
  brief stays transient, bound through stored HMAC only. A real generated plan
  could copy confidential input, so derived-output retention needs approval too.
- Strict task/feedback parsers already enforce exact versions/fields,20 total
  nodes/3 child levels, enums, aware dates, byte/string bounds and authorized
  citations. Future provider-native JSON must still pass them.
- Current manager/tenant/session/CSRF boundaries and explicit atomic human
  confirmation are preserved. Same-key overlapping generation can dispatch
  twice before one durable winner; confirmation safety does not prove no duplicate
  provider charges. No in-flight dispatch or shared spend reservation exists.
- Analyzer source resolution uses selected Review.comment/nondeleted Comments
  for one authorized Task and repeated current checks. Preserve stateless advisory
  behavior. Future outbound projection must send only {ref,text}+focus, stripping
  FeedbackSource's internal tenant/task IDs, source DB IDs, identity, URLs and secrets.
- Cooperative RequestControl is not wired to HTTP disconnect/deadline or actual
  network timeout/retry. Browser abort prevents stale UI, not remote charges.
  Proposed HTTPS transport uses bounded I/O, static errors, no silent fallback
  and no automatic retry until safe provider/cost semantics are approved.
- Default-false fixture flag is unchanged. New live config names in design are
  PROPOSED ONLY; no .env or secret/config value was read, added or changed.
- Official OpenAI structured-output/data docs fetched using OpenAI Docs; Google
  official Markdown terms/schema/rate docs fetched by public HTTP GET after the
  browser tool's content-type failure. Access date2026-11-08; no model requests.
  Provider/account/model quality/terms applicability remain unverified; do not
  infer private-data approval from a free tier, paid account or API key.
- Manual website checklist added to FRONTEND_GUIDE. FE05/Generator/Analyzer
  manual Owner acceptance remains PENDING; fixture-disabled UI is expected.
  Original requirements/reference audit provide business context, not approved
  current SRS/HLD or approval to add Project/client/media functionality.

### Current tests actually run

Exactly one .\scripts\test-backend.ps1 -TestLabel apps.ai run:
**215/215 PASS16.523s**, run3be0225ea26140d0b82b145d60a09879. Launcher0 and actual
Python container0 verified from process receipt and Docker die events. PG137 was
deliberate disposable cleanup, not a test failure. pip check, Django check,
makemigrations drift, graph/history and full isolated migration chain PASS.
Owned test database removed;0 run-labelled containers/networks remain.
Evidence: AiTargeted.stdout.log/stderr.log/process.json and ai-exit-events.json
under the ignored task directory. No current tests failed/skipped in this suite.

These tests verify existing fixture contracts, no-network/error/injection-data
checks, current tenant/CSRF/source controls, no Analyzer domain writes and
Generator confirm/replay/concurrency/rollback. They do not prove live adapter,
provider timeout/billing cancellation, shared budget or model prompt-injection
resistance. Those adapter tests are NOT IMPLEMENTED/NOT RUN because provider
selection is blocked; no extra synthetic feature was added just to increase counts.
Full backend719/frontend675/browser36/type/lint/build below are historical,
not rerun: no runtime/test changes justify repeating them. No manual website,
provider smoke, production or remote CI result is claimed.

### Persistent development and final checks

Read-only preflight2026-11-08T09:00:49.5785442Z confirms original
container49ef9315294450710e2c71eefb1559993c821aff94531e79541d9811534ebbbe,
docker_postgres_data,127.0.0.1:5432,hustlytasker_db,PostgreSQL16.14,Engine29.8.2.
There are36 applied migrations/29 tables, **4 Users**,2 Sessions,
1 Profile/1 ProfileMembership/1 Workspace/1 Task/3 AuditLogs,AI rows0. Four Users
is the new legitimate starting state; never delete one to match historical3.
No .env read, development login/mutation/fixtures, migration or fixture/live flag
change occurred. ai.0001_initial is already applied and never reapplied.

Final READ ONLY comparison at2026-11-08T09:08:21.9174345Z matches all29 tables'
row fingerprints, schema/columns/FKs/constraints/indexes, sequences, migration
history and cluster identity exactly; ephemeral connection counts are excluded.
Still4 Users/2 Sessions/36 migrations/1 Profile/membership/Workspace/Task/
3 AuditLogs;Review/Comment/AI rows0. Proof and before/after snapshots are ignored
under .local_backups/HT-AI-P4-04A/preservation-proof.json. All245 runtime/test/
config source hashes remain identical, preserving every pre-existing dirty edit.
git diff --check exits0;132 local Markdown paths resolve with0 broken links.
No run-owned test container/network remains. No operational blocker is present;
the unresolved dependency is the explicit provider/data/cost/contract approval.
Safe continuation is Owner review only, not another test runner or live code.

### Files and approval dependency

Documentation only: AI_ARCHITECTURE_DESIGN, AI_PERSISTENCE_REVIEW,
FEEDBACK_ANALYZER_FOUNDATION, API_DOCUMENTATION, FRONTEND_GUIDE, PROGRESS,
PROJECT_ROADMAP, REQUIREMENT_STATUS, CHANGELOG, DECISION_LOG, PROJECT_CONTEXT
and this HANDOVER. All runtime/untracked prior work remains preserved.

OWNER DECISION REQUIRED: named provider/model/API/data mode; permitted content,
terms/region/provider and derived-output retention; budget/concurrency limits and
durable enforcement; reviewed Generator provenance/dispatch-accounting contract
and minimum schema scope. Existing manager RBAC/human confirmation/stateless
Analyzer/tenant/task hierarchy rules are ALREADY APPROVED and are not reopened.
Recommended next task after approval is a named-provider offline adapter slice,
followed by separate accounting/schema review before any migration/paid wiring.
Live synthetic smoke, private data, billing and production require explicit
separate approval. No next task begins automatically; preserve the permanent
exact predeployment Owner question in AGENTS.

---

## Historical checkpoint — 2026-11-02 — HT-AI-P4-03C IMPLEMENTATION COMPLETE / OWNER REVIEW GATE

Owner-approved active task is Feedback Analyzer React integration and isolated
E2E validation. P4-03B durable analysis persistence is not needed for the current
stateless fixture MVP and is not implemented. Preserve all existing FE05,
P4-02C and P4-03A dirty work on main/32ccad220bee20540ba7a0e0f6f532250139d48c.
Their implementation/tests are historical; manual Owner FE05/02C acceptance
remains pending. No live provider, persistent flag/schema/data write or deployment.

Before coding, actual source confirms POST nested Task ai/feedback-analysis/
accepts1..20 sources[{kind:review|comment,id:UUID}] +optional focus≤1000. The
ai.v1 READY fixture envelope contains exact ai.feedback.v1 payload, ordered
S1..Sn source manifest, generated_by_ai:false,persisted:false and zero usage.
It has no operation/proposal/confirmation/history semantics. Existing authorized
Deliverable reads expose singular review:{id,comment,...}; current Comment reads
expose id/content/is_deleted. No backend bridge or expanded visibility is needed.

Chosen integration: lightweight section after existing TaskCollaboration in
Task Detail, no route redesign. Current active manageTasks capability gates UI;
existing permission-checked aiApi.availability OPTIONS reuses the shared flag.
Paginated existing Review/Comment reads provide eligible IDs. Only selected
source refs/focus go in POST; original text stays distinct from fixed suggestions.
Result is local only, current User/Profile/Workspace/Task keyed, aborts on exit,
explicit Analyze/no automatic retry/no generator idempotency/no Apply buttons.

DONE: source/contract audit, strict feedback-analysis.ts transport/tests,
FeedbackAnalyzer component/tests, TaskDetail integration, source selection,
validation/citations and clear-on-observed-drift. Existing client gains only
static sources/focus localized errors. Backend runtime/models/migrations/flags
are unchanged. Isolated-only seed scopes/snapshot helper and two browser suites
extend the existing runner, preserving Generator empty fixtures.

UI UX Pro Max/master were read in full. Actual offline searches were
`checkbox group error summary --domain ux` and
`async request cleanup race --stack react`. Their web-appropriate guidance is
applied through semantic checkbox groups, linked/focused errors, pending/cancel
controls and scope-bound async cleanup; existing teal/neutral tokens and shared
components remain. No design-system replacement or dependency was added.

Read-only development inventory at2026-11-02T06:52:44Z confirms original
49ef93152944/docker_postgres_data/127.0.0.1:5432,hustlytasker_db,PG16.14,
36 migrations,3 Users/2 Sessions,1 Profile/Workspace/Task,Review/Comment/AI0.
238 original source SHA256s and snapshots are ignored under
.local_backups/HT-AI-P4-03C/. No .env read or development mutation.
Current Windows venv --version really exits103 (configured Python312 missing);
do not recreate it. Node20.17/npm10.8.2 and existing Docker Python3.12 runner are
used. Old719/537/30 results are not current P4-03C evidence.

### Recovery inventory and work completed

The interrupted work already included the transport, React section, Task Detail
integration, strict contracts, isolated fixtures/browser specs and tests. Recovery
checked actual files/hashes/receipts rather than restarting implementation. The
last saved checkpoint lagged behind the completed tests: the sequential browser
pipeline had finished all ten suites; no duplicate runners were started.

An initial Analyzer browser run was4/5 (43.6s, run14e4d15515f1479e980b823eac458082):
the helper wrongly expected Dashboard after legitimate return-to navigation.
The helper now explicitly opens Dashboard. Independent review also found a real
direct-GET→shared-cache-write race that could restore an unselected deleted
Comment. Selected-page refresh now uses tracked exact-key fetchQuery cancellation
and rejects an aborted query even when TanStack resolves it with reverted cache
data. A focused regression verifies redacted content cannot reappear or trigger
Analyze. Preserve attempt-1 evidence; final results below follow these fixes.

| Recovery requirement | Final status/evidence |
|---|---|
| 1. API transport | DONE — existing nested POST, shared client |
| 2. Request/response types | DONE — exact bounded DTO/provenance/citations |
| 3. Session/CSRF | DONE — shared client + real enforcement tests |
| 4. Task entry | DONE — section after TaskCollaboration, no new route |
| 5. Authorization visibility | DONE — current manager capability; server rechecks |
| 6. Eligible reads | DONE — existing paginated Deliverable.review/Comments |
| 7. Selection | DONE — unique Review/Comment refs, selected-page refresh |
| 8. Source bounds | DONE —1..20 and≤12000 aggregate characters |
| 9. Optional focus | DONE —≤1000 valid characters, no raw logging/storage |
| 10. Request lifecycle | DONE — explicit submit, pending lock/cancel, no POST retry |
| 11. Synthetic results | DONE — honest fixed fixture/no semantic AI claim |
| 12. Citations | DONE — ordered authorized manifest; fixed example cites S1 |
| 13. Errors | DONE — Vietnamese validation/disabled/auth/rate-limit responses |
| 14. Disabled mode | DONE — real browser test, no Analyze POST |
| 15. Context isolation | DONE — User/Profile/Workspace/Task key, abort/unmount/reset |
| 16. Domain preservation | DONE — all installed isolated model fingerprints unchanged |
| 17. Unit/contracts | DONE —675/675 full frontend tests |
| 18. Real browser | DONE —36/36 across10 isolated suites |
| 19. Responsive/accessibility | DONE —4 viewports, keyboard, reduced motion, axe0 |
| 20. Documentation | DONE — synchronized source/test/preservation checkpoint |

No implementation PARTIAL/TODO/BLOCKED remains. Durable history, live AI and
Apply Suggestions are NOT APPLICABLE to this stateless advisory contract.

### Final current verification (not historical baselines)

Transport focused153/153 PASS1.80s (106new+47client); component32/32 PASS13.29s,
including the cache-redaction race. Full frontend675/675 PASS27.31s in20 files;
launcher exit0. TypeScript, Biome and production build exit0, build7.58s.
The existing bundle-size advisory remains (531.77kB JS,153.77kB gzip); no unrelated
splitting/refactor is included.

| Real isolated Chromium suite | Result | Launcher / Playwright / backend exits |
|---|---|---|
| feedback-analyzer |5/5,45.8s|0 /0 /0|
| feedback-disabled |1/1,9.9s|0 /0 /0|
| ai-generator |4/4,32.2s|0 /0 /0|
| ai-disabled |1/1,8.1s|0 /0 /0|
| onboarding |3/3,31.6s|0 /0 /0|
| foundation |6/6,36.7s|0 /0 /0|
| work-management |7/7,1.0m|0 /0 /0|
| collaboration |7/7,1.1m|0 /0 /0|
| acceptance |1/1,33.8s|0 /0 /0|
| account-security |1/1,21.1s|0 /0 /0|

Total36/36. Every suite logs owned database removal and container/network cleanup.
Final Docker inspection finds0 repository-labelled FE containers/networks and0
targeted backend containers. Analyze itself is exercised through React source
selection/focus/button and actual Django/PostgreSQL. Denial checks and the
separate source-deletion/session-expiry setup use API/private isolated helpers;
the delayed-response test holds a real backend response, not invented JSON.
No mock test is called live-provider or UI E2E evidence.

Real Analyze's before/after snapshots compare every installed model's row count
and fingerprint; all match, with only the intended Analyze unsafe request.
No Task/Review/Comment/Notification/AiProposal/AiOperation write occurs. Disabled
mode likewise preserves state. Responsive375/768/1440 and812×375 landscape,
keyboard Space/Enter/result focus, reduced motion and axe WCAG2/2.1AA pass with0
violations. Root visually inspected final375/1440 screenshots. Evidence is ignored
under `.local_backups/HT-AI-P4-03C/screenshots/69fd94a56faa40508b3e0fc68cbe31c3/`.

Fresh current backend apps.ai215/215 PASS16.494s, run09360a4dc2124ce988db57b246499e92,
launcher/actual Python exits0, dependency/Django/model-drift/full migration chain
and owned cleanup PASS. All160 backend source files are unchanged. Full719 is
historical and not rerun for this frontend-only change. No live provider, manual
Owner browser acceptance or production test is claimed.

Final read-only development comparison at2026-11-02T09:24:35.6407031Z matches
all29 tables' row fingerprints, columns/FKs/constraints/indexes, sequences,
migration history and cluster identity exactly (ephemeral connection counts
excluded). Still36 migrations/3 Users/2 Sessions/1 Profile/1 ProfileMembership/
1 Workspace/1 Task/3 AuditLogs; Reviews/Comments/AiProposal/AiOperation0.
Original container49ef93152944/volume docker_postgres_data/loopback5432 remains.
`ai.0001_initial` is already applied and untouched; no migration was created or
applied in P4-03C. Proof: `.local_backups/HT-AI-P4-03C/preservation-proof.json`.
All33 final tested source hashes match. Of238 original source files, only the
five intended existing frontend/test-infrastructure files differ; all other233
and all160 backend files remain byte-identical. Existing dirty work is preserved.
Final `git diff --check` exits0;85 local Markdown links across the affected
documentation/README resolve with0 broken links. Recovery reused the actual
passing test receipts on this exact source rather than restarting finished suites.

### Files changed by P4-03C

- New frontend: src/features/ai/FeedbackAnalyzer.tsx and its test;
  src/services/api/feedback-analysis.ts and its test;
  e2e/feedback-analyzer.spec.ts, feedback-disabled.spec.ts, feedback-helpers.ts.
- Existing runtime: frontend/src/pages/tasks.tsx (section), styles.css (scoped
  existing-token styles), services/api/client.ts (two static localized fields).
- Isolated infrastructure: scripts/frontend_integration.py and
  scripts/test-frontend-integration.ps1; no production/development fixture change.
- Documentation: HANDOVER, PROGRESS, PROJECT_ROADMAP, REQUIREMENT_STATUS,
  CHANGELOG, PROJECT_CONTEXT, FRONTEND_GUIDE, API_DOCUMENTATION,
  FEEDBACK_ANALYZER_FOUNDATION, design-system/hustlytasker/MASTER and README.
  Unrelated pre-existing dirty files belong to earlier tasks, not this change.

### Limits, manual acceptance and safe next step

This is fixed offline synthetic output: it does not understand selected text,
video or audio. Results disappear on reload/navigation and cannot be applied.
The source reads/rechecks are optimistic; they cannot retract content already
delivered or detect unobserved server changes. Shared process-local3/minute20/day
quota is approximate, not a distributed budget; repeated requests are recomputed,
not durable/idempotent recovery. Persistence/live provider require separate scope.

Manual Owner FE05, Generator and Analyzer acceptance remains PENDING. With the
current persistent flag disabled, an authorized Manager can open Task Detail and
verify the honest unavailable state plus unchanged Review/Comments. Do not enable
the persistent fixture flag merely to test this task. For the complete synthetic
flow without development data writes, run from root:
`.\scripts\test-frontend-integration.ps1 -Suite feedback-analyzer`, then
`-Suite feedback-disabled` sequentially. Enabled isolated fixtures cover selecting
Review/Comment→optional focus→Analyze→synthetic result/citations→reload/reset;
Viewer/Editor/CSRF/foreign scope/session expiry are verified independently.

NEXT: STOP AT HT-AI-P4-03C OWNER REVIEW GATE. No implementation blocker remains.
Owner reviews UI/limits and decides a separate future task; do not auto-start
P4-03B, live provider, apply-suggestions, another module or deployment. The exact
permanent predeployment question in AGENTS and explicit authorization remain
mandatory before any public/production rollout.

---

## Historical checkpoint — 2026-11-02 — HT-AI-P4-03A DESIGN AND FIXTURE BACKEND COMPLETE

Active Owner-approved task: Feedback Analyzer domain/security audit and safe
fixture backend foundation. Routine technical choices are delegated; no frontend,
live provider, persistent fixture enablement, schema or development mutation.
Preserve all existing FE05/P4-02C dirty work on main/32ccad220bee20540ba7a0e0f6f532250139d48c.
Their implementation/test completion is historical; Owner manual acceptance of
FE05 and P4-02C is still pending, not inferred from existing business rows.

### Source-backed decisions before implementation

- Actual feedback: reviews.Review.comment through Deliverable→Task, plus
  tasks.TaskComment.content. Exclude deleted/tombstone and null/blank sources.
  Deliverable.file_url is only a URL locator, never fetched or treated as media.
  A legacy clients.Client model exists, but no Client Portal/video/transcript
  source is authorized for this task. Project remains pending separately.
- Reuse current can_manage_workspace_tasks: active Profile/Workspace Owner/Admin
  or Profile Member+Workspace Admin. No Editor/Viewer/staff shortcut. Re-resolve
  current actor and nested Task, and selected source IDs. Existing Review decision
  restrictions remain unchanged; history/self-authored feedback can be read for
  advisory analysis without granting self-review or latest-revision approval.
- Existing FeedbackAnalysis/FeedbackInput/FixtureApplicationService.analyze already
  validate bounded text, citations and pre/post authorization/source changes.
  Reuse them and the offline fixed subtitle fixture. AiProposal/AiOperation are
  Generator-specific; no analysis store or fake confirmation is introduced.
- Chosen stateless POST:
  /api/v1/profiles/{P}/workspaces/{W}/tasks/{T}/ai/feedback-analysis/.
  Body: sources:[{kind:review|comment,id:UUID}],1..20 unique selections, optional
  focus≤1000 Unicode chars. Server assigns S1..Sn in request order. Raw source text,
  arbitrary identity/provider/roles/tenant metadata are not accepted from client.
- Response: ai.v1, status READY (transient response, not persisted lifecycle),
  mode fixture_demo, generated_by_ai false, persisted false, fixture.v1, source
  manifest ref/kind/id only, payload ai.feedback.v1, zero fixture usage. No raw
  source/author/URL/prompt or fake proposal/analysis ID/expiry/retrieval route.
- Reuse existing source≤12000 aggregate,20/request32KiB/output64KiB bounds,
  strict parser, existing fixture-disabled/dev-only guard, shared approximate
 3/minute20/day/user generation quota. Stateless repeats reauthorize/recompute;
  no durable idempotency, operation rows, audit or notifications are written.

Read-only development inventory at2026-11-02T06:13:16Z: Docker29.8.2, original
container49ef93152944/docker_postgres_data,loopback5432,hustlytasker_db/PG16.14,
36 applied migrations,29 tables,3 Users/2 Sessions,1 Profile/1 membership/
1 Workspace/1 Task; Review/Comment/AI rows0. Snapshot/235 original source hashes
are ignored .local_backups/HT-AI-P4-03A/ artifacts. No .env access or write.

DONE: repo/domain/AI audit, read-only identity/inventory and source snapshot;
new feedback_services.py/feedback_api.py, additive errors.NOT_FOUND and URL;
43 focused test methods in test_feedback_api.py. Existing services.py changes
only its orchestration docstring; logic is unchanged. No models, migrations,
settings, provider or Generator service/contract change. Runtime/tests are frozen.

Current apps.ai215/215 PASS15.272s, run9477db811e2c45d0873341d7762ac124, includes
43 new Analyzer and172 existing AI regression tests. Launcher/actual Python exits0
verified (Docker events); PG137 is deliberate owned cleanup. pip check, Django,
model drift/graph/full isolated migration chain and owned DB removal all PASS.
232/235 original source files remain byte-identical; only intended errors.py/
urls.py additive changes and services.py docstring differ. All frontend files,
models/migrations/settings/provider and Generator implementation are preserved.
Full backend719/719 PASS217.696s, rund9a4b96be82a4c4c81de1a6332d4fdfd;
launcher and actual Python container exits0 independently verified through Docker
events. All Auth/Invitation/RBAC/Workspace/Task/Subtask/Review/Comment/Notification/
Generator regressions are included. Owned test databases were removed; final
inspection finds0 target/full owned containers and0 networks. No full test skipped.
Frontend537/browser30 below are historical P4-02C, not run in this backend task.

The existing Owner Windows venv py_compile attempt exited103 (its configured
Python312 interpreter is missing). No venv/credential was recreated. The shared
Docker Python3.12/PostgreSQL runner works and provides real current test results.
Final read-only development comparison at2026-11-02T06:34:34.1216245Z matches all
29 tables' row fingerprints, schema/FKs/indexes, sequences, migration history and
cluster identity exactly. Still36 migrations/3 Users/2 Sessions/1 Profile/
1 membership/1 Workspace/1 Task; Review/Comment/AI rows0. Preservation proof and
before/after snapshots remain Git-ignored in .local_backups/HT-AI-P4-03A/.
All6 tested file hashes are stable and232 unrelated original source files unchanged.

No implementation blocker remains. This completes only the design and fixture
backend foundation, not the complete Feedback Analyzer product. Checks are
optimistic reads/re-reads, not locks/serializable snapshots or a guarantee to
revoke responses already delivered. The shared locmem3/minute20/day limits are
approximate, not distributed quotas. The fixed fixture cites the first selected
source but does not understand feedback/media. No persistence/history/recovery/
confirmation/apply-suggestions, live/private provider or Analyzer frontend.

Files changed by P4-03A: new backend/apps/ai/feedback_services.py,
feedback_api.py,test_feedback_api.py; additive errors.py/urls.py; services.py
docstring only. AGENTS.md adds only the permanent predeployment gate. Docs:
FEEDBACK_ANALYZER_FOUNDATION.md, API_DOCUMENTATION.md, AI_ARCHITECTURE_DESIGN.md,
DECISION_LOG.md, PROJECT_CONTEXT.md, REQUIREMENT_STATUS.md, PROJECT_ROADMAP.md,
CHANGELOG.md, DATABASE_SCHEMA.md, PROGRESS.md, HANDOVER.md and related README.
All prior FE05/P4-02C changes remain intact; no commit/push/reset/clean/stash.

Reproduce current checks from root: .\scripts\test-backend.ps1 -TestLabel apps.ai
and .\scripts\test-backend.ps1. Exact native process receipts/stdout/stderr and
actual Python exit events are in the ignored task directory. No fixture/source
selection was POSTed to persistent development. git diff --check and doc links
pass. No frontend/browser tests run in P4-03A because no frontend source changed.

Next: STOP AT HT-AI-P4-03A OWNER REVIEW GATE. Proposed separate P4-03B could
integrate the existing fixture endpoint with React, after explicit authorization.
Live/private-data, persistence/retention and any apply-suggestion mutation need
their own approved scope; do not auto-start P4-03B/C or any deployment.

Permanent deployment gate is added to AGENTS.md from the explicit Owner request:
before any public/production rollout, ask the specified readiness question and
wait for explicit approval. No deployment is authorized or being attempted.

---

## Historical checkpoint — 2026-11-02 — HT-AI-P4-02C IMPLEMENTATION COMPLETE / OWNER REVIEW GATE

Owner now approves the fixture-only React Smart Task Generator preview/edit/
confirm integration. Preserve all33 pre-existing dirty FE05 files on
main/32ccad220bee20540ba7a0e0f6f532250139d48c. FE05/R3 remain completed historical
checkpoints below; manual Owner development acceptance is still unverified.
No live provider, persistent fixture flag change, migration or development test
mutation is authorized. Backend172/172 targeted and676/676 full PostgreSQL tests
have run and PASS; launcher/Python exits0 are independently verified. The
first AI browser attempt is NOT PASS (2 passed/2 failed): exact priority label
selection failed and axe was interrupted during a source reload. Tiny UI
label/target-revision guards are fixed and frozen; stable-source rerun4/4 PASS.
The ignored operational wrapper initially masked the Playwright failure as0;
the actual runner printed FRONTEND_PLAYWRIGHT_EXIT_CODE=1. Failed evidence is
retained under .local_backups/HT-AI-P4-02C/failed-attempt-1-*. The helper now uses
PowerShell -File for reliable launcher propagation; no production harness rewrite.

### Source-backed integration map — before UI coding

Base: /api/v1/profiles/{profile_id}/workspaces/{workspace_id}/ai/task-proposals/.
Every operation requires current active same-tenant manager authority; read/
confirm/replay also require the original proposal actor. SessionAuth/CSRF remains.

| Contract | Actual source behavior |
|---|---|
| Generate POST base |scenario_id: subtitle-check-v1 or task-tree-v1, plus Owner-approved optional synthetic brief≤6000; Idempotency-Key UUID header;201 first/200 replay. Saves proposal/operation, never raw brief or Tasks/AuditLog|
| Read GET {proposal_id}/ |Current scoped original actor only; returns proposal/recovery, no list endpoint|
| Confirm POST {proposal_id}/confirm/ |Literal confirmed:true, proposal_revision and full edited payload; separate scoped UUID key;201 first/200 same-key/body replay|
| Editing |CASE B: confirm validates the edited plan, then creates topologically using existing Task service in one atomic transaction. No separate draft-save endpoint; local edits are not server-saved before confirm|
| Payload |ai.task-plan.v1;1–20 flat nodes with local_ref/parent_ref, max3 child edges; title255/description2000/notes500; LOW/MEDIUM/HIGH/URGENT; nullable timezone-aware deadline; assumptions/warnings≤10×300|
| Lifecycle |AVAILABLE→CONFIRMED or derived EXPIRED.30-minute preview; confirmation clears payload; created_tasks maps local refs to Task UUIDs;30-day recovery; logical expiry is not physical purge|
| Safety/provenance |mode fixture_demo, generated_by_ai:false, persisted:true; zero usage/cost; no live adapter; feature default false and always refused in production|
| Recovery |Known proposal GET after ambiguous confirm; same generate key/body explicit retry can recover lost generation response. Never ordinary Task POST or a fresh blind confirmation key|
| Errors |Shared frontend client now retains only allowlisted sanitized AI codes; typed expiry410/conflict409/throttle429/disabled503/permission403/tenant-safe404 handling, no raw provider error|

TEXT BRIEF DECISION RESOLVED: Owner explicitly selected the bounded optional
synthetic brief extension during P4-02C. Implement max6000 valid Unicode/nonblank,
no raw storage/logging/response echo, body-bound HMAC idempotency, fixed-output
fixture disclosure. Preserve old scenario-only request canonicalization/replay.
No real customer data, live provider, billing or fixture flag enablement on
persistent development is approved. This supersedes only the prior HTTP brief
rejection within the synthetic demo scope; no Task/schema/lifecycle redesign.

Fresh READ ONLY development inventory differs from FE05 history and is preserved:
PostgreSQL16.14, original container49ef93152944/docker_postgres_data/loopback,
36 migrations,3 Users/2 Sessions,1 Profile/1 ProfileMembership/1 Workspace/1 Task,
AI rows0. Do not infer how these records were created or delete them to match
older0-row snapshots. Manual Owner website acceptance remains unverified.
Ignored evidence .local_backups/HT-AI-P4-02C/development-before.json and45
protected model/migration/settings/provider/validator/business-service hashes.

Implemented additive availability: retain existing permission-checked
OPTIONS base response and add ai metadata(enabled/mode/scenarios/limits), no
new endpoint/permission/schema. OPTIONS does not consume POST generation quota.
Transport uses UUID-only Idempotency-Key and allowlisted AI error codes
through the existing API client; no parallel client/auth store.

IMPLEMENTED: permission-checked OPTIONS metadata, brief/body-bound digest,
strict shared transport, scoped entry/page, local supported edits, native explicit
confirmation and GET recovery. No model/migration/provider/business-service edit.
Final component27/27, combined Tasks/Generator51/51 and frontend537/537 across18
files PASS24.35s; typecheck/Biome/build exit0(build8.97s). The first full frontend
attempt527/537 failed because old direct TasksPage tests lacked the new child's
auth context. A boundary mock in that test harness preserves all original
Task/cache/RBAC assertions and the real AuthProvider403 test. Failure logs retained.

| New current-source verification | Result / run |
|---|---|
| Targeted AI backend |172/172 PASS12.169s; c3841cf24120422ca99d584d6d687a9a|
| Full PostgreSQL |676/676 PASS213.712s;75c0d99a663e4d6faed6ed0596df9728|
| AI enabled browser |4/4 PASS49.5s;71178bfad5c24cefac78ec063cd54897|
| AI disabled browser |1/1 PASS8.4s;4edb6ba5399a4416b55b02043a150156|
| Onboarding browser |3/3 PASS43.4s;721e264a15414462a6ce797980bca286|
| Auth/CSRF/tenant browser |6/6 PASS43.6s;0f7a6fa8b7214139acb12691ec6bf24f|
| Workspace/Task browser |7/7 PASS1.2m;ebbf5ff548ca47b6bf6da51a623473e4|
| Collaboration browser |7/7 PASS1.3m;1113feb3287b401fa05e5b8e6da467cd|
| Whole MVP browser |1/1 PASS34.2s;26221457d5694003b2ec6acb3f5392a0|
| Account lifecycle browser |1/1 PASS23.2s;fde86d5ab20946bca133b5b418e5b6a0|

AI browser tests perform Generate/Edit/Confirm through real React and Django,
assert0 Tasks before confirm,2 PENDING parent/child Tasks only after confirm,
edit persistence, same-key replay/no duplicates, lost-response GET recovery,
actor/tenant/Viewer/CSRF denial and ordinary Task creation. PostgreSQL fixtures
and feature enablement exist only in owned isolated server mode serve-ai.
Four-size375/768/1440/812×375 preview/dialog axe0, keyboard/Escape/focus/overflow
and reduced motion PASS. Eight PNGs retained; root viewed preview1440/confirm375.
This is automated isolated verification, not manual development acceptance.

Read-only development comparison at2026-11-02T05:25:34.4313966Z exactly matches
29 tables' row fingerprints, schema/constraints/indexes, sequences, migration
history and PostgreSQL identity. Still36 migrations/3 Users/2 Sessions/1 Profile/
1 membership/1 Workspace/1 Task/AI0. Protected45 source SHA256s unchanged;
tested33 source hashes unchanged before the additional tested harness mock.
Receipt: .local_backups/HT-AI-P4-02C/preservation-proof.json. No .env access,
persistent migration/fixture/flag write or provider call.
Post-all-tests read-only recheck at2026-11-02T05:31:20Z also matches exactly;
final receipts are development-final-after.json and preservation-final-proof.json
in that same ignored task directory. All34 final tested-source hashes are stable.

All eight real isolated browser suites30/30 PASS. Every launcher, Playwright and
backend exit0 is recorded; owned test database removal is confirmed per run.
Final read-only Docker check05:28:55Z finds0 owned frontend/backend containers
and0 networks. No development volume is mounted by tests. Final tested-source
manifest has34 files (the additional TasksPage harness change is test-only).
Normal repository-configured git diff --check and new-file whitespace checks pass.

Next: OWNER REVIEW ONLY. No runtime work or implementation blocker remains;
documentation is synchronized. Do not auto-start Analyzer, live provider or
another task. Retain build advisory(>500kB bundle)
and local-draft limitation: in-app links/beforeunload prompt; SPA Back/Forward may
discard edits, and refresh recovers original proposal rather than local edits.

### P4-02C files, commands and acceptance boundary

Task-owned backend changes: apps/ai/api.py, durable_services.py, test_api.py and
new test_frontend_contract.py. React additions: services/api/ai.ts + ai.test.ts,
features/ai/GeneratorEntry.tsx, pages/task-generator.tsx + test; integration in
app/App.tsx, pages/tasks.tsx, pages/tasks.test.tsx, services/api/client.ts and
styles.css. New browser specs ai-helpers.ts, ai-generator.spec.ts, ai-disabled.spec.ts;
scripts/frontend_integration.py and test-frontend-integration.ps1 extend only
the isolated fixture mode/suite selection. No dependency/models/migrations/settings
or protected Task/Review/Comment/Notification business-service change.

Docs affected: HANDOVER, PROGRESS, ROADMAP, REQUIREMENT_STATUS, CHANGELOG, API,
FRONTEND_GUIDE, PROJECT_CONTEXT, DATABASE_SCHEMA, DECISION_LOG, AI_ARCHITECTURE_DESIGN,
AI_PERSISTENCE_REVIEW, design-system MASTER and README. Earlier dirty FE05 source
and documentation are retained, not claimed as newly implemented AI work.

Reproduce from repository root using the existing shared launchers:

```powershell
.\scripts\test-backend.ps1 -TestLabel apps.ai
.\scripts\test-backend.ps1
.\scripts\test-frontend-integration.ps1 -Suite ai-generator
.\scripts\test-frontend-integration.ps1 -Suite ai-disabled
cd frontend
npm test
npm run typecheck
npm run lint
npm run build
```

Other browser suites: onboarding, foundation, work-management, collaboration,
acceptance and account-security. Each runner uses a fresh owned database and
records Playwright/backend exit and safe cleanup. Ignored logs/process receipts
are under .local_backups/HT-AI-P4-02C/; screenshots remain Git-ignored.

Owner manual website check: start the existing backend and Vite using FRONTEND_GUIDE,
log in and select an authorized Profile→Workspace→Tasks. Manual Create Task remains
available. With fixture disabled, AI entry/direct page must explain unavailability;
this is expected. Do not turn on the persistent flag or create an AI proposal on
Owner's behalf. Full enabled preview/edit/confirm was verified only in isolated
automated mode serve-ai (AI_FIXTURE_ENABLED=True after ownership/test-settings
checks), using synthetic input. A manual development enabled-demo configuration
requires separate Owner authorization. No live provider/manual Owner development
acceptance, SMTP, remote CI or production verification is claimed.

---

## Historical checkpoint — 2026-11-02 — HT-FE-P3-05 IMPLEMENTATION COMPLETE

**IMPLEMENTATION COMPLETE — HT-FE-P3-05 OWNER REVIEW GATE.** All scoped
implementation, isolated backend/frontend/browser checks and development
preservation checks pass. No manual development login/create was performed.

Owner approved **Create Profile & First-Time User Onboarding**. This task ID is
for onboarding, not AI UI. Keep **HT-AI-P4-02C** reserved for Generator preview/
edit/confirm. The older R3 recommendation below was a proposal and is superseded
by this explicit scope; no AI, Invitation UI or membership-candidate work.

Starting evidence: main/32ccad220bee20540ba7a0e0f6f532250139d48c, clean Owner
commit before this task. Existing R1/R2/R3 evidence retained. Read-only development
inventory confirms original container49ef93152944, docker_postgres_data,
hustlytasker_db/127.0.0.1:5432, PostgreSQL16.14,36 migrations,ai.0001 applied,
3 Users/2 Sessions and0 Profile/Workspace/Task/AI rows. No development mutations.
Safe metadata baseline in ignored .local_backups/HT-FE-P3-05/development-before.json;
52 model/migration/AI source hashes saved separately for preservation comparison.

Discovery DONE: existing create_profile_with_owner is atomic, creates an ACTIVE
Profile, active OWNER membership for the supplied User and safe membership audit.
Profile only needs name(max255), with no global name uniqueness. Existing API
was GET-only /api/v1/profiles/. React has no creation form or global active-Profile
store: current tenant is the /profiles/:profileId URL and scoped query keys.
Workspace create already uses the selected route's Profile plus current backend
permission hints. No schema/migration/service rewrite is needed.

IMPLEMENTED: strict authenticated name-only POST on existing Profile collection,
reusing that service and read DTO; protected /profiles/new page, useful Dashboard/
Profiles empty CTA, existing URL selection and Workspace creation integration.
The form is keyed by current User identity, aborting old requests/drafts even
when quiet authentication revalidation changes User without leaving the route.

Current-source verification (not historical643/395/22): targeted backend
40/40 PASS1.577s; full isolated PostgreSQL662/662 PASS245.938s, native launcher
and actual Python container exit0 independently verified through Docker events.
The disposable PG137 exit is intentional owned cleanup, not a test failure.
Dependency/Django/model-drift/full migration chain and owned DB cleanup PASS.
Frontend full426/426 PASS28.98s/16 files; focused54/54 PASS13.22s. TypeScript,
Biome and build gate exit0. No dependencies/settings/models/migrations changed.

Real isolated onboarding browser3/3 PASS48.1s, launcher/Playwright/backend exits0
and owned DB/container/network cleanup PASS. Actual UI first/second Profile,
Workspace creation, selected URL refresh, cross-user privacy, missing CSRF,
injection and session expiry verified. Keyboard/reduced-motion/no-overflow/axe
checked empty/form errors at375/768/1440/812×375;8 PNGs Git-ignored under
.local_backups/HT-FE-P3-05/screenshots/5c76bc72ce04486ba4b953b3d4b17a8e/.
Root inspected desktop empty/mobile form PNGs; not a manual development login.
All six real isolated Chromium suites now pass **25/25**:

| Suite | Result | Run ID |
|---|---|---|
| Onboarding |3/3 PASS48.1s|5c76bc72ce04486ba4b953b3d4b17a8e|
| Auth/CSRF/tenant foundation |6/6 PASS42.8s|4d5dfb6c08864af18eb48134fb74637d|
| Workspace/Task/Start |7/7 PASS1.2m|422da94c66514827a28409e12b5762d3|
| Collaboration/Notifications |7/7 PASS1.3m|33f650b84e9e41f98908d0d03b8759e7|
| Whole Task→Deliverable→changes→resubmit→approve |1/1 PASS35.1s|e15a0cdab307467a826f55255cd2590a|
| Registration/verification/recovery/session |1/1 PASS23.3s|ffc5a52b1a824dbfb24b4f8ec88a8493|

Each suite records launcher/Playwright/backend exits0, owned DB removal and
container/network cleanup. Backend targeted run2e0ba346095840bd92cef8908f766c44;
full run00041f815e944843a08747702f32b8e8. Full includes current Auth/Invitation/
RBAC/Task/Review/AI regressions, concurrent Profile creates and migration tests.
No full test was skipped or represented using a historical baseline. An initial
targeted launcher invocation rejected comma-joined labels before setup; corrected
array invocation passed40 tests. Initial focused mock selector failure was fixed
by selecting the correct success region, without weakening security assertions.

UI UX Pro Max full skill/master read; local focused empty-state onboarding UX
and React async form error searches executed. Apply helpful CTA, visible label,
linked/focused errors, pending duplicate guard and existing teal/neutral tokens.
Do not create another Profile context, auth client, design system or dependency.

### API and behavior contracts

POST /api/v1/profiles/ accepts exactly a text name, trimmed/nonblank/max255,
rejects invalid Unicode/NUL and client identity/role/status/tenant fields. Owner
is request.user. Existing service atomically creates Profile+active OWNER
membership+safe audit; failure leaves no orphan. Response201 uses the existing
five fields id/name/status/created_at/updated_at, with no User/membership PII.
Current active identity, SessionAuthentication/CSRF and GET pagination remain.
Names are not unique; distinct valid/retried POSTs may create distinct Profiles.
No new idempotency/constraint/quota is introduced. After an ambiguous network
result, check the Profile list before deliberately creating again.

React /profiles/new is protected; Dashboard/Profiles show the actionable zero
state and existing Users have create-another in the list header. A successful
response seeds only the new detail, invalidates Profile list pages and selects
/profiles/{id}/workspaces. Existing server OPTIONS/current tenant context gates
Workspace creation. No Workspace is created automatically, no localStorage or
second active-Profile context. Server still enforces all permissions at mutation.

### Development and source preservation

Final read-only comparison at2026-11-02T04:37:31Z matches the pre-task snapshot
exactly: every row fingerprint, schema object, sequence and migration record.
Still36 migrations/ai.0001 applied,3 Users/2 Sessions,0 business/AI rows. Original
container/volume continues running. No persistent test/demo Profile, Workspace,
Task, AI state, User or Session write; no .env inspection/loading or credential
change; no migration or production action. All52 model/migration/AI files and
19 changed runtime/test file hashes remain stable. No test container/network
remains; no unrelated resource or process was stopped or removed.

Evidence is Git-ignored under .local_backups/HT-FE-P3-05/: before/after inventory,
preservation-report.json, schema-ai-before.json, final-runtime-tested.json,
native process receipts/logs and backend Python die-event receipts. Logs contain
synthetic test context only; no secret/environment/legacy row values. Existing
R1/R2/R3 archives/reports remain untouched. No new backup or migration required.

### Changed files and review steps

Backend: workspace/serializers.py,views.py,test_api.py,new
test_profile_creation_api.py. Existing service/models/permissions/URLs unchanged.
Frontend source: app/App.tsx,App.test.tsx; pages/overview.tsx,tenants.tsx,
profile-create.tsx,profile-create.test.tsx; features/profiles/ProfileOnboarding.tsx;
services/api/queries.ts,types.ts,profile-create.test.ts; styles.css.
Browser/test-only integration: e2e/onboarding.spec.ts,account-security.spec.ts;
scripts/frontend_integration.py,test-frontend-integration.ps1 (new Suite onboarding).
Docs: README plus HANDOVER,PROGRESS,PROJECT_ROADMAP,REQUIREMENT_STATUS,CHANGELOG,
API_DOCUMENTATION,DATABASE_SCHEMA,PROJECT_CONTEXT,DECISION_LOG,RBAC_DESIGN,
FRONTEND_GUIDE,FRONTEND_MVP_ACCEPTANCE and design-system/hustlytasker/MASTER.md.
No dependency/settings/authentication/AI edit, commit/push/reset/stash/revert.

No implementation blocker remains. Manual Owner development browser acceptance
is pending; production, real email delivery and remote CI remain unverified.
Invitation UI/general membership onboarding/candidate API and Project remain
separately gated; physical AI purge/shared quotas retain their prior limitations.
See FRONTEND_GUIDE for two-terminal startup and exact manual React steps:
login→Tổ chức→Tạo tổ chức→name→submit→Tạo không gian→name/month→submit→refresh/
open Workspace→Xem công việc. All successful automated mutations ran in isolation.
Owner should restart an already-running backend in their own terminal before
manual acceptance because start-backend-dev.ps1 uses --noreload; then run the
existing backend/frontend two-terminal commands. The agent stopped no Owner app.

**Exact continuation: STOP AT HT-FE-P3-05 OWNER REVIEW GATE.** Owner reviews and
tests the real React flow; do not create their development organization for them,
repeat completed tests/code, reapply AI migration or begin HT-AI-P4-02C/another
task automatically. Final quality PASS:33 changed files (19 runtime/tests,
14 documentation),49 local Markdown/source links valid/0 missing, new-file
whitespace0, runner PowerShell parse0 and git diff --check exit0. HEAD and all
52 protected/19 tested hashes preserved. quality-report.json/final-report.json
retain this evidence; no further code or required verification remains.

---

## Historical checkpoint — 2026-11-02 — HT-AI-P4-02B-R3 DEVELOPMENT MIGRATION SUCCESS

**DEVELOPMENT MIGRATION SUCCESS — OWNER REVIEW GATE.** Owner's R3 request
conditionally authorized exactly `ai.0001_initial` on development. All gates
passed and the migration was applied once. Earlier R1/R2 no-apply instructions
below are historical. No further task, fixture enablement, live provider or
production change is authorized. **Do not rerun the migration.**

### Execution and target

Existing `backend/venv/Scripts/python.exe`, cwd `backend`, ran exactly:

```text
manage.py migrate ai 0001_initial --noinput
```

Native Python exit **0**, no stderr; `Applying ai.0001_initial... OK`.
Database migration timestamp **2026-11-02T04:07:32.213869Z**, or11:07:32
Asia/Saigon. Target: PostgreSQL16.14/hustlytasker_db,127.0.0.1:5432,
original container49ef9315294450710e2c71eefb1559993c821aff94531e79541d9811534ebbbe,
hustlytasker_postgres/postgres:16, volume docker_postgres_data,
cluster7671936116369391654. Engine29.8.2. No container/server restart by R3.

The existing repository environment parser/assertion/process-construction
functions privately consumed the Git-ignored local configuration for child
processes. No secret value was inspected, displayed, serialized or changed.
Startup script/settings/venv remain unchanged. Read-only checks use libpq
read-only guards; the one apply used5s lock/60s statement timeouts, without
disabling security or enabling AI. Immediate preflight preceded apply by seconds:
target/mount/backup/source hashes, no matching application/test process, no other
DB connections and unchanged snapshot/only-AI plan. No external process stopped.

### Backup and preservation

Retained R2 archive:
`.local_backups/HT-AI-P4-02B-R2/20261028T174156Z_12cd6e8c27b34c3f971b84c00aee32cd/development.dump`.
Size **110161 bytes**, SHA256
`c2987ee549e85ee83536f66bd934033cdbe1aa3dd1b06efc6bf9cb6b6195fe5a`.
Current pre-apply schema, all row fingerprints, sequences and history matched
R2's final snapshot exactly. This made that recovered snapshot suitable; no
unnecessary duplicate backup/rehearsal. Owner-context readability/hash/Git-ignore,
251-line TOC/full archive read reverified. Actual isolated restore PASS/exit0
is retained R2 evidence, not a restore rerun in R3. All backups retained unchanged.

| Development verification | Before → after / result |
|---|---|
| Migration records / AI |35/0 →36/1; exactly ai.0001_initial added; no pending migrations|
| Tables / indexes |27/122 →29/136; old schema exact|
| Constraints / FKs |121/44 →139/51; all valid, indexes valid/ready|
| AI columns |AiProposal15, AiOperation9; types/nullability/defaults match review|
| AI integrity |7 validated deferred NO ACTION FKs, lifecycle CHECKs, scoped key uniqueness, partial one-confirmation uniqueness and lookup/expiry indexes verified|
| Framework metadata |ContentTypes23→25, permissions92→100; only2 AI types/8 AI permissions plus1 migration added|
| Existing data |Every old row fingerprint preserved, Users3/Sessions2/AdminLogs7/business0|
| AI rows |Both tables0; no proposal, operation or Task demo created|
| Sequences |Only migration/ContentType/permission sequences+1/+2/+8; every other sequence unchanged|

SQL FKs/constraints do not enforce all cross-table tenant equality, JSON shape,
hierarchy or current RBAC. Those invariants remain in existing services/tests.

### Checks actually run in R3

- Preflight, immediate-preflight, exact migration and post-verification native
  Python exits **0**. Graph/history/model consistency, Django system check,
  makemigrations --check --dry-run, showmigrations ai and migrate --check PASS;
  final migration plan empty. Independent read-only SQL confirmed one AI record,
  empty AI tables, no invalid constraints/indexes and no other DB connection.
- **8/8 actual loopback HTTP GET smoke checks PASS** through Django WSGI:
  health200, CSRF bootstrap200, auth/me403, Profiles403, Notifications403 and
  three AI route boundaries403 for anonymous callers. CSRF token/cookie values
  never logged; error responses minimized. No login, POST, business fixture or
  provider call. All rows/schema/sequences exact before/after smoke. The owned
  temporary HTTP listener closed; no server or isolated test resource remains.
- AI fixture setting false; no live adapter/provider enabled. All210 reviewed
  runtime hashes match R1/R2 and R3 before/after. No source/model/migration edit.
- R1's72/158 and full643 results remain historical. They were **not rerun** in
  R3; no full-suite, authenticated mutation success or browser UI E2E is claimed.

Evidence stage:
`.local_backups/HT-AI-P4-02B-R3/preflight-005e4ca1ceb04629b47166c777360c95/`.
Contains development-before.json, preflight/post snapshots and reports,
runtime-before.json, final-sql-check.json and native process receipts. The
single-attempt marker prevents automatic reapply. The helpers are Git-ignored
operational artifacts, not application code; no private environment/row values.

### Files, remaining limits and exact continuation

Preserved main/157d495ccc7afe42980d6af7a83dd7f432296092 and the six dirty R2
documentation files. R3 updates documentation only: HANDOVER, readiness,
PROGRESS, PROJECT_ROADMAP, REQUIREMENT_STATUS, CHANGELOG, DATABASE_SCHEMA,
PROJECT_CONTEXT, API_DOCUMENTATION, AI_PERSISTENCE_REVIEW and DECISION_LOG.
No commit/push/reset, fixture enablement, production action, restore or rollback.

No R3 blocker remains. Overall Generator is still PARTIAL: frontend preview/
edit/confirm, live providers and Analyzer are absent. Physical retention purge
and shared multi-worker quotas remain unimplemented. This is development DDL
success, not production/live-AI readiness. Project and onboarding gates remain.

**Exact next step: STOP FOR OWNER REVIEW.** Recommend a separately approved
HT-FE-P3-05 fixture preview/edit/confirm UI, reusing current backend contracts and
isolated tests. Do not start it or enable fixtures/live AI automatically. On any
later anomaly inspect schema/history first; never automatically fake, retry,
rollback or restore development.

Final R3 quality:11 documentation files dirty only; all58 local Markdown/source
links valid/0 missing; four documented PowerShell blocks and the operational
helper parse with0 errors; git diff --check exit0. All210 reviewed runtime hashes
unchanged. Final checks/receipts are retained in quality-report.json and
r3-final-report.json in the R3 stage. No untracked non-ignored source file,
isolated container/network or owned HTTP listener remains. R3 is complete;
**STOP AT OWNER REVIEW GATE**, no migration reapply or follow-on implementation.

---

## Historical checkpoint — 2026-10-29 — HT-AI-P4-02B-R2 READY / OWNER APPROVAL REQUIRED

**HT-AI-P4-02B-R2 — READY FOR DEVELOPMENT MIGRATION EXECUTION — OWNER APPROVAL
REQUIRED.** This means preparation only; ai.0001_initial remains unapplied.

Owner authorizes read-only preflight, fresh inventory/backup/integrity/recovery
verification, plan and checklist only. **NO DEVELOPMENT MIGRATION EXECUTION IS
AUTHORIZED.** Stop at PRE-EXECUTION OWNER GATE after checks. Source baseline is
main/157d495ccc7afe42980d6af7a83dd7f432296092, clean Owner commit; preserve it.
Migration ai.0001 SHA2FA99CFCD14334E270F178EFDEAF1FD0BE7381C1F20459EF5836D535651CBF55
is unchanged/additive-only. No runtime/model/migration edit, .env read or provider.

Fresh read-only preflight: Engine29.8.2; exact original container49ef93152944,
hustlytasker_postgres/postgres:16, docker_postgres_data,127.0.0.1:5432;
PostgreSQL16.14/UTF8/en_US.utf8.35 migrations/0AI; no AI tables;27 tables,
122 indexes,121 constraints/44 FKs all valid/ready. Users3/Sessions2/AdminLogs7/
ContentTypes23/permissions92; all business/token/Audit rows0. No other DB
connections/active transactions or matching Django/Vite process was observed at
inspection; no process was stopped. R2 baseline data matches the newer R1-resume
User/Session snapshot, not the old R1 backup. All snapshots are count/schema/hash
metadata only; no private row values are printed.

Fresh retained archive:
`.local_backups/HT-AI-P4-02B-R2/20261028T174156Z_12cd6e8c27b34c3f971b84c00aee32cd/development.dump`
110161 bytes, SHA256
`c2987ee549e85ee83536f66bd934033cdbe1aa3dd1b06efc6bf9cb6b6195fe5a`.
Custom pg_dump/copy/251-line TOC/full archive read exits0, host/container hashes
match, Git-ignored. Exact Owner account read/write/hash was verified before
archive creation; protected DACL has no broad user-group grant. Initial benign
permission probe failed because only Sandbox/SYSTEM/Admin grants existed;
explicit Owner-account access resolved it without granting broad groups or
touching R1 backups. The timestamp is UTC; local date is29 October.

Artifact stage:
`.local_backups/HT-AI-P4-02B-R2/preflight-12cd6e8c27b34c3f971b84c00aee32cd/`.
It holds inventory.sql, fresh development-before.json, runtime-before.json,
context.json, backup-metadata.json and a new read-only preflight_restore.py.
Runtime snapshot210 files. Do NOT run the old R1 helper: it applies AI schema
and runs mutation tests, which are not part of this R2 preparation scope.

DONE: fresh restore command --single-transaction/--no-owner/--no-acl/
--exit-on-error exited0 on owned database
ht_ai_r2_12cd6e8c27b34c3f971b84c00aee32cd, isolated systemID7701777503690309672,
role ht_test_runner and comment hustlytasker-ai-r2:12cd6e8c27b34c3f971b84c00aee32cd.
The existing test Compose topology verified internal network/tmpfs/no public
DB ports/no persistent development-volume mount. Host→target archive SHA matched.

Redacted evidence is r2-report.json in the stage. Five checkpoints PASS; direct
Python PID1 command/exit0 independently inspected:

| R2 checkpoint | Actual result |
|---|---|
| Fresh restore identity/data/schema comparison |All27 tables, logical columns/constraints/indexes, sequences, migration history and every row fingerprint match the fresh source snapshot, including current User/Session state |
| Dependency check |pip check exit0 |
| Read-only Django check/model/graph/history/plan |PASS; default_transaction_read_only and transaction_read_only verified ON; plan exactly ai.0001_initial forward, two CreateModel; default fixture flag false |
| Restored snapshot preservation |All data/schema/sequences unchanged after checks;35 migrations/0AI; no AI tables or new business rows |
| Source preservation |162 scoped helper hashes stable; separate210-file host snapshot unchanged versus R1 and R2 baseline |

No helper path invokes migrate. No AI migration was applied even in isolation;
no test suite/fixture/mutation/API provider was run. R1's72/158 and implementation
643 remain historical, not R2 results. The prior migration rehearsal remains
applicable to unchanged source/schema; this fresh restore proves recovery of the
newer snapshot. Catalog comparison uses the reviewed logical ordinal and native
PostgreSQL CHECK reparsing, without relaxing any constraint or changing source.

DONE: owned restore DB removed only after exact system/owner/comment/no-use
checks; shared labeled container/network cleanup exit0. No isolated resource
remains. Original container49ef93152944/volume stays running. Final development
READ ONLY comparison matches the fresh R2 baseline in every row fingerprint,
schema object, sequence and migration:35 records/0AI,3 Users/2 Sessions and all
business rows0. No active external DB connection or matching Django/Vite process
was seen at initial/final inspection. These observations do not reserve a future
quiet window. R1 archive is retained and unchanged; R2 archive remains protected.

The reviewed future command is manage.py migrate ai 0001_initial --noinput in
the existing backend venv/cwd, through the documented loader-aware child-process
procedure. It is commented/gated, NOT executed. Expected later outcome is two AI
tables15/9 columns,7 FKs,18 constraints/14 indexes plus exactly1 migration record,
2 ContentTypes and8 permissions; original rows stay exact. Metadata sequences
may increase only by the expected1/2/8; other sequences must remain unchanged.
No fixture/live flag or business data creation is part of that authorization.

R2 Git changes: HANDOVER.md, AI_DEVELOPMENT_MIGRATION_READINESS.md, PROGRESS.md,
CHANGELOG.md plus roadmap/requirement current-status reconciliation. No runtime,
model, migration, settings, secrets or dependency change; no commit/push/reset.
The backup/helper/report artifacts are local and Git-ignored.

**Exact continuation: STOP AT PRE-EXECUTION OWNER REVIEW GATE.** Ask for separate
explicit approval of exact ai.0001_initial on DEVELOPMENT hustlytasker_db,
127.0.0.1:5432, hustlytasker_postgres/docker_postgres_data only. Before any later
write, reverify target/source checksum, unchanged AI-only plan, current inventory,
backup freshness and quiet window. If anything changed, stop and refresh the
affected preflight/backup evidence rather than applying from stale approval.
Never auto-stop a server, fake migration history, rollback/restore development,
enable live/fixture AI, run business fixtures or start frontend/another task.
See AI_DEVELOPMENT_MIGRATION_READINESS.md for exact execution/post-check/recovery
checklist. Passing preflight is not execution permission; no blocker currently
remains except the required Owner approval and immediate pre-write rechecks.
Final R2 quality checks:26 local Markdown links valid/0 missing, both documented
PowerShell blocks parse without errors, git diff --check exit0;210 runtime hashes
unchanged and both retained R1/R2 archive checksums match. Only six documentation
files are dirty against the Owner's main/157d495 baseline.

---

## Historical checkpoint — 2026-10-29 — HT-AI-P4-02B-R1 MIGRATION READINESS VERIFIED

**MIGRATION READINESS VERIFIED — OWNER REVIEW GATE.** Development apply of
`ai.0001_initial` is still **NOT AUTHORIZED**. R1 execution evidence below is
from2026-10-28; the2026-10-29 resume verified retained artifacts/current targets
and completed documentation, without rerunning backup/restore/tests. All older
checkpoints below this section are historical and do not authorize more work.

### Resume classification

| Item | Status / evidence |
|---|---|
| Source/migration audit | DONE — unchanged ai.0001, two additive CreateModel operations; no business-schema/data operation |
| Read-only database inventory | DONE — original development identity verified, inventory described below |
| Docker/PostgreSQL health | DONE — Engine29.8.2, original PostgreSQL16.14 container49ef93152944 running; no restart/recreate |
| Backup preparation | DONE — unique timestamp/run path, Git-ignored, protected local archive |
| Backup creation | DONE — retained custom archive110161 bytes; no overwrite/new dump in resume |
| Backup integrity | DONE — dump/copy/TOC251/full archive read and host/container SHA-256 checks; hash rechecked in resume |
| Isolated restore | DONE — owned PostgreSQL tmpfs/internal network/no public port; restore exit0 |
| AI migration on restored DB | DONE — exact ai.0001 only, standard Django; no development apply |
| Schema/data preservation | DONE — private row fingerprints/sequences/logical schema checks and metadata allowlist |
| Isolated smoke/security | DONE —72 restored-DB tests; separate fresh AI158, both actual exits0 |
| Test resource cleanup | DONE — owned DB/containers/network removed with gates; none remain at resume inspection |
| Development rollout plan | DONE — documented only; apply command commented and separately gated |
| Documentation/HANDOVER | DONE — readiness report and coordination documents synchronized |
| Final report | DONE — evidence and approval package in AI_DEVELOPMENT_MIGRATION_READINESS.md |

Development rollout, live AI, frontend AI, Analyzer, Project and onboarding are
OUT OF SCOPE. No remaining implementation blocker exists for this readiness
task. Current data drift and backup-access limits below remain review items.

### Retained backup and completed rehearsal

Archive:
`.local_backups/HT-AI-P4-02B-R1/20261028T125103Z_c7060a0b55c94f41b44d5c440325d89c/development.dump`

Size110161 bytes; SHA-256
`306e3c49d11b03da3a5e46f7ea6cf5acde2035cd418a44bfb3c09c1bb1144585`.
Custom archive,251-line TOC/full read and actual restore all exited0. It remains
Git-ignored/protected/retained, not uploaded or overwritten. Workspace-context
host readability/hash is verified. The restricted escalated worker's FILE_READ_DATA
limit was handled by binary transfer of the exact matching container-temp archive;
target hash matched. Normal manual Owner readability is not claimed; no broad
Everyone/Authenticated Users/Builtin Users grants were added as a workaround.

Owned restore run c7060a0b55c94f41b44d5c440325d89c used database
`ht_ai_r1_c7060a0b55c94f41b44d5c440325d89c`, private systemID7701703092750774312,
role ht_test_runner and comment hustlytasker-ai-r1:c7060a0b55c94f41b44d5c440325d89c.
Before apply, all27 legacy table fingerprints/sequences/history/logical schema
matched the backup. Comparison preserved visible column order/types/defaults,
normalizing only two historical dropped-column physical slots. Fifteen CHECK
array-cast renderings were reparsed with PostgreSQL on ON COMMIT DROP temporary
tables and required exact canonical equality, without weakening constraints.

Only that restored target received ai.0001: two tables15/9 columns,7 FKs,
18 constraints and14 indexes valid/ready. Its totals became29 tables/136 indexes/
36 migrations,25 ContentTypes and100 permissions. Exactly1 migration record,
2 ContentTypes and8 permissions were added; every original row hash remained.
Users3/Sessions2 were comparison data only, never used as AI fixture identities.

| Verification executed2026-10-28 | Result / actual exit |
|---|---|
| Direct restored-database synthetic security/atomicity/idempotency |72/72 PASS7.337s;0 failures/errors/skips; Python PID1 exit0 |
| Separate fresh-cluster AI migration/concurrency/security |158/158 PASS12.242s; run edc9c2a3ee964c9c9843abb7aa141ad8; launcher/Python exits0 |
| Dependency/Django/model-drift/graph/full-chain/plan |PASS; only pending ai.0001 before restored apply; no pending plan after |
| Owned DB/container/network cleanup |PASS; shared cleanup exit0 after owner/comment/system/inactivity checks |

The72 tests used selected Django TestCase classes directly on the restored DB,
without DiscoverRunner/new database/flush. Rollbacks left legacy data unchanged
and AI rows0. The158 concurrency/migration tests ran separately on a fresh cluster.
Earlier helper exit1 attempts stopped before migration on ACL/catalog comparison
issues and were corrected only in ignored operational helpers. Full643 is
historical, not rerun or claimed as a new R1/resume result.

Retained redacted report:
`.local_backups/HT-AI-P4-02B-R1/c706-final-report.json`.
Operational metadata/helper stage (no raw archive/rows):
`.local_backups/HT-AI-P4-02B-R1/rehearsal-c7060a0b55c94f41b44d5c440325d89c/`.
The helper checked162 scoped runtime files. A separate host snapshot checked210
runtime files unchanged across R1. Resume source baseline is retained at
`.local_backups/HT-AI-P4-02B-R1/resume-20261029-runtime-hashes.json`.

### Development preservation and the later resume delta

R1's2026-10-28 before/after comparison verified every development row fingerprint,
schema object and sequence unchanged. At2026-10-29 resume, the original container/
volume/loopback target is still hustlytasker_postgres/49ef93152944,
docker_postgres_data,127.0.0.1:5432. Schema/sequences/history remain identical:
PostgreSQL16.14,UTF8/en_US.utf8,35 migrations/0AI,27 tables,122 indexes,
121 constraints/44 FKs; business/token/Audit rows0. AI tables remain absent.

Counts remain3 Users/2 Sessions, but one User and one Session row fingerprint
changed between the R1 final snapshot and this resume. Actor/cause is not
verified; no private values were queried or logged. Do not describe all current
data as unchanged since28 October. This resume used READ ONLY inventory, did not
mutate/revert those rows and did not recreate an older state. The original R1
preservation proof remains scoped to its execution window. The retained backup
is not certified as the latest User/Session state; take a fresh backup and
inventory during a quiet window before any separately approved development apply.
Current safe metadata snapshot is development-resume-20261029.json in the stage.

### Files, limits and exact continuation

Only R1 documentation changed: AI_DEVELOPMENT_MIGRATION_READINESS.md, HANDOVER.md,
PROGRESS.md, PROJECT_ROADMAP.md, REQUIREMENT_STATUS.md, CHANGELOG.md,
DECISION_LOG.md and DATABASE_SCHEMA.md. Ignored backup/helpers/reports are local
operational artifacts. Existing dirty code/model/migration/settings files were
preserved. No .env read, credentials change, provider call, production action,
commit/push/reset or database development mutation occurred. Existing venv
Python3.12.5/pip check worked in the escalated context; no venv repair was done.

Physical AI purge and shared multi-worker quota remain outside R1. See
[AI_DEVELOPMENT_MIGRATION_READINESS.md](AI_DEVELOPMENT_MIGRATION_READINESS.md)
for exact future environment loading, command, downtime and failure/restore
limitations. **Exact continuation: STOP FOR OWNER REVIEW.** Require a separate
explicit approval for controlled ai.0001 development rollout with fresh gates;
do not apply from this handover, enable providers or start another task.
Final resume checks:31 local Markdown links valid,0 missing; future PowerShell
plan parsed with0 errors;210 current runtime hashes unchanged; git diff --check
passed. No completed backup/restore/test step was rerun in the final resume.

---

## Historical checkpoint — 2026-10-28 — HT-AI-P4-02B-R1 IN PROGRESS

**IN PROGRESS — BACKUP RESTORED / ISOLATED MIGRATION VERIFICATION PENDING.** R1 permits
read-only development inventory, backup and isolated restore/migration/security
verification only. **Persistent-development apply of ai.0001_initial is NOT
authorized.** Keep all previous dirty source/documentation on main/502a444;
no runtime rewrite, commit/push/reset, live AI or frontend task.

Fresh read-only development identity: PostgreSQL16.14, hustlytasker_db,
container49ef93152944/hustlytasker_postgres, docker_postgres_data,
127.0.0.1:5432; encoding UTF8, locale en_US.utf8. There are35 migration records,
no AI migration/tables,27 existing tables,122 indexes,121 constraints including44
FKs; checked indexes/constraints are valid/ready. Counts:3 Users,2 Sessions,
7 Admin logs,23 ContentTypes,92 permissions,0 inventoried business rows.
Other active connections were0 at inspection. No private row/session/hash values
or .env contents were printed and no development data/schema mutation occurred.

New retained local backup:
`.local_backups/HT-AI-P4-02B-R1/20261028T125103Z_c7060a0b55c94f41b44d5c440325d89c/development.dump`

- PostgreSQL custom archive,110161 bytes.
- SHA-256: `306e3c49d11b03da3a5e46f7ea6cf5acde2035cd418a44bfb3c09c1bb1144585`.
- Dump/copy/pg_restore --list/full archive read exits0; TOC251 lines. Host and
  container sizes/hashes match. Backup is Git-ignored and must be retained.
- Backup ACL protection has no Everyone/Authenticated Users/Builtin Users grants.
  Initial Windows ACL setup denied escalated-worker file access; access was
  corrected for the exact intended identity without broad group grants. The
  protected host archive remains readable/checksum-verified in the workspace
  context; the restricted escalated worker still cannot FILE_READ_DATA. This is
  a worker-access limitation, not evidence of a failed dump, and does not prove
  normal manual Owner readability. Do not weaken ACLs merely to bypass it.
- Binary BaseStream transfer from the exact matching development-container
  temporary archive to the isolated target completed with both process exits0;
  target SHA-256 matches the protected host backup. Restore command
  pg_restore --exit-on-error --single-transaction --no-owner --no-acl exited0.
  Row/schema preservation and actual AI migration are still pending; restore
  exit0 alone is not yet the complete readiness result.

Owned ht-test-c7060a0b55c94f41b44d5c440325d89c target was verified through existing
Compose labels/repository/mount/port checks: internal network, PostgreSQL tmpfs,
no public DB port or development-volume mount. Restore database is exactly
ht_ai_r1_c7060a0b55c94f41b44d5c440325d89c, isolated systemID7701703092750774312,
owner ht_test_runner and comment hustlytasker-ai-r1:c7060a0b55c94f41b44d5c440325d89c.
The test PostgreSQL container remains in use; do not cleanup while helper runs.
Next, compare schema, migration history and legacy row fingerprints privately, apply
exact ai.0001 only on that restored isolated DB, and validate expected new metadata
separately. Run selected synthetic security/smoke tests there; the proposed72
TestCases have not run. New fresh-cluster AI158/158 PASS12.242s, run
edc9c2a3ee964c9c9843abb7aa141ad8: launcher0, Python PID1/container die exit0,
pip/Django/model-drift/graph/full-chain checks and owned DB/container/network
cleanup passed. This is fresh-cluster concurrency/migration/security evidence,
not a test of the restored backup. Historical378/643 below are not R1 results.

Files changed by R1 documentation checkpoint: AI_DEVELOPMENT_MIGRATION_READINESS.md,
PROGRESS.md and HANDOVER.md. Existing code/model/migration/other dirty files stay
preserved. The detailed readiness report is
[AI_DEVELOPMENT_MIGRATION_READINESS.md](AI_DEVELOPMENT_MIGRATION_READINESS.md).
Exact continuation: complete isolated restore/migrate/data-preservation/security
checks and actual exits, then verify owned cleanup and read-only development
preservation. Keep the backup, finish the concrete rollout plan and stop at
OWNER REVIEW GATE. Passing R1 does not authorize the development migration.

---

## Historical checkpoint — 2026-10-28 — HT-AI-P4-02B IMPLEMENTATION COMPLETE

**IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION APPROVAL.**
**STOP AT OWNER REVIEW GATE.** This covers only the fixture Generator backend.
The overall Smart Task Generator remains PARTIAL: no React AI UI/live adapter.
Everything below this current checkpoint is historical unless explicitly reused.

Owner explicitly approved fixture-only Generator backend, concrete manager gate,
durable state and additive migration tested ONLY in isolated PostgreSQL. New
approved v1 policy: confirmation eligibility30 minutes, unconfirmed payload7 days,
recovery metadata30 days; no automatic physical purge if unsafe/unimplemented.
Live/production/provider/Analyzer/frontend remain unauthorized. Previous AI02A
dirty files and docs are preserved on main/502a444; no commit/push/reset.

Schema gate completed BEFORE writing models/migration; see AI02B_SCHEMA_REVIEW.md.
Two tables: AiProposal and scoped AiOperation. PROTECT tenant/actor FKs, status/
timestamp CHECKs, unique actor/Profile/Workspace/operation/key, partial UNIQUE one
CONFIRM per proposal. UUID generated only server-side. Confirmed marker independent
of payload/result so scrub never reopens creation. No cross-table CHECK claim.

Code now present: apps.py/models.py/migrations/0001_initial.py, durable_services.py,
api.py/urls.py, API/durable/concurrency/migration tests. Existing settings register
AI app and add default-false DJANGO_AI_FIXTURE_ENABLED; api/urls includes3AI routes.
Existing errors/provider extended only for lifecycle codes and task-tree synthetic
scenario. No Task/User/business model or applied migration modified. Generate
accepts only two server scenario IDs, no raw brief. Provider call is outside own
transactions; common tenant→proposal→operation lock order. Confirmation reuses
unchanged create_task in one atomic batch, no assignment/status override.

Docker recovered after the previous session's interruption. Current read-only
inspection verified Engine29.8.2 and the unchanged development identity:
hustlytasker_postgres/postgres:16, docker_postgres_data,127.0.0.1:5432. No old
test process/container/network remained; run c8e199e5f66e46bd8f88109019a87637
is historical/uncompleted, not a test result. No restart/prune/development action.

First current isolated run5b8b150d67be48e7a9501b28e5d9c0ff:154/154 PASS10.410s,
launcher exit0, dependency/Django/model-drift/graph/full-chain checks and owned
database/container/network cleanup passed. This is an intermediate result:
afterward generation audit was removed to meet the latest explicit requirement
that generate creates no Task or AuditLog rows, both generation replay branches
were aligned on expiry, and regression proofs were added for final-audit rollback,
concurrent generation, stale deactivated actor and expired session/old CSRF.
Final targeted run bf34f0b7fd384c7a9958b4513cea18ac:158/158 PASS11.208s.
Targeted Task/Review/Workspace/RBAC run d41c6561e93f4b6489e0a858d87a75de:
378/378 PASS165.639s. Both launcher exits0 and Python container die events0
were verified; owned databases/containers/networks removed. Disposable PostgreSQL
exit137 is the launcher's intentional rm --force cleanup, not Python test failure.
Full run6bdba3440f8d46edb28df73a9b30fe03:643/643 PASS215.115s, launcher exit0
and Python container die exit0. Confirmed the test container command was directly
python /workspace/scripts/test_backend.py. Dependency/Django/model drift/graph/
history/full migration-chain checks and owned database/container/network cleanup
passed in all final runs. No test container/network remains; original development
container49ef93152944/volume is still running and was not restarted/recreated.
Historical77/562 below is not current proof. Frozen210 runtime file hashes match
across the final targeted/full tests, with no changed/removed path.

Read-only development verification: PostgreSQL16.14/hustlytasker_db,35 migration
records, no ai migration/tables,3 Users/2 Sessions. Inventoried Profile/membership/
Workspace/invitation/token/Task/assignment/Deliverable/Review/TaskComment/
Notification/Audit/Client/ShareLink/Invoice/Payment rows all0. SQL used BEGIN READ
ONLY and ended ROLLBACK; no .env/key/password/session value read or printed.
One initial inventory statement used the wrong Comment table name and failed;
after inspecting TaskComment source, the corrected read-only inventory passed.
No persistent schema/data mutation or AI migration apply occurred.
Final post-test read-only check again confirmed35 migrations/0AI migrations,
both AI tables absent,3 Users/2 Sessions and0 Profile/Workspace/Task/Audit rows.

DONE: current AI158 includes36 API tests,42 durable-service/concurrency tests,
3 additive empty/related-data/forward/reverse/constraint migration tests and77
existing contract/boundary tests. Verified current manager/original actor, expiry,
cross-tenant denial, Session/CSRF/session expiry, canonical same/different-key
replay, concurrent generate/confirm, archive/revoke serialization, Task/node/audit
failure rollback, stable recovery and HMAC fallback. Full643 covers existing
Authentication/account security/Invitation/Workspace/Task/Review regressions.
No frontend/browser/live-provider test was needed or claimed by this backend slice.

API base: /api/v1/profiles/{profile_id}/workspaces/{workspace_id}/ai/task-proposals/.
POST base generates; GET {proposal_id}/ reads/recover results; POST
{proposal_id}/confirm/ confirms. Both POSTs require UUID Idempotency-Key and CSRF.
Generate accepts scenario_id only: subtitle-check-v1/task-tree-v1. Confirm takes
positive proposal_revision, literal confirmed=true and complete edited payload.
Provenance mode=fixture_demo/generated_by_ai=false/persisted=true/usage0. Manager
checks are repeated under existing tenant locks, with no is_staff shortcut.
See API_DOCUMENTATION.md for strict schema/errors and UI-state contracts.

Physical7d/30d retention is NOT automatically enforced: reads mask expired payload,
recovery stops30d and confirmation clears payload, but controlled purge is deferred.
AI-D decisions are updated only to Owner-approved fixture scope; future live
parts remain pending. Generation throttles3/minute and20/rolling-day/user are
process-local/non-atomic; no shared production quota or live budget guarantee.
Do not enable the default-off DJANGO_AI_FIXTURE_ENABLED on unmigrated development.
No implementation blocker remains within this bounded scope; persistent rollout,
physical purge, frontend, live/provider budgets and Analyzer are separate gates.

Source inventory for this task (including previously existing dirty AI02A files):
- Existing tracked integration changes: backend/config/settings.py and
  backend/api/urls.py only. No existing User/Task/business model, applied migration,
  Task/Review/Comment/Notification service, frontend or dependency change.
- New02B AI files: apps.py, models.py, migrations/__init__.py,
  migrations/0001_initial.py, durable_services.py, api.py, urls.py,
  test_api.py, test_durable_services.py and test_migrations.py.
- Extended existing AI02A files: __init__.py/contracts.py docstrings,
  errors.py lifecycle codes and providers.py fixed Task-tree scenario. Original
  validation.py/services.py/test_contracts.py/test_boundaries.py are preserved.
- Documentation: HANDOVER, PROGRESS, PROJECT_ROADMAP, REQUIREMENT_STATUS,
  CHANGELOG, PROJECT_CONTEXT, DECISION_LOG, API_DOCUMENTATION, DATABASE_SCHEMA,
  AI_ARCHITECTURE_DESIGN, AI_PERSISTENCE_REVIEW and AI02B_SCHEMA_REVIEW.

UI UX Pro Max and the current design master were read. Focused error-summary
validation search ran with existing Python image/read-only skill mount/network
none, exit0: keep inline fields plus focusable summary for the future UI. Safe
API error fields/lifecycle states support it; no frontend UI/a11y PASS is claimed.

Reproduce from repository root, with Docker available; runner never reads .env:
```powershell
.\scripts\test-backend.ps1 -TestLabel apps.ai
.\scripts\test-backend.ps1 -TestLabel @('apps.tasks','apps.reviews','apps.workspace')
.\scripts\test-backend.ps1
```

Exact next step: Owner reviews this implementation. Recommended separate task:
controlled development rollout of ai.0001_initial after fresh identity/inventory,
backup/readability/isolated restore rehearsal and exact plan approval. Then Owner
may authorize P4-02C fixture preview/edit/confirm UI. Do not run either task, enable
live AI, create/apply another migration or change Project/onboarding automatically.
No .env read, credentials change, production action, commit/push/reset occurred.
Final documentation validation found57 valid local Markdown links,0 missing;
git diff --check passed and new AI files have no trailing whitespace.

---

## Historical Owner review checkpoint — 2026-10-28 — AI DECISION PACKAGE PREPARED

Current task is the Owner's final review package for AI-D01–AI-D10, not P4-02B
implementation. Read the architecture/persistence/decision/RBAC/schema/status
documents and current Git evidence. Branch main/502a444; existing AI02A dirty
source and documentation are preserved. No decision status changed: every
unapproved portion of AI-D01–AI-D10 remains PENDING OWNER APPROVAL.

The report distinguishes already approved contracts/fixture-only scope and
unchanged tenant/workflow safeguards from recommended future provider, feature
authority, durable stores, expiry/retention, quotas and confirmation policies.
Recommended next slice for review: backend durable Generator flow with explicit
human confirmation and current tenant checks, using fixtures only and live budget
zero until a separate provider/data/budget authorization. This recommendation is
not approval to create models/migrations, endpoints, Tasks or enable a provider.

Key dependencies: AI-D02/03/04/06/09 gate real authorization/persistence/atomic
confirmation; AI-D05 gates applicable shared quotas and any live spend; AI-D01/10
may be deferred for an explicitly approved fixture-only slice; AI-D08 primarily
gates the later Analyzer. Physical retention/recovery windows and model quality
thresholds have no approved numeric values. Revoked/inactive/cross-tenant users
must never recover saved content or created IDs through replay; archived-preview
policy remains an AI-specific pending decision, not permission from Task reads.

This review did not read .env, run providers, access databases, change runtime,
models/migrations/settings, commit or push. Only this handover checkpoint was
added. Public provider documentation was consulted for policy context; no model
API call/key/account/billing action. Prior AI77/full562 results below are retained
evidence from AI02A, not tests rerun for this report. Final Git diff/whitespace
check passes. Exact next step: Owner chooses/approves pending decisions and a
bounded next scope; STOP AT OWNER REVIEW GATE without implementation.

---

## Historical checkpoint — 2026-10-28 — HT-AI-P4-02A IMPLEMENTATION COMPLETE

**IMPLEMENTATION COMPLETE — OWNER REVIEW PENDING.** This status covers only the
approved stateless contracts/fixture slice. Live AI, durable state/confirmation,
public endpoints and frontend AI are NOT STARTED. Stop at OWNER REVIEW GATE.

Owner authorizes typed contracts, strict validation, a deterministic offline
fixture adapter and persistence/locking review only. This is not blanket approval
of AI-D01–AI-D10. Branch main, starting HEAD502a444, initially clean. The previous
task's changes were committed by Owner before this task; do not reset that history.

DONE: new internal backend/apps/ai package (not an installed Django app), immutable
DTOs, strict bounded JSON/input/Task DAG/deadline/citation validation, static safe
errors, provider Protocol, fixture adapter and fail-closed application boundary.
No models, routes, settings, migrations, SDK, key, live calls, persistence or Task
mutations. Fixture requires explicit test/development construction and opt-in;
production/unknown environments refuse it. No .env is read. Access/source ports
are integration contracts, not a new permission engine or approved AI role grant.
Default access denies; concrete tenant/feature integration remains approval-gated.

Fixture text is fixed synthetic output, not analysis of input by a model. Usage
is zero and provenance explicitly fixture/not generated by AI/not persisted.
All fixture output passes the same strict parsers intended for later adapters.
The bounded fixture limits are technical test contracts, not approved live quotas.
AI_PERSISTENCE_REVIEW.md documents options, scoped idempotency/confirmation,
expiry vs retention and lock/FK risks. No durable guarantee is implemented today.

Current evidence: final shared runner apps.ai77/77 PASS0.046s, run
98c2aecfd05649b0b12c34bc6c617352. Actual launcher/Python exits0; pip check,
Django checks, no model drift, graph/full migration chain and owned DB/container/
network cleanup pass. Prior contracts45 and combined73 runs also passed but are
not final-source evidence after added hardening/citation tests. Initial full
558/558 PASS204.386s (run3e55332122104f0cbf3e0b63fb1d22af) was discovered before
four additional tests and final provider hardening; do not use as final result.
Final full suite run28724dd1667a4fb59dd4932567b9ca3f: **562/562 PASS201.889s**,
actual launcher/Python exits0 and owned DB/container/network cleanup completed.
Pip check, Django system check, makemigrations --check --dry-run, graph/history/
model consistency and complete existing migration chain passed in the isolated
runner. New tests are discovered by the default full runner despite no new
installed app. All eight code hashes match their frozen final-test baseline.
All DB activity is isolated; development was not connected. Historical35/3/2/0
is not a fresh inventory, and no AI migration exists or was applied anywhere.

DONE: boundary/no-network/file-read/no-mutation/error tests and independent review.
Review fixed a hardcoded S1 citation so valid S2-only selection works, strict
limits/control types and finite non-bool clock/cancellation checks. Fixture content
stays synthetic. UI UX Pro Max/master read; focused error-summary search ran via
read-only/no-network existing image, exit0; contracts support later accessible
inline errors/summary, without React UI. No frontend typecheck/lint/build/browser
rerun because frontend is unchanged. No live-provider quality, cost-enforcement,
durability or real AI-RBAC integration claim follows from fixture tests.

Files from this task: eight new backend/apps/ai files (__init__, contracts,
validation, errors, providers, services, test_contracts, test_boundaries); new
AI_PERSISTENCE_REVIEW.md; updated AI_ARCHITECTURE_DESIGN.md, HANDOVER.md,
PROGRESS.md, PROJECT_ROADMAP.md, REQUIREMENT_STATUS.md, CHANGELOG.md,
PROJECT_CONTEXT.md and DECISION_LOG.md. Final comparison: all209 original runtime
hashes/path set preserved, exactly eight new AI files, no tested-code drift.
Documentation links/whitespace and normal git diff --check verified; no existing
runtime, dependencies, frontend, settings, routes, models or migrations changed.

Reproduction commands from repository root (Python supplied by existing isolated
image, no local venv repair or .env needed):

```powershell
.\scripts\test-backend.ps1 -TestLabel apps.ai
.\scripts\test-backend.ps1
```

No blocker remains in the approved technical slice. AccessPort has no concrete
product authorization/source DB implementation: default denial is intentional
until AI-D02 and the next integration scope are approved, not a missing public
feature silently labeled complete. RATE_LIMITED/BUDGET_EXCEEDED are error contracts
only; there is no active limiter/ledger. Cancellation is cooperative, not a live
provider cancellation or refund guarantee. Physical retention/purge remains open.

Exact next safe step: **STOP AT OWNER REVIEW GATE.** Owner review persistence
options/AI-D01–AI-D10 and then explicitly authorize the next bounded P4-02B scope.
Do not infer installed-app/schema/live/confirmation/frontend approval from this
completion status. Do not create models, call a provider or start a new task.

---

## Historical checkpoint — 2026-10-28 — HT-AI-P4-01 DESIGN COMPLETE

**DESIGN COMPLETE — PENDING OWNER APPROVAL. AI implementation: NOT STARTED.**
Owner authorized documentation/design only. Branch main, HEAD e083060; all
pre-existing dirty FE02/API/FE03/API03A/FE04 work is preserved. No runtime,
settings, model, migration, frontend, private environment or database change.
No .env read, database connection, SDK installation, model API call, key/account/
billing setup or cost. No disposable resources were created or need cleanup.

Primary deliverable: [AI_ARCHITECTURE_DESIGN.md](AI_ARCHITECTURE_DESIGN.md),
20 sections covering both use cases, shared adapter/service, strict JSON/API
proposals, privacy/provider/cost review, threat matrix, UX, tests and roadmap.
Source verified LOW/MEDIUM/HIGH/URGENT, nullable aware deadlines, root depth0
plus at most3 child edges, no estimated_duration, Project or durable AI stores.
Existing tenant predicates, create_task locks/validation/PENDING/audit and
independent Deliverable/Review/Comment/Notification workflow are unchanged.

Proposed flow: generate a bounded plan, human preview/edit, separate confirmation,
fresh tenant/role checks, atomic calls to existing Task services. Analyzer uses
selected authorized text/citations and has no business mutation. Every stored
analysis GET/replay must recheck current readable/nondeleted sources; stale data
must not return its old payload. Confidential fingerprints stay server-side as
versioned HMAC; public provenance uses opaque revision. Shared API client will
need a backward-compatible AI error extension in a future approved code slice.

All provider/model choices, feature authority, numeric caps, new app/persistence,
expiry/physical retention and live-data policies are PROPOSED, not APPROVED.
Suggested defaults: disabled, labeled deterministic fixtures first; Gemini
gemini-3.5-flash-lite for server-curated synthetic-only live demo if eligible;
GPT-6 Luna or Gemini Standard Paid for private data only after contract/privacy/
account review and quality evaluation. Official public sources accessed2026-10-28
are linked in the design. No account quota, latency, Vietnamese quality or live
integration is verified. Unpaid mode cannot accept business text by trusting a
client checkbox. No automatic model/provider/paid fallback.

Durable proposal/invocation/usage/idempotency requires a separately approved
additive schema and retention/lock design. Unique request scope+key+body and
single-confirmed proposal protect replay across keys; no network in DB locks.
Budget and business lock families/implicit FK locks require concurrency tests.
Expired unconfirmed preview does not redispatch. Committed same-key confirmation
can recover existing IDs after fresh authorization within retained-ledger policy;
it never creates the batch again. LocMemCache is not a cross-worker budget guard.

UI UX Pro Max full skill/master and focused UX/React searches were applied to
design text: Brief→Preview/Edit→Confirm, inline selected-feedback analysis,
accessible pending/error/focus states and keyboard Move up/down alternative.
No React component or new design system was created.

Current documentation verification (not application tests):

- Independent provider and source/security/UX reviews completed; findings above
  incorporated. Source/requirement traceability and proposed-only labels checked.
- Five JSON blocks parsed; two schemas and three synthetic examples checked
  against every keyword used via an in-memory subset validator, plus sample
  DAG/depth/citations. This is not a full JSON Schema engine or runtime AI test.
- Cost arithmetic checked: at2000 input/1000 total billable output tokens,
  Gemini Standard estimates0.31/3.10/31USD and OpenAI Standard0.07/0.70/7USD
  for100/1000/10000 requests. These exclude taxes/other listed costs, not invoices.
- 20 local Markdown links checked, no missing targets. Runtime path set and all
  209 SHA-256 hashes equal the task-start baseline. Only8 documentation files
  changed. Normal git diff --check exit0; CRLF conversion notices are harmless.
- Optional Python JSON Schema engine availability probe could not run: the
  existing Windows venv points at a missing base Python312 executable. Nothing
  was recreated or repaired; this is outside the design-only scope. The in-memory
  documentation validation above ran successfully without installing packages.
- No backend/frontend/Playwright tests rerun. Historical FE04395/22/13 and
  backend485 remain baseline only. Development35 migrations/3 Users/2 Sessions/
  0 business rows is historical, not freshly inventoried in this task.

Files changed by THIS task only: AI_ARCHITECTURE_DESIGN.md (new), HANDOVER.md,
PROGRESS.md, PROJECT_ROADMAP.md, REQUIREMENT_STATUS.md, CHANGELOG.md,
PROJECT_CONTEXT.md and DECISION_LOG.md. Existing API_DOCUMENTATION, database/
RBAC docs, design master and every runtime dirty/untracked file are preserved.

Pending: Owner review AI-D01–AI-D10 in design section18 (provider/data mode,
authority, durable storage, expiry/retention, caps, strict plan/atomic batch,
dates, Analyzer scope, operator policy and private-data/live evaluation).
No design blocker remains; live account policy/quality and future schema need
approval before implementation. Project and onboarding retain separate gates.

Exact next safe step: **STOP AT OWNER REVIEW GATE.** Proposed next work is
P4-02A contracts/fixture and detailed app/schema/retention/locking review, only
after explicit code/scope approval. Then separately approved Generator backend/
UI slices, Analyzer and hardening. Do not infer approval from DESIGN COMPLETE;
do not call a provider, apply migrations or begin a new task automatically.

---

## Historical checkpoint — 2026-10-27 — HT-FE-P3-04 COMPLETE / OWNER REVIEW GATE

Owner approves MVP completeness audit, bounded missing frontend using existing
APIs, cohesive real UI acceptance and safe PowerShell local startup. Preserve
all existing main/e083060 dirty work. No backend/schema/migration/business-rule/
auth architecture change, persistent business fixtures, AI/Project or next task.

Owner decisions now explicit: MVP is account lifecycle plus current Workspace/
Task/Review/Comment/Notification. Invitation UI, Profile Creation, member-candidate
API and remaining membership onboarding/management are OUT OF CURRENT TASK SCOPE
/ PENDING OWNER REVIEW, retained as future product requirements. Do not add them.

DONE source before resume: new account pages/contracts/tests, registration and
login links, personal account navigation; safe startup launcher+guard tests;
completeness/AI design notes; two real browser specs and isolated mailbox bridge.
No duplicate implementation. Existing Workspace/Task/collaboration and five hints
remain. Historical485 backend/356 frontend/browser7+7+6 are baseline only.
DONE during resume: corrected2 unsupported test-only ByRoleOptions in App tests;
corrected acceptance test login expectation to respect legitimate return route,
then navigate via real sidebar. Neither change weakens application authorization.

Current frontend395/395 PASS14files15.94s; TypeScript0, Biome52files0,
productionbuild6.65s0 (JS479.99kB/gzip139.09kB,CSS39.06kB/gzip11.00kB).
Actual retained native-process exits and paired logs verify. Initial failed
typecheck/acceptance results are retained, not relabelled PASS.
Real isolated acceptance1/1 PASS43.6s, run6a1ec11fb62741aabcc330571015c828:
Task and Subtask creation; parent Task assignment/Start/Submit/changes/resubmit/
approve, comments/read-notification/logout+different User all through React.
The child remains PENDING, proving no automatic status cascade. Separately labeled negative
CSRF/replay/old/self/tenant API probes; axe0 four viewports. Account-security1/1
PASS22.4s, run77a73580faf34927b8970208eca6f658: real UI register/no auto-login,
verification through locmem delivery, neutral reset requests, reset, old-session
expiry/replay/old-password denial and new-password login. All native launcher/
Playwright/backend exits0 and owned DB/resources cleanup verified. Real email
delivery NOT VERIFIED. Final real browser verification totals22/22 across5 suites:

| Suite | Result | Run ID |
|---|---|---|
| Cohesive MVP UI acceptance | 1/1 PASS43.6s | 6a1ec11fb62741aabcc330571015c828 |
| Account lifecycle UI | 1/1 PASS22.4s | 77a73580faf34927b8970208eca6f658 |
| Collaboration | 7/7 PASS1.2m | 8a940dabeedc41ceaf63b8669f461b28 |
| Workspace/Task/Start | 7/7 PASS1.0m | e1470330e0904f9d92e5254324892455 |
| Auth/CSRF/tenant | 6/6 PASS36.3s | 5d6f2f14dbbf4829ad54c0d054584d81 |

All actual native launcher/Playwright/backend exits0, Django check/model-drift/
full migration chain and owned DB/container/network cleanup verified. Successful
Task and account mutations above are actual React actions; direct negative API
probes and fixture setup are labeled separately. Missing CSRF, nonassignee,
Viewer, self-review, old revision, wrong-state/replay, tenant IDOR, revoked access,
archived contexts and session expiry keep existing behavior. Account tokens are
issued by unchanged services, delivered to locmem and consumed through a guarded
container-only mailbox helper into Node memory; no fake API or token logging.
No real provider delivery is inferred from this adapter.

UI UX Pro Max full skill/master and actual focused authentication/navigation/
async-error searches were applied to paste/autocomplete, visible labels, linked
focused safe errors, pending/abort and native focus behavior. Existing teal/
neutral tokens, typography/layout/components stay unchanged. Axe WCAG2/2.1AA0
violations, no horizontal overflow and keyboard/focus/dialog checks pass at375/
768/1440 and812x375 landscape. New acceptance4/account12 screenshots plus current
regression PNGs retained in ignored run folders. Empty Register375, Reset812 and
completed Task1440 PNGs visually inspected; populated secrets are never captured.
No interactive manual browser claim. Final frontend tests include the final
acceptance-spec fix (source predates final TypeScript/Biome/build verification).

Local configuration update resolved: Owner's two configured values were actually
in .env.example, with no root .env. Root preserved the exact values into a NEW
Git-ignored root .env and blanked only example secret fields; no generated or
changed credential and no value printed. Do not overwrite/recreate this .env.
ValidateOnly0 and existing venv Python3.12.5 Django check0 PASS. Read-only Django
connection to PostgreSQL16.14/hustlytasker_db PASS, no pending migration;35 records,
Users3/Sessions2/all business-token-Notification-Audit0, metadata92/23/7 unchanged.
Actual Django8000 and Vite5174 startup/proxy smoke PASS helperexit0: direct/proxy
health and CSRF bootstrap200, anonymous me403, profiles403, register OPTIONS200.
No persistent login or unsafe request. Token/cookies not printed or stored in
logs. Controlled child-server stops exit-1 (intentional termination), not a claim
of graceful server exit0. Backend connection and smoke evidence are ignored in
.local_backups/HT-FE-P3-04/. Existing venv is not broken; sandbox103 is access.
No credential blocker remains. Manual Owner browser/real email/remote CI/production
remain unverified. Final readonly Django inventory again matches before smoke:
all27 public-table counts identical,35 migration records/no pending migrations,
3 Users/2 Sessions/all business-token-Notification-Audit0. No persistent business
or authentication writes occurred. Final launcher guard13/13 PASS/native0;
configuration validation, actual Django check and read-only DB helper each exit0.

Root owns docs, overall security/connectivity/read-only development verification.
Agents own scripts/start-backend-dev.ps1+tests, bounded account lifecycle frontend,
and isolated acceptance spec/launcher selection. All must read AGENTS/current
source; frontend uses full UI UX Pro Max/master and actual focused searches.
All144 protected backend/model/service/migration/config/harness/package hashes
match preflight; no model/schema/migration/backend-application/dependency change.
Full backend485/485 is historical API03A baseline, NOT rerun/relabelled in FE04.
No owned frontend test containers/networks or local smoke servers remain.
Main/HEAD e083060 and earlier dirty code preserved; no commit/push/reset/revert,
venv rebuild, database/volume reset, production action or automatic migration.

Current task files: NEW frontend/src/pages/account-security.tsx+test and services/
api/account-security.ts+test; App.tsx/App.test.tsx, AppLayout.tsx, pages/auth.tsx,
services/api/client.ts/queries.ts/types.ts; NEW e2e/mvp-acceptance.spec.ts and
account-security.spec.ts; scripts/frontend_integration.py and existing frontend
launcher; NEW scripts/start-backend-dev.ps1 and test-backend-dev.ps1. Test mailbox,
fixtures and suite selection are test infrastructure, not application backend.
Root ignored .env contains only preserved Owner configuration; .env.example has
blank secret fields. Edit only private .env for local credentials going forward.
Docs: HANDOVER/PROGRESS/ROADMAP/REQUIREMENT_STATUS/CHANGELOG/PROJECT_CONTEXT/
FRONTEND_GUIDE/API_DOCUMENTATION/MASTER/README/DECISION_LOG and NEW
FRONTEND_MVP_ACCEPTANCE.md. AI readiness, JSON/tenant/hierarchy/human-confirmation
dependencies and SRS/HLD/Project discrepancies are design-only notes there.

DONE: approved MVP audit, account UI, cohesive acceptance/regressions, startup,
connectivity, privacy/source/data checks and affected documentation. PARTIAL/TODO/
BLOCKED within approved implementation: none. OUT OF SCOPE: deferred onboarding,
Project, AI implementation and other business domains. AUTOMATED VERIFIED /
MANUAL OWNER CHECK PENDING. REAL EMAIL DELIVERY NOT VERIFIED. Remote CI and
production are unverified; this is not an all-product/production-ready claim.

Source baseline, initial dirty inventory, paired logs/native exit JSON, aggregate
browser_final_evidence.json, startup/local connectivity/read-only/source safety
evidence are ignored under .local_backups/HT-FE-P3-04/. Screenshots for the two
new suites use its screenshots/<run-id>/; regression screenshots retain existing
FE01/FE02/FE03 runner paths. Exact safe continuation: Owner reviews the completed
MVP and runs the two-terminal procedure in FRONTEND_GUIDE with the existing .env.
Do not overwrite credentials or rerun implementation/migrations. Recommended
next separately approved task: review/design AI provider/API/JSON/permission/cost
contract using the readiness notes; Project and onboarding keep their own gates.
STOP at OWNER REVIEW GATE; no AI/onboarding/Project/next task starts automatically.

---

## Historical checkpoint — 2026-10-27 — HT-API-FE-P3-03A COMPLETE / OWNER REVIEW GATE

**HT-FE-P3-03: IMPLEMENTATION COMPLETE.** All three former core API gaps are
resolved and current acceptance checks pass. No next task is authorized.

Owner now approves resolving the three FE03 gaps through additive read-only
capabilities and real frontend mutations. Preserve all existing dirty FE02/
API02A/FE03 work on main/e083060; no reset/commit/schema/migration/auth/RBAC or
service-workflow change, no persistent development fixtures/writes.

Source verified before code: Task.can_submit uses current active assigned Editor,
WORKING and no unresolved PENDING/SUBMITTED Deliverable. Deliverable.can_approve/
can_request_changes use manager authority, Task.REVIEW, SUBMITTED, latest by
created_at DESC/id DESC (not numeric revision), non-self uploader and no Review
row. Comment.can_edit/delete require current commenter authority, nondeleted
row, author for edit and author-or-manager for delete. Tombstone delete hint is
false even though the unchanged service keeps repeat-delete idempotent.
All fields bind authenticated request/verified tenant context and fail closed;
mutation services remain authoritative under existing locks. No new endpoint.

DONE before resume: backend serializers/query context/annotations,37 new security
tests, frontend required guards/Submit/Approve/RequestChanges forms and server-
based old-comment controls. These parts were preserved, not rewritten on resume.
DONE during resume: equivalent-path query-growth test correction, real UI browser
flows, final runtime verification, independent source review and documentation.
Five exact field names approved: can_submit/can_approve/can_request_changes/
can_edit/can_delete. UI forms reuse existing master/native dialogs; no redesign.
Targeted PostgreSQL95/95 PASS13.020s, runa718df8ac97a4813aa6c2aebfff0ccd8:
native launcher/Python exits0 and owned DB cleanup verified. Initial94/95 run
failed a query comparison between all-REJECTED versus eligible-SUBMITTED paths;
test now compares the same eligible role path, retaining strict +1 query-growth
bound. No service change; initial failed logs retained separately.
Frontend356/356 PASS12files41.49s; actual native typecheck/lint46/build6.69s exits0.
JS465.75kB/gzip135.48kB, CSS39.06kB/gzip11.00kB. No dependency/lock change.
Full isolated PostgreSQL485/485 PASS231.054s, run3b2abcd913324644b6240bfc49ca1c18.
Actual native launcher/Python exits0, Django OK and owned DB cleanup verified.
pip check, Django check, makemigrations --check --dry-run, graph/history/model
drift and full migration chain all PASS in isolated PostgreSQL. Existing
Authentication/account security/Invitation/RBAC/Task/hierarchy/Review/Notification
regressions are included; historical448 is not used as current evidence.

Real isolated Django/PostgreSQL/Chrome browser results on final source:

| Suite | Result | Run ID |
|---|---|---|
| Collaboration | 7/7 PASS,1.3m | ff6abc6459954d6d83f47ec94c426a62 |
| Workspace/Task/Start | 7/7 PASS,1.1m | 3074e74939f84f3b8039665dab7196ba |
| Auth/CSRF/tenant | 6/6 PASS,43.0s | c125145b536b480badeccfba582f4c90 |

All actual native launcher/Playwright/backend exits0, owned DB/container/two-
network cleanup verified. Browser collaboration now performs Submit → Request
Changes → resubmit → Approve through React with a separate reviewer context,
plus independent first-submission approval. Task state is read from backend,
never overridden by client. Existing Comment reload/navigation/page2 edit and
author deletion, manager moderation, Viewer denial, missing CSRF403, stale
revision409, cross-user Notification404, real events/read count/navigation,
revoked target and session-expiry cleanup all pass. Negative API assertions and
fixture setup are labeled separately; they are not substitutes for UI mutations.
The collaboration spec changed after initial checks, so final TypeScript/Biome
were repeated on the final E2E source: both native exits0,46 linted files.

UI UX Pro Max full instructions and existing teal/neutral master were reused.
Actual focused UX error-summary/modal-focus and React async-error searches
informed linked errors, caught failures, pending/abort, native dialogs and focus.
No new theme, dependency, upload/storage or component framework. Axe WCAG2/2.1AA
0 violations, no horizontal overflow, native-dialog keyboard/focus/Escape and
reduced-motion checks pass at375/768/1440 and812x375 landscape.24 collaboration
screenshots retained under .local_backups/HT-FE-P3-03/screenshots/<run-id>/;
Submit375/RequestChanges812/Approve1440 PNGs were visually inspected. No claim of
interactive manual browser review, production, real email or remote CI testing.

Final readonly development identity verified again: original
hustlytasker_postgres, loopback127.0.0.1:5432/docker_postgres_data,
PostgreSQL16.14/hustlytasker_db.35 migrations,3 Users,2 Sessions; all checked
business/token/Notification/Audit rows0, metadata23 content types/92 permissions/
7 Admin logs unchanged. No persistent login/fixture/write/migration/restore.
All137 protected backend/model/service/migration/config/harness hashes unchanged;
no new migration/model or dependency/lock change. No owned backend/frontend test
containers/networks remain. Main/e083060 and all previous dirty work preserved;
no commit/push/reset, venv recreation, production action or infrastructure change.

Current task code files: backend/apps/tasks/{serializers.py,views.py,
comment_serializers.py,comment_views.py,test_api.py,test_comments.py,
NEW test_collaboration_capabilities.py}; frontend/src/features/collaboration/
{TaskCollaboration.tsx,TaskCollaboration.test.tsx,NEW CollaborationActions.tsx,
NEW CollaborationActions.test.tsx}; services/api/{collaboration.ts+test,
work-management.ts+test}; TaskForms.test.tsx and pages/tasks.test.tsx typed fixture
updates; frontend/e2e/collaboration.spec.ts. Other pre-existing dirty source,
including Workspace/API02A/FE03 shell/Notifications/test infrastructure, is kept.
Affected docs: HANDOVER,PROGRESS,ROADMAP,REQUIREMENT_STATUS,CHANGELOG,CONTEXT,
API_DOCUMENTATION,FRONTEND_GUIDE,FE03_CONTRACT_MATRIX,MASTER and README. Schema,
RBAC and accepted architecture decisions have no new change in this task.
Paired logs/native exit JSON/source baseline/final readonly inventory/safety
evidence live ignored under .local_backups/HT-API-FE-P3-03A/.

DONE: all source, security/runtime/UI/browser checks and documentation. PARTIAL/
TODO/BLOCKED within this approved task: none. Limits: no separate Deliverable
edit/delete/upload API (new revision uses existing workflow); no real email,
production, remote CI or AI integration verified or added. Notification/Review
transaction policy and locked service authorization remain unchanged.
Exact safe continuation: Owner reviews this completed extension and FE03 closure.
Do not rerun implementation/migrations or start another task automatically.
Suggested next work for separate approval is SRS/HLD and Project architecture
review, reconciling optional cross-month Profile/Client Project ownership; Project
remains PENDING OWNER DECISION in PROJECT_ARCHITECTURE_REVIEW.md. No Project/AI/
frontend domain starts before a new approved scope. STOP at OWNER REVIEW GATE.

---

## Historical checkpoint — 2026-10-26 — HT-FE-P3-03 PARTIAL — API GAP / OWNER REVIEW GATE

Owner authorizes frontend Deliverable/Review/Comment/Notification UI only.
Read AGENTS/HANDOVER/current docs/source; preserve all dirty FE02/API02A work on
main/e083060. No backend/model/migration/auth/security change or persistent
development writes. Existing review gate superseded only for this FE03 scope.

Before code, verified matrix is documentation/FE03_CONTRACT_MATRIX.md. Existing
Deliverable/Review reads, Comment creation/manager moderation and personal
Notification feed/count/read/navigation are supported. GAP: no can_submit or
general self-membership mapping in WORKING; Review OPTIONS is role-only and
cannot prove non-self/latest workflow permission; existing Comment author IDs
cannot prove current User for old comments. Keep unsupported mutations hidden,
do not fix backend without separate approval. Only legitimate current-scope
comment POST response can prove ownership for that exact newly created comment
while the authenticated component remains mounted; discard proof on remount.

Resume checkpoint: preserved typed collaboration contracts +18k TaskCollaboration
source from interrupted work; they were not recreated. Contracts/client focused
106/106 PASS after safe-URL lint/control test fix. TaskCollaboration27/27 PASS:
bounded Deliverable/review reads, new-comment ownership proof, manager moderation,
Unicode4000 validation, aborts and stale-GET cancellation before confirmed cache
redaction. New NotificationHub12/12 PASS covers feed/filter/page/read/errors,
User-keyed cache/late response isolation, aborts and count/preview behavior.
Root integrated TaskCollaboration into existing detail using current User passed
by existing authenticated Layout Outlet; no second AuthProvider. Personal
/notifications route, navigation, bell/native-dialog preview, unread counter
and same-origin mark-read are implemented. Query reads hide stale private rows
on failed revalidation and denied targets are redacted; no extra polling.
Shared CSS/tokens retained with responsive collaboration/notification patterns.

Final mocked/contract frontend322/322 PASS (11files,21.69s), native npm exit0.
An intermediate320/321 failure was an old App test assuming only one status
region; its loading-message selector was corrected. Strict TypeScript, Biome44
files and production build13.75s PASS (JS460.14kB/gzip134.24kB;
CSS39.06kB/gzip11.00kB), actual exits0. No dependency/lockfile changes.

Real isolated PostgreSQL/Django/Chrome browser suites, current source:
- collaboration7/7 PASS1.4m, runca613d41c174462c9375f03c201ac4c8;
- Workspace/Task/Start7/7 PASS1.6m, runf97f35926ad24bc2abb174f9a4edd83d;
- Auth/CSRF/tenant6/6 PASS55.6s, runf7f4970fb102434699fcd26c9ef9d8e2.
All actual native launcher/Playwright/backend exits0, owned DB/container/two-
network cleanup verified. Collaboration Submit/Review transitions are explicitly
API-driven, not evidence of blocked UI mutation actions. Backend448 is
historical, not rerun because all backend source is unchanged at this checkpoint.
Each isolated startup did Django system/model-drift/full-chain/migrate checks;
existing migrations run only on disposable test DBs, never persistent development.
Current axe WCAG2/2.1 AA0violations, viewport-overflow, keyboard/native-dialog/
focus and reduced-motion checks passed at375/768/1440 and812x375 landscape.
12 collaboration screenshots retained;4 representative desktop/mobile Task,
notification feed/preview PNGs visually inspected. No interactive manual browser
or production/real-email/remote-CI verification claim.
Root owns routing/layout/styles/notification/docs and cache integration; agents
own new contracts, Task collaboration component and new collaboration E2E.
Previous448/224/7/6 results are historical. Final readonly development identity:
PostgreSQL16.14/hustlytasker_db, original hustlytasker_postgres, loopback5432,
docker_postgres_data.35migration records/Users3/Sessions2, all checked business/
token/Notification/Audit rows0. No persistent login/fixture/write/migration.
All144 protected backend/config/model/migration/harness hashes unchanged, stored
ignored in .local_backups/HT-FE-P3-03/protected_baseline.json.0 owned frontend
test containers/networks remain. Existing dirty FE02/API02A work and main/e083060
are preserved; no commit/push/reset or Owner runtime/venv recreation.

DONE: independent Deliverable/Review reads, bounded Comment UI, personal
Notifications, Task-detail integration, final checks and affected documentation.
BLOCKED/API GAP: Submit in WORKING; Approve/Request Changes with verified non-self/
latest capabilities; general old-comment author edit/delete. No unblocked code
or test work remains. Safe next step: Owner reviews UI and approves a bounded
HT-API-FE-P3-03A read-capability proposal (can_submit/per-Deliverable review/
per-Comment edit/delete), using unchanged service predicates/no schema changes.
That task is proposed only. Do not infer backend authorization from this handover
or mark FE03 COMPLETE with these core gaps. No Project/AI/FE04 starts automatically.

FE03 source inventory: NEW services/api/collaboration.ts+test,
features/collaboration/TaskCollaboration.tsx+test,
features/notifications/NotificationHub.tsx+test, pages/notifications.tsx,
e2e/collaboration.spec.ts. Existing frontend files changed minimally: App.tsx+
App.test.tsx, AppLayout.tsx (authenticated Outlet identity and bell/nav),
pages/tasks.tsx, styles.css, client.ts (content/file_url/comment safe field text).
Integration-only scripts/frontend_integration.py and test-frontend-integration.ps1
add owned fixtures and -Suite collaboration; ownership gates retained.
Docs refreshed: HANDOVER,PROGRESS,ROADMAP,REQUIREMENT_STATUS,CHANGELOG,CONTEXT,
FRONTEND_GUIDE,MASTER,API_DOCUMENTATION, NEW FE03_CONTRACT_MATRIX and README.
Ignored paired logs/exit JSON and screenshots live under .local_backups/HT-FE-P3-03/;
regression screenshots keep existing FE01/FE02 runner paths. No backend file was
modified during FE03; prior backend dirty changes belong to completed API02A.

---

## Historical checkpoint — 2026-10-26 — HT-API-FE-P3-02A COMPLETE / OWNER REVIEW GATE

Owner authorizes the bounded API/FE gap-resolution task. Existing FE02 dirty work
is preserved on main/HEAD e083060; no commit/reset/schema/migration or persistent
development writes. The previous gate is superseded only for these two gaps.

Verified source: TaskAssignment.user is a User FK, while assignment inputs/read
identity use ProfileMembership. Start requires active Profile MEMBER + active
Workspace MEMBER, active tenant lifecycle, active current User assignment and
ASSIGNED status. Existing transaction-locked Start service stays unchanged.
Plan approved within task: add TaskRead.can_start from authenticated request and
verified workspace context; existing manager-only WorkspaceMemberRead adds
display_label + is_assignable. Full-name label or safe membership-code fallback,
never email/username fallback. Existing roster visibility/pagination preserved.
No new endpoint/role or access expansion. Only the approved manager display
label is exposed; no email/phone/credential/global User ID fields are added.

DONE implementation: four backend modules tasks/serializers.py+views.py,
workspace/serializers.py+access.py add the three fields and bounded query reads;
no model/service/auth/rule changes. NEW tasks/test_identity_api.py33tests plus
two expected-field sets. Frontend typed guards/TaskStart/assignment labels and
roster integrate both hints; direct Start invokes existing protected service.
Selector submits ProfileMembership ID and filters backend is_assignable, no
client-role identity inference. New browser coverage tests actual Start CSRF/
nonassignee denial/success/replay plus label/eligible roster, not API mocks.

Current targeted PostgreSQL91/91 PASS8.358s, run824d2ba3d4464db5978f8b6ab1895a53,
actual native launcher/Python runner exits0 and owned DB cleanup verified.
Frontend targeted107/107 and full224/224 PASS10.20s, typecheck and lint PASS exits0.
Production build PASS6.42s (JS434.13kB/gzip127.67kB,CSS37.12kB/gzip10.65kB).
node_modules was empty on preflight; npm ci restored181packages from unchanged
lockfile, no dependency upgrade. Work browser run0f46f8b31207406c8b073d606b593d36
7/7 PASS1.1m; actual native/Playwright/backend exits0 and owned cleanup verified.
Real current-assignee Start, nonassignee denial, missing CSRF403 and replay409
passed. Friendly roster labels/exact membership ID/backend eligibility and
no extra email/User fields verified. Four-size axe/overflow/keyboard and existing
Workspace/Task flows passed;20 screenshots retained in reused FE02 run directory.
Full PostgreSQL448/448 PASS199.251s, runcb5fc651e02340989ac22c21b64d8857;
actual native/Python exits0, Django OK and owned test database removal verified.
Runner also passed pip check, Django system check, model drift, migration
graph/history/full-chain checks. No historical415 substitution.
Foundation browser run10f640b6e0e44666874a9cb1a9939186:6/6 PASS36.3s, actual
native/Playwright/backend exits0 and owned cleanup. Current Auth/CSRF/login/logout/
expiry/revoked-access checks passed. Typecheck, Biome36files and git diff check
PASS on final source. Two Start PNGs (375/1440) visually reviewed; current real
browser axe/keyboard/overflow/reduced-motion checks cover four viewports.
No interactive manual browser, real-email/provider, remote-CI or production claim.

Both gaps resolved; HT-FE-P3-02 is now IMPLEMENTATION COMPLETE after its earlier
acceptance criteria were rechecked with the extension. No implementation blocker
or pending migration. Development readonly identity/counts remain PostgreSQL16.14,
hustlytasker_db/hustlytasker_postgres, loopback5432/docker_postgres_data,
35migrations/Users3/Sessions2/all checked business/token/Notification/Audit rows0.
No persistent login/fixture/write/migration.135 protected backend/model/service/
migration/config/harness hashes unchanged; package+lock unchanged. node_modules
restoration did not replace the Owner's Node or Python runtime.

Current task changed backend tasks/serializers.py, views.py, test_api.py,
NEW test_identity_api.py; workspace/access.py, serializers.py, test_write_api.py.
Frontend changes on preserved FE02 files: services/api/work-management.ts+test,
features/tasks/TaskForms.tsx+test, features/workspaces/WorkspaceMembers.tsx,
pages/tasks.tsx+test, e2e/work-management.spec.ts. Integration fixture only:
scripts/frontend_integration.py. No new endpoint/model/migration or service edits.
Docs refreshed: HANDOVER,PROGRESS,ROADMAP,REQUIREMENT_STATUS,CHANGELOG,API,
FRONTEND_GUIDE,PROJECT_CONTEXT and RBAC_DESIGN; README frontend scope reconciled.
Previous FE02 dirty files remain
uncommitted on main/e083060; all earlier change inventories below are historical.

Evidence: ignored .local_backups/HT-API-FE-P3-02A/ contains paired backend/browser
logs, native/Docker-exit JSON and protected hash baseline. Work20screenshots are
under reused .local_backups/HT-FE-P3-02/screenshots/0f46f8b31207406c8b073d606b593d36/;
foundation artifacts retain the FE01 directory by runner convention.
Safe continuation: stop for Owner review; do not rerun implementation or database
rollouts. Proposed HT-FE-P3-03 requires separate approval. Project remains PENDING
OWNER DECISION; no AI/frontend domain expansion is authorized.

---

## Historical checkpoint — 2026-10-26 — HT-FE-P3-02 PARTIAL — API GAP / OWNER REVIEW

Owner authorizes Workspace/Task business UI on the existing frontend, with no
backend business/schema/auth change or persistent development writes. Initial
Git is clean, main/HEAD e083060 (Owner committed the preceding foundation).
Do not reset/recreate frontend, rerun rollout or infer Project/AI approval.
The prior FE01 gate is superseded only for this explicitly approved FE02 scope.

DONE: read current task, AGENTS/HANDOVER/design master/docs/source. Verified
Workspace/Task write/read/filter/assignment contracts and permissions. Existing
foundation/design tokens/AuthProvider/API client are retained. Work is split:
typed work-management API/contracts/OPTIONS hints; Workspace callback-prop
components; new isolated fixtures/browser suite; root Task UI/integration/docs.
Prior96/6/415 are historical baselines. Current FE02 evidence is below.

Important verified constraints/gaps: collection OPTIONS actions.POST rechecks
POST permission and is a current capability hint, unlike static Allow methods.
Task manage and Workspace metadata-edit checks are identical; lifecycle action
OPTIONS enforces Profile-manager capability. Server revalidates every mutation.
START role metadata does NOT prove the caller is the assigned User. me has a
global User ID while assignment/member reads expose only ProfileMembership IDs;
no self-membership mapping is available. Keep Start hidden, document gap; no
fabricated ID match/new backend endpoint. Member selector uses actual scoped
active Workspace MEMBER candidates identified by membership code, no invented
names/global IDs; Profile role eligibility still must be validated by server.
Task.Status also contains existing legacy CANCELLED; render read-only legacy
state, never add a cancel transition. Record this source/doc discrepancy.

Checkpoint implementation: typed work-management contracts/OPTIONS hints have
79/79 focused tests PASS, Workspace forms21/21 PASS. Task list/detail/create/edit,
assignment selector, bounded ancestor/direct-child navigation, deadline/priority,
server filters and pagination are implemented and under final verification.
Workspace create/edit/archive/restore and sanitized member roster are integrated.
Dialog busy blocks Escape/close and Pagination supports disabled while submitting.
Final mocked/contract suite201/201 PASS across8files,11.35s, native npm exit0.
API47+contracts32, primitives15, AuthProvider16, App18, Workspace21, TaskForm31,
Task pages21. Strict typecheck PASS, Biome36files PASS, production build7.01s
PASS (JS432.83kB/gzip127.33kB,CSS37.12kB/gzip10.65kB), actual exits0.
Earlier intermediate failures were fixed; they are not final acceptance evidence.

Development fresh read-only verification: exact Compose container/volume/loopback
identity, PostgreSQL16.14,35migrations,Users3,Sessions2,all checked business/token/
notification/Audit rows0. No migration or writes. Protected backend baseline is
143 source hashes in ignored .local_backups/HT-FE-P3-02/backend_baseline.json.
First real work suite run87075dd1965d423292fc7ed7bc75cc64:1/7 PASS,6 failures,
launcher/Playwright exit1, backendexit0 and owned cleanup PASS. Root cause for
hidden actions: Vite CORS middleware swallowed OPTIONS with204; actual isolated
Django metadata proved POST hints correct. Fixed frontend vite.server.cors=false
so same-origin OPTIONS reaches DRF (no Django CORS/CSRF/security edits). Also
fixed explicit filter accessible labels and ambiguous E2E unavailable heading.
Second run b69905012f6446cabfb8b0fca2864ed9:5/7 PASS; fixed disabled modal
triggers losing return focus and a depth test incorrectly POSTing a GET-only
subtasks route. Native dialogs make background triggers inert without disabling
them before opener focus is captured. Pending form controls remain disabled.
Final work run4f85817849a4403eb4c01d7f72fb6fd5:7/7 PASS56.5s, actual native
launcher/Playwright/backend exits0, owned DB/container/two-network cleanup PASS.
Real Django/PostgreSQL/Chrome, no API mocks. Workspace CRUD/lifecycle, manager
metadata role ceiling, Task metadata/assignment/subtask, filters/pagination,
cross-tenant denial, CSRF, Viewer/Editor and archived-context checks passed.
Axe WCAG2/2.1 AA0 violations/overflow/keyboard modal-return-focus/reduced motion
passed at375/768/1440 and812x375 landscape;16 screenshots retained ignored.
Foundation run72ef3c1c844e40aa8cfe2588d3ff0769:6/6 PASS34.2s with actual
launcher/Playwright/backend exits0 and owned cleanup PASS. Current Auth/CSRF/
login/logout/expiry/revoked-Workspace regressions passed, not historical FE01.
Four representative final FE02 PNGs visually inspected: desktop Task list,
mobile Task form/detail, landscape Workspace form; wrapping/contrast/layout
consistent with master. Dialog scrolling handles short landscape height.
No interactive manual browser verification or production deployment claim.
Shared integration runner now selects -Suite foundation|work-management; default
foundation, fresh owned PostgreSQL for each. Both final suites completed.
Each isolated startup ran Django system check, migration drift/full chain and
migrate --check successfully; no persistent database selected. The historical
415/415 full backend suite was not rerun because backend source is unchanged.

Final readonly development confirms the same35 migrations/Users3/Sessions2 and
all business/token/notification/Audit rows0; task0004/notification0002 remain
applied. No migration, schema, fixture, login or business write performed there.
143 protected backend/config/CI/shared-backend-harness hashes unchanged;0 owned
frontend test containers/networks remain. No dependency/lockfile upgrade.

DONE: all implemented UI, mocked/contract/browser/static/visual verification and
affected documentation. PARTIAL/BLOCKED: START and friendly/prevalidated assignee
identity require an approved backend contract; do not claim full FE02 completion.
No remaining unblocked implementation/testing work. Safe next step: Owner reviews
UI plus API gaps and approves either a bounded identity/capability API task or
explicit deferral. HT-FE-P3-03 remains a proposal, never starts automatically.

Changed source inventory (all uncommitted): frontend/src/app/App.tsx,
components/ui.tsx, pages/tenants.tsx, pages/tasks.tsx+tasks.test.tsx,
features/workspaces/WorkspaceCreate.tsx, WorkspaceActions.tsx+test,
WorkspaceMembers.tsx, useWorkContext.ts; features/tasks/TaskForms.tsx+test;
services/api/client.ts, work-management.ts+test; styles.css; vite.config.ts;
e2e/work-management.spec.ts. Integration-only helpers scripts/frontend_integration.py
and scripts/test-frontend-integration.ps1. Docs: HANDOVER,PROGRESS,ROADMAP,
REQUIREMENT_STATUS,CHANGELOG,PROJECT_CONTEXT,API_DOCUMENTATION,FRONTEND_GUIDE,
design-system/hustlytasker/MASTER.md. No AGENTS/backend/models/migrations edits.
Ignored evidence .local_backups/HT-FE-P3-02/ retains paired launcher logs/exit
JSON, backend hash baseline and16work screenshots; foundation run evidence stays
under .local_backups/HT-FE-P3-01/. Git branch/HEAD still main/e083060; no commit.

Stop at OWNER REVIEW GATE after verified scope; next proposed HT-FE-P3-03 is
not authorized. Project remains PENDING OWNER DECISION; no AI/Finance/Payroll.

---

## Historical checkpoint — 2026-10-26 — HT-FE-P3-01 IMPLEMENTATION COMPLETE / OWNER REVIEW GATE

All foundation acceptance criteria are DONE with current evidence below.
No remaining implementation blocker. Stop for Owner review; do not start
HT-FE-P3-02, Project, AI, another business UI or a persistent migration.
Branch main/HEAD3a736f0 and all pre-existing dirty work are preserved; no commit,
push, reset, production action or Owner venv/runtime replacement.

### Recovery and completed scope

On resume the single frontend already contained transport/contracts, auth state,
layout/routes/pages, design tokens/master, UI primitives and partial test/harness
work. Source was inspected and preserved rather than recreated. The existing
78 mock cases passed. Continued missing App regression coverage, Tailwind lint
configuration, actual build/browser verification and documentation. Fixed a
permission403→me200 remount/refetch loop with a quiet identity probe. Also fixed
private tab-title retention after logout/expiry, safe fatal fallback outside
router context and contextual unavailable/CSRF feedback. These are minimal
frontend fixes; no Django authentication/business rule or schema change.

Actual stack on Node20.17.0/npm10.8.2: React19.3.1,strict TypeScript6.0.3,
Vite6.4.5,ReactRouter7.18.4,Tailwind4.3.3,TanStackQuery5.104.5; Vitest4.1.12,
Playwright1.64.1/axe and Biome2.6.3. Biome replaces the initial incompatible/
deprecated ESLint toolchain without upgrading the Owner's Node. npm lock and
dependency tree verify; installation audit reported0 vulnerabilities.

### Skill, design and implementation

ui-ux-pro-max exists at .agents/skills/ui-ux-pro-max/SKILL.md and was read in
full. Its CLI actually ran in existing Python3.12 image, network none/read-only
skill mount: design-system, narrowed minimal dashboard, color/typography,
accessible authentication, React async errors and keyboard/modal UX searches.
Unsuitable generated landing/motion/native recommendations were filtered, not
persisted as approved design. Verified synthesis is documented in
documentation/design-system/hustlytasker/MASTER.md and frontend/src/styles.css.
Retained deep-teal/warm-neutral/lime, self-hosted Vietnamese PlusJakartaSans,
shared semantic tokens/spacing/radius/controls and reduced-motion behavior.

Single app: app/,features/auth/,services/api/,components/,layouts/,pages/.
Reusable Button/Input/FormField/Card/Badge/Alert/Dialog/Pagination/loading/
empty/error states; responsive sidebar/topbar and native modal navigation.
Dashboard uses actual accessible Profile count/preview, no invented metrics.
Profile/Workspace list/detail, monthly period and ACTIVE/ARCHIVED are read-only;
no dead Task/Review/AI links, creation controls or frontend permission authority.

Public /login,/403,/404 and fallback; protected /dashboard,/profiles,
/profiles/:profileId,/profiles/:profileId/workspaces and nested Workspace detail.
Root redirects through the same auth guard. Local return-to URLs are preserved;
external redirects rejected. Routes keep IDs scoped through actual backend APIs.

### Session/CSRF and privacy

Same-origin /api/ client sends credentials/no-store, typed/runtime-validated
contracts and controlled local errors. CSRF bootstrap token is memory-only;
unsafe requests attach X-CSRFToken, login/logout clear stale CSRF after Django
rotation, and no mutation is automatically replayed. Browser manages HttpOnly
session cookies; no JWT/localStorage/sessionStorage/password/token persistence.
Vite loopback proxy preserves Host; no CORS/CSRF/cookie/backend setting changed.

Initial /me resolves before private queries mount. Focus/visible-page return
and60-second visible-page polling revalidate; uncertain identity hides private
UI. Logout/expiry cancel and clear queries plus private tab titles. Generation/
abort guards prevent stale identities. Tenant403 probes /me quietly and keeps
a stable permission error if session remains valid; anonymous403 and uncertain
network states clear identity. Tenant404 remains non-enumerating. Query cache is
memory-only,staleTime0/gcTime0/no retry; backend memberships remain authoritative.
Logout failure does not pretend the server session has been invalidated.

### Current verification actually run

| Layer | Result |
|---|---|
| Mock API/contract tests |47/47 PASS|
| Mock UI primitives |15/15 PASS|
| Mock AuthProvider |16/16 PASS|
| Mock App/routes/states/privacy |18/18 PASS|
| Full mock frontend suite |96/96 PASS,4 files,8.60s|
| Biome lint |24 files PASS,exit0|
| Strict TypeScript |PASS,exit0|
| Production build |PASS,6.67s;JS388.07kB(gzip116.31kB),CSS31.44kB(gzip9.43kB)|
| Real Django/PostgreSQL/Chrome integration |6/6 PASS,40.7s|

Final real run86b46affb2724fd9be868fac2955c63d uses actual HTTP and synthetic
fixtures only in a fresh owned UUID PostgreSQL16 database. Cases cover real
CSRF failure/rotation, invalid/successful login, me/logout, cookie HttpOnly,
protected return-to, Profile/Workspace pagination/detail/tenant denial,
revoked membership and expired sessions/private UI+tab cleanup. No API mock
response is used by these tests. Native launcher0,Playwright0,Python backend0
and owned database/container/two-network cleanup all explicitly verified.

Responsive375/768/1440 and812×375 landscape: axe WCAG2/2.1A/AA rules found0
violations, no horizontal overflow, visible keyboard focus/reduced-motion and
native dialog Escape/focus return PASS.13 final screenshots retained ignored;
root opened desktop dashboard,mobile login and tablet Workspace screenshots to
review actual layout/typography/states. This is automated browser interaction
plus direct PNG visual review, NOT manual interactive browser testing or a full
accessibility certification. No authenticated E2E on persistent development.

Evidence: .local_backups/HT-FE-P3-01/integration_20261026T062010570Z.stdout.log,
paired stderr and _evidence.json; final screenshots/86b46affb2724fd9be868fac2955c63d/.
Historical attempts are retained: internal-only Docker network prevented host
publication before browser start; fixed by second owned HTTP bridge while PG
stays internal/unpublished. Another attempt had one wrong dashboard-return
test expectation; corrected to intended /profiles return. Both cleaned owned
resources; neither is claimed as a full PASS. Later6/6 run preceded the final
privacy fixes; the final run above verifies the frozen implementation.

### Backend/database safety and files

Before/after read-only development inventory: original PG16.14/hustlytasker_db,
hustlytasker_postgres,127.0.0.1:5432,docker_postgres_data;35 migrations,3 Users,
2 Sessions,0 checked Profile/Workspace/Task/Comment/Notification/Audit rows.
No persistent login, fixture, mutation, migration, email or production contact.
All143 pre-existing backend/config/Docker/CI/shared-harness hashes unchanged.
No existing models, migrations, auth/RBAC/Invitation/Task/Review events edited.
Full backend415/415 is the historical HT-DB-P1-11 baseline, not rerun or claimed
as current frontend proof; unchanged backend plus real isolated checks suffice
for this scope. Integration runs current Django check/model drift/full chain
only against disposable PostgreSQL. New test helpers are separate additions.

Only original development PG container/volume remains; test DB/containers/both
networks are cleaned, Vite/test backend listeners5173/8001 gone. Integration PG
was unpublished tmpfs on an internal UUID network; only backend additionally
used an owned HTTP bridge for127.0.0.1:8001. No development network/credentials
were passed. Private environment/test artifacts remain Git-ignored; frontend
.env.example is explicitly trackable. Final diff/source/ignore checks PASS.

Task files: frontend/ (30 source/config/assets/test/lock/example files), new
scripts/frontend_integration.py and test-frontend-integration.ps1; .gitignore
and README; HANDOVER/PROGRESS/ROADMAP/REQUIREMENT_STATUS/CHANGELOG/PROJECT_CONTEXT;
new FRONTEND_GUIDE/design master, TECH_STACK_DECISION and minimal API/decision
consumer notes. AGENTS/ui-ux skill and all older dirty business files preserved.

### Exact continuation and limits

Start Owner's configured backend on127.0.0.1:8000, then from frontend/ run
npm ci and npm run dev; open127.0.0.1:5173. Full setup/proxy/environment,
commands/architecture/contracts and isolated runner are in FRONTEND_GUIDE.md.
Do not reset credentials/venv, regenerate the app/master or run DB rollout again.

No remaining implementation TODO/blocker for HT-FE-P3-01. Production deployment,
remote CI, real email and manual interactive testing are unverified/out of scope.
Task/Review/write/member/invitation/account-recovery UIs remain future scope;
their existing backend APIs are unchanged. Project remains PENDING OWNER
DECISION; AI has documented future integration points only, no active UI/API.
Safe continuation: Owner review only. Proposed next task HT-FE-P3-02 Workspace
& Task Management UI requires separate approval; do not start automatically.

---

## Historical checkpoint — 2026-10-26 — HT-DB-P1-11 COMPLETE / OWNER REVIEW GATE

All rollout acceptance criteria are DONE. No implementation blocker or remaining
rollout step. Stop for Owner review; Project remains PENDING OWNER DECISION.
Do not reapply migrations, restore development or start another task. Branch
main/HEAD3a736f0 and all39 pre-existing dirty files are preserved; no commit/push.

### Recovery, target and inventory

Before interruption, source/migration review and ignored operational scaffolding
existed, without backup/apply/test evidence for this rollout. Resume verified
the actual database read-only: both target migrations and new columns absent,
case B,33 migration records. Existing stopped container was restarted only after
identity checks, without recreation. Target: PostgreSQL16.14/hustlytasker_db,
original hustlytasker_postgres,127.0.0.1:5432,docker_postgres_data,docker_default,
matching repository Compose service/configuration. No production action.

Pre/post inventory:3 Users,2 Sessions;0 Profiles/ProfileMemberships/Workspaces/
WorkspaceMembers/Invitations/security tokens/Tasks/Assignments/Deliverables/
Reviews/Comments/Notifications/Clients/ShareLinks/Invoices/Payments/AuditLogs.
Metadata23 content types,92 permissions,7 Admin logs unchanged. Exact legacy
values in every public table compared privately in memory before/after each
apply and against restored rehearsal after all regression. Only the two new
migration records and approved nullable columns differ; no demo or guessed mapping.

### Retained backup and staged migration

Fresh Git-ignored custom archive:
`.local_backups/HT-DB-P1-11/hustlytasker_dev_pre_comments_notifications_20261025T175311Z.dump`,
104,092 bytes, SHA256
`72ae8d37df5e35ed535ddd29549bf681ee3de1bfebb703a3433f9d320a5fe4d0`.
Host/container size/hash match;240-line pg_restore TOC/full archive read PASS.
Owned isolated restore DB
`htdb_p111_restore_0f68d3b0f5ea43a78fff281937f41351` was checked by owner/comment
marker and exact restored data, then both migrations rehearsed separately PASS.
Development remained untouched during rehearsal; no persistent restore occurred.

| Exact target | Development applied at UTC | Records / public FKs |
|---|---|---|
| tasks.0004_task_comments | 2026-10-25T17:54:39.849628+00:00 | 33→34 /40 |
| notifications.0002_notification_context | 2026-10-25T17:55:08.420459+00:00 | 34→35 /44 |

Both timestamps are October26 locally. Graph/individual target plans contained
only these migrations, in this order. Each applied once through standard Django;
stage1 integrity passed before stage2. Two transactions, not one atomic rollout.
No migration file changed, new migration, fake, rollback or manual schema fix.

### Schema, APIs and business/security invariants

Comment6→8 columns: nullable edited_at/deleted_at without permanent defaults;
comment_edit_after_create/comment_delete_after_create CHECKs and
comment_task_created_id_idx valid. Existing Task/User FK targets unchanged.
Notification7→12 columns: nullable event_type(varchar32),Profile/Workspace/Task/
AuditLog-event FKs; notif_context_complete/notif_valid_event_type CHECKs,
notif_user_read_created_idx and partial UNIQUE(user_id,event_id) WHERE event_id
IS NOT NULL valid/ready. All44 public FKs validated/orphan-free. New legacy
columns remain NULL; no invalid constraints/indexes or unexpected defaults.
SQL FKs are deferred NO ACTION; PROTECT is ORM policy. The4000 text limit and
cross-row tenant/event proof are application validation, not added DB guarantees.

No API contract, authentication, role or Task/Subtask/Review policy changed.
Comment author-only edit/author-or-manager soft delete/tombstone and current
tenant capability rules remain. Personal notification feed/count/read repeat
current target access. Assignment, submission, approval, requested changes and
comment events use existing recipient rules, event/recipient dedup and atomic
business+AuditLog+notification persistence; insertion failure rolls back all.
Current isolated tests cover tenant/IDOR/revocation/archive/staff/CSRF boundaries,
all events, rollback, moderation, replay and concurrent mutations. No async/email.

### Current verification actually run after rollout

| PostgreSQL test group | Result | Django duration |
|---|---|---|
| Comment + migrations |40/40 PASS|13.140s|
| Notification + migrations |34/34 PASS|8.431s|
| Task/Comment/hierarchy/Deliverable/Review |128/128 PASS|41.694s|
| Auth/security/Invitation/Workspace/RBAC/API |253/253 PASS|224.745s|
| Full suite |415/415 PASS|259.978s|

All five runs through unchanged scripts/test-backend.ps1: actual native launcher
exit0 AND Python runner Docker die-event exit0, Django OK, pip check/system/
model-drift/graph/history/full-chain and owned cleanup PASS. The prior exit-code
capture limitation is resolved for these runs by ignored native Process-handle
and run-labelled die-event evidence; no shared harness edit. Historical415/415
below is not reused. Paired logs and *_exit_evidence.json remain in task directory.

DEVELOPMENT SMOKE PASSED:67 anonymous Django-handler requests inside READ ONLY
transaction +28 serializer-only checks, including health200, CSRF bootstrap200,
unsafe auth CSRF rejection and protected tenant/Task/Comment/Notification403.
New-column ORM selects/context joins PASS, no HTTP500/email/login/fixture/row
change. AUTHENTICATED SUCCESS FLOWS NOT TESTED ON PERSISTENT DEVELOPMENT;
authenticated success/mutations/method contracts are covered only on isolated PG.
Final post checks/showmigrations[X]/migrate-check/empty plan/exact legacy compare
PASS after full regression, before rehearsal cleanup. See final_post.log.

Owned rehearsal DB and exact /tmp dump copy removed after owner/UUID checks;
host backup retained and digest/size reverified. Only hustlytasker_db/postgres
remain on original cluster; no owned test containers/networks remain. Original
development container is running with original named volume. See cleanup.log.

### Files, limits and exact continuation

This task changed documentation only: HANDOVER,PROGRESS,PROJECT_ROADMAP,
REQUIREMENT_STATUS,CHANGELOG,DATABASE_SCHEMA,API_DOCUMENTATION,PROJECT_CONTEXT;
minimal rollout reconciliation in DECISION_LOG/RBAC_DESIGN. All143 protected
backend/config/Docker/CI/test-harness asset hashes match the initial baseline.
Existing uncommitted implementation remains intact. Operational helpers, backup,
inventory/schema logs and test evidence are Git-ignored under the task directory.

REAL EMAIL DELIVERY NOT VERIFIED; remote GitHub Actions NOT VERIFIED. These
are existing limits outside this database rollout. Windows venv unchanged.
AI Feedback Analyzer remains data readiness only; no new provider/AI schema or
frontend. No production, notification policy or workflow change was made.

Safe continuation is Owner review only. Do not rerun apply/rehearsal/cleanup or
the post helper (its comparison DB has been deliberately cleaned). If a future
session must establish state, use read-only history/schema/inventory checks.
Proposed next gate: Owner selects Project scope A/optional Profile/Client-scoped
B′ from PROJECT_ARCHITECTURE_REVIEW.md before a separately scoped implementation;
do not reopen the11 accepted architecture groups or infer Project approval.

---

## Historical checkpoint — 2026-10-25 — HT-COM-P2-06 OWNER REVIEW GATE

**IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION APPROVAL.**
Project remains **PENDING OWNER DECISION**. No next task, persistent migration,
commit, push, reset or production action is authorized. Branch `main`, HEAD
`3a736f0`; preserve all pre-existing dirty hierarchy/source/documentation work.

### Recovery and completed implementation

On resume, Comment CRUD/model/tasks.0004 and Notification model/access/content/
partial services plus Task event hooks already existed, without new test proof.
Those were preserved and completed. Missing Notification API/migration and both
test suites were added; no second Comment/Notification system or duplicate
migration was created. All implementation items are now DONE and verified;
only the separate development rollout and Owner review are pending, no blocker.

Comments reuse TaskComment for roots/subtasks. New/edited text is trimmed,
nonblank valid Unicode without NUL, max 4000 characters. Current Profile
Owner/Admin, Workspace Admin and Editor create; authors with current capability
edit own text; author or manager soft-deletes, never manager rewrite of others.
Viewer is read-only; archive blocks writes; revoked/inactive users lose access.
Author/Task cannot be reassigned through API. Deleted body is retained internally
but API returns tombstone/null content. Audit contains IDs/action facts only.
Repeated delete is idempotent, edits of deleted rows conflict. Supported locks
are Profile→Workspace→Task→Comment. Last-writer-wins edit serialization is not
optimistic versioning/full-text revision history. Task/parent/review state is
unchanged by discussion.

Notifications reuse is_read and add nullable typed Profile/Workspace/Task/
AuditLog-event context. Legacy unscoped records remain unchanged and hidden;
no tenant/event mapping is guessed. Supported events and recipients:

- Task assigned/reassigned → the current eligible Editor assignee.
- Deliverable submitted → current Profile Owner/Admin and Workspace Admin.
- Review approved/request changes → persisted Deliverable uploader if eligible.
- Comment created → Task creator and active assignee if eligible.

Actor, duplicate, inactive and non-readable recipients are excluded. Producer
uses persisted event/entity/Task/Review/uploader proofs and tenant locks. Safe
constant display messages contain no body/title/User PII. `(event,user)` dedup
preserves read state on replay; it is not general HTTP POST idempotency.
Persistence is atomic with business mutation/AuditLog: notification failure
rolls back the whole operation. No email/push/signal/on_commit/worker/outbox.
Own feed/count/read repeat current canonical target and membership predicates;
notification IDs never grant access. Revoked rows are hidden, not deleted, and
may reappear on restored Task access with read state preserved. Mark-read
locks Profile→Workspace→Notification and works on still-readable archives.

### APIs and schema

Base Task path: `/api/v1/profiles/{profile_id}/workspaces/{workspace_id}/tasks/{task_id}/`.
`comments/` supports GET/POST; `comments/{comment_id}/` GET/PATCH/DELETE.
Personal `/api/v1/notifications/` supports paginated GET with is_read filter;
`notifications/unread-count/` GET; `notifications/{notification_id}/read/` POST.
All use SessionAuthentication, CSRF on unsafe methods, active identity,
strict input, bounded pagination/stable ordering and non-cacheable responses.
No new AllowAny, staff bypass, Client principal or authentication mechanism.

New `tasks.0004_task_comments`: nullable edited_at/deleted_at, Task FK PROTECT,
new-write MaxLengthValidator, timestamp CHECKs and history index. Legacy
oversized text/timestamps remain intact; moderation preserves unchanged text.
New `notifications.0002_notification_context`: nullable context/type/event FKs,
completeness/type checks, unique event/recipient and user/read/created index.
Both migrations were verified only on isolated PostgreSQL, including empty
and related legacy cases. No applied migration or User model was edited.

### Current verification actually run

- Comment/API/model/service/concurrency + migration: **40/40 PASS**, 6.919s.
- Notification/event/API/concurrency + migration: **34/34 PASS**, 5.401s.
- Full Task/Comment/hierarchy/Deliverable/Review: **128/128 PASS**, 22.637s.
- Auth/security/Invitation/Workspace/RBAC/API: **253/253 PASS**, 165.756s.
- Full PostgreSQL: **415/415 PASS**, 191.226s (341 baseline +74 new tests).

All five successful runs have actual native launcher exit 0 and Python runner
container die-event exit 0, Django OK and owned DB/container/network cleanup.
Each runs pip check, system checks, model drift, graph/history and full migration
chain through the unchanged shared harness. Paired logs and *_exit_evidence.json
are retained ignored under `.local_backups/HT-COM-P2-06/`. First Notification
attempt failed (3 failures/2 errors, both exits 1): an intermediate lock-fetch
guard inverted the Workspace existence check. The corrected frozen source
passed rerun/full regression; original attempt1_* evidence is retained. No
permission was relaxed. Independent final source review found no blocker.

Shared StrictInputSerializer has one minimal malformed Unicode/NUL field-name
guard to avoid response-rendering 500; normal unknown-field errors remain
unchanged. Of 84 protected assets captured at resume, 83 match SHA-256 exactly;
that validator is the sole expected exception. Auth/config/harness and applied
migrations are preserved. Final diff/UTF-8 checks pass (line-ending notices only).

### Persistent development and AI limits

Final READ ONLY inventory: original PostgreSQL16.14/hustlytasker_db,
hustlytasker_postgres, loopback127.0.0.1:5432, docker_postgres_data unchanged;
33 migrations, 3 Users/2 Sessions and zero checked Comment/Notification/business/
security-token/Audit rows. tasks.0003 and notifications.0001 remain latest
applied in those apps; **tasks.0004/notifications.0002 and their new columns
are absent**. No fixture/write/migration on development, no production contact.
Only original development PG remains; no test database/container/network or
test process is active. Source needs the separate new-schema rollout before
the new communication flows are exercised on persistent development.

AI Feedback Analyzer is data readiness only: authorized Task/Workspace,
Comment and Review/Deliverable revision projections, honoring soft-delete and
current access. Notification text is navigation/event metadata, not feedback.
Immutable comment edit snapshots/citations, aggregate retrieval/provenance and
human acceptance semantics remain future design. No LLM/provider/key, AI table,
autonomous Task creation or frontend was added.

### Dirty files and exact safe continuation

Task changes: TaskComment section in models.py, notification hooks in services.py,
comment routes in urls.py; comment_{services,serializers,views}.py;
test_comments.py/test_comment_migrations.py; migrations/0004_task_comments.py.
Notification app: models/views/access/content/services/serializers/urls,
test_notifications.py/test_notification_migrations.py and migration0002.
Shared: api/urls.py and workspace/serializers.py. Updated docs: HANDOVER,
PROGRESS, PROJECT_ROADMAP, REQUIREMENT_STATUS, CHANGELOG, DATABASE_SCHEMA,
API_DOCUMENTATION, PROJECT_CONTEXT, RBAC_DESIGN and DECISION_LOG. Older dirty
hierarchy files/PROJECT_ARCHITECTURE_REVIEW.md remain preserved, not newly
implemented here. Operational evidence/capture helpers are Git-ignored.

Stop at OWNER REVIEW GATE. Proposed next task: a separately authorized
controlled development rollout of tasks.0004 then notifications.0002, with
fresh inventory/backup/rehearsal and smoke checks. Do not apply automatically,
rewrite/recreate migrations, commit/push, implement Project/AI or another domain.
Future full command: `.\scripts\test-backend.ps1`; targeted examples use
`-TestLabel apps.tasks.test_comments,apps.tasks.test_comment_migrations` or
`-TestLabel apps.notifications`. Historical notes below do not override this gate.

---

## Historical checkpoint — 2026-10-25 — HT-DB-P1-10 COMPLETE / OWNER REVIEW GATE

Owner conditionally authorized exactly tasks.0003 development rollout after
preflight, fresh backup and isolated restore rehearsal. No production, feature
change, demo data, fake migration, rollback/restore-over-development, commit or
push is authorized. Preserve all 21 dirty feature/doc files from HT-TASK-P2-05.
Branch `main`, HEAD `3a736f0`. All pre-existing source changes are preserved;
129 backend/config/Docker/harness assets match their pre-rollout SHA-256.

Read-only identity verified: repository Compose postgres service/container
hustlytasker_postgres, PostgreSQL 16.14, database hustlytasker_db, loopback
127.0.0.1:5432, original docker_postgres_data volume. Preflight development had
32 migration records; tasks.0001/0002 applied, tasks.0003 absent and no parent_id.
Existing Task CHECK/FK/index definitions are valid/ready. Only development and
standard maintenance DB exist. CaseB (unapplied), no schema/history mismatch.

Independent source review: nullable parent/selfCHECK/lookup index only, no data
backfill/destructive operation/new model. Expected data delta is one migration
record only. PROTECT is Django ORM policy; SQL parent FK was verified as
NO ACTION, DEFERRABLE INITIALLY DEFERRED. Graph/cycle/depth/cross-tenant
rules remain service/model checks, not cross-row database guarantees.

Preflight inventory: 3 Users/2 Sessions, 0 checked business/security-token/Audit
rows; metadata 23 content types/92 permissions/7 admin logs. All 39 public FKs have
zero orphans; constraints/indexes validated. Django system/drift/graph/history
PASS, plan is exactly tasks.0003 (three additive operations).

Fresh retained Git-ignored custom backup:
`.local_backups/HT-DB-P1-10/hustlytasker_dev_pre_tasks_0003_20261025T034208Z.dump`,
102,780 bytes, SHA256
`5225dc8a531df81c30d932bf400c896e707f9562d627e0336c51e1ee50ff4c83`.
Host/container size/hash match, 237-line TOC and full archive read PASS.
Restored into owned isolated DB
`htdb_p110_restore_14fc78f514ef4d8f91b6c165e14786db` (same cluster, separate DB,
UUID+owner/comment verified). Exact legacy rows matched source in memory;
rehearsed exact tasks.0003 successfully, 33 migrations/11 Task columns/40 valid
FKs, parent CHECK/index valid, all legacy rows preserved. Development remained
unchanged during rehearsal. No production contact or secret emitted.

Applied exactly tasks.0003 at 2026-10-25 03:43:19.588793 UTC through standard
Django after all safety gates PASS. Apply/post inventory PASS: 33 migration records, 11 Task
columns, nullable UUID parent_id, validated self-parent CHECK/FK, valid/ready
lookup index, 40 FKs without orphans. Every legacy row compared exactly equal
before/after in process memory; metadata remains 23/92/7, 3 Users/2 Sessions,
no business/token/Audit rows. showmigrations marks 0003[X], migrate --check and
empty pending plan PASS. No rollback/restore/fake or demo data used.

Read-only development smoke PASS: 51 handler requests with CSRF enforcement,
16 serializer-only checks and Task.parent ORM column select. No 500/PII/email/
login/fixture/mutation; exact rows before/after match. Authenticated success,
hierarchy mutations and validation HTTP flows are NOT TESTED ON PERSISTENT
DEVELOPMENT; use isolated test fixtures instead.

Current isolated Task suite 88/88 PASS in 11.780s (hierarchy/API/workflow/migrations,
including two concurrency races). Native shared-launcher exit 0 and Python runner
container die-event exit 0 both verified, Django OK and owned DB cleanup PASS.
No shared harness/source edit needed. Evidence/logs are ignored under this
task folder: tasks_postgresql_tests{,.stderr}.log, tasks_exit_evidence.json.

Current Auth/security/Invitation/Workspace/API regression 253/253 PASS in
162.615s; full PostgreSQL 341/341 PASS in 170.987s. Both have launcher exit 0
and Python runner exit 0, Django OK and owned cleanup PASS. All current runs
include pip check, Django checks, model drift, migration graph/history and
complete migration-chain checks. The Python runner invokes Django in-process;
its Docker die event is process exit evidence, distinct from the native
launcher exit. Missing historical child codes were not treated as zero.
Shared harness files were not changed; only ignored task-specific capture
orchestration was used. Paired stdout/stderr logs and *_exit_evidence.json
for tasks/regression/full are retained under .local_backups/HT-DB-P1-10/.

Final checks after tests: migrate --check, empty plan, model drift, system
check and exact legacy-row comparison with migrated rehearsal all PASS.
Backup original size/hash reverified. The owned rehearsal DB was then dropped
only after checking its UUID/owner/comment; only the task's temporary container
dump copy was removed. Host backup is retained. No test/rehearsal DB, labelled
test container/network or running test process remains; only original
development PostgreSQL/volume remain. Development is 33 migrations, 3 Users,
2 Sessions and zero checked business/token/Audit rows; no demo data exists.

This rollout changes documentation only: HANDOVER, PROGRESS, PROJECT_ROADMAP,
REQUIREMENT_STATUS, CHANGELOG, DATABASE_SCHEMA, API_DOCUMENTATION, PROJECT_CONTEXT;
DECISION_LOG/RBAC_DESIGN have minimal operational-state reconciliation only.
PROJECT_ARCHITECTURE_REVIEW.md and all business/models/migration/harness assets
remain unchanged from task start. The 21 dirty files listed in the historical
checkpoint remain pre-existing feature work, not newly implemented here.
Operational scripts/logs/metadata are ignored; credentials were passed only
in temporary process environment; Owner venv and development Compose untouched.

No blocker remains. Stop at OWNER REVIEW GATE. Do not reapply tasks.0003,
restore development, recreate rehearsal just to repeat evidence, or rerun
case-B operations scripts after cleanup (their old preconditions no longer
hold). The retained custom archive can be inspected with pg_restore --list;
any recovery into persistent development needs separate explicit approval.
Next proposed step: Owner reviews rollout and selects Project A/B′ scope or
another roadmap task before separately authorizing implementation. Project
remains PENDING OWNER DECISION; no Project/Notification/AI/frontend began.

---

## Historical checkpoint — 2026-10-25 — HT-TASK-P2-05 OWNER REVIEW GATE


**IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION APPROVAL.**
**PROJECT ARCHITECTURE REVIEW — PENDING OWNER DECISION.**

Owner authorized Task hierarchy/deadline/priority and Project analysis only.
The pre-existing HANDOVER/PROGRESS revalidation edits were preserved. Branch
`main`, HEAD `3a736f0`; all current feature/documentation work is uncommitted.
No next task, persistent migration, commit, push or reset is authorized here.

### Implemented

- Reused Task and its existing priority/deadline. Added nullable protected
  self-FK `parent` (`subtasks` reverse relation). Root depth0, maximum depth3
  (four levels). Validation rejects self-parent, cycles, cross-Workspace
  parents and moved subtrees exceeding the cap. Same Workspace implies same
  Profile. Services resolve parents within tenant scope and serialize changes
  using the existing Profile→Workspace→membership→Task lock sequence.
- Each node retains independent assignment/status/Deliverable/Review and
  deadline/priority. A parent may complete with unfinished children; approval
  never approves children. Child changes/completion never change parent
  status. Existing reviewer, self-review, revision and audit checks remain.
- Reused nullable aware deadline and LOW/MEDIUM/HIGH/URGENT priority (default
  MEDIUM). API normalizes to UTC, preserves existing UTC interpretation of
  naive ISO input, and rejects invalid/overflowing values. Direct service
  datetimes must be aware. No parent deadline inequality, inheritance,
  overdue status mutation, scheduler or notification is introduced.
- Existing scoped Task POST/PATCH accept `parent_id`, deadline and priority;
  only existing managers may write. New GET/HEAD/OPTIONS
  `/api/v1/profiles/{profile_id}/workspaces/{workspace_id}/tasks/{task_id}/subtasks/`
  returns paginated direct children. Existing flat list remains default;
  root/parent/status/priority/deadline filters and priority/deadline/creation
  ordering are additive. Old fields/pagination/format behavior remain intact;
  assignment membership lookup no longer adds a query per listed child.
- No Project model/API/migration or estimated-duration field was added.
  `PROJECT_ARCHITECTURE_REVIEW.md` compares A/B and proposes A now, optional
  Profile/Client-scoped B′ later. Literal Workspace-owned B conflicts with
  accepted cross-month Project ownership and needs explicit Owner amendment.
  No separately named new SRS/HLD was found to supersede that decision.

### Migration and verification actually run

- New `tasks.0003_task_hierarchy` depends on tasks.0002 and adds only nullable
  parent, DB self-parent CHECK and Workspace/parent/created lookup index.
  Existing Tasks become roots without guessed mapping/backfill. Applied
  migration files, other models and authentication mechanism are unchanged.
- All runs used `scripts/test-backend.ps1` with disposable PostgreSQL16/Python
  3.12. Dependency (`pip check`), Django, model drift (`makemigrations --check
  --dry-run`), graph/history and full migration-chain checks PASS.
- Hierarchy migration **2/2 PASS**, 1.465s: empty DB and representative related
  legacy Task/Assignment/Deliverable/Review, preserving IDs/metadata/deadlines.
- New planning + existing Task API **42/42 PASS**, 4.990s.
- Hierarchy + existing Task/Review services **43/43 PASS**, 4.770s, including
  two real PostgreSQL concurrent cycle/depth races and audit rollback.
- Workspace/RBAC regression **122/122 PASS**, 60.495s.
- Full PostgreSQL **341/341 PASS**, 174.058s: existing 286 +55 new tests,
  including Auth/security/Invitation/Workspace/Task/Review/migration regression.
  Final independent source review found no outstanding issue.
- Full stdout/stderr logs are retained under ignored
  `.local_backups/HT-TASK-P2-05/full_postgresql_tests{,.stderr}.log`. Django
  reports `OK` and owned-resource removal is verified. The outer PowerShell
  logging wrapper did not retain the child exit code; `.exit` explicitly
  records that limitation rather than inventing one. An earlier log-pipeline
  invocation stopped before tests; no business test failed/code fix was needed.
- Final `git diff --check` passes (line-ending notices only). No test process
  remains active and no labelled test container/network/DB remains.

### Persistent development remains unchanged

Read-only post-test inventory confirms the repository Compose PostgreSQL16.14,
loopback `127.0.0.1:5432`, original `docker_postgres_data` volume, 32 migrations,
3 Users/2 Sessions, zero verified Users/security tokens/checked business and
AuditLog rows. tasks.0002, reviews.0002, workspace.0004 and accounts.0002 remain
applied. **tasks.0003 is NOT APPLIED; parent_id column is absent**. No development
fixture, migration or data write occurred; production was untouched. Do not
run the new source against that old Task schema before its rollout is approved.

### Dirty files and exact continuation

Code: tasks/{models,services,serializers,views,urls,test_api}.py; new
tasks/migrations/0003_task_hierarchy.py, test_hierarchy.py,
test_hierarchy_migrations.py and test_planning_api.py. Docs: HANDOVER, PROGRESS,
PROJECT_ROADMAP, REQUIREMENT_STATUS, CHANGELOG, DATABASE_SCHEMA,
API_DOCUMENTATION, RBAC_DESIGN, DECISION_LOG, PROJECT_CONTEXT and new
PROJECT_ARCHITECTURE_REVIEW.md. Preserve all of them.

No implementation blocker remains. Cross-row graph invariants require the
validated service/model-clean boundary; bulk/raw/unvalidated ORM writes remain
outside it, while DB enforces FK/self-parent. Existing real-email/distributed-
throttling limits and remote-CI-not-verified status are unchanged.

Stop for Owner review of the Task behavior and Project proposal. Proposed next
operational task: separately authorized controlled development rollout of
tasks.0003, with fresh inventory, verified backup/rehearsal and smoke checks.
Do not apply it or implement Project/AI/another module automatically. Future
full command is `.\scripts\test-backend.ps1`; targeted Task command is
`.\scripts\test-backend.ps1 -TestLabel apps.tasks`.

---

## Historical checkpoint — 2026-10-25 — HT-TEST-P1-01 COMPLETE / OWNER REVIEW GATE

**LOCAL TEST HARNESS VERIFIED. CI WORKFLOW IMPLEMENTED — REMOTE RUN NOT VERIFIED.**

Current task: **HT-TEST-P1-01 — PostgreSQL Test Harness Standardization & CI Baseline**.
Owner authorized test tooling/CI only. Preserve all pre-existing uncommitted
Authentication/Invitation/Workspace code. Do not modify business rules/models/
migrations or migrate persistent development.

### Revalidation — 2026-10-25

- The repeated task request was reconciled with actual source, tracked test
  assets, documentation and Git. Branch `main`, HEAD `3a736f0`; the worktree
  was clean before this documentation refresh. The harness/CI implementation
  is already tracked; no unfinished implementation or new local blocker was
  found. No code, model, migration or workflow was rewritten.
- Read-only Docker inspection confirms the original repository Compose
  PostgreSQL service, loopback port and `docker_postgres_data` volume. A
  PostgreSQL `READ ONLY` transaction confirms version 16.14, 32 migrations,
  `accounts.0002` and `workspace.0004` applied, 3 Users, 2 Sessions, zero
  security tokens and zero checked business/AuditLog rows. Only the
  development and standard maintenance databases exist; no labelled test
  containers/networks remain. No migration or data write was performed.
- PowerShell launcher syntax, test Compose `config --quiet`, and
  `git diff --check` pass in this revalidation. The 14/14, 10/10 and 286/286
  test results below belong to the completed 2026-10-24 implementation run;
  they were not rerun or relabelled as a new test run. No implementation
  change required a repeat of the full suite.
- This continuation changes only `documentation/HANDOVER.md` and
  `documentation/PROGRESS.md`. Remote CI remains **NOT VERIFIED**; no commit,
  push, workflow dispatch or next-task implementation occurred. The exact
  next step remains Owner review, then explicit authorization for a new task.

### Implemented and verified

- Dedicated `backend/config/test_environment.py` and `test_settings.py` read
  only explicit test endpoints/run identity, isolate DB/mail/security flags,
  and retain application/session/CSRF/hash/validator behavior.
- `scripts/test_backend.py` runs dependency/system/model-drift/graph checks,
  creates a unique owned PostgreSQL test DB, builds it from the migration chain,
  runs serial full/targeted tests, and cleans only that DB after checking its
  cluster/role/run marker. Existing databases cause refusal, not autoclobber.
- `scripts/test_test_backend.py` contains meaningful safety guard unit tests.
- Local `scripts/test-backend.ps1` plus `docker/compose.test.yml`,
  `Dockerfile.test` and Dockerfile-specific ignore create labelled disposable
  PostgreSQL 16/Python 3.12 resources, no published PG port or persistent data
  volume. Source is read-only; the build context excludes private data.
  A printed UUID supports verified cleanup after a hard interruption.
- `.github/workflows/backend-ci.yml` uses Python 3.12 and a fresh PG16 service,
  runs harness safety tests and the same core command, PR/push-main, no deploy
  or production secrets. **CI WORKFLOW IMPLEMENTED — REMOTE RUN NOT VERIFIED**.
- Read-only development baseline reconfirmed: PostgreSQL 16.14, 32 migrations,
  `accounts.0001`/`0002` applied, 3 Users, 2 Sessions, zero token rows.

### Exact continuation

1. Stop at Owner Review Gate. No task work is outstanding and no command/test
   process remains active. Do not repeat completed rollout/migration work.
2. Local full suite: `.\scripts\test-backend.ps1`; targeted example:
   `.\scripts\test-backend.ps1 -TestLabel apps.accounts.tests,api.tests`.
   Requires Docker Engine/Desktop with Compose v2 and PowerShell 5.1+ (or
   PowerShell 7). It needs no local Python/venv/DB credentials. Build dependency
   image is cached, not production infrastructure.
3. If a future run is forcibly killed, use
   `.\scripts\test-backend.ps1 -CleanupRunId <printed-32-hex-ID>` from this
   repository. Labels/repository/image/mount identities must match or cleanup
   fails closed. No broad prune, development Compose, volume deletion, or
   prefix-based database cleanup is part of the harness.
4. GitHub workflow is ready for the Owner's normal commit/PR process. No push,
   remote workflow run, deploy or remote success claim was made in this task.
5. Next proposed task is **HT-PROJ-P2-05 — Project, Subtask, Deadline & Priority**,
   only after Owner review and task authorization; do not start automatically.

### Verification actually run

- Harness safety unit tests: **14/14 PASS** (0.513s), including settings isolation,
  unsafe endpoint/CLI refusal, existing-DB refusal, marker/cluster/owner cleanup
  guards, and failure exit propagation. No network was available to that unit
  test container.
- Targeted `api.tests`: **10/10 PASS** (0.044s) through the actual PowerShell
  command, with dependency/system/model-drift/graph/full migration-chain checks
  and automatic DB/container/network cleanup. Initial discovery exposed the
  SimpleTestCase-only DB-skip issue; the harness now forces the default test DB
  so even that target verifies the chain. No business source was changed.
- Intentional nonexistent-test failure returned exit 1, with its error visible
  and all owned resources cleaned. It is a negative harness test, not a business
  regression failure.
- Manual hard-interruption recovery (`-CleanupRunId`) removed two correctly
  labelled fixture containers and their network. A wrong-repository-label
  fixture was correctly refused and left intact, then removed separately by
  its captured test-fixture ID.
- PowerShell 5.1 parser, Compose configuration, and actionlint workflow checks
  PASS. Actionlint caught a numeric port-map key; the workflow now uses the
  string key `ports['5432']`. No GitHub run was performed.
- Full PostgreSQL suite: **286/286 PASS** in **166.382s**, local launcher exit 0.
  Dependency/system/model-drift/graph/history/full-chain checks all passed.
  The same full migration chain is checked even for DB-independent slices.
- Development safety after all runs: aggregate User/Session contents compared
  before/after in session memory match; no sensitive row values were emitted.
  Development remains 32 migrations, 3 Users, 2 Sessions, zero token/AuditLog
  rows, and accounts.0002 still applied exactly as before. No persistent
  development migration was run.
- Final inspection found zero labelled test containers/networks and no test
  databases on development. Only the original development PostgreSQL container
  remains. The reusable test dependency image/cache is intentionally retained.
- `git diff --check` PASS, with only existing LF/CRLF notices.

At the 2026-10-24 implementation checkpoint, the added files above were dirty
work and the original dirty business source was preserved. They are tracked
in the clean baseline observed on 2026-10-25; only the two checkpoint documents
listed above are changed by this continuation. The implementation updated
README, HANDOVER, PROGRESS, PROJECT_ROADMAP,
REQUIREMENT_STATUS, CHANGELOG and PROJECT_CONTEXT. No business source/model/
migration, runtime requirements, Owner venv, development Compose/volume, or
authentication mechanism changed. No commit/push/reset occurred.

No local implementation blocker remains. Remote GitHub execution is not
verified. Abrupt host/daemon termination cannot run a Python/PowerShell finally
block; the explicit ownership-checked cleanup path is provided and tested.
Real-provider email, distributed throttling and reset timing limitations from
the previous task remain unchanged. All older checkpoints below are historical.

---

## Historical checkpoint — 2026-10-24 — HT-DB-P1-09 COMPLETE / OWNER REVIEW GATE

Status: **CONTROLLED ACCOUNT-SECURITY DEVELOPMENT ROLLOUT VERIFIED**.

Current task: **HT-DB-P1-09 — Controlled Account Security Development Migration & Verification**.
The Owner conditionally authorized the exact `accounts.0002` development
rollout after preflight, fresh backup, and rehearsal. No other persistent
environment is authorized. Preserve all pre-existing dirty source/docs.

### Verified before development apply

- Target: repository Compose service `postgres`, container
  `hustlytasker_postgres`, PostgreSQL 16.14, database `hustlytasker_db`,
  `127.0.0.1:5432`, named volume `docker_postgres_data`, network
  `docker_default`. Container labels point to this repository's Compose file.
- Development: 31 migrations, accounts only `0001`, workspace `0001`-`0004`;
  3 active Users, 2 Sessions, 7 Admin log rows, 22 content types, 88 permissions,
  zero checked business/AuditLog rows. No verification columns/token table.
  Email null/blank/invalid/normalized-duplicate counts are all zero. All 37
  existing foreign keys have no orphans; constraints and indexes are valid.
  No competing connections or relevant locks were found.
- Global `migrate --plan` lists only
  `accounts.0002_accountsecuritytoken_user_email_verification`. Static/SQL
  review confirms additive transactional schema, no backfill/destructive action.
- Fresh Git-ignored backup:
  `.local_backups/HT-DB-P1-09/hustlytasker_dev_pre_accounts_0002_20261024T062543Z.dump`,
  93,598 bytes, SHA-256
  `195d7406015be1ce4d40f1b0f0f37094282abe7b82b7dd9b9c4b2c070827af49`.
  Host/container size and digest match; TOC has 223 lines; full archive read
  passed. This archive contains private data and must remain ignored/local.
- Restored into isolated `htdb_p109_restore_20261024_062543`; all 26 baseline
  tables compare exactly to development in memory, without logging private
  row contents. Applied the exact accounts.0002 there successfully: 32 migration
  records, 17 token columns, nine validated token CHECKs, two validated token
  FKs, nine valid/ready token indexes, nullable verification columns, no token
  rows or verified Users. All legacy rows still match. Rehearsal system check,
  migration drift, and `migrate --check` passed. Expected Django metadata delta
  is one content type and four permissions for the new model.
- Temporary `htp_p109_runner` (Python 3.12, source bind read-only) used pinned
  requirements and the existing DB credential. Its validation-only Django key
  does not replace local settings or re-sign Sessions. Owner venv untouched.

### Exact safe continuation

1. Stop at **OWNER REVIEW GATE**. All rollout acceptance criteria are met;
   no implementation or rollout work remains for this task. Do not reapply
   accounts.0002, create another migration/backup/rehearsal, or restore/rollback
   development merely to resume this completed task.
2. Owner must choose and authorize the next task. Suggested existing roadmap
   item: `HT-TEST-P1-01`, a reproducible isolated PostgreSQL test harness/CI
   foundation. This is a recommendation only; no new feature is authorized.
3. Retain the ignored host backup. Any later recovery or production/other
   persistent-target rollout needs its own explicit authorization and plan.
   The archive can be read with `pg_restore --list`; its restore into a newly
   created isolated target was already rehearsed with
   `pg_restore --exit-on-error --single-transaction --dbname=<approved-target>`.
   Do not restore over development without separate approval.

### Development apply and smoke completed

- Applied exactly `accounts.0002` through standard Django migration at
  `2026-10-24 06:30:28.634074 UTC`, once, after rechecking the same preflight,
  backup equality, and single-migration plan. No other migration was pending.
- Development now has 32 migration records, 15 User columns, 17 token columns,
  nine validated token CHECKs, two validated token FKs, nine valid/ready token
  indexes, and both User verification constraints. No unintended DB defaults.
  All 39 public foreign keys have zero orphans. Every legacy row still equals
  the restored baseline; the 3 active Users and 2 Sessions are unchanged.
  Verification state stays null and token/business/AuditLog tables stay empty.
  Standard Django metadata is now 23 content types and 92 permissions.
- Dependency, Django system, migration drift/applied/empty-plan checks PASS.
- **DEV SMOKE PASSED**: 36 fixture-free requests through the Django handler
  against development in a PostgreSQL READ ONLY transaction, with real CSRF
  enforcement. Health/CSRF 200, missing-CSRF 403, malformed register/login/reset
  400, anonymous protected/Invitation routes 403, public method restrictions
  405, unknown reset request neutral 202, fake reset confirm generic 400.
  No 500, PII disclosure, email attempt, login, or User/Session/token mutation.
  Authenticated success and real verification/reset/Invitation acceptance are
  **NOT TESTED ON PERSISTENT DEVELOPMENT**; isolated tests cover those paths.
- Resume reconfirmed the same applied migration record/schema and exact legacy
  rows; backup remains the same valid pre-migration archive (no replacement or
  restore to development). Added eight Task/Review anonymous boundary requests
  plus one CSRF bootstrap, all READ ONLY and PASS: list/detail, assign/start,
  Deliverable list/submit, approve/request changes. Total development smoke is
  **45 requests** (36 original + 8 boundaries + 1 bootstrap).

### Current isolated verification

- Account Security: **44/44 PASS** in 30.549s.
- Authentication/API Foundation: **29/29 PASS** in 7.523s.
- Invitation: **40/40 PASS** in 61.679s.
- Workspace/RBAC: **140/140 PASS** in 79.717s.
- Task/Review workflow: **33/33 PASS** in 8.457s.
- Final full PostgreSQL suite: **286/286 PASS** in **197.049s**, exit code 0.
  The interrupted first run had no retained verdict and is not counted as
  passing. Its inactive leftover test database was removed after verification;
  only the unfinished full run was restarted. Final full log and verdict are
  retained Git-ignored at `.local_backups/HT-DB-P1-09/full_postgresql_tests.log`
  and `.local_backups/HT-DB-P1-09/full_postgresql_tests.exit`.
- The five targeted groups above completed in this rollout before the resume
  interruption. Source file timestamps/diff confirm no subsequent backend
  edits, so those valid results are reused without rerunning them. Only the
  incomplete full run was restarted. No migration was reapplied.

### Final preservation, cleanup, and files

- After all tests, full schema/FK/identity checks and exact original-row
  comparison passed again. Users remain active with unchanged original fields,
  passwords and email identities; Session payloads/keys/expiry are unchanged.
  No verified User, token, or business/AuditLog row was created. Only expected
  Django migration/content-type/permission metadata changed.
- Final `pip check`, Django system check, migration drift check,
  `migrate --check`, and `git diff --check` PASS (only existing LF/CRLF notices).
- Removed only this task's isolated rehearsal database (after checking zero
  connections), disposable runner, and container-only backup copy. No
  `test_%`/`htdb_p109%` database remains. The retained host archive is still
  93,598 bytes with the same SHA-256; test logs/helpers remain local/ignored.
  The original PostgreSQL container and named volume remain intact/running.
- Updated `HANDOVER.md`, `PROGRESS.md`, `PROJECT_ROADMAP.md`,
  `REQUIREMENT_STATUS.md`, `CHANGELOG.md`, `DATABASE_SCHEMA.md`,
  `API_DOCUMENTATION.md`, and `PROJECT_CONTEXT.md`. `DECISION_LOG.md` and
  `RBAC_DESIGN.md` received only rollout-authorization/status reconciliation
  to supersede stale pending-development wording; no business rule changed.
- No backend source, models, migration file, requirements, configuration,
  secrets, or API contract was edited by this rollout. All existing dirty code
  was preserved. No commit/push/reset or production access occurred.

Repository edits are documentation and ignored operational helpers only;
pre-existing code/models/migrations have not been changed by this rollout.
No blocker is known. **REAL EMAIL DELIVERY NOT VERIFIED. DISTRIBUTED RATE
LIMITING NOT VERIFIED.** Reset-request status/body neutrality does not
establish timing indistinguishability.

All checkpoints below are historical and do not override this completed
development rollout or its current Owner Review Gate.

---

## Historical checkpoint — 2026-10-24 — HT-AUTH-P1-02 OWNER REVIEW GATE

Status: **IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION APPROVAL**

Repository: `D:\da\HustlyTasker`

Current task: **HT-AUTH-P1-02 — Account Verification & Password Recovery Foundation**

This is the authoritative continuation point. Preserve every existing
uncommitted HT-INV-P2-04/HT-DB-P1-08 change and the new Auth work. Do not apply
`accounts.0002_accountsecuritytoken_user_email_verification` to persistent
development or production.

### Completed implementation at this checkpoint

- Added nullable `User.email_verified_at` plus
  `User.verified_email_normalized`. Effective verification requires both fields
  and a normalized snapshot matching the current email. Existing Users are not
  backfilled, disabled, or blocked from login.
- Added `AccountSecurityToken` with separate email-verification/password-reset
  purposes, unique purpose-bound SHA-256 digest, 24-hour verification TTL,
  one-hour reset TTL, one-time lifecycle, delivery state, replacement lineage,
  terminal timestamps, constraints, partial uniqueness, and lookup indexes.
  Password-reset rows additionally store a SHA-256 fingerprint of the encoded
  password state; `acctok_fingerprint_by_purpose` requires that binding only for
  reset tokens.
- Added additive migration
  `accounts.0002_accountsecuritytoken_user_email_verification`. It was applied
  only by Django-created isolated PostgreSQL test databases. It is intentionally
  unapplied on persistent development.
- Added authenticated+CSRF verification request/confirm APIs and explicit
  public+CSRF password-reset request/confirm APIs. Strict serializers, no-cache
  output, separate throttles, HTTP status/body-neutral reset-request responses,
  purpose isolation, password validation, row locks, and atomic AuditLog writes
  are implemented. Reset confirmation has an independent token budget of
  10/hour and client-address budget of 30/hour.
- A normalized email change revokes every pending verification/reset token and
  clears verified state, so an old reset token cannot become usable again after
  an A→B→A email cycle. A normal password save revokes pending reset tokens;
  direct password updates are rejected at confirmation by the password-state
  fingerprint. Reset consumes the credential and changes the password in one
  transaction.
- Password reset uses Django `set_password()` and deliberately does not call
  `update_session_auth_hash()` or login. Existing sessions fail Django's stored
  auth-hash check and are flushed on their next request; two-session coverage
  proves this behavior.
- Added a shared `apps.common.email_delivery` transport guard and retained
  separate account/Invitation lifecycle state. Delivery runs on commit, rejects
  unsafe development backends for credential issuance, stores `SENT`/`FAILED`
  honestly, and never exposes raw credentials through APIs or audit metadata.
- Invitation identity now delegates only normalization/unique-user resolution
  to the shared account identity helper. Invitation proof remains independent:
  verification does not accept an invitation or grant membership; accepting an
  invitation does not set global verified state; unverified legacy Users retain
  the previously implemented invitation flow.
- Malformed Unicode credential/recipient inputs fail closed with HTTP 400 in
  account reset and Invitation paths instead of reaching unsafe hashing code.

### Files changed for this task

- Account/API/config: `backend/apps/accounts/{admin.py,email_delivery.py,identity.py,models.py,security_services.py,security_throttles.py,serializers.py,urls.py,views.py}`,
  `backend/apps/accounts/migrations/0002_accountsecuritytoken_user_email_verification.py`,
  the three `test_security_*.py` modules, `backend/api/tests.py`, and
  `backend/config/settings.py`.
- Shared/Invitation integration: `backend/apps/common/email_delivery.py` and
  the existing `backend/apps/workspace/invitation_{delivery,identity,services,throttles}.py`
  path plus Invitation API regression coverage. Pre-existing Workspace/Task/
  Invitation dirty work was preserved; nothing was reset or overwritten.
- Documentation: `PROGRESS.md`, `PROJECT_ROADMAP.md`, `REQUIREMENT_STATUS.md`,
  `CHANGELOG.md`, `DATABASE_SCHEMA.md`, `API_DOCUMENTATION.md`,
  `RBAC_DESIGN.md`, `DECISION_LOG.md`, `PROJECT_CONTEXT.md`, and this
  `HANDOVER.md`.

### Verification actually run

- Development read-only reconfirmation: PostgreSQL 16.14 database
  `hustlytasker_db`, not in recovery, 31 applied migration rows, only
  `accounts.0001` applied, 3 Users, 2 sessions, and zero checked business/AuditLog
  rows. The two new User columns and account-token table are absent. No `test_%`
  database remains.
- Disposable Python 3.12 runner `htp_auth_test_runner`, source mounted
  read-only: `pip check` PASS; Django system check PASS; migration drift check
  PASS (`No changes detected`). The runner had no data volume and was removed
  after final verification; the development PostgreSQL container remains.
- Final Auth security/migration suite: **44/44 PASS** in 32.336s. It covers token
  lifecycle/secrecy, identity ambiguity, CSRF, throttle, delivery failure,
  session invalidation, rollback, PostgreSQL constraints, concurrency, and
  migration `accounts.0001 -> 0002` with legacy rows.
- Authentication/API Foundation plus complete Invitation regression:
  **113/113 PASS** in 99.629s.
- Workspace/RBAC/Task/Review regression: **173/173 PASS** in 93.895s.
- Full PostgreSQL suite after the final fixes: **286/286 PASS** in 188.592s.
- `git diff --check` passes with only existing LF-to-CRLF notices and no
  whitespace error.

### Exact safe continuation

1. Stop at this Owner Review Gate. Do not begin another roadmap task.
2. If the Owner authorizes rollout, open a separate controlled development
   migration task for `accounts.0002`: re-inventory, backup, plan, rehearsal,
   apply, post-check, smoke verification, and regression. This handover does
   not itself authorize applying the migration.
3. Do not apply this migration to production or any other persistent target
   without a target-specific approval and safety gate.

### Current limitations / blockers

- No implementation blocker is known. Persistent development is intentionally
  schema-behind current source; User/account ORM paths (including the four new
  APIs) may fail on missing columns/table until the separately gated
  `accounts.0002` rollout. Do not treat it as a current-source smoke target yet.
- **REAL EMAIL DELIVERY NOT VERIFIED.** Only locmem/mock delivery is tested.
- Auth and Invitation DRF cache throttles remain process-local and are not
  production-grade distributed rate limits. No Redis/shared cache was added.
- Database case-insensitive email uniqueness is not introduced because other
  target inventories are unknown; every security flow fails closed on ambiguous
  case-insensitive identities.
- Password-reset request responses are neutral in status/body, but synchronous
  configured-mail delivery means response timing is not equalized or proven
  indistinguishable between eligible and ineligible identities.

---

## Historical checkpoint — 2026-10-23 — HT-DB-P1-08 COMPLETE / OWNER REVIEW GATE

Status: **CONTROLLED DEVELOPMENT ROLLOUT VERIFIED**

Repository: `D:\da\HustlyTasker`

Current task: **HT-DB-P1-08 — COMPLETE / OWNER REVIEW GATE**

This is the authoritative continuation point. Preserve all existing uncommitted
HT-INV-P2-04 implementation. Do not recreate or edit
`workspace.0004_profileinvitation`.

### Verified target, backup, and rehearsal

- Confirmed the target is the repository-owned PostgreSQL 16.14 development
  service `hustlytasker_postgres`, database `hustlytasker_db`, loopback-bound
  on `127.0.0.1:5432`, not in recovery, with no production indicators.
- Development inventory before migration: 30 migration records; 3 Users; 2
  sessions; zero Profile, ProfileMembership, Workspace, WorkspaceMember,
  ProfileInvitation, Task, TaskAssignment, Deliverable, Review, Client,
  Invoice, Payment, or AuditLog rows. Workspace migrations 0001-0003 are
  applied; `workspace.0004` is pending and its table is absent.
- Static and SQL review found one additive transactional `CreateModel` only:
  no backfill, `RunPython`, `RunSQL`, drop, rename, or alteration of existing
  tables. `migrate --plan` lists only `workspace.0004_profileinvitation`.
- Fresh custom-format backup retained at
  `.local_backups/HT-DB-P1-08/hustlytasker_dev_pre_workspace_0004_20261023T050527Z.dump`
  (78,758 bytes; SHA-256
  `57f05837925c74a1bef83200a4211c3ed1cffbbe1e24552377d7efefc9baaf76`).
  Host/container hashes and sizes matched; `pg_restore --list` returned 198
  TOC lines and a full archive read completed successfully. The path is
  gitignored and no secret was recorded.
- Restored that archive into isolated database
  `htdb_p108_restore_20261023_050527`, verified its baseline, applied only
  `workspace.0004`, and verified 31 migration records, an empty 22-column
  invitation table, seven validated check constraints, seven validated foreign
  keys, two partial unique indexes, all indexes valid/ready, no schema drift,
  and unchanged source counts. Django `check`, migration drift check, and
  `migrate --check` passed there. The exact rehearsal database was then removed
  and its absence verified.

### Development apply and post-check

- Reconfirmed the same target, clean inventory/anomaly checks, no competing
  connection or relevant lock, and a global plan containing only
  `workspace.0004_profileinvitation` immediately before apply.
- Applied exactly `workspace.0004_profileinvitation` to `hustlytasker_db` at
  **2026-10-23 05:09:39.628419 UTC**. No broad/fake/reverse migration, data
  mapping, fixture, deletion, production access, or source/migration edit was
  performed.
- Development now has 31 migration records and exactly one applied 0004 row.
  `workspace_profileinvitation` is empty and has 22 expected columns, seven
  validated named CHECKs, seven validated foreign keys, two partial unique
  constraints, and 16 total indexes that are all valid/ready. It has no
  unintended permanent database defaults.
- Post-apply counts remain 3 Users, 2 sessions, and zero Profile,
  ProfileMembership, Workspace, WorkspaceMember, ProfileInvitation, Task,
  TaskAssignment, Deliverable, Review, Client, Invoice, Payment, or AuditLog
  rows. No integrity, validation, or index anomaly was found.
- Django `check`, `makemigrations --check --dry-run`, and `migrate --check`
  pass against the migrated development schema.

### Fixture-free development smoke

- Health `GET` returns 200 and unsupported `POST` returns 405; CSRF bootstrap
  returns 200; registration without CSRF returns 403; an invalid registration
  payload with a valid CSRF token returns 400.
- Anonymous Auth/Profile route shapes; Profile lifecycle; Workspace
  list/create/detail/update/archive/restore; Workspace membership
  list/create/update/revoke; and Invitation manager
  list/create/detail/revoke/resend plus recipient accept/decline all return
  403. No request returned 500, exposed a token/digest/User PII, or changed
  row/session counts.
- Development has no Profile/Workspace business fixture and no valid existing
  authenticated session. Successful authenticated Invitation mutations were
  therefore **NOT TESTED ON PERSISTENT DEVELOPMENT** and no credential or
  business data was created or changed there.
- **REAL EMAIL DELIVERY NOT VERIFIED.** No SMTP/provider credential was
  configured or exercised. DRF cache throttles remain process-local by
  default; the database-backed issuance ceilings remain authoritative for
  create/resend.

### Regression and cleanup evidence

- Targeted Invitation tests pass **39/39** in 62.528s; Authentication/API pass
  **29/29** in 7.475s; Workspace/RBAC/Task/Review pass **173/173** in 97.378s;
  and the full PostgreSQL suite passes **241/241** in 167.960s. Each
  Django-created test database was destroyed and the full run reported zero
  system-check issues.
- No `test_%` or `htdb_p108_restore_%` database remains. The exact
  container-side temporary backup was verified/hash-matched and removed.
  Disposable runners `htp_p108_runner` and `htp_p108_resume_smoke` were
  removed after their verified checks.
- The host backup remains at the documented path, still 78,758 bytes with the
  same SHA-256, and remains Git-ignored. The original development PostgreSQL
  container was running when the task started and remains intentionally
  running; its named volume was not removed or reset.
- Final `git diff --check` passes with only existing LF-to-CRLF conversion
  warnings and no whitespace error. Final `git status --short` contains the
  expected preserved HT-INV-P2-04 backend/documentation changes only; the
  ignored backup and removed temporary resources do not appear.

### Exact continuation / review gate

Stop at **OWNER REVIEW GATE**. The Owner must select and explicitly authorize
the next roadmap task; `HT-AUTH-P1-02 — Account Verification & Recovery` is a
candidate only. Do not start it or another feature, configure real credentials,
change production, or apply this migration to another target automatically.

### Working-tree and file boundary

- `HT-DB-P1-08` created or edited no backend source, model, API contract, or
  migration file. The pre-existing uncommitted HT-INV-P2-04 source and
  `workspace.0004_profileinvitation` remain preserved exactly as the rollout
  input.
- This operational checkpoint updates only `documentation/PROGRESS.md`,
  `PROJECT_ROADMAP.md`, `CHANGELOG.md`, `REQUIREMENT_STATUS.md`,
  `DATABASE_SCHEMA.md`, `API_DOCUMENTATION.md`, `PROJECT_CONTEXT.md`, and this
  `HANDOVER.md`. `DECISION_LOG.md` and `RBAC_DESIGN.md` require no P1-08 change
  because no architecture or product decision changed.
- No implementation or operational blocker remains. The host backup must be
  retained. The task stops because the agreed Owner review gate has been
  reached, not because another feature is implicitly authorized.

---

## Previous checkpoint — 2026-10-23 — HT-INV-P2-04

Status: **IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION APPROVAL**

Repository: `D:\da\HustlyTasker`

Current task: **HT-INV-P2-04 — Profile Invitation & Membership Onboarding**

This historical implementation checkpoint records that the Invitation source,
additive migration, services, authenticated APIs, security tests, and required
documentation are complete. The migration was exercised only on disposable
PostgreSQL test databases. It has **not** been applied to persistent
development or production.

### Completed implementation

- Added `ProfileInvitation` in the existing Workspace app with Profile scope,
  normalized recipient email, optional recipient binding, `ADMIN`/`MEMBER`
  role ceiling, protected inviter membership, SHA-256 digest-only credential,
  `PENDING`/`ACCEPTED`/`DECLINED`/`REVOKED`/`EXPIRED` lifecycle, seven-day TTL,
  delivery state, terminal actors/timestamps, replacement lineage, constraints,
  and indexes.
- Added additive `workspace.0004_profileinvitation`. It creates only the new
  aggregate and performs no backfill or guessed tenant/email mapping.
- Added locked transactional create, revoke, resend/rotate, accept, decline,
  expiry, membership create/reactivation, stale Workspace-access revocation,
  original-inviter revalidation, durable issuance limits, and atomic AuditLog
  services.
- Recipient accept/decline requires an active authenticated account whose
  freshly locked current normalized email uniquely matches the invitation,
  plus the one-time credential accepted by the configured mail backend. This
  is proof scoped to one invitation; no global `email_verified` claim or
  recipient inbox was added.
- Added manager list/create/detail/revoke/resend and recipient accept/decline
  routes. All retain SessionAuthentication, CSRF, deny-by-default access,
  scoped/non-enumerating lookup, strict input, role ceilings, no-cache output,
  and token/digest/PII-safe responses.
- Delivery runs through Django's configured mailer after transaction commit.
  `QUEUED`, `SENT`, and `FAILED` are stored honestly. A failed committed
  delivery is recovered by a scoped manager list/detail followed by resend,
  which rotates the token. Console/dummy/file backends are rejected; locmem is
  allowed only in isolated tests.
- Added API, model/service, migration-preservation, concurrency, CSRF, IDOR,
  audit atomicity, lifecycle, role, identity, delivery-failure, replay, and
  throttling tests.

### Verification actually completed

- `python -m pip check`: PASS (`No broken requirements found`).
- `python manage.py check`: PASS (0 issues).
- `python manage.py makemigrations --check --dry-run`: PASS (`No changes
  detected`).
- Targeted Invitation model/service/API/migration suite: **39/39 PASS** in
  61.056s on a Django-created PostgreSQL test database; database destroyed.
- Authentication/API Foundation regression: **29/29 PASS** in 7.220s;
  database destroyed.
- Workspace/RBAC/Task/Review regression: **173/173 PASS** in 90.298s;
  database destroyed.
- Full PostgreSQL suite: **241/241 PASS** in 157.059s; database destroyed and
  system check reported 0 issues.
- Migration plan contains only `workspace.0004_profileinvitation`.
- Final read-only development inventory: 30 migration records; 3 Users; 2
  sessions; zero Profile, ProfileMembership, Workspace, WorkspaceMember, Task,
  Client, Invoice, Payment, or AuditLog rows. `workspace.0004` remains
  unapplied, `workspace_profileinvitation` is absent, and no `test_%` database
  remains.
- Final `git diff --check`: PASS; only line-ending conversion warnings, no
  whitespace error. Disposable runner `htp_inv_test_runner` was removed, and
  `hustlytasker_postgres` was returned to its original stopped state without
  deleting the container or named volume.

### Files changed by HT-INV-P2-04

- Modified backend: `apps/workspace/models.py`, `access.py`, `permissions.py`,
  `serializers.py`, `views.py`, `urls.py`, and `config/settings.py`.
- Added backend: `apps/workspace/invitation_identity.py`,
  `invitation_delivery.py`, `invitation_services.py`,
  `invitation_throttles.py`, `migrations/0004_profileinvitation.py`, and three
  Invitation test modules.
- Reconciled documentation: `PROGRESS.md`, `PROJECT_ROADMAP.md`,
  `CHANGELOG.md`, `REQUIREMENT_STATUS.md`, `DATABASE_SCHEMA.md`,
  `API_DOCUMENTATION.md`, `RBAC_DESIGN.md`, `DECISION_LOG.md`,
  `PROJECT_CONTEXT.md`, and this file.

### Remaining limits and exact continuation

- **REAL EMAIL DELIVERY NOT VERIFIED.** Only locmem/test adapters were used;
  no SMTP/provider credential was configured or tested.
- Cache-based DRF throttles remain process-local by default and are not a
  multi-worker production control. Locked database counters enforce the
  approved create/resend issuance limits.
- No global email-verification state, invitation inbox, automated retention
  purge, Workspace auto-add, Client/Project/Finance/Portal, frontend, or other
  adjacent feature was introduced.
- Stop at **OWNER REVIEW GATE**. The only proposed next operational task is a
  separately authorized `HT-DB-P1-08 — Controlled workspace.0004 Development
  Migration & Invitation Smoke Verification`, beginning with fresh target
  verification, inventory, backup, restore rehearsal, and exact plan review.
  Do not apply `workspace.0004`, configure real credentials, or start another
  module from this checkpoint.

---

## Previous checkpoint — 2026-10-21 — HT-INV-P2-04 IN PROGRESS

Repository: `D:\da\HustlyTasker`

Current task: **HT-INV-P2-04 — Profile Invitation & Membership Onboarding**

This checkpoint supersedes the HT-DB-P1-07 checkpoint below as the safe
continuation point. The Owner opened the Invitation implementation task. The
source implementation is present and preliminary checks pass, but Invitation
targeted/full PostgreSQL verification and final documentation are still in
progress. Do not mark the task complete from this checkpoint alone.

### Recovered state and development boundary

- Existing uncommitted HT-DB-P1-07 documentation was preserved. No reset,
  revert, commit, push, data deletion, or production access occurred.
- The existing local container was identified as PostgreSQL 16.14,
  `hustlytasker_postgres`, loopback-bound on `127.0.0.1:5432`, using named
  volume `docker_postgres_data` and this repository's Compose file.
- Read-only development inventory on 2026-10-21: 3 Users and zero Profile,
  ProfileMembership, Workspace, WorkspaceMember, Task, or AuditLog rows.
  Workspace 0001-0003, Tasks 0001-0002, and Reviews 0001-0002 are applied.
- `workspace.0004_profileinvitation` is **not applied** on development and the
  `workspace_profileinvitation` table is absent there. No development
  migration is authorized by HT-INV-P2-04.

### Implementation present

- Added `ProfileInvitation` under the existing Workspace app with normalized
  recipient email, optional account binding, requested `ADMIN`/`MEMBER` role,
  inviter ProfileMembership, SHA-256 token digest only, five lifecycle states,
  seven-day expiry, delivery state/timestamps, terminal actor/timestamps, and
  immutable resend lineage. Constraints protect role/status/delivery/terminal
  consistency, expiry ordering, pending uniqueness, and token uniqueness.
- Added additive migration
  `workspace.0004_profileinvitation`; it creates only the new invitation table,
  constraints, indexes, and foreign keys. It does not backfill or alter
  existing business rows.
- Added locked transactional services for create, revoke, resend/rotation,
  accept, decline, expiration materialization, role ceilings, original-inviter
  revalidation, durable issuance-count limits, and atomic AuditLog events.
- Acceptance requires an active authenticated account whose freshly locked,
  current normalized email uniquely matches a token delivered with `SENT`
  state. This is per-invitation proof of email control; it does not create or
  claim a global verified-email flag. Ambiguous case-insensitive account
  identity fails closed.
- Compatible single inactive ProfileMembership history is reactivated in the
  same row. Active membership, ambiguous/mismatched history, inactive OWNER,
  or an unauthorized original inviter fails closed. Any stale active
  WorkspaceMember rows for a rejoining user are transactionally soft-revoked
  with audit so Profile rejoin never restores Workspace access implicitly.
- Delivery uses Django's configured mailer after transaction commit. Console,
  dummy, and file backends are rejected for Invitation delivery; locmem is
  permitted for isolated tests. Failure is recorded as `FAILED` and surfaced
  generically; no API returns a token. Real SMTP/provider delivery remains
  unverified.
- Added manager routes for list/create/detail/revoke/resend and authenticated
  recipient routes for accept/decline under `/api/v1/`. No recipient inbox was
  added because the current account model lacks persistent account-level email
  verification. APIs keep SessionAuthentication, CSRF, strict input,
  non-cacheable responses, tenant-safe 404 behavior, role ceilings, and
  sanitized output.
- Added authenticated-user/normalized-recipient cache throttles plus locked
  database issuance counts. The process-local default cache remains a stated
  multi-worker deployment limitation; no Redis infrastructure was introduced.

### Files currently changed for HT-INV-P2-04

- Modified: `backend/apps/workspace/models.py`, `access.py`, `permissions.py`,
  `serializers.py`, `views.py`, `urls.py`, and `backend/config/settings.py`.
- Added: `invitation_identity.py`, `invitation_delivery.py`,
  `invitation_services.py`, `invitation_throttles.py`, and
  `migrations/0004_profileinvitation.py`.
- Invitation test files are being added under `backend/apps/workspace/`; treat
  them as work in progress until the targeted run below is recorded as pass.
- The eight pre-existing modified documentation files from HT-DB-P1-07 remain
  preserved. Final Invitation reconciliation must also update
  `DECISION_LOG.md` and `RBAC_DESIGN.md`.

### Verification actually completed at this checkpoint

- Disposable Python 3.12 runner, source mounted read-only:
  `pip check` PASS; Django system check PASS; migration drift check PASS (`No
  changes detected`); migration plan lists only
  `workspace.0004_profileinvitation`.
- Isolated PostgreSQL Authentication/API regression: **29/29 PASS**. The test
  database successfully applied 0004 and was destroyed afterward.
- Development was queried only read-only for the migration boundary; no
  migration was applied there.
- Not yet authoritative/pending: Invitation targeted tests, migration test,
  Workspace/Task regression, full PostgreSQL suite, final diff check, final
  development post-check, and complete documentation reconciliation.

### Exact safe continuation

1. Finish/review Invitation model/service/API/migration tests; fix production
   defects without changing the approved architecture.
2. Run targeted Invitation tests on a disposable PostgreSQL database, then
   Authentication/API, Workspace/Task/Review, and full regression.
3. Reconfirm no test database remains and development still stops at
   `workspace.0003` with no invitation table.
4. Update all documents required by the Owner and set
   `IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION APPROVAL` only if
   every acceptance criterion has current evidence.
5. Stop at the Owner Review Gate. Do not apply 0004 to development, configure
   real credentials, or start another roadmap task.

---

## Previous checkpoint — 2026-10-21 — HT-DB-P1-07 COMPLETE / OWNER REVIEW GATE

Repository: `D:\da\HustlyTasker`

Branch/HEAD at task start: `main` / `f5a2147` (`HT-TASK-P2-03`)

Current task: **HT-DB-P1-07 — COMPLETE / OWNER REVIEW GATE**

Owner authorized a condition-gated rollout of only
`tasks.0002_task_workflow_foundation` and
`reviews.0002_review_workflow_foundation` to the identified local development
database. Inventory, backup, restore rehearsal, explicit apply, post-check,
smoke, and regression verification are complete. Production and feature
implementation remained out of scope.

### Target and pre-apply evidence

- Verified local Docker Desktop/Compose target `hustlytasker_postgres`,
  PostgreSQL 16.14, database `hustlytasker_db`, loopback-only
  `127.0.0.1:5432`, named volume `docker_postgres_data`, and Compose labels
  pointing to this repository's `docker/docker-compose.yml`. No other client
  connection or relevant lock was present.
- Baseline has 28 migration records: Workspace 0001-0003 applied; Tasks and
  Reviews only 0001. The two approved 0002 columns/constraints/indexes were
  absent, so migration history and physical schema agreed.
- Inventory: 3 active Users, 2 sessions, and zero Profile,
  ProfileMembership, Workspace, WorkspaceMember, Task, TaskAssignment,
  TaskComment, Deliverable, Review, Client, Invoice, Payment, or AuditLog rows.
- Legacy preflight found zero invalid Task/Deliverable/Review status, invalid
  Task priority, multiple/duplicate assignment, duplicate Review, orphan,
  unmapped tenant, cross-tenant membership anomaly, or unvalidated
  constraint. No data was edited or mapped.
- `pip check`, Django system check and migration drift check passed. The exact
  plan lists only Tasks 0002 followed by Reviews 0002.
- Fresh ignored custom-format backup:
  `.local_backups/HT-DB-P1-07/hustlytasker_dev_pre_task_review_0002_20261020T233252Z.dump`
  (75,502 bytes), SHA-256
  `4d89fe198da9a245c6ae39c466a11944a80914735c876dbeb18f546d55391f22`.
  Host/container hashes match; `pg_restore --list` produced a readable
  192-line TOC and a full archive read passed.
- Full restore rehearsal in isolated database
  `htdb_p107_restore_20261020233252` reproduced the baseline. Applying Tasks
  0002 then Reviews 0002 there passed, produced 30 migration records and all
  expected validated schema objects without changing inventory. The rehearsal
  database was removed and its absence verified.

### Development apply and post-check

- The final gate immediately before apply still matched the verified baseline.
  `tasks.0002` was applied explicitly at 2026-10-20 23:35:36 UTC; its
  intermediate schema/integrity gate passed. `reviews.0002` was then applied
  explicitly at 2026-10-20 23:36:12 UTC. No migration was faked, reversed,
  edited, or applied outside development.
- Development now has 30 applied migration records: Workspace 0001-0003,
  Tasks 0001-0002, and Reviews 0001-0002 are applied. Inventory remains 3
  active Users, 2 sessions, and zero checked Profile/Workspace/Task/Review,
  Client, Invoice, Payment, or AuditLog rows; no mapping, fixture, or data
  deletion occurred.
- Physical inspection confirmed `TaskAssignment.is_active` is non-null boolean
  with no permanent database default and `Deliverable.revision` is nullable
  integer with no permanent database default. All five named CHECK constraints
  and the Review uniqueness constraint are validated; all six named lookup or
  unique indexes are valid and ready.
- Workflow actor foreign keys are validated with PostgreSQL `NO ACTION`;
  Django's `PROTECT` enforcement remains ORM behavior. Final checks found zero
  invalid enum, duplicate active assignment/revision/Review, orphan,
  cross-tenant, or unvalidated-constraint condition. No other connection,
  test/rehearsal database, or disposable runner remained.
- `pip check`, Django system check, migration drift check, `migrate --check`,
  migration plan, and `showmigrations` all passed after apply.

### Smoke and regression evidence

- **Fixture-free development smoke passed:** health `GET`/`HEAD`/`OPTIONS`
  returned `200`; health `POST`/`PUT`/`DELETE` returned `405`; CSRF bootstrap
  returned `200`; login without CSRF returned `403`; invalid login with a valid
  token returned `400`; anonymous me/logout and Profile/Workspace/Task/
  Deliverable action route shapes returned `403`. No response was `500` and no
  development row/session changed.
- Successful authenticated business mutations and method-specific Task
  behavior were not exercised on persistent development because it has no
  business fixture and credentials were not changed. Isolated PostgreSQL tests
  are the evidence for those paths.
- Current isolated results: Task workflow/API/migration **33/33 PASS** in
  7.998s; Authentication/API Foundation **29/29 PASS** in 7.183s; Workspace
  **140/140 PASS** in 77.774s; full suite **202/202 PASS** in 93.368s. Every
  Django test database was destroyed.
- Two earlier smoke harness invocations stopped before sending any request
  (Docker argument parsing, then a harness `NameError` after Django checks).
  They did not indicate an application failure; the corrected authoritative
  third run produced the smoke evidence above.

### Files and retained recovery artifact

- HT-DB-P1-07 changed documentation only. It did not edit backend source,
  models, migration files, API contracts, Authentication, or business data.
- Updated task documents: `PROGRESS.md`, `PROJECT_ROADMAP.md`, `CHANGELOG.md`,
  `REQUIREMENT_STATUS.md`, `DATABASE_SCHEMA.md`, `API_DOCUMENTATION.md`,
  `PROJECT_CONTEXT.md`, and this `HANDOVER.md`. `DECISION_LOG.md` and
  `RBAC_DESIGN.md` remain unchanged because no decision or architecture
  contract changed.
- The verified pre-apply archive remains at the ignored local path listed
  above for controlled recovery. It is not tracked and contains no credential
  in documentation.

### Exact safe continuation / review gate

1. Stop at **HT-DB-P1-07 — COMPLETE / OWNER REVIEW GATE**.
2. The Owner must select and explicitly authorize the next roadmap
   implementation. Do not infer or start a new module from this rollout.
3. Production and every other persistent environment remain unauthorized;
   each requires independent target identification, inventory, backup,
   rehearsal, plan, apply, integrity, smoke, and regression evidence.

---

## Previous checkpoint — 2026-10-21 — HT-TASK-P2-03

Repository: `D:\da\HustlyTasker`

Branch: `main`

HEAD/local `origin/main`: `9ff7eb0`

Current task: **HT-TASK-P2-03 — IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT MIGRATION APPROVAL**

This checkpoint replaces the prior HT-DB-P1-06 continuation. Owner explicitly
opened the backend-only Task Management & Internal Approval Workflow task.
Implementation, targeted verification, full regression, independent code
review, and final development post-check are complete. The two additive source
migrations remain unapplied and require separate Owner approval.

### Recovered baseline and development state

- Read root `AGENTS.md`, the prior handover/current documentation, dirty Git
  state, Task/Review/Workspace source, migrations, routes, tests, and the
  approved task request before continuing. Existing uncommitted HT-DB-P1-06
  documentation changes were preserved.
- Development is the existing local Compose PostgreSQL 16.14 database from
  HT-DB-P1-06. Final read-only verification found 3 Users, 2 sessions, and zero Profile,
  ProfileMembership, Workspace, WorkspaceMember, Task, TaskAssignment,
  Deliverable, Review, or AuditLog rows.
- Development has `workspace.0003` applied. It has only `tasks.0001` and
  `reviews.0001`; the new `tasks.0002` and `reviews.0002` migrations are not
  applied. `showmigrations` confirms this state; `migrate --plan` succeeds and
  lists only additive `tasks.0002` followed by `reviews.0002`. Production was
  not contacted and no migration was applied.
- This task does not authorize a development or production migration, fixture,
  data mapping, reset, deletion, commit, push, or history rewrite.

### Implementation completed in source

- `Task.created_by`, `TaskAssignment.user`, `TaskComment.user`,
  `Deliverable.uploaded_by`, and `Review.reviewer` now use `PROTECT`.
- `tasks.0002_task_workflow_foundation` adds Task status/priority checks and
  scoped lookup index, `TaskAssignment.is_active`, at most one active assignment
  per Task, and its lookup index. Migration sets every legacy assignment
  inactive before changing the default for new rows to true; it never guesses
  a current assignee.
- `reviews.0002_review_workflow_foundation` adds nullable legacy-safe positive
  Deliverable revisions, unique non-null `(task, revision)`, Deliverable/Review
  status checks and lookup index, and one Review per Deliverable. Existing
  Deliverables retain null revision; no ordering is invented.
- Task create/update/assign/start, Deliverable submit, internal approve, and
  request-changes run through locked transactional services and atomic
  AuditLog writes. Workflow is `PENDING -> ASSIGNED -> WORKING -> REVIEW`, then
  `COMPLETED` after approval or back to `WORKING` after requested changes.
- Profile Owner/Admin and assigned Workspace Admin manage and internally review
  Tasks. Only an active ordinary Profile Member with Workspace `MEMBER`
  (Editor) capability and the Task's current active assignment may start or
  submit. Self-review, stale revision, repeat decision, invalid transition,
  cross-tenant and wrong-parent access fail closed.
- Any effective Workspace reader may read Task/Deliverable history. Serializer
  output contains current ProfileMembership attribution only, never global User
  ID/PII; stale/deactivated membership attribution becomes null.
- Task, TaskAssignment and TaskComment Admin are inspection-only. Workspace
  delete in Django Admin is disabled because the existing Workspace -> Task FK
  would otherwise cascade-delete workflow history.
- Internal approval is not Client/Guest approval and creates no Payroll,
  Payment, Invoice, or compensation calculation. No comments, Marketplace,
  media upload/storage, Finance, Invitation, frontend, soft-delete, arbitrary
  status, cancellation, PUT, or delete API was added.

### Current Task API surface

All paths are under `/api/v1/`, use SessionAuthentication/global
`IsAuthenticated`, tenant-scoped permissions, CSRF on unsafe methods, strict
input, non-cacheable responses, and generic IDOR-safe `404`:

```text
GET/POST  /profiles/{profile_id}/workspaces/{workspace_id}/tasks/
GET/PATCH /profiles/{profile_id}/workspaces/{workspace_id}/tasks/{task_id}/
POST      /profiles/{profile_id}/workspaces/{workspace_id}/tasks/{task_id}/assign/
POST      /profiles/{profile_id}/workspaces/{workspace_id}/tasks/{task_id}/start/
GET/POST  /profiles/{profile_id}/workspaces/{workspace_id}/tasks/{task_id}/deliverables/
POST      /profiles/{profile_id}/workspaces/{workspace_id}/tasks/{task_id}/deliverables/{deliverable_id}/approve/
POST      /profiles/{profile_id}/workspaces/{workspace_id}/tasks/{task_id}/deliverables/{deliverable_id}/request-changes/
```

No Task/Deliverable `DELETE`, no `PUT`, and no arbitrary status endpoint exists.
See `documentation/API_DOCUMENTATION.md` for request/response contracts.

### Verification actually run

Completed in a disposable Python 3.12 runner on `docker_default`, with source
mounted read-only and Django creating/destroying its isolated PostgreSQL test
database:

- `python -m pip check`: PASS.
- `python manage.py check`: PASS, zero issues.
- `python manage.py makemigrations --check --dry-run`: PASS, `No changes
  detected`.
- `python manage.py test apps.tasks.test_workflow_services apps.tasks.test_api
  apps.tasks.test_migrations -v 2`: PASS, **33/33** in 7.673s.
- Migration coverage preserved legacy Task/Assignment/Deliverable/Review rows,
  left two legacy assignments inactive, retained null legacy revision, and
  enforced the new one-active-assignment constraint.
- Existing Authentication/API/Workspace regression group: PASS, **169/169** in
  87.783s.
- Final full PostgreSQL suite: PASS, **202/202** in 92.343s; the test database
  was destroyed.
- Independent final code review: PASS.
- Documentation-scoped `git diff --check`: PASS; only LF-to-CRLF conversion
  warnings were emitted.
- Final development post-check: Workspace 0001-0003 applied; Tasks/Reviews only
  0001; 3 Users, 2 sessions, zero checked business/workflow rows; no
  test/rehearsal database or `htp203` runner remains.

### Migration rollout hazards and mandatory preflight

Before any future persistent apply, identify the exact authorized target,
inventory and back it up, rehearse, review dependencies and exact plan, then
check at minimum:

- Task/Deliverable/Review status and Task priority values that would violate
  the new CHECK constraints;
- more than one existing Review for the same Deliverable, which would block the
  new uniqueness constraint;
- every legacy Task assignment and Deliverable revision requiring business
  reconciliation.

The migration deliberately preserves ambiguous history. Do not auto-delete or
deduplicate Reviews, choose an active assignee, synthesize a revision, re-parent
a Task, or apply/fake/reverse either migration without separate Owner approval.

### Dirty files to preserve

Current backend/source/test files touched by HT-TASK-P2-03:

- `backend/api/urls.py`
- `backend/apps/tasks/{models,admin,access,permissions,serializers,services,views,urls}.py`
- `backend/apps/tasks/{test_workflow_services,test_api,test_migrations}.py`
- `backend/apps/tasks/migrations/0002_task_workflow_foundation.py`
- `backend/apps/reviews/models.py`
- `backend/apps/reviews/migrations/0002_review_workflow_foundation.py`
- `backend/apps/workspace/{access,services,admin}.py`

Documentation remains dirty because the prior controlled rollout notes and the
current Task checkpoint are uncommitted. Current affected documents are:

- `documentation/PROGRESS.md`
- `documentation/PROJECT_ROADMAP.md`
- `documentation/CHANGELOG.md`
- `documentation/REQUIREMENT_STATUS.md`
- `documentation/DATABASE_SCHEMA.md`
- `documentation/API_DOCUMENTATION.md`
- `documentation/RBAC_DESIGN.md`
- `documentation/DECISION_LOG.md`
- `documentation/PROJECT_CONTEXT.md`
- `documentation/HANDOVER.md`

No file may be reset, reverted, overwritten wholesale, committed, or pushed.

### Exact safe continuation / review gate

1. Re-read this top checkpoint and inspect current `git status`/diff; do not
   redo completed implementation/verification unless evidence changed.
2. Stop for Owner review at `IMPLEMENTATION COMPLETE — PENDING DEVELOPMENT
   MIGRATION APPROVAL`.
3. Only if separately authorized, open a controlled development migration task
   that repeats target identity/inventory, backup, preflight, exact plan,
   apply, integrity and API smoke verification for `tasks.0002` then
   `reviews.0002`.
4. Do not apply either migration from this checkpoint; do not
   start Workspace/Task follow-on, Invitation, Client/Project, Finance,
   Client/Guest review, Payroll, frontend, or any other module.

No owner-decision blocker is known for the implemented internal slice. The
only gate is separate Owner authorization for controlled development migration.

---

## Superseded checkpoint — 2026-10-20 — HT-DB-P1-06

Repository: `D:\da\HustlyTasker`

Branch: `main`

HEAD and local `origin/main` before this documentation checkpoint: `9ff7eb0`

Current task: **HT-DB-P1-06 — COMPLETE / OWNER REVIEW GATE**

The Owner authorized a condition-gated application of
`workspace.0003_workspace_lifecycle_and_period` to the identified development
database only. The migration was applied successfully at
2026-10-20 07:44:40 UTC. Production remains out of scope.

### Verified development target and pre-migration state

- Existing Compose-labeled container `hustlytasker_postgres` was already
  running when this task resumed. It is PostgreSQL 16.14, database
  `hustlytasker_db`, bound only to `127.0.0.1:5432`, with named volume
  `docker_postgres_data` mounted at `/var/lib/postgresql/data`. Compose labels
  point to this repository's `docker/docker-compose.yml`; production was not
  contacted.
- Immediately before the approved apply, development had 27 migration records.
  `workspace.0001` and `workspace.0002` were applied; `workspace.0003` and its
  physical columns, constraints, and indexes were absent, so migration history
  and schema agreed.
- Inventory: 3 active Users; 2 existing Django sessions; zero Profile,
  ProfileMembership, Workspace, WorkspaceMember, Task, TaskAssignment,
  TaskComment, Deliverable, Review, Client, ShareLink, Invoice, Payment,
  Notification, and AuditLog rows. There are no other PostgreSQL connections,
  unvalidated constraints, or leftover test/rehearsal databases.
- `pip check`, Django system check, and
  `makemigrations --check --dry-run` passed in a disposable Python 3.12
  container with source mounted read-only. Both global and targeted
  `migrate --plan` list only the reviewed additive `workspace.0003` operations.

### Fresh pre-apply backup

- New ignored custom-format archive:
  `.local_backups/HT-DB-P1-06/hustlytasker_dev_pre_workspace_0003_20261020T073750Z.dump`
- Size: 73,521 bytes.
- SHA-256:
  `b004c1e102b0fedde5eea4418010d46fec76ea18788e59b937e7ef4cb63f7df4`.
- `pg_restore --list` returned a readable 188-line TOC; a complete archive read
  to `/dev/null` passed; container and host hashes match.
- A full restore rehearsal into isolated database
  `htdb_p106_restore_20261020073818` reproduced 27 migrations, 3 Users, zero
  checked business rows, no `0003` columns, and no unvalidated constraint. The
  rehearsal database was then removed and its absence verified.

### Post-apply database checkpoint

- Development now has 28 migration records; `workspace.0001`, `0002`, and
  `0003` are applied.
- `Profile.status` and `Workspace.status` are non-null varchar columns;
  `Workspace.period` is nullable date for legacy compatibility; and
  `WorkspaceMember.is_active` is non-null boolean. Django left no permanent
  database defaults, as expected for these `default=` model fields.
- All three lifecycle/period CHECK constraints are validated. The conditional
  unique `(profile_id, period)` index, including archived rows, and all three
  lookup indexes are valid and ready.
- Pre/post inventory is unchanged: 3 active Users, 2 Django sessions, and zero
  rows in every checked business table. There are no invalid lifecycle values,
  invalid period days, duplicate Profile/period pairs, unvalidated constraints,
  other PostgreSQL connections, or leftover test/rehearsal databases.
- No reverse migration, `--fake`, fixture, data deletion, or production action
  occurred.

### Verification completed after apply

- Dependency and framework checks passed: `pip check`, `manage.py check`,
  `makemigrations --check --dry-run`, and `migrate --check`. `showmigrations`
  reports Workspace `0001`, `0002`, and `0003` applied.
- **DEV SMOKE PASSED:** a direct development request-stack smoke used no
  business fixture and changed no row or session. Health returned `200`; CSRF
  bootstrap returned `200`; login without CSRF returned `403`; invalid login
  with a valid CSRF token returned `400`; anonymous `/api/auth/me/` and
  `POST /api/auth/logout/` returned `403`; and every implemented
  Profile/Workspace/membership business method exercised by the smoke returned
  `403`. Before and after remained 3 active Users, 2 sessions, and zero checked
  business rows.
- **ISOLATED INTEGRATION TEST PASSED:** lifecycle/schema/concurrency 17/17,
  Workspace API/service/migration 140/140, Authentication/API Foundation
  29/29, and the independently rerun full PostgreSQL suite 169/169. The full
  suite ran in 85.858s. Each run created and destroyed its own Django test
  database.
- Final post-check still reports 28 migrations, unchanged inventory, all four
  expected columns, three validated CHECK constraints, and four valid/ready
  indexes. No invalid lifecycle/period row, duplicate Profile/month,
  unvalidated constraint, other database session, temporary test/rehearsal
  database, or temporary runner remains.
- **NOT TESTED ON PERSISTENT DEVELOPMENT:** successful authenticated tenant
  operations, role/tenant/IDOR behavior, archive/restore, and
  revoke/reactivate, because development has no business fixtures and no
  credential was requested or changed. Those cases passed in the isolated
  PostgreSQL integration suites above.

### Files and safe next step

Only tracked repository documentation files were edited by this operational
task:
`documentation/HANDOVER.md`, `PROGRESS.md`, `PROJECT_ROADMAP.md`,
`REQUIREMENT_STATUS.md`, `CHANGELOG.md`, `DATABASE_SCHEMA.md`,
`API_DOCUMENTATION.md`, `PROJECT_CONTEXT.md`, `RBAC_DESIGN.md`, and
`DECISION_LOG.md`. The backup is Git-ignored. Backend source and migration files
were not edited; no business row, credential, authentication mechanism, API
contract, or production state changed.

Stop at the Owner review gate. `HT-TASK-P2-03` is only the next roadmap
candidate and must not start without separate authorization and approval of
the canonical Task states, reviewer authority, and payroll trigger. Invitation,
Client, Project, Finance, Review workflow, and frontend also remain out of
scope. Any rollout outside this development database requires its own
inventory, backup, risk review, and authorization.

---

## Superseded checkpoint — 2026-10-20 — HT-WORK-P2-02

Repository: `D:\da\HustlyTasker`

Branch: `main`

HEAD and local `origin/main`: `cb8e338`

Current task: **HT-WORK-P2-02 — IMPLEMENTATION COMPLETE — PENDING
DEVELOPMENT MIGRATION APPROVAL**

Read root `AGENTS.md` before any later action. Preserve every dirty file, the
development database, and the ignored HT-DB-P1-05 backup. Do not commit, push,
reset, rewrite migration history, apply `workspace.0003`, create development
business fixtures, or begin another roadmap feature without separate Owner
authorization.

### Resume classification

- `DONE before the latest token interruption`: approved schema-dependent code,
  additive migration `0003`, API/service integration, schema/API/concurrency
  tests, the full isolated PostgreSQL verification, and read-only development
  migration/inventory checks.
- `PARTIAL at interruption`: permanent documentation reconciliation. The API
  contract had just been updated; the remaining current-state documents and
  this handover still described the superseded schema approval gate.
- `DONE after resume`: all required current-state documentation reconciled with
  source/test/development evidence and the final dirty-tree checks rerun.
- `BLOCKED`: no source implementation blocker. Applying `workspace.0003` to
  development is intentionally blocked by the required Owner approval gate.

### Implementation now complete in source

- `Profile.status` supports only `ACTIVE` and `ARCHIVED`, defaults safely to
  `ACTIVE`, and has a database check plus lookup index. A current Profile Owner
  may archive/restore; Profile Admin cannot. Archived Profiles remain scoped
  and readable but block supported child and membership writes. Hard delete is
  not exposed.
- `Workspace.period` is a canonical first-of-month date. Supported new writes
  require it, later changes are rejected, and the database prevents more than
  one non-null `(profile, period)` even when the existing Workspace is archived.
  A Profile row lock and database uniqueness protect concurrent creation.
- `Workspace.status` supports `ACTIVE`/`ARCHIVED`. Profile Owner/Admin may
  archive/restore; Workspace Admin cannot. Archived Workspaces stay readable to
  callers with effective access but metadata and membership mutations fail
  closed until restore. Tenant hard delete is not exposed; existing
  platform/Admin destructive paths remain outside this task and require
  separate control.
- `WorkspaceMember.is_active` provides soft revoke. Revoke immediately removes
  effective access and roster visibility while retaining the row. Direct-add
  of the same eligible Profile member reactivates that same unique
  `(workspace, user)` row; no duplicate history row is created.
- Service boundaries lock in Profile → Workspace → membership order, recheck
  active tenant authority and role ceilings, and write lifecycle/revoke/
  reactivate AuditLog events in the same transaction. Audit failure rolls back
  the state change. Workspace Admin stays limited to `MEMBER`/`VIEWER`; legacy
  Workspace `OWNER` remains fail-closed.
- Read selectors remain tenant-scoped, include archived resources when the
  caller still has effective read access, and exclude inactive WorkspaceMember
  assignments immediately. Cross-Profile, wrong-parent, stale-context, and
  concurrent privilege-escalation paths stay fail-closed.
- Django Admin exposes lifecycle values for inspection but does not offer an
  unaudited status or WorkspaceMember activation toggle. A mapped/non-null
  monthly period is read-only.

### Schema and migration state

- New source migration:
  `workspace.0003_workspace_lifecycle_and_period`, dependent only on applied
  `workspace.0002_profile_workspace_foundation`.
- It additively adds `Profile.status`, `Workspace.period`, `Workspace.status`,
  and `WorkspaceMember.is_active`, their status/period checks, uniqueness, and
  lookup indexes. It does not edit `0001`/`0002`, delete a row, invent a tenant,
  or guess a monthly period.
- Existing rows gain `ACTIVE` status and active membership defaults. Existing
  pre-`0003` Workspaces retain `period=NULL` until an explicit verified mapping.
  `NULL` is a transitional direct-write boundary only: model/service/API paths
  reject a new Workspace without a period. Once a non-null period is assigned,
  supported model/API paths do not permit changing it.
- MigrationExecutor rehearsal from `0002` to `0003` on isolated PostgreSQL
  preserved Profile, Workspace, WorkspaceMember and the related
  `Task → Deliverable → Review` chain without synthesizing a period.

### API implemented in source

- Existing Profile/Workspace reads and Workspace create/update remain intact.
  Create now requires `period`; response objects expose lifecycle fields.
- New Profile actions:
  `POST /api/v1/profiles/{profile_id}/archive/` and `/restore/`.
- New Workspace actions:
  `POST /api/v1/profiles/{profile_id}/workspaces/{workspace_id}/archive/` and
  `/restore/`.
- Nested member detail now accepts `DELETE` for soft revoke (`204`). A later
  collection `POST` reactivates the retained row (`200`); a new row returns
  `201`, while an already-active duplicate remains `409`.
- All unsafe routes retain SessionAuthentication and CSRF enforcement. No new
  `AllowAny`, authentication mechanism, frontend, or downstream domain was
  introduced.

### Verification actually run

- `python -m pip check`: PASS, no broken requirements.
- `python manage.py check`: PASS, zero issues.
- `python manage.py makemigrations --check --dry-run`: PASS, no changes.
- New lifecycle/concurrency service module: PASS, 7/7 in 6.872s.
- Entire Workspace PostgreSQL suite: PASS, 140/140 in 79.278s.
- Full PostgreSQL suite: PASS, 169/169 in 82.920s, including Authentication,
  Session/CSRF, deny-by-default, health, tenant/IDOR, lifecycle, concurrency,
  atomic audit rollback, last-active-Owner, and migration regressions.
- Django applied `workspace.0003` only inside the disposable `test_postgres`
  database and destroyed it after each run; the post-check found zero remaining
  test database.
- Development `showmigrations` shows `0001`/`0002` applied and `0003` unchecked.
  `migrate --plan` lists only the reviewed additive `0003` operations.
  `migrate --check` exits `1` as expected because `0003` is deliberately
  pending; that expected result is not reported as a failed consistency check.
- `git diff --check`: PASS after final source/documentation reconciliation;
  Git may emit only existing LF-to-CRLF conversion warnings.

### Development and production state

- The identified target remains the repository Compose PostgreSQL 16
  development container. A read-only process check on 2026-10-20 found that
  existing container stopped cleanly (`Exited (0)`); it was not restarted or
  altered in this documentation-only resume. Production was not contacted.
- Development has 27 migration rows: `workspace.0002` is applied and
  `workspace.0003` is not applied.
- Latest successful read-only database inventory, taken immediately after the
  full suite on 2026-10-19: 3 Users and zero Profile, ProfileMembership,
  Workspace, WorkspaceMember, Task, Client, Invoice, Payment, and AuditLog
  rows, with no remaining test database. No tenant, period, membership, or
  business fixture was synthesized.
- **IMPLEMENTED IN SOURCE:** yes.
- **TESTED IN ISOLATED POSTGRESQL:** yes.
- **APPLIED TO DEVELOPMENT:** no.
- **PRODUCTION TOUCHED:** no.

### Files changed in the current worktree

Backend implementation:

- `backend/apps/workspace/access.py`
- `backend/apps/workspace/admin.py`
- `backend/apps/workspace/models.py`
- `backend/apps/workspace/permissions.py`
- `backend/apps/workspace/serializers.py`
- `backend/apps/workspace/services.py`
- `backend/apps/workspace/urls.py`
- `backend/apps/workspace/views.py`
- `backend/apps/workspace/migrations/0003_workspace_lifecycle_and_period.py`

Tests:

- `backend/apps/workspace/test_api.py`
- `backend/apps/workspace/test_write_api.py`
- `backend/apps/workspace/tests.py`
- `backend/apps/workspace/test_schema_lifecycle.py`
- `backend/apps/workspace/test_lifecycle_services.py`

Current-state documentation:

- `documentation/API_DOCUMENTATION.md`
- `documentation/CHANGELOG.md`
- `documentation/DATABASE_SCHEMA.md`
- `documentation/DECISION_LOG.md`
- `documentation/HANDOVER.md`
- `documentation/PROGRESS.md`
- `documentation/PROJECT_CONTEXT.md`
- `documentation/PROJECT_ROADMAP.md`
- `documentation/RBAC_DESIGN.md`
- `documentation/REQUIREMENT_STATUS.md`

No file was reset, reverted, deleted, committed, or pushed.

### Exact safe continuation / review gate

Stop at the **OWNER REVIEW GATE**. Review the source diff, additive `0003`, API
contract, isolated migration rehearsal, 140-test Workspace run, and 169-test
full regression. Do not begin Invitation, Client, Project, Task/Review,
Finance, or frontend work.

If the Owner approves development rollout, open a separately controlled
migration task: repeat development identity/inventory, verify the existing
backup policy (and create a fresh pre-apply backup if required), review
`migrate --plan`, apply exactly `workspace.0003` to development, then verify
constraints, inventory, API smoke, and the full regression suite. Do not apply
it from this checkpoint.

---

## Superseded checkpoint — 2026-10-19 — HT-WORK-P2-02 schema approval gate

Historical only: the schema-free slice and schema approval gate below were
superseded after the Owner approved and Codex implemented the schema-dependent
requirements. Do not follow its continuation instruction as current work.

Repository: `D:\da\HustlyTasker`

Branch: `main`

HEAD and local `origin/main`: `b8f1767`

Current task: `HT-WORK-P2-02 — IN PROGRESS / SCHEMA APPROVAL GATE`

Read root `AGENTS.md` before taking any later action. Preserve every dirty
file, the migrated development database, and the verified HT-DB-P1-05 backup.
Do not commit, push, reset, alter migration history, create/apply a new
migration, write development business fixtures, or begin another roadmap task.

Owner accepted `HT-DB-P1-05` and explicitly opened the limited Workspace Write
API and Membership Management task. The schema-free portion is implemented and
fully verified. The task is not `COMPLETE`, because the remaining lifecycle,
monthly-period, and membership-history requirements need an approved additive
schema and business contract.

### Completed implementation

- `POST /api/v1/profiles/{profile_id}/workspaces/` creates a Workspace for a
  Profile Owner/Admin. Profile and legacy owner fields are server-owned; the
  request cannot impersonate an owner or re-parent the Workspace.
- `PATCH /api/v1/profiles/{profile_id}/workspaces/{workspace_id}/` changes only
  `name` and `description`. Profile Owner/Admin and the assigned Workspace
  Admin may perform this action; Editor/Viewer and an unassigned Profile Member
  are denied.
- `GET`/`POST` on the nested Workspace member collection list the effective
  roster and direct-add an active User who already has an active membership in
  the same Profile. `PATCH` on the nested member detail changes the Workspace
  role.
- Profile Owner/Admin may manage `ADMIN`, `MEMBER` (Editor), and `VIEWER`.
  Workspace Admin may manage only `MEMBER` and `VIEWER`. The legacy Workspace
  `OWNER` role fails closed and cannot be assigned or changed through this API.
- Strict input serializers reject unknown and server-owned fields. Member
  output exposes the ProfileMembership reference and assignment metadata, but
  no global User ID, username, email, or other User PII.
- Tenant path and target resolution remain scoped. The implemented mappings are
  invalid input `400`, insufficient capability `403`, unknown/wrong-parent/
  cross-tenant resource `404`, and duplicate direct-add `409`.
- Create, update, direct-add, and role-update run in locked transactions with
  AuditLog writes in the same transaction. Audit failure rolls the state change
  back.
- The final roster hardening binds the queryset to the requesting actor's
  current Profile/Workspace authority in SQL. It also rechecks that roster
  targets still have an active same-Profile membership. A manager role revoked
  after permission resolution but before lazy queryset evaluation therefore
  fails closed instead of returning a late, stale roster.

### Explicitly blocked remainder

- Workspace archive/restore is not exposed. `Workspace` has no lifecycle field,
  so archive state, default visibility, child-write behavior, restore rules,
  and actor ceiling cannot be implemented without inventing policy.
- The approved architectural description says Workspace is monthly, but the
  current model has no month/period field or approved uniqueness semantics.
- WorkspaceMember revoke/deactivate is not exposed. The model has no active or
  history field, and deactivate/rejoin/history semantics are not approved.
- Profile itself has no active/lifecycle field. Tenant lifecycle behavior must
  be decided before relying on such a state in access enforcement.
- `DELETE` remains `405 Method Not Allowed`; there is no hard-delete shortcut.

No model changed and no migration was created or applied in HT-WORK-P2-02.
Development remains at `workspace.0002_profile_workspace_foundation`; there is
no `workspace.0003`.

### Development database evidence

- Read-only verification identified the existing loopback-bound Compose
  PostgreSQL 16.14 development service. Production was not contacted.
- `django_migrations` contains 27 rows and
  `workspace.0002_profile_workspace_foundation` is applied.
- Inventory remains 3 Users and 0 Profile, ProfileMembership, Workspace,
  WorkspaceMember, Task, Client, Invoice, Payment, and AuditLog rows. No
  business fixture or tenant mapping was created, and the final read-only
  check found no `test_%` database left behind.
- There is no `workspace.0003`. HT-WORK-P2-02 performed no development schema
  or data write.

### Verification actually run

- `python -m pip check`: PASS, no broken requirements.
- `python manage.py check`: PASS, zero issues.
- `python manage.py makemigrations --check --dry-run`: PASS, no changes.
- `python manage.py migrate --check`: PASS.
- Workspace service/read/write/API tests: PASS, 111/111 in 62.011s.
- Authentication/API Foundation regressions (`api apps.accounts`): PASS,
  29/29 in 7.295s.
- Full PostgreSQL suite: PASS, 140/140 in 69.873s.
- The isolated Django test database was destroyed after each test run.
- `git diff --check`: PASS; Git reports only existing LF-to-CRLF conversion
  warnings for several dirty files.

These results include permissions, tenant and wrong-parent isolation, strict
inputs, duplicate handling, CSRF and anonymous denial, role ceilings,
transaction/audit rollback, existing last-active Profile Owner invariants, and
the late-revocation roster regression. They do not constitute approval for a
new schema or for the blocked endpoints.

### Files changed in the current worktree

HT-WORK-P2-02 backend implementation and tests:

- `backend/apps/workspace/access.py`
- `backend/apps/workspace/permissions.py`
- `backend/apps/workspace/serializers.py`
- `backend/apps/workspace/services.py`
- `backend/apps/workspace/urls.py`
- `backend/apps/workspace/views.py`
- `backend/apps/workspace/test_api.py`
- `backend/apps/workspace/test_write_api.py` (new)
- `backend/apps/workspace/tests.py`

Current-state documentation:

- `documentation/API_DOCUMENTATION.md`
- `documentation/CHANGELOG.md`
- `documentation/DATABASE_SCHEMA.md`
- `documentation/DECISION_LOG.md`
- `documentation/HANDOVER.md`
- `documentation/PROGRESS.md`
- `documentation/PROJECT_CONTEXT.md`
- `documentation/PROJECT_ROADMAP.md`
- `documentation/RBAC_DESIGN.md`
- `documentation/REQUIREMENT_STATUS.md`

The pre-existing `.gitignore` change and ignored HT-DB-P1-05 backup remain
preserved. No file was reset, deleted, committed, or pushed.

### Exact continuation / Owner decision required

Stop at `SCHEMA APPROVAL GATE`. Do not start a new task. Owner must approve the
small additive schema and exact contract for all of the following before any
further implementation:

1. Profile active/lifecycle representation and its access effects.
2. Workspace month/period representation and uniqueness rules.
3. Workspace archive/restore state, default visibility, child-write behavior,
   restore rules, and authorized actors.
4. WorkspaceMember revoke/deactivate representation, history retention,
   rejoin semantics, and authorized actors.

After that approval, the safe next step is a separately reviewed additive
migration/backfill plan and test plan. Do not create or apply that migration to
development from this checkpoint. Invitation, Profile Write API, downstream
business domains, and frontend remain out of scope.

---

## Superseded checkpoint — 2026-10-19 — HT-DB-P1-05

Historical only: HT-DB-P1-05 was accepted by the Owner before HT-WORK-P2-02
opened. Its evidence remains below for traceability, but its continuation
instruction is superseded by the current checkpoint above.

Repository: `D:\da\HustlyTasker`

Branch: `main`

HEAD and local `origin/main`: `b8f1767`

Current task: `HT-DB-P1-05 — COMPLETE / OWNER REVIEW GATE`

Read root `AGENTS.md` before taking any later action. Preserve the verified
backup, development database, and all dirty files. Do not commit, push, reset,
recreate PostgreSQL, create business fixtures, or begin Workspace Write,
Membership, Invitation, or frontend work without separate Owner authorization.

### Resume classification and environment

- `ALREADY DONE` before the final resume: repository/source/config audit,
  development database identity and pre-migration inventory, additive
  migration review, verified pre-migration backup, target-specific migration
  plan, safe development apply, post-migration schema/integrity checks, and
  direct HTTP smoke were complete. None was repeated destructively.
- `IN PROGRESS` at the recovered checkpoint: regression evidence and permanent
  documentation. These are now complete.
- `NOT DONE` by design: development business fixtures and a successful login
  using an existing development account. Development has no Profile/Workspace
  rows and no account credential was requested, reset, or invented; successful
  SessionAuthentication, tenant detail, cross-tenant, and IDOR paths were
  verified in Django's isolated PostgreSQL test database instead.
- `BLOCKED`: none inside HT-DB-P1-05. The task stops at Owner review by scope.
- Root/backend `.env` remains absent and was not required or created. Django
  settings do not auto-load `.env`. Commands used a development-only
  cryptographically random Django key in process memory and the existing
  PostgreSQL container runtime values, passed to disposable Python containers
  without logging or persisting secret values.
- The Owner-reported host PowerShell check returned Python 3.12.5 and a clean
  `pip check`, but the live check from Codex's managed execution context exits
  `103` and reports the referenced base interpreter path unavailable. This
  environment-visibility discrepancy was not treated as a Django/database
  failure and the venv was not modified. The approved cached
  `python:3.12-slim` fallback was used; source was mounted read-only and pinned
  requirements passed `pip check`.

### Development target, backup, and restore rehearsal

- The only target changed was the existing local Compose development service
  `hustlytasker_postgres` (PostgreSQL 16.14), loopback-bound on port 5432,
  database `hustlytasker_db`, named volume `docker_postgres_data`. Compose
  labels point to this repository. Production was not contacted and no
  PostgreSQL container or volume was recreated.
- Before apply: 26 migration rows; `workspace.0001_initial` applied;
  `workspace.0002_profile_workspace_foundation` unapplied; Profile tables and
  `workspace_workspace.profile_id` absent. Inventory was 3 active Users and 0
  Workspace, WorkspaceMember, Task, Client, Invoice, Payment, or AuditLog rows,
  with no checked orphan, unvalidated FK, or tenant mapping to infer.
- Backup artifact (Git ignored):
  `.local_backups/HT-DB-P1-05/hustlytasker_dev_pre_workspace_0002_20261018T185438Z.dump`.
  It is a 66,721-byte PostgreSQL custom archive. SHA-256 is
  `118533290c6179e63d71b7abc7b591c0882012b91c0c0e810c1d27e3965c020e`;
  host/container hashes match. `pg_restore --list` and a complete archive read
  to `/dev/null` passed.
- A full restore rehearsal also passed in a uniquely named isolated temporary
  database: 26 migrations, `workspace.0002` absent, 3 Users, 0 Workspaces, and
  the expected pre-migration schema. The exact rehearsal database was dropped;
  final checks found zero `htdb_p105_restore_%` databases.

### Migration applied and post-checked

- `python manage.py check`: PASS before apply.
- Exact plan for `workspace.0002_profile_workspace_foundation`: create
  `Profile`, create `ProfileMembership`, add nullable `Workspace.profile`, and
  alter `Workspace.owner` to the reviewed protected relationship. It matched
  the unchanged additive source and contained no data backfill or destructive
  operation.
- Applied exactly
  `python manage.py migrate workspace 0002_profile_workspace_foundation --noinput`
  on the development database: PASS (`OK`). No `--fake`, rollback, reset, or
  old-migration edit was used.
- Final state: 27 migration rows and `workspace.0002` applied. Tables
  `workspace_profile` and `workspace_profilemembership`, nullable
  `workspace_workspace.profile_id`, reviewed FKs/check/partial-unique
  constraints, and lookup indexes all exist and validate.
- Post-apply inventory remains 3 Users and zero Profile, ProfileMembership,
  Workspace, WorkspaceMember, Task, Client, Invoice, Payment, or AuditLog rows.
  There are zero unmapped Workspaces, orphan Workspace/Profile references, and
  unvalidated constraints. No tenant/backfill row was synthesized.

### Direct development HTTP smoke

- A disposable Django server started successfully against the migrated
  development database; its source mount was read-only and it was removed
  after the smoke.
- `GET /api/health/`: `200`, body status `ok`, non-cacheable response.
- Anonymous requests to all four `/api/v1/` Profile/Workspace routes: `403`;
  none returned `500`. Anonymous `GET /api/auth/me/`: `403`.
- `GET /api/auth/csrf/`: `200` with CSRF cookie. Invalid login without the
  token: `403`; the same neutral invalid credential request with the token:
  `400`. No token, cookie, password, or secret was recorded.
- `django_session` count was `1` before and after smoke. No development
  Profile/Workspace fixture or account/session data was created.

### Verification actually run

- `python -m pip check`: PASS, no broken requirements.
- `python manage.py check`: PASS, zero issues.
- `python manage.py makemigrations --check --dry-run`: PASS, no changes.
- `python manage.py migrate --check`: PASS.
- `showmigrations workspace --plan`: `0001` and `0002` both applied.
- Targeted `apps.workspace.test_api`: PASS, 21/21 in 0.692s.
- Authentication/API Foundation (`api apps.accounts`): PASS, 29/29 in 7.200s.
- Full PostgreSQL suite: PASS, 101/101 in 55.762s. Every Django test database
  was destroyed.
- Final read-only database check: migration/data/session counts unchanged from
  the intended post-apply state; zero `test_%` and restore-rehearsal databases.
- `git diff --check`: PASS after documentation reconciliation; Git may report
  only existing LF-to-CRLF conversion warnings.

### Files and artifacts changed

- `.gitignore` — excludes `/.local_backups/`.
- Ignored local backup artifact listed above.
- Current-state documentation: `HANDOVER.md`, `PROGRESS.md`,
  `PROJECT_ROADMAP.md`, `CHANGELOG.md`, `REQUIREMENT_STATUS.md`,
  `DATABASE_SCHEMA.md`, `API_DOCUMENTATION.md`, `PROJECT_CONTEXT.md`,
  `DECISION_LOG.md`, and `RBAC_DESIGN.md`.

No backend source, model, migration, API contract, authentication setting, or
business row was changed in HT-DB-P1-05. The only application-database schema
change was the already-reviewed existing `workspace.0002` migration on the
approved development target.

### Exact continuation

Stop at `OWNER REVIEW GATE`. Review the backup/rehearsal, migration state,
direct smoke, 101-test evidence, and documentation diff. The roadmap candidate
after approval is `HT-WORK-P2-02`, but its exact Workspace write/membership
slice must be separately authorized; Invitation remains gated by its account/
email-binding dependency. Do not implement either automatically.

---

## Superseded checkpoint — 2026-10-19 — HT-DB-P1-05 pre-migration blocker

Historical only: every status, blocker, instruction, and continuation step in
this block is superseded by the completed checkpoint above.

Repository: `D:\da\HustlyTasker`

Branch: `main`

HEAD and local `origin/main`: `b8f1767`

Current task: `HT-DB-P1-05 — BLOCKED BEFORE MIGRATION / OWNER ACTION REQUIRED`

Read root `AGENTS.md` before taking action. Preserve the verified backup and
all dirty files. Do not commit, push, reset, recreate PostgreSQL, restore over
development, synthesize a Django secret, or start another roadmap task.

### Checkpoint recovered and verified

- `HT-API-P1-04` is committed at `b8f1767`; the worktree was clean when this
  operational task began. Its four read endpoints and 101-test historical
  evidence were not reimplemented.
- The only PostgreSQL container is the existing repository Compose service
  `hustlytasker_postgres` (`postgres:16`), bound to `127.0.0.1:5432`, with the
  existing `docker_postgres_data` named volume. Compose labels point to
  `D:\da\HustlyTasker\docker\docker-compose.yml`. No container, database, or
  volume was created, replaced, reset, or deleted.
- Read-only SQL identified `hustlytasker_db` owned/used by
  `hustlytasker_user`, PostgreSQL 16.14, database size 9,149,463 bytes. The
  local Compose identity, loopback binding, project path, and named volume are
  the evidence that this is the approved development target; production was
  not contacted.
- `django_migrations` has 26 rows. `workspace.0001_initial` and the swappable
  User dependency are applied; `workspace.0002_profile_workspace_foundation`
  is not applied. `workspace_profile`, `workspace_profilemembership`, and
  `workspace_workspace.profile_id` remain absent.
- Pre-migration inventory: 3 Users, all active; 0 Workspace,
  WorkspaceMember, Task, Client, Invoice, Payment, and AuditLog rows. Profile
  and ProfileMembership counts are `TABLE ABSENT`, not zero. Orphan checks for
  Workspace owner, WorkspaceMember workspace/user, and Task workspace/creator
  returned zero; no unvalidated foreign key or leftover test database exists.
- Static review confirms existing migration `0002` is unchanged and additive:
  it creates Profile/ProfileMembership with approved indexes/constraints,
  adds nullable `Workspace.profile`, and changes `Workspace.owner` to
  `PROTECT`. It contains no `RunPython`, backfill, delete, drop, rename, or
  guessed tenant mapping. With zero Workspace rows, no mapping is required.

### Backup completed and verified

- Relative artifact:
  `.local_backups/HT-DB-P1-05/hustlytasker_dev_pre_workspace_0002_20261018T185438Z.dump`.
  The UTC filename corresponds to 2026-10-19 local time. The directory is now
  excluded by root `.gitignore`; the archive is intentionally not tracked.
- Format: PostgreSQL 16.14 custom archive; size: 66,721 bytes; source database
  metadata: `hustlytasker_db`.
- SHA-256:
  `118533290c6179e63d71b7abc7b591c0882012b91c0c0e810c1d27e3965c020e`.
  Host and container hashes match.
- `pg_restore --list` succeeded and exposed the expected migration, User, and
  Workspace schema/data entries. Streaming the entire archive through
  `pg_restore --file=/dev/null` also exited 0 without connecting to a target
  database. This verifies archive readability, not a restore rehearsal.
- The archive requires a separately created empty target database for any
  future rehearsal. Never restore it over development automatically.

### Blocking condition before plan/apply

- Root/backend `.env` files are absent. Required runtime variables are not
  loaded at Process/User/Machine scope, including a legitimate development
  `DJANGO_SECRET_KEY`; Django settings do not load `.env` automatically.
- The PostgreSQL container holds only its database variables and is not a
  source for the missing Django secret. Extracting or inventing credentials is
  prohibited.
- Host `python`, `python3`, and `py` are unavailable. The old
  `backend/venv` launcher points to a removed Python 3.12.5 installation and
  exits 103. A cached `python:3.12-slim` image exists, but it cannot make an
  unapproved secret/configuration legitimate.
- Therefore `manage.py migrate --plan`, the apply, Django system/migration
  checks, live application smoke, targeted regressions, and the full suite
  were not run in this checkpoint. `workspace.0002` remains unapplied and the
  development schema/data remain unchanged. Historical 101/101 results are
  not relabeled as current-task evidence.

### Verification actually run

- Independent Git/source/migration review and two read-only database
  inventories: PASS. The final inventory used an explicit read-only
  transaction and reconfirmed 3 Users, zero checked business rows, `0002`
  unapplied, and all three target schema objects absent.
- Backup hash comparison, `pg_restore --list`, and full archive read to
  `/dev/null`: PASS.
- `git diff --check`: PASS; Git reports only existing LF-to-CRLF conversion
  warnings. Strict UTF-8/no-BOM/no-NUL validation passes for every changed
  text file.
- Django check, migration consistency command, API smoke, targeted tests,
  Authentication/API regressions, and full PostgreSQL suite: **NOT RUN** due
  to the blocking environment condition above.

### Files and artifacts changed in this checkpoint

- `.gitignore` — ignores `/.local_backups/` so operational dumps cannot be
  committed accidentally.
- `.local_backups/HT-DB-P1-05/...dump` — verified local backup, ignored by Git.
- Current-state documentation: `HANDOVER.md`, `PROGRESS.md`,
  `PROJECT_ROADMAP.md`, `CHANGELOG.md`, `REQUIREMENT_STATUS.md`,
  `DATABASE_SCHEMA.md`, `API_DOCUMENTATION.md`, `PROJECT_CONTEXT.md`,
  `DECISION_LOG.md`, and `RBAC_DESIGN.md`.

No backend code, model, migration, authentication setting, API contract, or
database row/schema was changed.

### Exact safe continuation

Owner action is required: restore the legitimate ignored development `.env`
or load the approved development variables into the process, especially the
existing/approved `DJANGO_SECRET_KEY`. Do not paste secrets into chat, source,
logs, or documentation, and do not extract/reset PostgreSQL credentials.

After that configuration is available:

1. Reconfirm `DJANGO_ENVIRONMENT=development`, the same local Compose target,
   migration state, counts, archive presence/hash, and absence of anomalies.
2. Use the existing approved Python-container mechanism without recreating
   PostgreSQL. Run `migrate --plan` for exactly
   `workspace.0002_profile_workspace_foundation` and review the plan.
3. Only if the plan still matches the additive source, apply exactly that
   migration. Do not auto-rollback or use `--fake` if it fails.
4. Verify migration history, new tables/column/indexes/constraints, counts,
   relationships, and migration consistency.
5. Smoke health and anonymous denial directly on development without creating
   business fixtures. Because development has no Profile/Workspace and no
   approved session credentials, verify authenticated/session/CSRF/detail,
   tenant isolation, and IDOR behavior in Django's isolated PostgreSQL test
   database.
6. Run system check, migration drift check, targeted API tests,
   Authentication/API Foundation regressions, the full PostgreSQL suite, and
   `git diff --check`; then update this checkpoint with actual results.

Do not mark `HT-DB-P1-05` complete until every acceptance condition above has
current evidence. Stop at `OWNER REVIEW / CONFIGURATION GATE`; do not begin
Workspace Write, Membership, Invitation, or any other task.

---

## Superseded checkpoint — 2026-10-18 — HT-API-P1-04 (historical only)

Repository: `D:\da\HustlyTasker`

Branch: `main`

HEAD and local `origin/main`: `eb76395`

Current task: `HT-API-P1-04 — COMPLETE / OWNER REVIEW GATE`

Read root `AGENTS.md` before taking action. Source, migrations, Git status and
current test output override historical notes. Do not commit, push, reset,
revert, clean, apply migrations or alter development data without owner
authorization.

### What was already complete before this resumed checkpoint

- `HT-RBAC-P1-03` supplied verified Profile/Workspace access contexts,
  tenant-scoped selectors, capability revalidation and scoped membership
  services. The owner authorized using that foundation for this read API task.
- Before the interruption, the complete P1-04 code and 20 API tests were already
  present. Independent review found a late membership-revocation race; it had
  already been fixed by mapping stale access during queryset evaluation to the
  same generic DRF `404` and adding an exact regression.
- Final code/test verification had already passed. The interrupted work was the
  required documentation and handover reconciliation, which this checkpoint
  completes without rewriting the valid implementation.
- Final documentation review then found that unsupported unsafe methods can be
  rejected by session CSRF before DRF reaches method dispatch. One focused API
  regression was added; the read implementation itself did not change.

### Implementation completed

- Added `/api/v1/` routing for exactly four read-only endpoints:
  - `GET /api/v1/profiles/`
  - `GET /api/v1/profiles/{profile_id}/`
  - `GET /api/v1/profiles/{profile_id}/workspaces/`
  - `GET /api/v1/profiles/{profile_id}/workspaces/{workspace_id}/`
- Added minimal Profile and Workspace read serializers. They expose only the
  identifiers, names/descriptions and timestamps documented in
  `API_DOCUMENTATION.md`; no owner, membership, role, email, or PII is exposed.
- Added explicit DRF tenant permissions for a current active identity, active
  Profile access and effective Workspace read access. SessionAuthentication and
  global deny-by-default remain unchanged; no new `AllowAny` exists.
- Lists and lookups use only `profiles_visible_to()` and
  `workspaces_visible_to()`. Owner/Admin inheritance is same-Profile only;
  ordinary Members require an effective explicit `ADMIN`, `MEMBER` or `VIEWER`
  Workspace role. Legacy `OWNER`, transitional owner, Profile-null rows and
  staff/superuser flags fail closed.
- Malformed, random, cross-tenant, wrong-parent and otherwise out-of-scope IDs
  share `404 {"detail":"Not found."}`. Pagination is page-number based,
  default 20/max 100, with fixed `created_at`/`id` ordering.
- Views support only `GET`, `HEAD` and `OPTIONS` and are non-cacheable. Unsafe
  requests run auth/CSRF and tenant permissions first (`403`/`404` on failure);
  an authorized request with valid CSRF then receives `405` for unsupported
  methods. No branch implements a Profile/Workspace write, membership
  management or Invitation.

No endpoint approved for this read-only task remains missing.

### Files changed in the current worktree

Backend:

- `backend/api/urls.py`
- `backend/api/pagination.py` — new
- `backend/apps/workspace/views.py`
- `backend/apps/workspace/permissions.py` — new
- `backend/apps/workspace/serializers.py` — new
- `backend/apps/workspace/urls.py` — new
- `backend/apps/workspace/test_api.py` — new

Documentation:

- `documentation/API_DOCUMENTATION.md`
- `documentation/CHANGELOG.md`
- `documentation/DATABASE_SCHEMA.md` — runtime status wording only; no schema
  design or migration changed
- `documentation/DECISION_LOG.md` — clarified P1-03/P1-04 chronology only; no
  accepted decision changed
- `documentation/HANDOVER.md`
- `documentation/PROGRESS.md`
- `documentation/PROJECT_CONTEXT.md`
- `documentation/PROJECT_ROADMAP.md`
- `documentation/RBAC_DESIGN.md`
- `documentation/REQUIREMENT_STATUS.md`

No model, migration, settings, authentication, `access.py`, `services.py`,
Docker, dependency or development-data file changed in this task.

### Verification actually run

All Django tests below used Django-created disposable PostgreSQL databases; no
SQLite fallback or development migration was used. At resumed verification the
workspace had no `.env` and its old Windows virtualenv pointed to a removed
Python install, so the final run used the already-cached `python:3.12-slim`
image, installed the pinned manifest inside an ephemeral container, and mounted
the repository read-only. The existing PostgreSQL container was not recreated.
The initial local verification attempt therefore did not start Django tests;
only the successful isolated runs below are reported as test evidence.

- Targeted `apps.workspace.test_api`: PASS, 21/21 in 0.747s, including the new
  session-CSRF-before-`405` case.
- Authentication/API Foundation regression run (`api apps.accounts`): PASS,
  29/29, including existing session and CSRF policy coverage.
- Final full PostgreSQL suite after every code/test change: PASS, 101/101 in
  55.129s. This includes 72 Workspace, 19 Authentication and 10 API Foundation
  tests; Django destroyed the test database.
- `python -m pip check`: PASS.
- In-memory Python syntax compile for all new/modified code and tests: PASS.
- `python manage.py check`: PASS, zero issues.
- `python manage.py makemigrations --check --dry-run`: PASS, no changes.
- `python manage.py showmigrations workspace --plan`: development state remains
  `0001` applied and `0002` unapplied.
- Read-only PostgreSQL check after tests: zero leftover `test_%` databases.
- `git diff --check`: PASS, with only Git's existing LF-to-CRLF conversion
  warnings. Strict UTF-8/no-BOM/no-NUL, balanced-code-fence,
  trailing-whitespace and secret-assignment QA: PASS for all 17 changed/new
  source and documentation files.
- Independent code and test review found no blocking/high/medium issue. Optional
  non-blocking future assertions are page-size cap/default, explicit no-store
  header, and an additional cross-tenant Workspace-list parity case.

### Migration and data state

- Source still contains the unchanged additive
  `workspace/0002_profile_workspace_foundation.py`.
- Development PostgreSQL still has only `workspace.0001_initial` applied;
  `workspace.0002` is intentionally unapplied and Profile tables are absent.
- Final read-only inventory confirms 3 User rows, 0 Workspace rows, no Profile
  table and no leftover test database. Only the pre-existing PostgreSQL
  container remains running; every Python test container was removed. No
  development row/schema/container/volume was created, modified, deleted,
  reset, backfilled or migrated by P1-04.
- The API implementation is complete and verified on isolated PostgreSQL test
  databases, but cannot be runtime-smoked against development before the
  separately approved `0002` operational rollout.

### Remaining boundaries and exact continuation

- Direct ORM/bulk/raw/Admin bypasses, global User-deactivation/session purge,
  Workspace writes/membership lifecycle, Invitation, and all downstream
  Client/Project/Task/Review/Finance APIs remain outside this task.
- There is no implementation blocker inside the approved P1-04 scope. The
  active gate is Owner review of the API contract, diff and 101-test evidence.
- Do not apply `workspace.0002` automatically. If the owner separately
  authorizes a development rollout, first repeat read-only inventory, take the
  required backup, apply only the existing migration, then smoke all four
  endpoints and record the result.
- Do not begin Workspace write/membership or Invitation work automatically.
  After review and any operational migration approval, the next implementation
  task must be separately scoped; Invitation still depends on account/email
  verification.

Stop at `OWNER REVIEW GATE`.

---

## Superseded checkpoint — 2026-10-18 — HT-RBAC-P1-03 (historical only)

Repository: `D:\da\HustlyTasker`

Branch: `main`

HEAD and local `origin/main`: `5e89971`

Current task: `HT-RBAC-P1-03 — COMPLETE / OWNER REVIEW GATE`

Read root `AGENTS.md` before taking action. Source, migrations, Git status and
current test output override historical notes. Do not commit, push, reset,
revert, clean, apply migrations or alter development data without owner
authorization.

### What was completed

- `HT-RBAC-DESIGN-P0-01` is `COMPLETE / ACCEPTED — APPROVED BY OWNER
  DELEGATION`. `RBAC_DESIGN.md` and `DECISION_LOG.md` record all 14 delegated
  decisions; do not ask the owner to decide them again.
- Added `backend/apps/workspace/access.py`:
  - resolver-produced immutable ID-only Profile/Workspace contexts;
  - active-User and active-ProfileMembership verification;
  - tenant-scoped Profile and Workspace selectors;
  - Profile Owner/Admin same-Profile Workspace inheritance;
  - ordinary Profile Member access only with explicit effective
    WorkspaceMember;
  - DB-revalidated read/edit/member-management capabilities;
  - generic `TenantAccessNotFound` for unknown/out-of-scope/malformed tenant
    identifiers;
  - fail-closed handling for direct construction, `dataclasses.replace()`,
    inactive/stale membership and stale Workspace role.
- Kept the existing WorkspaceMember schema vocabulary:
  - `ADMIN` = Workspace Admin;
  - `MEMBER` = Editor;
  - `VIEWER` = read-only Viewer;
  - legacy `OWNER` grants no capability through this boundary and is never
    assigned by the scoped service.
- Refactored `update_profile_membership()`:
  - signature now requires `profile_id`;
  - actor/Profile authorization precedes target lookup;
  - target is filtered inside the verified Profile;
  - Profile Admin may manage a current ordinary Member only and cannot grant
    or modify Admin/Owner;
  - Profile-first locking, last-active-owner, transitional Workspace-owner
    guard and atomic AuditLog behavior remain.
- Refactored `add_workspace_member()`:
  - signature requires `profile_id`, `workspace_id` and
    `target_profile_membership_id`; it no longer accepts a globally resolved
    User;
  - actor, Workspace, target ProfileMembership and active User are verified in
    the same Profile and rechecked under locks;
  - Profile Owner/Admin may grant `ADMIN`, `MEMBER` or `VIEWER`;
  - Workspace Admin may grant only `MEMBER` or `VIEWER` in its own Workspace;
  - Editor/Viewer cannot manage membership; no actor may grant legacy `OWNER`;
  - sequential/concurrent duplicates raise `WorkspaceMembershipConflict` and
    successful mutation writes exactly one audit event.
- Expanded Workspace tests for contexts, tenant isolation, IDOR-equivalent
  failures, stale/forged contexts, role ceilings, denied-audit behavior,
  last-owner protection and duplicate concurrency.
- Independent review found one medium context-forgery issue involving
  `dataclasses.replace()`. It was fixed with non-init provenance plus exact DB
  revalidation, regression tests were added, and follow-up review found no
  blocking/high/medium issue.

### Files changed in the worktree

Backend:

- `backend/apps/workspace/access.py` — new, untracked until the owner chooses to
  commit.
- `backend/apps/workspace/services.py`
- `backend/apps/workspace/tests.py`

Documentation:

- `documentation/CHANGELOG.md`
- `documentation/DATABASE_SCHEMA.md`
- `documentation/DECISION_LOG.md`
- `documentation/HANDOVER.md`
- `documentation/PROGRESS.md`
- `documentation/PROJECT_CONTEXT.md`
- `documentation/PROJECT_ROADMAP.md`
- `documentation/RBAC_DESIGN.md`
- `documentation/REQUIREMENT_STATUS.md`

`API_DOCUMENTATION.md` is unchanged because no HTTP route or API contract was
added. No model or migration file changed.

### Verification actually run

Environment:

- Existing PostgreSQL 16 container `hustlytasker_postgres`; no container was
  created, replaced, stopped or reset.
- Existing local Python 3.12.5 virtualenv synchronized to pinned Django 6.1.2
  and DRF 3.18.3; no requirement file changed.

Final acceptance evidence after the independent-review fix:

- `python -m pip check`: PASS.
- Version assertion: Django 6.1.2 / DRF 3.18.3: PASS.
- Python compile for access/services/tests: PASS.
- `python manage.py check`: PASS, zero issues.
- `python manage.py makemigrations --check --dry-run`: PASS, no changes.
- `python manage.py test apps.workspace --noinput -v 1`: PASS, 51/51.
- `python manage.py test --noinput -v 1`: PASS, 80/80. This includes all 19
  Authentication and 10 API Foundation regressions.
- `git diff --check`: PASS (only existing LF-to-CRLF conversion warnings).
- Strict UTF-8/no-NUL/code-fence QA and secret-assignment scan: PASS for all
  changed code/documentation files.

Pre-fix diagnostic runs also passed 49/49 targeted and 78/78 full. They are
historical within this task and are not the final acceptance evidence.

Django created and destroyed only disposable `test_hustlytasker_db` databases.
It did not migrate the development database.

### Migration and data state

- Source still contains additive
  `workspace/0002_profile_workspace_foundation.py`; no migration was created or
  edited by HT-RBAC-P1-03.
- Read-only development PostgreSQL inventory on 2026-10-18 confirmed only
  `workspace.0001_initial` is applied. `workspace.0002` is unapplied.
- Development inventory: 3 User rows; 0 Workspace, WorkspaceMember, Task,
  Client, Invoice, Payment and AuditLog business rows. Profile tables do not
  exist in development because `0002` is unapplied.
- No development row was created, changed, deleted, reset or backfilled. The
  named volume was preserved.

### Security boundaries that still exist

- Direct ORM `.save()`/`.update()`, bulk operations, raw SQL and unsafe Django
  Admin paths can bypass the reviewed membership services. This task does not
  claim database-wide enforcement against privileged code.
- Django Admin remains a platform-operations surface. Tenant-wide business
  model access is for platform superusers only until tenant-scoped Admin exists.
- Direct `User.is_active` changes can bypass cross-Profile last-owner and
  session-revocation requirements. The approved account-deactivation service
  and established-session purge are not implemented.
- No Workspace/Profile API or DRF tenant permission class exists. The new
  exception is a service boundary that a future API must map without revealing
  object existence.
- No Invitation model/migration/service/API exists. Verified email/account
  binding is required before production Invitation; token hashing alone is not
  identity verification.
- No Client, Project, Finance, Audit, Task or Review tenant selector/API was
  added. Concrete Review role/states and the payroll trigger remain deferred.
- WorkspaceMember has no active flag and legacy membership/history semantics
  remain for later lifecycle work. Soft delete is not implemented.

### Blockers and exact continuation

There is no implementation blocker for the completed scope. The active gate is
owner review.

1. Review the three backend files, the delegated decisions and the 51/80-test
   evidence. Do not reopen the 14 accepted decisions unless the owner explicitly
   changes them.
2. Do not apply `workspace.0002` as part of this task. A future operational
   apply requires target-specific inventory, retention-appropriate backup and
   explicit authorization even though current development has no business rows.
3. Do not open Workspace or Invitation APIs in this worktree yet.
4. After owner approval, define a separately authorized next task. The expected
   next implementation slice is minimal Profile/Workspace read/API permission
   integration using this foundation, scheduled with the account-verification
   dependency; Invitation remains later.

Stop at `OWNER REVIEW GATE`. Do not start the next task automatically.

---

## Superseded checkpoint — 2026-10-17 (historical only)

Checkpoint: 2026-10-17

Repository: `D:\da\HustlyTasker`

Branch: `main`

HEAD and local `origin/main`: `5e89971`
Current task: `HT-RBAC-DESIGN-P0-01 — DESIGN READY / OWNER REVIEW GATE`

This historical checkpoint is retained only for traceability. Continue from
the current checkpoint above.
Read root `AGENTS.md` before taking action. Source code, migrations, Git status,
and current test results override any stale historical note.

## 1. Project and stack

HustlyTasker is a backend-first workflow system for content-production teams
and agencies.

- Backend: Python 3.12, Django 6.1.2
- API: Django REST Framework 3.18.3
- Database: PostgreSQL 16
- ORM: Django ORM
- Local database workflow: Docker Compose with named volume
  `docker_postgres_data`
- Authentication foundation: Django server-side sessions, CSRF, DRF
  `SessionAuthentication`
- Default API access: DRF `IsAuthenticated`; public endpoints must explicitly
  use reviewed `AllowAny`
- Frontend: planned React/Next.js, no frontend source implemented

Do not replace this stack, start frontend, or introduce another framework
without explicit owner approval.

## 2. Current implementation status

### Backend implemented

- Modular Django apps for accounts, workspace, tasks, reviews, clients,
  finance, notifications, and audit.
- Fourteen concrete initial domain models and eight domain
  `0001_initial.py` migrations.
- Environment-based Django/PostgreSQL/security/mailer configuration and a safe
  `.env.example`.
- PostgreSQL Compose workflow preserving the named volume.
- Session authentication API:
  `/api/auth/csrf/`, `register/`, `login/`, `logout/`, and `me/`.
- DRF deny-by-default policy and reviewed public allowlist.
- Public JSON-only `/api/health/` liveness endpoint; legacy `/api/test/` is
  removed.
- Accepted Profile/Workspace architecture: Profile is the company/team tenant
  root; Workspace is the monthly operational scope; User remains global.
- `Profile` and `ProfileMembership` foundation with Profile roles, uniqueness,
  indexes, multi-owner/last-owner services and membership audit events.
- Transitional nullable `Workspace.profile`, protected Workspace owner
  deletion, and same-Profile validation for validated Workspace writes.
- Additive `workspace/0002_profile_workspace_foundation.py` in source; it has
  run only on disposable PostgreSQL test databases.
- Reviewable `documentation/RBAC_DESIGN.md` with the proposed capability
  matrix, tenant-scoped request/query/service boundary, Profile Invitation
  contract, planned routes, negative/concurrency tests, open decisions, and
  dependency-ordered implementation plan. It is not runtime behavior.

### Not implemented

- Applying Workspace `0002` to the development database
- Workspace lifecycle/invitation API
- Workspace/Profile RBAC and object-scoped querysets
- Owner approval of the seven residual RBAC groups covering Workspace roles,
  Profile Admin/lifecycle, Task visibility/contributor membership, account/
  membership lifecycle, Invitation identity/operations, and error/operator policy
- Project model/API
- Client/Profile, Workspace-scoped Invoice, public-link and soft-delete schema
  migrations
- Task, Review, Client, Finance, Notification, or Audit business APIs
- Account activation/OTP, password recovery, and logout-all
- Frontend
- Backend container image, production deployment, or CI pipeline

Most business app `views.py` files remain scaffolds. Workspace now has focused
foundation tests, but global DRF authentication still proves identity only; it
does not provide tenant authorization.

## 3. Completed tasks and verification evidence

| Task | Status | Evidence |
|---|---|---|
| HT-OPS-P0-01 dependency synchronization | COMPLETE | Clean Python 3.12 install, `pip check`, Django check, dependency versions verified on 2026-10-13. |
| HT-SEC-P0-02 environment hardening | COMPLETE | Development and production-like checks, fail-fast env cases, migration checks, PostgreSQL smoke on 2026-10-13. |
| HT-AUTH-P0-01 authentication foundation | COMPLETE | 19 authentication/session/CSRF/throttle/admin tests and API smoke passed on 2026-10-14. |
| HT-API-P0-03 DRF/health foundation | COMPLETE | Full suite 29/29 (19 auth + 10 API), checks, migration consistency, runserver health/auth smoke passed on 2026-10-15. The same suite and non-server checks passed again on 2026-10-16. |
| Permanent documentation/handover foundation | COMPLETE | Root `AGENTS.md` and this handover checkpoint created on 2026-10-16. |
| HT-DATA-P2-01 Workspace architecture design | COMPLETE / ACCEPTED | Source/reference audit, alternatives, ownership matrix, invariants and migration plan completed; owner approved all 11 decision groups on 2026-10-16. |
| PROFILE/WORKSPACE SCHEMA FOUNDATION | COMPLETE | Foundation implemented and verified: targeted Workspace tests 32/32 and full PostgreSQL suite 61/61 pass; `pip check`, system check and migration drift check pass. Owner authorized the subsequent design task; `0002` intentionally remains unapplied to development. |
| HT-RBAC-DESIGN-P0-01 capability/scoping/invitation design | DESIGN READY / OWNER REVIEW GATE | Full evidence-labeled design in `RBAC_DESIGN.md`; reconciled against all 11 approved groups (all now `MATCH`); seven residual review groups only; source/migration/database unchanged; current PostgreSQL migration/data state reconfirmed read-only on 2026-10-17. |

Latest foundation verification on 2026-10-17: targeted `apps.workspace` tests
passed 32/32 and the complete PostgreSQL suite passed 61/61. The full run
includes 19 Authentication and 10 API Foundation regression tests. `pip check`,
Django system check, and `makemigrations --check --dry-run` passed. See
`PROGRESS.md` for dated evidence.

For `HT-RBAC-DESIGN-P0-01` on 2026-10-17, the final reconciliation QA passed:
the 11-row table and seven open-group structure are present; all nine affected
files pass strict UTF-8/no-NUL/code-fence and secret-pattern checks; and
`git diff --check` passes with only line-ending conversion warnings. No backend
code changed, so the 32/32 and 61/61 results above were not relabeled as a new
run. The local venv references a missing Python 3.12 installation and no
`py`/`python` exists on PATH; no replacement environment or new container was
created for this design-only checkpoint.

## 4. Active task checkpoint

`HT-RBAC-DESIGN-P0-01` has all requested design deliverables and is
`DESIGN READY — PENDING OWNER APPROVAL`. Stop here; this status is not approval
to implement RBAC, Workspace, Invitation, or another business API.

Work completed:

- Re-read requirements, accepted decisions, current models/services/admin,
  migrations, API routing/settings/tests, and relevant legacy discovery. The
  design marks each rule as requirement, approved, current, proposed, or open.
- Added `documentation/RBAC_DESIGN.md` with a full Profile/Workspace capability
  matrix. It preserves approved Owner/Admin inheritance and ordinary-Member
  explicit Workspace access while treating Workspace Admin/Viewer/Owner action
  semantics as proposals pending approval.
- Reconciled the complete RBAC design against all 11 owner-approved
  architecture groups. The original findings were 1–3/5/10 `MATCH`, group 4 a
  labeling `CONFLICT`, and groups 6–9/11 `NOT DOCUMENTED` in part or whole.
  The conflict was corrected back to “at least one active Owner membership”;
  every missing approved boundary was added. All 11 now read as `MATCH` without
  asking the owner to approve them again.
- Defined a fail-closed per-request Profile context, scoped Workspace and
  child-resource querysets, same-tenant request-body resolution, and proposed
  non-enumerating `404`/`403`/generic `400` behavior.
- Defined service/transaction enforcement, Profile-first lock order, database
  versus service responsibilities, and controls for direct ORM, bulk writes,
  jobs, Django Admin, User deactivation, and platform-operator access.
- Identified a concrete pre-API issue: `update_profile_membership()` globally
  resolves membership ID; `add_workspace_member()` globally resolves Workspace
  ID and accepts an already-resolved unscoped target User before actor scope.
  They have no HTTP route today, but implementation must refactor both
  boundaries before exposure to avoid an IDOR existence oracle.
- Defined the Profile Invitation aggregate, recipient/authority boundary,
  `PENDING` terminal transitions, 256-bit token/hash-at-rest rules, CSRF and
  account binding, duplicate/replay/concurrency behavior, audit events,
  proposed routes, and negative tests. Invitation acceptance never creates a
  Workspace membership automatically.
- Defined dependency order from owner approval through safe `0002` apply,
  access primitives, membership-service refactor, minimal endpoints, future
  additive Invitation migration/API, and later business domains.
- Reconfirmed PostgreSQL through read-only SQL on 2026-10-17: only
  `workspace.0001_initial` is applied; 3 Users and 0 Profile, membership,
  Workspace, Task, Client, Invoice, Payment, or AuditLog business rows;
  `workspace.0002` remains unapplied. Existing Docker/PostgreSQL state was
  returned to stopped; no migration or data write occurred.

Work pending at this checkpoint:

- Owner review/edits of the seven genuinely open groups in
  `RBAC_DESIGN.md`: Workspace role/action ceiling; Profile Admin/lifecycle
  authority; Task visibility/contributor attribution; Profile/account/
  membership lifecycle; Invitation identity/role ceiling; Invitation
  operations/retention; and API error/operator policy.
- Development database migration apply is still a separate operational gate.
  Do not apply `0002` merely because the current inventory has no business rows.
- There is no blocker to reviewing the design. The unresolved owner decisions
  intentionally block implementation, not completion of this review package.

Deliberately not implemented in this design task:

- No access context, queryset selector, permission class, RBAC, or Workspace API.
- No Invitation model/migration/service/API or email delivery flow.
- No Client/Profile, Finance, public-link, AuditLog-tenant or soft-delete schema
  was added.
- No User/authentication mechanism, model, migration, database row, frontend,
  or runtime API contract was changed.

## 5. Current ownership facts and gaps

| Entity | Current source truth | Gap before business API |
|---|---|---|
| User | Global Django identity | Profile access is separate; no auth-model change. |
| Profile | Company/team tenant root exists in source | No soft-delete lifecycle or API. |
| ProfileMembership | Partial unique active Profile/User; inactive history; OWNER/ADMIN/MEMBER | Invitation lifecycle/API absent; aggregate last-owner invariant depends on service use; direct User deactivation/ORM mutation can bypass it. |
| Workspace | Nullable protected Profile FK plus transitional protected owner User | Development migration unapplied; FK remains nullable for safe legacy transition; old Workspace role/owner representation remains. |
| WorkspaceMember | Unique Workspace/User with OWNER/ADMIN/MEMBER/VIEWER; persistence validation plus audited direct-add service | No invitation lifecycle/API; bulk/raw writes remain outside the service boundary; inactive Profile membership does not erase historical WorkspaceMember rows. |
| Task | Required Workspace and creator User | Creator/member relationship is not enforced. |
| Assignment/Comment | Derive Workspace through Task | Actor membership is not enforced. |
| Deliverable/Review | Derive Workspace through Task | Uploader/reviewer membership is not enforced. |
| Client | No tenant FK | Cannot be safely tenant-filtered. |
| ShareLink | Client only; raw unique token | Client is global; no hash/revoke/capability/creator contract. |
| Invoice/Payment | Current schema still derives through global Client | Approved target is Invoice→Workspace plus same-Profile Client, but migration is not implemented. |
| Notification | User recipient | No structured tenant/resource context. |
| AuditLog | Optional User + generic entity ID | No reliable tenant path or target integrity. |

There is no current Workspace/business API, so the new foundation does not
claim complete tenant authorization. Django Admin currently uses global model
querysets and must be treated as a platform-operations surface, not a tenant
admin UI.

## 6. Accepted architecture decisions

The following are accepted and implemented:

- Modular Django architecture under `backend/apps/`.
- PostgreSQL with the existing Docker workflow.
- Django server-side session authentication for the current same-origin API.
- DRF session authentication plus global `IsAuthenticated` deny-by-default.
- Explicit reviewed `AllowAny` for health, CSRF bootstrap, registration, and
  login only.
- `/api/health/` is process liveness, not database readiness.

The owner also accepted these tenancy/business boundaries on 2026-10-16:

- Profile represents a company/team and is the tenant root; Workspace is its
  monthly operational scope.
- User may join multiple Profiles. Switching selected Profile is navigation,
  not authorization.
- Profile roles are OWNER/ADMIN/MEMBER. Profile Owner/Admin administer all
  Workspaces in that Profile; ordinary Members need explicit Workspace access;
  nothing is inherited across Profiles.
- Profiles support multiple equal Owners and always retain at least one active
  Owner; Owner changes are transactional and Admin cannot change Owners.
- Joining Profile requires invitation acceptance. Direct Workspace add is
  allowed only for an already-active Profile member; material changes are
  audited and active memberships do not duplicate.
- Client belongs to Profile; a Client has Projects; a Project may span monthly
  Workspaces through Tasks. Task remains in one Workspace and all referenced
  Client/Project/Workspace records must share one Profile.
- Invoice belongs to one Workspace and same-Profile Client; Payment belongs to
  Invoice. Numbering and detailed billing are deferred.
- Client Portal supports account and secure-link access; its link and Guest
  Review link are separate hashed, scoped, expiring and revocable principals.
  Client accounts receive no internal membership automatically.
- Soft delete is the target default for Profile, Workspace, Client, Project
  and Task; hard delete is controlled, finance/audit history is protected, and
  User departure does not cascade-delete business data. Retention duration and
  purge remain deferred.
- Migration requires inventory, no guessed mapping, backup/rehearsal for risky
  data, and new migrations only.
- High-level Task workflow is assignment → work → Deliverable → Review →
  approval/completion or revision/resubmission. Task completes only after its
  Deliverable is approved. Exact states, approvers and payroll trigger are
  deferred.

## 7. Approved target and remaining decisions

Accepted target:

```text
User (global identity)
  ↕ ProfileMembership
Profile / Organization (tenant root)
  ├─ Workspace (operational/monthly scope)
  │    └─ Task → Deliverable/Review
  ├─ Client / CRM → Project (may span monthly Workspaces through Tasks)
  ├─ Workspace → Invoice → Payment (Client must share Profile)
  └─ tenant AuditLog
```

Client Portal and Guest Review remain separate principals/link aggregates and
are not Workspace roles.

Still requires later task decisions:

RBAC owner-review gate (seven groups):

1. Workspace role vocabulary and action ceiling.
2. Profile Admin and Profile/Workspace lifecycle authority.
3. Task visibility and contributor-membership requirement.
4. Profile/account/membership lifecycle, including self-service eligibility,
   leave/rejoin, history, and account/session mechanics. Initial-Owner creation
   already exists and is not pending re-approval.
5. Invitation identity, onboarding, grant/management role ceiling, including
   whether invitations can ever request `OWNER` (proposal: no).
6. Invitation TTL/reinvite/throttle/delivery, inviter revalidation, optional
   combined UX that preserves the two fixed transitions, and record retention.
7. Non-enumerating error/`409` and platform-operator/Django Admin policy.

Separate downstream decisions: Invoice numbering/billing; Client Portal/Guest
Review exact capabilities/account linking/default expiry; retention/legal hold/
purge; and exact Task/Review states, approvers, and payroll trigger. An unknown
tenant mapping becomes a target-environment blocker only when inventory finds
such a row; the approved policy is already to never guess it.

Detailed proposal and owner-review checklist: `documentation/RBAC_DESIGN.md`.
Accepted rationale and proposal status: `documentation/DECISION_LOG.md`.

Current source/development state versus accepted target:
`documentation/DATABASE_SCHEMA.md`.

## 8. Git and uncommitted work to preserve

Repository evidence on 2026-10-17:

- Branch, `HEAD`, and local `origin/main` are `main` / `5e89971`. That existing
  owner commit contains the previously completed environment, authentication,
  API, schema-foundation, and initial RBAC-design work.
- This reconciliation did not commit, push, reset, rewrite history, edit
  backend source, or touch the database.
- `git status --short --untracked-files=all` currently reports exactly nine
  modified tracked documentation files and no untracked files:
  `CHANGELOG.md`, `DATABASE_SCHEMA.md`, `DECISION_LOG.md`, `HANDOVER.md`,
  `PROGRESS.md`, `PROJECT_CONTEXT.md`, `PROJECT_ROADMAP.md`, `RBAC_DESIGN.md`,
  and `REQUIREMENT_STATUS.md` under `documentation/`.
- `API_DOCUMENTATION.md` is unchanged because no runtime API contract changed.

Preserve all nine documentation changes. Before any future edit, rerun
`git status --short --untracked-files=all`; do not use reset/checkout/clean to
make the tree appear clean.

## 9. Environment setup and test commands

The complete Windows/PowerShell onboarding flow is in root `README.md`.

At this checkpoint on 2026-10-17, the development database was queried read-only and
contained 0 business rows and 3 User rows. The named volume was preserved.
Migration `workspace.0002_profile_workspace_foundation` was applied only in
disposable Django test databases and not in development. Future sessions must
inspect Docker and migration state rather than assume either is unchanged.

1. Copy `.env.example` to the ignored `.env` and fill only local values. Never
   paste real values into documentation or Git.
2. Load `.env` into the current PowerShell process using the validated loader
   block in `README.md`.
3. Start PostgreSQL without replacing its named volume:

   ```powershell
   docker compose --env-file .env -f docker/docker-compose.yml config --quiet
   docker compose --env-file .env -f docker/docker-compose.yml up -d postgres
   ```

4. Create/activate a fresh Python 3.12 virtual environment if the existing
   local venv is broken, then install:

   ```powershell
   py -3.12 -m venv backend/venv
   .\backend\venv\Scripts\Activate.ps1
   python -m pip install -r backend/requirements.txt
   ```

5. With environment variables loaded:

   ```powershell
   Set-Location backend
   python -m pip check
   python manage.py check
   python manage.py makemigrations --check --dry-run
   python manage.py test -v 2
   ```

`migrate --check` is expected to report the unapplied Workspace `0002` until an
approved development apply occurs. Do not run `migrate` against an unknown
database, reset the named volume, or reuse production credentials for tests.
Django tests must use a disposable test database.

## 10. Exact safe continuation

Current review gate: `HT-RBAC-DESIGN-P0-01` deliverables are ready. Stop before
Workspace API/RBAC/Invitation implementation until the owner approves or edits
the proposal in `RBAC_DESIGN.md`.

1. Owner reviews only the seven open decision groups in `RBAC_DESIGN.md`. Do
   not request re-approval of the reconciled 11 architecture groups; all now
   match the authoritative accepted decision.
2. Record accepted answers in `DECISION_LOG.md`; proposals remain proposals
   until then. Do not silently select defaults from legacy reference material.
3. If implementation is authorized, repeat Git/source/database inventory.
   Treat the prior 32/32 targeted and 61/61 full PostgreSQL runs as historical
   evidence and rerun checks after any source change.
4. Apply `workspace.0002` only as a separately approved operational step after
   target-specific inventory and backup policy. Preserve nullable legacy rows
   and never synthesize a Profile for unknown data.
5. Proposed first implementation slice of existing `HT-RBAC-P1-03` after
   approval: Tenant Access Context and Scoped Service Foundation. Implement
   scoped selectors/error mapping, refactor the two unsafe membership service
   boundaries, and add IDOR/concurrency tests before opening broad Workspace
   CRUD. Invitation schema/API follows only after its open decisions.

Do not implement Workspace API/RBAC, Invitation, Project/Client/Finance
migration, public-link flows, soft delete, Task workflow, or frontend in this
task. Do not commit, push, reset, rewrite history, or migrate development.
