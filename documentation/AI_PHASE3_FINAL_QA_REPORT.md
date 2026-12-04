# HT-AI-MVP — Báo cáo Phase 3A Final QA

## 1. Checkpoint ban đầu

Phase 3A bắt đầu 01/12/2026 và resume ngày 02/12/2026, giờ Asia/Saigon.
Nhánh `main`, HEAD `8fda401` ở cả hai lần kiểm tra.
Working tree bắt đầu với 34 file sửa và hai báo cáo Phase 1/2 chưa track,
không có file bị xóa hoặc staged. Đã chụp trạng thái và fingerprint các
file đó trong `.local_backups/HT-AI-MVP-PHASE3-QA-d93e8fdb5e49/`, thư mục
Git bỏ qua. Bằng chứng Phase 1 và 2 được giữ làm checkpoint. Các biên nhận
live cũ thuộc những phiên đã kết thúc.

Khi resume, full Django và Vitest, build, lint, 14 mode Chromium cùng các
kiểm chứng guard đã có log và exit code. 36 file checkpoint ban đầu còn
khớp fingerprint tại thời điểm resume. Phase 3A bổ sung hai file của CLI
evaluation (validator và unit test), cập nhật hai selector Playwright,
và ghi hai báo cáo cùng các mục bàn giao. Không đổi runtime Django/React.

## 2. Full regression

Full backend chạy với `scripts/test-backend.ps1` trên network Docker
internal, PostgreSQL tạm và source mount chỉ đọc. `config.test_settings`
lọc cấu hình deployment và dùng email locmem. Frontend chạy toàn bộ
Vitest với hai worker, giống lần chạy Phase 1 thành công sau lỗi timing mặc
định. Browser dùng các launcher hiện có với database riêng cho từng
suite và Vite loopback. Mọi đường AI trong QA dùng fixture hoặc fake
transport. Resume dùng bằng chứng có sẵn cho toàn bộ backend, frontend và
14 browser mode đã xác minh, rồi tiếp tục các mode chưa có kết quả.

Full Django, Vitest và browser trong phạm vi được phép đều đạt.
Bài tái hiện blocker v1 và kết quả diễn tập v2 được lưu riêng.
[Báo cáo diễn tập v2](AI_PHASE3_CONTROLLED_LIVE_V2_REPORT.md)

## 3. Backend

```powershell
& '.\scripts\test-backend.ps1'
```

Lượt đầu `20250ffa46d645629612400f99134544` dừng trước test, exit 1.
PowerShell WinPS chuyển stderr thông thường của Docker build thành lỗi
terminating khi bọc launcher trong `2>&1 | Tee-Object`. Chạy lại cùng
launcher với stdout/stderr tách ở cấp process. Đây là lỗi cách ghi log,
chưa phải kết quả test Django. Giữ cả hai log.

Lượt đầy đủ `0856643e04d845a2bafbdd519f21684a` chạy **1.320/1.320 PASS**
trong 492,506 giây, exit **0**, không có lỗi hoặc skip được báo. Django
system check, dependency check, model drift và chuỗi 48 migration cô lập
đều PASS. Suite có AI/vòng đời video, Task/Review/Deliverable, TaskComment,
Invitation V2, Trash, tenant, Analytics, AuditLog và Notification. Các ca
kiểm thử Django của Trash có gọi purge nội bộ trên fixture dùng một lần.
Không chạy purge vận hành hoặc đụng dữ liệu development. Database của suite
đã được gỡ. Xem `backend-final.stdout.log`, `backend-final.stderr.log` và
`backend-final.exit` trong evidence directory ở mục 1.

## 4. Frontend

Chạy từ `frontend`.

```powershell
npm.cmd test -- --maxWorkers=2
npm.cmd run lint
npm.cmd run build
```

Build gọi `tsc --noEmit` trước Vite. Giữ assertion và timeout hiện có.

| Lệnh | Kết quả | Exit |
| --- | --- | ---: |
| `npm.cmd test -- --maxWorkers=2` | 1.338/1.338 PASS, 40 file, 182,82 giây. Các ca session stability và invitation qua trong full suite. | 0 |
| `npm.cmd run lint` | Biome kiểm tra 137 file. | 0 |
| `npm.cmd run build` | TypeScript và Vite PASS. Main chunk vẫn có cảnh báo vượt 500 kB. | 0 |

