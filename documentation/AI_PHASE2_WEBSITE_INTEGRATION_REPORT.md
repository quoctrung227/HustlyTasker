# HT-AI-MVP — Báo cáo Phase 2 Website Integration

**HT-AI-MVP — PHASE 2 OFFLINE INTEGRATION PASS — READY FOR FINAL QA AND CONTROLLED LIVE ACCEPTANCE**

## 1. Checkpoint bắt đầu

Ngày 01/12/2026, múi giờ Asia/Saigon. Nhánh `main`, HEAD `8fda401`.
Phase 2 bắt đầu với 28 file đã sửa và một báo cáo Phase 1 chưa track.
Khi resume, có 33 file sửa và báo cáo Phase 1 chưa track. Giữ nguyên các
thay đổi này và biên nhận cũ. Phase 1 đã có bằng chứng 471 test AI,
1.333 test frontend, 3 ca browser và 3 rehearsal. Các số liệu đó là
checkpoint lịch sử. Phạm vi Phase 2 gồm tích hợp website và kiểm thử offline.
Khi kết thúc, HEAD vẫn `8fda401`. Worktree có 34 file sửa và hai báo cáo
chưa track. Báo cáo Phase 1 giữ nguyên fingerprint. Không có file bị xóa
hoặc thay đổi staged.

## 2. Runner v2

Runner gọi Django API thật trên PostgreSQL riêng, dùng FFmpeg/ffprobe thật
để lấy mẫu clip synthetic và fake transport thay cho provider. Runner
xác minh JPEG, chế độ strict, nguồn tiêu chí v2, reservation trước từng lượt,
khoảng cách ít nhất 61 giây, usage/settlement, không fallback, thao tác duyệt
partial và lưu `estimated_hours=3.25` sau confirm. Biên nhận đặt trong
`.local_backups/HT-AI-MVP-VIDEO-MULTIFRAME/fake-<run-id>/`.

| Kịch bản v2 | Run ID | Kết quả |
| --- | --- | --- |
| `full` | `cdffad88d4814d01974604e3cd047620` | PASS, đủ ba khung, một synthesis |
| `empty-first` | `711810f6a22b4e41926d4185067cdbcb` | PASS, F1 thiếu bằng chứng, F2 cảnh báo mô tả rỗng, giữ F3 |
| `empty-two` | `6fb35fb2faa1426dafa0a0b1de9f50c2` | PASS, F1/F3 thiếu bằng chứng, giữ F2 |
| `malformed-first` | `4a4eaa2c3eab4da3a0cc371ae48fb8a5` | PASS, JSON F1 lỗi sau đối soát, F2/F3 tiếp tục |
| `empty-all` | `7b20ae35fe314141a25a0e01261afc03` | PASS, `NO_EVIDENCE`, không proposal hay Task |
| `malformed-middle` | `149da55931d747c6a42bbdb81f4f8cc4` | PASS, F2 lỗi, giữ F1/F3, consent và đúng một Task 3,25 giờ |
| `malformed-last` | `2bb24a79f2b549708bd3710a72e486c9` | PASS, F3 lỗi, giữ F1/F2, consent và đúng một Task 3,25 giờ |
| `malformed-all` | `cd3fdfd6eb21430dae4ec575110702fa` | PASS, 502, ba lượt đã đối soát, không proposal hay Task |
| `timeout` | `42d5af1a203b43bc9396221d0303d65d` | PASS, 504, dừng sau F1, giữ reservation |
| `rate-limited` | `16c4ba9d5a674c37ad621bbd38d7b6db` | PASS, 429 và `Retry-After: 61`, dừng sau F1 |
| `invalid-usage` | `61c37ac2f2354bfa979a1822d9181e6e` | PASS, 502, dừng sau F1, không điền usage |

Năm biên nhận đầu đã có trước khi resume. Sáu dòng cuối là test mới, mỗi
lệnh exit 0. Cả 11 báo 0 request thật và cleanup PASS. Các ca có synthesis
dự trữ 18.944 token. Kịch bản chỉ gửi ba lượt Vision dự trữ 13.824 token.
Ca dừng ở F1 giữ 4.608 token với `OUTCOME_UNKNOWN` trong ledger. Concurrent
confirm và tenant isolation được kiểm tra riêng qua Django/PostgreSQL.
Runner kiểm tra replay tuần tự để giữ nhịp provider.

## 3. Vấn đề phát hiện

- `max_frames` phản ánh cấu hình, trong khi upload thực tế chịu trần của
  một cửa sổ quota. Trang nay đọc thêm `max_frames_per_upload` và thông
  báo giới hạn trước khi người dùng gửi. Số khung trong kết quả lấy từ API.
- Feedback đã có sửa/sao chép gợi ý. Bổ sung chuyển gợi ý sang ô Thảo luận
  của Task hiện tại, giữ nội dung đang soạn và đưa focus về ô đó.
- Lượt browser đầu chờ thanh điều hướng desktop tại 375 px và hết 30 giây.
  Ca kiểm thử nay mở drawer mobile bằng bàn phím rồi dùng điều hướng chính.
  Thời gian chờ và các xác nhận nghiệp vụ được giữ nguyên.
- Typecheck phát hiện hai kiểm tra `.count` trên map fingerprint chưa
  chứng minh key tồn tại, cùng một `auth.user` nullable trong harness.
  Các assertion nay kiểm tra đủ bằng chứng trước khi đọc giá trị.

## 4. File Phase 2

| Phạm vi | File |
| --- | --- |
| Giới hạn video và kiểm thử API | `backend/apps/ai/video_services.py`, `backend/apps/ai/test_video_api.py` |
| UI và hợp đồng video | `frontend/src/features/ai/VideoGenerator.tsx`, `frontend/src/services/api/video-analysis.ts`, `frontend/src/services/api/video-analysis.test.ts`, `frontend/src/pages/task-generator.test.tsx` |
| Handoff vào thảo luận | `frontend/src/features/ai/FeedbackAnalyzer.tsx`, `frontend/src/features/ai/FeedbackAnalyzer.test.tsx`, `frontend/src/features/collaboration/TaskCollaboration.tsx`, `frontend/src/pages/tasks.tsx` |
| Browser | `frontend/e2e/ai-mvp.spec.ts`, `frontend/e2e/video-analysis.spec.ts` |
| Rehearsal | `scripts/run-ai-video-multiframe.ps1`, `scripts/ai_video_multiframe_rehearsal.py` |
| Tài liệu | `documentation/AI_PHASE2_WEBSITE_INTEGRATION_REPORT.md`, `documentation/HANDOVER.md`, `documentation/PROGRESS.md`, `documentation/AI_MVP.md`, `documentation/API_DOCUMENTATION.md`, `documentation/DATABASE_SCHEMA.md`, `documentation/CHANGELOG.md`, `documentation/PROJECT_ROADMAP.md`, `documentation/REQUIREMENT_STATUS.md`, `documentation/design-system/hustlytasker/MASTER.md` |

Thay đổi Phase 1 vẫn hiện cùng diff. Không stage, commit, push hoặc deploy.

## 5. Smart Task Generator từ văn bản

Quản lý mở **Tạo công việc bằng AI**, chọn **Dùng mô tả văn bản**, nhập
mô tả tiếng Việt, số việc hoặc thời hạn chung nếu cần. Bản nháp cho phép
chỉnh tên, mô tả, độ ưu tiên, thời hạn và số giờ. Chọn các dòng cần lưu
trước khi xác nhận. Loại bỏ đề xuất giữ trạng thái cuối, không tạo Task.
Các Task được tạo ở trạng thái `PENDING`, không có Assignment, Project,
hay Subtask. Reload đề xuất và Task dùng dữ liệu server theo scope.

## 6. Smart Task Generator từ video

Quản lý có thể chọn tệp bằng bàn phím hoặc kéo thả, xem trước cục bộ rồi
xác nhận quyền chia sẻ khung mẫu. Backend kiểm tra tệp, giới hạn 50 MiB,
120 giây, định dạng và codec. UI hiển thị trạng thái đang xử lý, số khung
và timestamp. Các quan sát, gợi ý dựng, nội dung cần xác minh xuất hiện
riêng. Quản lý bỏ chọn quan sát, duyệt từng gợi ý, thêm yêu cầu và đồng ý
dùng kết quả hạn chế trước khi gửi tổng hợp. Chỉ lưu Task khi xác nhận bản
nháp. Khi thiếu quan sát trực tiếp, có thể chuyển sang nhập văn bản.