Chứng cứ trong `vitest.log`, `biome.log`, `build.log` và các file `.exit`
tương ứng. Sau khi chỉnh hai nhãn browser, chạy lại Biome và build, gồm
TypeScript. Cả hai exit 0. Main chunk 733,05 kB, còn cảnh báo kích thước.
Log `frontend-lint-final.*` và `frontend-build-final.*` nằm cùng batch
resume. Không tăng timeout hoặc giảm assertion.

## 5. Playwright và accessibility

Chạy `& '.\scripts\test-frontend-integration.ps1' -Suite <suite> -BackendPort 8002`
tuần tự. Mỗi suite tạo database/container riêng, bắt buộc Vite cổng 5173
riêng và dọn tài nguyên khi thoát. Phạm vi dự kiến gồm 23 mode từ launcher,
bao gồm fake Groq, fake OpenAI, video, feedback, account, workspace, Task,
Deliverable/Review, invitation, thông báo, analytics, Trash và smoke. Log
14 mode trước reset ở `.local_backups/HT-AI-MVP-PHASE3A-BROWSER-46d57ae405a245b4a6702bae009ad46d/`.
Lượt resume ghi vào `.local_backups/HT-AI-MVP-PHASE3A-BROWSER-RESUME-20261202/`.
Chỉ loại case browser có tên `eligible purge requires confirmation` vì
case đó thực sự gửi purge lên fixture. Các ca Trash còn lại giữ nguyên.
Browser audit dùng UI UX Pro Max và design system hiện tại để xem keyboard,
focus, axe và layout 375/768/1440 px cùng landscape tại các màn hình có test.

| Suite | PASS / đã chọn | Exit launcher / Playwright / Django |
| --- | ---: | --- |
| Fake Groq · `ai-mvp-groq` | 4/4 | 0 / 0 / 0 |
| `video-analysis` | 3/3 | 0 / 0 / 0 |
| `feedback-analyzer` | 6/6 | 0 / 0 / 0 |
| `foundation` | 6/6 | 0 / 0 / 0 |
| `work-management` | 7/7 | 0 / 0 / 0 |
| `collaboration` | 7/7 | 0 / 0 / 0 |
| `acceptance` | 1/1 | 0 / 0 / 0 |
| `account-security` | 1/1 | 0 / 0 / 0 |
| `onboarding` | 3/3 | 0 / 0 / 0 |
| `ai-generator` | 4/4 | 0 / 0 / 0 |
| `ai-disabled` | 1/1 | 0 / 0 / 0 |
| `feedback-disabled` | 1/1 | 0 / 0 / 0 |
| Fake OpenAI · `ai-mvp` | 4/4 | 0 / 0 / 0 |
| `task-stability` | 4/4 | 0 / 0 / 0 |
| `members` | 4/4 | 0 / 0 / 0 |
| `workspace-members` | 4/4 | 0 / 0 / 0 |
| `invitation-delivery-failure` | 2/2 | 0 / 0 / 0 |
| `workspace-inheritance` | 4/4 | 0 / 0 / 0 |
| `task-brief` | 4/4 | 0 / 0 / 0 |
| `task-ux` | 4/4 | 0 / 0 / 0 |
| `reassign-analytics` | 4/4 | 0 / 0 / 0 |
| `invitation-v2` sau sửa nhãn | 7/7 | 0 / 0 / 0 |
| `trash` sau sửa nhãn, loại một ca purge | 6/6 | 0 / 0 / 0 |
| **Tổng 23 suite** | **91/91** | **0 / 0 / 0** |

Lượt đầu Invitation V2 exit 1 sau khi đã kiểm tra trang kết quả và
số lựa chọn bằng 0. Locator vẫn chờ tiếng Việt cũ về tên đăng nhập.
Một lượt Trash không khởi động Playwright do PowerShell bỏ đối số `--`
khi đi qua wrapper. Lượt Trash có bộ lọc đúng chạy hai ca PASS rồi exit 1
ở locator cho nút Workspace đã đổi thành **Xóa không gian làm việc**.
Sửa hai chuỗi dự kiến để khớp UI hiện tại, giữ so khớp nguyên văn, timeout
và kiểm tra trạng thái HTTP. Chạy lại hai suite chính thức, với Trash
chuyển trực tiếp `--grep-invert "eligible purge requires confirmation"` vào
Playwright. Hai lần khởi động launcher trung gian dừng trước test vì
execution policy của tiến trình con và sandbox chặn Docker. Hai lượt cuối
`ba8cabb9e0714a26891abd4f8cbd8752` và
`b272bd3c2d1240168e6ceffda477c048` đều exit 0 và báo cleanup. Lượt cuối
mỗi suite không có ca fail, skip hoặc chưa chạy trong số đã chọn. Ghi kết
quả vào `browser-verified-results.json` và log `*-verified.*`.
[Spec Invitation V2](../frontend/e2e/invitation-v2.spec.ts) ·
[Spec Trash](../frontend/e2e/trash.spec.ts)