## 7. Feedback Analyzer

Mở **Phân tích phản hồi** trong chi tiết Task. Có thể chọn từng bình luận,
chọn tất cả từ các trang đủ điều kiện, xem số đã chọn và bỏ chọn. Backend
kiểm tra scope và nguồn đã xóa. Kết quả phân loại vấn đề, độ nghiêm trọng
và trích dẫn nguyên văn, với gợi ý có thể sửa, sao chép hoặc bỏ. Dùng
**Đưa gợi ý vào bình luận** để chèn phần gợi ý đã sửa vào ô Thảo luận. Quản
lý có thể tiếp tục sửa bản nháp và bấm **Gửi bình luận**. Kết quả mô phỏng
vẫn chỉ để minh họa.

## 8. Endpoint, model và nơi ghi bình luận

Lệnh chuyển gợi ý chỉ thay đổi state React. Lệnh **Gửi bình luận** gửi
`POST /api/v1/profiles/{profile_id}/workspaces/{workspace_id}/tasks/{task_id}/comments/`
với `{ "content": "..." }` theo session và CSRF hiện có.
`CommentListView.post` kiểm tra `CommentWriteSerializer`, rồi gọi
`create_comment`. Service khóa scope hiện tại, lấy `task_id` từ URL đã
đối chiếu và `user_id` từ tài khoản đang đăng nhập. PostgreSQL ghi
`public.tasks_taskcomment.content`, cùng `id`, `task_id`, `user_id`,
`created_at`, `updated_at`; `edited_at` và `deleted_at` ban đầu là `NULL`.
Chuỗi giao dịch thông thường ghi `task.comment.created` và notification
đủ quyền nhận. Việc phân tích và soạn gợi ý không ghi vào Review, Task
hay bảng bình luận. Không có endpoint hoặc migration mới cho thao tác này.

Chromium chứng minh không phát sinh POST bình luận khi chuyển gợi ý. Sau
double-click **Gửi bình luận**, ghi nhận đúng một POST có CSRF, HTTP 201 và
đọc lại qua GET chi tiết cùng Task. Sau reload UI hiển thị nội dung đã lưu.
Fingerprint PostgreSQL tăng đúng một `TaskComment`, một `AuditLog` và một
`Notification` cho fixture. Task, Review, Deliverable và các bảng còn lại
khớp trước/sau thao tác gửi.

## 9. Nhiều khung hình trên website

`OPTIONS video-analyses/` phân biệt `max_frames` và
`max_frames_per_upload`. Giá trị sau dùng giới hạn cấu hình của Groq và
Vision trước usage/budget hiện tại. Một reservation Vision là
4.096 input + 512 output. Cửa sổ 6.000 TPM trống chứa tối đa một
reservation 4.608. Hai khung cần 9.216 và ba khung cần 13.824. Website
xử lý đồng bộ và không chờ sang cửa sổ khác. Nếu chưa đủ quota, backend
trả lỗi đã phân loại và giữ các hàng rào hiện có.

Decoder có giới hạn tổng 45 giây và timeout provider mặc định là 30 giây
mỗi request. Ba Vision với khoảng cách 61 giây cần ít nhất 122 giây trước
lượt thứ ba, kể cả khi chưa tính decode hoặc latency. Runner cô lập lấy
ba mẫu và chủ động giãn lượt. Nếu sau này cần ba khung qua website ở
6.000 TPM, thay đổi tối thiểu là quy trình tiếp tục có lưu tiến độ ở từng
cửa sổ quota, với idempotency và một UX chờ rõ ràng. Chưa triển khai.

## 10. Kiểm thử

| Phạm vi | Lệnh | Kết quả / exit | Bằng chứng |
| --- | --- | --- | --- |
| Django Video, Vision, confirm đồng thời | Lệnh PostgreSQL thứ nhất bên dưới | 51/51 PASS, 0 | `23921097740841059e57ee38d8237f0c` |
| Django Feedback, Generator, governance, TaskComment và migration | Lệnh PostgreSQL thứ hai bên dưới | 108/108 PASS, 0 | `57ae5083a83144578ea9d1163dbeada3` |
| Runner FFmpeg v2 | `& '.\scripts\run-ai-video-multiframe.ps1' -Scenario <tên>` cho từng ca ở mục 2 | 11/11 PASS, 0 mỗi lượt | Biên nhận `summary.json` và `result.json`, 5 đã có + 6 resume |
| Vitest Video/Generator | `npm.cmd test -- --maxWorkers=2 src/services/api/video-analysis.test.ts src/pages/task-generator.test.tsx` | 51/51 PASS, 0 | Hai file, chạy tại `frontend` |
| Vitest Feedback/collaboration | `npm.cmd test -- --maxWorkers=2 src/features/ai/FeedbackAnalyzer.test.tsx src/features/collaboration/TaskCollaboration.test.tsx src/services/api/feedback-analysis.test.ts src/services/api/collaboration.test.ts` | 275/275 PASS, 0 | Bốn file, chạy tại `frontend` |
| Chromium Text/Feedback + axe | `& '.\scripts\test-frontend-integration.ps1' -Suite ai-mvp-groq -BackendPort 8002` | 4/4 PASS, 0 | `507678ca20c24eb8a0bccbfd9cf2666a`, fake Groq, rerun sau type guard |
| Chromium Video + axe | `& '.\scripts\test-frontend-integration.ps1' -Suite video-analysis -BackendPort 8002` | 3/3 PASS, 0 | `6689dc0c4ba24e7aa4e026edcbe0375c`, fake decoder/transport, thực FFmpeg ở runner |
| Chromium Feedback nguồn lớn + axe | `& '.\scripts\test-frontend-integration.ps1' -Suite feedback-analyzer -BackendPort 8002` | 6/6 PASS, 0 | `99534b70b1ac4c4c8a7eb2dc01cfb784`, fixture; phân trang thật, CSRF, session và tenant |
| Lint | `npm.cmd run lint` | PASS, 0 | 137 file |
| TypeScript + production build | `npm.cmd run build` | PASS, 0 | `tsc --noEmit`, Vite; main chunk khoảng 733 kB |
| Django check và model drift | Chạy tự động trong `test-backend.ps1` và preflight development read-only | PASS, 0 | Chuỗi 48 migrations trên test và plan development trống |
| Git diff và báo cáo | `git -c core.safecrlf=false diff --check` và kiểm tra whitespace của Markdown mới | PASS, 0 | Đủ 15 mục và liên kết tài liệu nội bộ |

```powershell
& '.\scripts\test-backend.ps1' -TestLabel @('apps.ai.test_video_api','apps.ai.test_video_partial_replay','apps.ai.test_video_vision','apps.ai.test_live_generator.LiveGeneratorConcurrencyTests')
& '.\scripts\test-backend.ps1' -TestLabel @('apps.ai.test_feedback_api','apps.ai.test_live_feedback','apps.ai.test_live_generator.LiveGeneratorAPITests','apps.ai.test_governance.GovernanceConcurrencyTests','apps.tasks.test_comments','apps.tasks.test_comment_migrations')
```

Lượt Chromium khởi đầu có 3/4 và timeout ở bước tìm điều hướng mobile.
Biên nhận `fb0266a591b64bd0afc1104aabafb035` giữ ảnh và lỗi, mã exit launcher
cũ không còn trong phiên. Lượt sửa drawer `64dbf60f36d1405fa932fef293a49907`
đạt 4/4. Lượt build trước khi thêm type guard lỗi TypeScript, exit 2. Lượt
chạy cuối giữ nguyên assertion nghiệp vụ và đạt. Browser kiểm tra 375,
768, 1440 px và landscape, keyboard/focus và axe ở các màn hình liên quan.
Full regression và các ca Vitest không thuộc thay đổi Phase 2 chờ Phase 3.
Live, evaluation và Owner web acceptance chưa chạy.

## 11. Database, migration và cleanup

PostgreSQL development 16.14, `hustlytasker_db`, system ID
`7671936116369391654`, giữ 48 migrations, 35 bảng và plan trống. Hai snapshot
read-only `video-phase2-before-2268bb22b30243b0a407fe84ca6b7d8c` và
`video-phase2-after-ed22a525a83341248d890d93ff212766` khớp dữ liệu, bảng, cột,
constraints, indexes, sequences và migration history. Catalog xác nhận
`tasks_taskcomment`. Django check, no model drift và hậu kiểm exit 0.