## 6. Security audit

- Đọc source về session/CSRF, actor/RBAC và tenant. Synthesis chọn bằng
  chứng từ bản phân tích còn TTL. Confirm có khóa và giao dịch, đề xuất
  hoặc replay không tự tạo thêm Task. Nút Feedback chỉ điền bản nháp;
  nhấn gửi dùng POST bình luận hiện có, xác minh lại scope và quyền.
- `test_settings` loại biến deployment trước khi load test settings.
  Backend PostgreSQL test chỉ dùng bridge internal. Browser có một bridge
  HTTP riêng bind loopback, thay transport đã chọn và chặn transport còn
  lại ở tầng provider. Các bài test media dùng phạm vi test,
  decoder mạng `none` và thư mục tạm có cleanup. Test lịch sử của chốt chạy
  keyless trong Docker `--network none`. Không nạp giá trị API key vào log.
- Fake Groq/OpenAI browser xác minh chỉnh bản nháp, xác nhận/từ chối, reload
  và đọc lại Task 3,25 giờ. Luồng Analyzer dùng hai ảnh chụp fingerprint
  database test để xác minh chuyển gợi ý chưa ghi dữ liệu, sau đó double-click
  gửi đúng một POST. `TaskComment`, AuditLog và Notification tăng mỗi bảng
  một dòng, còn fingerprint của Task, Review, Deliverable và các model còn
  lại khớp qua bước gửi. Đây là kiểm tra nút gửi và scope hiện tại.
- Django kiểm tra tenant, RBAC, CSRF, TTL, xác nhận đồng thời, replay và
  rollback. Runner fake v2 từ Phase 2 kiểm tra decoder thật và thu dọn file
  tạm trên cùng source. Không khởi động lại runner đó trong resume.
- Không cấp key thật vào test settings hoặc guard probe. Hậu kiểm chỉ in
  trạng thái hiện diện của Groq key. Rủi ro lịch sử của credential SMTP/Groq
  vẫn chưa xử lý trong Phase 3A.

## 7. Database integrity

Trước QA, read-only preflight xác minh `hustlytasker_db`, PostgreSQL 16.14,
system ID `7671936116369391654`, 48 migrations và 35 bảng. Plan `[]`, Django
check và model drift exit 0. Tên snapshot `video-phase3-before-d93e8fdb5e49`.
Snapshot resume `video-phase3-resume-c96c0798edac4b61ad6759bec66e2762`
và snapshot cuối `video-phase3-after-36f78b54297e4e16898c450b65d80be7`
khớp toàn bộ dữ liệu, bảng, cột, constraints, indexes, sequences và
migration history so với đầu Phase 3A. Phép đối chiếu dữ liệu bao gồm
Task, Review, Deliverable, TaskComment và AuditLog. Hậu kiểm vẫn có 48
migrations, 35 bảng, plan `[]`, Django check và model drift exit 0.
Các tiến trình read-only buộc tắt live. `.env` có cùng fingerprint với
Phase 2, được Git bỏ qua và chưa được track.

Hậu kiểm Docker trả về 0 container, network và volume có các nhãn test
frontend, backend, decoder và probe guard. Không còn worker QA, thư mục
decoder tạm hoặc listener cổng 8000, 8002, 5173. Bằng chứng nằm trong
`final-preservation.json` của batch resume. Hậu kiểm exit 0.

Đã đối chiếu chỉ đọc file backup development
`hustlytasker_development_20261128T053845Z.dump` ngoài repository. Kích thước
và SHA-256 khớp `backup-rehearsal-result.json`, exit 0. Biên nhận cũ và
11 rehearsal v2 của Phase 2 vẫn có mặt. Không còn thư mục decoder `tmp-*`
trong khu vực rehearsal đó khi resume.

## 8. Evaluation

**Bộ Owner 100 tình huống BLOCKED.** Kiểm kê đường dẫn hiện có tìm được
0 manifest/kết quả Owner đủ điều kiện. Tài liệu ghi kế hoạch 50 Generator
và 50 Feedback. Chưa xác minh nhóm dự án, actual_hours hoặc người chấm
độc lập. Ground truth hiện có chỉ gồm một video synthetic 6 giây và ba
khung chú giải. Ba fixture Groq trong testdata là replay lịch sử.

Harness có thể đánh giá batch từ input và output đã lưu, giới hạn 1.000
ca mỗi manifest và 20 MiB mỗi file. Ghép giờ bằng ID ca và `item_n`. Ước
lượng null, missing hoặc thiếu cặp actual hợp lệ không vào MAE. Rubric hiện
tại là `single_owner`. Độ đúng ngữ nghĩa, nhận xét bỏ sót và nội dung sai
cần người chấm. Schema, exact quote và MAE chỉ kiểm tra các đặc tính định lượng.

Đã sửa validator nhãn model để chấp nhận namespace của
`openai/gpt-oss-120b`, giữ giới hạn 64 ký tự và validator ID ca. Trước sửa,
CLI exit 2 `INVALID_MODEL_LABEL`. Sau sửa, 4/4 unittest exit 0. Chạy CLI
`--mode mock` bằng 50+50 fixture synthetic lặp lại trong Docker không mạng,
100/100 qua kiểm tra hợp đồng, một cặp synthetic được ghép để kiểm tra phép
tính MAE, exit 0. Không có số MAE thực hay đánh giá chất lượng Owner từ
fixture. Mode `live` của harness chỉ đọc output đã lưu, nhãn mode không xác
minh nguồn độc lập. [Nguồn harness](../scripts/evaluate_ai_mvp.py) ·
[Test harness](../scripts/test_evaluate_ai_mvp.py)

Lệnh kiểm tra trong container không mạng với source mount read-only.

```text
python -B -m unittest discover -s scripts -p test_evaluate_ai_mvp.py -v
python -B scripts/evaluate_ai_mvp.py --mode mock --generator-cases <mock-cases> --generator-results <mock-results> --feedback-cases <mock-cases> --feedback-results <mock-results>
```

## 9. Tài liệu Groq