Tất cả container, network và thư mục decoder tạm theo nhãn 11 runner đã
được dọn. Kiểm tra lại xác nhận không còn listener trên 11 cổng runner và
8002/5173, container/network/volume PostgreSQL test đã gỡ. Backend thường
không lắng nghe cổng 8000. `.env` giữ cùng fingerprint, được Git ignore và
không tracked. `.env.example`, migrations, governance và OpenAI adapter
giữ nguyên. Backup và biên nhận lịch sử được bảo toàn.

## 12. Giới hạn

Kiểm thử offline chỉ chứng minh hành vi tích hợp với dữ liệu synthetic.
Độ chính xác về graphic, typography, màu, sự thay đổi giữa các khung và
nội dung sinh ra trên Groq thật chờ kiểm tra riêng. Tĩnh ảnh mẫu không
chứng minh được FPS, font chính xác, mã màu hoặc chuyển động liên tục.
Trạng thái lịch sử của biên nhận và backup được giữ. Rủi ro SMTP/Groq key
đã ghi ở Phase 1 chưa thuộc phạm vi xử lý.

## 13. Cấu hình website

Dùng các launcher test dưới mục 10 để nghiệm thu offline. Chúng dùng
database riêng và fake transport. Kiểm tra các biến cho phép xác nhận `.env`
hiện chọn Groq/GPT-OSS, trần chung 6.000 TPM, cờ live bật từ trước, còn video
dùng mặc định tắt. Qwen, hạn mức Vision và timeout dùng mặc định. Test không
khởi động backend development bằng cấu hình đó. Việc Free tier còn quota
thực tế cần xác nhận riêng từ tài khoản trước một phiên live.
Khi có phê duyệt riêng cho website live, cấu hình server theo
[AI_MVP](AI_MVP.md) với `DJANGO_AI_PROVIDER=groq`,
`DJANGO_AI_MODEL=openai/gpt-oss-120b`,
`DJANGO_AI_VISION_MODEL=qwen/qwen3.8-27b`, `GROQ_API_KEY` trong môi trường
server riêng, `DJANGO_AI_GROQ_FREE_TIER_CONFIRMED`,
`DJANGO_AI_VIDEO_DECODER_IMAGE` đã pin và Docker hoạt động. Website thông
thường dùng `DJANGO_AI_CONTROLLED_LIVE=false` và cần bật các cờ
`DJANGO_AI_LIVE_ENABLED`, `DJANGO_AI_VIDEO_ENABLED` trong cửa sổ đã duyệt.
Tại trần hiện tại, trình duyệt thông báo một khung trong một cửa sổ rảnh.

## 14. Điều kiện Phase 3

Owner xem chứng cứ runner/browser, phần bảo toàn database và giới hạn
website một khung. Phase 3 rà soát hồi quy toàn hệ thống, kiểm tra lỗi chờ
Vitest nếu tái xuất hiện, đánh giá chất lượng và nghiệm thu hướng dẫn.
Mọi lượt provider thật cần phê duyệt riêng. Chỉ dùng biên nhận live mới
sau khi runner và chốt phiên có hợp đồng v2 đã được duyệt.

## 15. Kế hoạch live chưa thực thi

| Cửa sổ | Giới hạn lượt | Reservation tối đa |
| --- | ---: | ---: |
| Video cô lập | 3 Qwen + 1 GPT-OSS | 3 × 4.608 + 5.120 = 18.944 token |
| Text và Feedback tùy phê duyệt riêng | 1 GPT-OSS mỗi chức năng | 2 × 5.120 = 10.240 token |
| Tổng nếu duyệt cả hai | 6 lượt, tính cả lỗi | 29.184 token |

Xác nhận Groq Free, quyền cả hai model, quota và không có tiến trình đồng
thời. Giữ 6.000 TPM, mỗi lượt cách nhau ít nhất 61 giây và có kiểm tra quota
mới, không retry/fallback. Nghiệm thu bằng clip và input synthetic, đối
chiếu ground truth, provenance, usage và readback. Với website cá nhân,
kiểm tra phạm vi một khung trước. Phase 2 gửi 0 request provider thật.