Tài liệu công khai đã đối chiếu ngày 01/12/2026, kiểm tra lại danh sách
model, strict schema và quota ngày 02/12/2026. Qwen 3.8 27B được liệt kê
Preview, GPT-OSS 120B được liệt kê Production trên Groq. Giá trị này không
xác minh quyền model hay quota của project. Qwen nhận tối đa ba ảnh, mỗi
ảnh được tài liệu hóa 2.048 input token. Cả hai model có strict JSON
Schema theo tập con Groq hỗ trợ. Quota tài khoản, usage/reasoning và giá
tham chiếu được dẫn chi tiết trong kế hoạch live.
[Groq Vision](https://console.groq.com/docs/vision) ·
[Structured Outputs](https://console.groq.com/docs/structured-outputs) ·
[Rate Limits](https://console.groq.com/docs/rate-limits) ·
[Reasoning](https://console.groq.com/docs/reasoning) ·
[Live plan](AI_PHASE3_LIVE_ACCEPTANCE_PLAN.md)

## 10. Live preflight ban đầu

**Bằng chứng lịch sử — BLOCKED trước dispatch.** Chốt live cũ chỉ chấp nhận schema
`hustlytasker_video_task_plan_v1`. Đường synthesis hiện tại tạo schema v2,
với `completion_refs` và phạm vi frame do lựa chọn đã duyệt quyết định.
Container keyless `--network none` chạy adapter hiện tại ở fake mode và
xác minh `SYNTHETIC_ADAPTER_INPUT`, `attempt_count=0`, fake transport calls
`0`. Bài tái hiện exit 0, xác nhận chặn đúng. Bài kiểm tra này không mở một
phiên live hoặc đổi chốt lịch sử.

Read-only preflight báo `GROQ_KEY=present`. `.env` trước đó có cờ live bật;
fingerprint hiện tại vẫn khớp. Các tiến trình QA ép offline hoặc thay bằng
fake transport. Có key và model xuất hiện trong tài liệu chưa xác minh
quyền dùng model, Free tier hay quota còn lại của project.

`python -B -m unittest test_ai_video_multiframe_live_guard test_ai_video_acceptance_guard`
trong container `--network none` chạy 29 test method, exit 1 và báo sáu failure entries ở ba
method. Các lỗi ở `test_all_content_failures_allow_no_synthesis`,
`test_continuation_allows_distinct_slots_only_after_reconciling_content_failure`
(bốn subtest) và `test_partial_window_permits_only_one_explicit_reviewed_text_after_invalid_f3`.
Các test cũ kỳ vọng `observations: []` ném lỗi content. Đường hiện tại lưu
thiếu bằng chứng có usage đối soát. Các kiểm tra Phase 2 của runner fake
v2 bao phủ hành vi dự kiến, nhưng không xác minh chốt egress live v2.

Log `guard-unittest.log` và `guard-v2-contract.log` nằm trong thư mục
evidence ở mục 1. Kế hoạch tách rõ điều kiện kỹ thuật còn thiếu và phê
duyệt Owner. Đợt tiếp theo sử dụng chốt v2 với transport giả và lưu kết
quả riêng. [Kế hoạch live](AI_PHASE3_LIVE_ACCEPTANCE_PLAN.md) ·
[Diễn tập v2](AI_PHASE3_CONTROLLED_LIVE_V2_REPORT.md)

## 11. Số request dự kiến

Tối đa ba lượt Qwen cho F1/F2/F3 và một lượt GPT-OSS cho synthesis. Tổng
tối đa **4 request**, tính cả lỗi. Kết quả không đủ bằng chứng có thể dừng
ở ít hơn bốn. Chỉ sử dụng clip synthetic được pin và database riêng. Website
thông thường ở cấu hình hiện tại chỉ phân tích một khung mỗi lượt upload.

## 12. Token reservation

Vision 4.096 input + 512 output = 4.608 mỗi lượt. Synthesis 4.096 + 1.024 =
5.120. Tổng tối đa 18.944 token, trần 6.000 TPM, một JPEG mỗi lượt và
giãn tối thiểu 61 giây. Dừng theo điều kiện quota, timeout, usage mơ hồ,
refusal hoặc thiếu nguồn. Giá tham chiếu và chi phí thực trả được ghi riêng.

## 13. Rủi ro và giới hạn

- **Đã xử lý offline** · Guard, runner và launcher tương thích v2 đã
  diễn tập fail-closed với fake transport. Chủ tài khoản vẫn cần duyệt
  phép chạy live riêng. Latch và biên nhận cũ được bảo toàn.
- **High** · Chất lượng Groq live mới chưa được đo. Kết quả fake và replay
  chỉ xác minh hành vi kỹ thuật và tình huống đã biết.
- **Medium** · Ba frame chỉ chứng minh điểm lấy mẫu, chưa cho phép suy ra
  chuyển động liên tục, font tuyệt đối hoặc âm thanh. Qwen hiện ở Preview.
- **Medium** · Bộ Owner, actual_hours và rater độc lập cần được cung cấp
  trước khi đánh giá có thể dùng cho kết luận đồ án.

## 14. Owner cần xác nhận

Sau khi chốt v2 được diễn tập an toàn, Owner cần phê duyệt một phiên riêng,
xác nhận Free tier, model permissions, quota còn lại, không có tiến trình
đồng thời, tối đa bốn lượt và ngân sách 0 USD. Việc đánh giá 100 ca cần một
manifest đã duyệt cùng outputs, actual_hours và nguồn chấm. Nghiệm thu
website và Feedback có phạm vi khác với lượt video cô lập này.

## 15. Kết luận

**HT-AI-MVP — PHASE 3A FINAL OFFLINE QA PASS — CONTROLLED LIVE V2 READY — AWAITING OWNER APPROVAL.**
Các suite ứng dụng đã đạt trong phạm vi đã chọn. Kiểm thử guard 38/38,
launcher 17/17 và end-to-end fake 13/13 đạt. Hậu kiểm dữ liệu, cleanup
và `git diff --check` đạt. Phase 3A gửi 0 request Groq/OpenAI thật.

Owner Review Gate còn chờ xác nhận một phiên live riêng. Bộ dữ liệu
evaluation Owner, chất lượng live và nghiệm thu website vẫn đang chờ.
[Bằng chứng v2](AI_PHASE3_CONTROLLED_LIVE_V2_REPORT.md)
