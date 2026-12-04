# HT-AI-MVP — Kế hoạch nghiệm thu website cuối

Kế hoạch dưới đây lưu phạm vi Owner đã duyệt. Phiên website đã đóng
sau ba lượt Groq, với kết quả Text PASS, Video FAIL và Feedback FAIL.
[Báo cáo nghiệm thu và biên nhận](AI_FINAL_WEBSITE_ACCEPTANCE_REPORT.md)

**FEATURE FREEZE — KẾ HOẠCH SẴN SÀNG — CHỜ OWNER DUYỆT LIVE VÀ MÔI TRƯỜNG CÔ LẬP**

Ngày 02/12/2026, giờ Việt Nam. Phạm vi gồm Text Generator, Video Generator
và Feedback Analyzer trên website hiện có. Phiên chuẩn bị gửi **0 request
model thật**. Run Phase 3B, biên nhận và latch đã đóng được giữ nguyên.
[Kết quả Phase 3B](AI_PHASE3B_CONTROLLED_LIVE_ACCEPTANCE_REPORT.md)

## 1. Kết quả kiểm tra trước nghiệm thu

| Hạng mục | Kết quả |
| --- | --- |
| Phần mềm và dữ liệu mẫu | Vite dependencies, image test backend và decoder FFmpeg đã pin có trên máy. Clip synthetic khớp SHA-256 `337794282162c037c97b1dbc3717ba0788fca91109d9c2cb8dfa39e7cc6be633`. |
| Cấu hình development, chỉ đọc | Groq và GPT-OSS đúng model, key có định dạng hợp lệ, cờ xác nhận Free bật, `DJANGO_AI_CONTROLLED_LIVE=false`. Cả hai trần TPM hiệu lực là 6.000. Cấu hình này hướng tới PostgreSQL development. |
| Video | Model mặc định của source là Qwen 3.8 27B. File local chưa có cờ bật video hoặc image decoder. Với bộ cap đã xác minh, trần app mỗi upload là một frame khi video sẵn sàng. |
| Startup | Chưa có listener ở 8000, 8001, 5173 hoặc 5174 tại thời điểm kiểm tra. Docker chỉ có PostgreSQL development trong các container app tìm thấy. Không có container của hai harness browser và video v2. Chưa có PostgreSQL synthetic sẵn schema để chạy phiên website. |
| PostgreSQL development | Kiểm tra chỉ đọc exit 0, PostgreSQL 16.14, 48 migrations, plan trống, Django check và model drift đạt. 0 `HELD`, 0 dispatch chưa đối soát, 0 active bucket. Hash `.env` trước/sau khớp. Các cờ live/video tắt trong tiến trình kiểm tra. |
| Bằng chứng tái sử dụng | Phase 3A ghi 1.320 backend, 1.338 frontend và 91 ca Chromium đã chọn. Bản sửa synthesis ghi 86/86 Django và 52/52 Vitest, typecheck và lint đạt. Phiên chuẩn bị không chạy lại các suite này. |

Biên nhận kiểm tra chỉ đọc ở
`.local_backups/HT-AI-MVP-VIDEO-ROLLOUT/video-phase3c-website-prep-20261202-674f49d2-process.json`.

Groq hiện có tài liệu cho cả hai model. Qwen 3.8 27B ở trạng thái
Preview. Để duyệt live, Owner xác nhận riêng Free tier, quyền sử dụng cả
hai model và quota còn lại của tổ chức/dự án. Cờ ứng dụng và định dạng
key chỉ là kiểm tra cấu hình local. Quota ngoài hệ thống lấy từ Groq
Console, gồm RPM/RPD/TPM/TPD và ITPM/OTPM nếu có. Kiểm tra các ứng dụng
khác dùng cùng hạn mức trước khi mở phiên.
[GPT-OSS 120B](https://console.groq.com/docs/model/openai/gpt-oss-120b) ·
[Qwen 3.8 27B](https://console.groq.com/docs/model/qwen/qwen3.8-27b) ·
[Groq Rate Limits](https://console.groq.com/docs/rate-limits)

[Kết quả browser Phase 3A](AI_PHASE3_FINAL_QA_REPORT.md) ·
[Kết quả sửa ngân sách](AI_PHASE3B_SYNTHESIS_BUDGET_FIX_REPORT.md) ·
[Luồng cài đặt frontend hiện có](FRONTEND_GUIDE.md)

## 2. Môi trường và điều kiện mở phiên

Sử dụng một PostgreSQL cô lập đã có đủ schema, gồm `ai.0002` đến
`ai.0005`, và chỉ chứa dữ liệu synthetic. Xác minh container, cổng
loopback riêng, tên database, system ID khác development, migration
history và ledger sạch. Chuẩn bị quyền và fixture theo mô hình của
`seed_fixtures`. Môi trường đi với phiên mới, giữ lại phạm vi từng
tổ chức và workspace của fixture. Nếu chưa có PostgreSQL synthetic
sẵn schema, dừng trước khi khởi động live. Bước chuẩn bị PostgreSQL
cần Owner duyệt riêng nếu cần cấp thêm môi trường.
[Fixture và scope hiện có](../scripts/frontend_integration.py)

Launcher `test-frontend-integration.ps1` đã kiểm chứng hai suite
`ai-mvp-groq` và `video-analysis` bằng fixture. Launcher dây chuyền này
chạy fake transport và dọn database khi kết thúc. Dùng kết quả suite
đó làm bằng chứng offline. Phiên website live dùng route bình thường
qua Django và Vite hiện có, với tiến trình Django riêng hướng đúng
PostgreSQL synthetic. `start-backend-dev.ps1` ràng buộc database
development nên không dùng lệnh đó để chọn database nghiệm thu. Không
chạy migration, phục hồi backup development, mở lại latch v2 hoặc đưa
thông tin từ database development vào fixture.
[Launcher offline](../scripts/test-frontend-integration.ps1) ·
[Kiểm tra database trong launcher development](../scripts/start-backend-dev.ps1)

| Tài khoản synthetic dự kiến | Dữ liệu và quyền |
| --- | --- |
| `ai_manager.<run_id>@example.test` | Owner của `AI ai_manager Integration`, có quyền quản lý Task trong `AI ai_manager Workspace`. Workspace bắt đầu chưa có Task AI. Dùng cho Text và Video, ghi số Task trước mỗi lần xác nhận. |
| `analyzer_manager.<run_id>@example.test` | Workspace Admin trong `Feedback analyzer_manager Workspace`, mở `Feedback analyzer_manager Task`. Có review và bình luận synthetic để đối chiếu. |
| `ai_viewer.<run_id>@example.test` | Viewer của workspace Generator. Dùng để kiểm tra quyền bằng UI/GET, với 0 request provider. |

Các tên trên là quy ước fixture, chưa có tài khoản được tạo trong phiên
này. Tạo hoặc nhận thông tin đăng nhập qua kênh riêng của môi trường
cô lập sau phê duyệt. Chỉ cấu hình key Groq trong tiến trình Django.
Đừng lưu key hoặc mật khẩu fixture vào tài liệu, React, ảnh hay log.
Mở một browser profile riêng cho phiên nghiệm thu để tránh dùng cookie
development trên cùng hostname.

### Cấu hình cần Owner duyệt cho tiến trình Django cô lập

| Biến | Giá trị hoặc điều kiện |
| --- | --- |
| `DJANGO_ENVIRONMENT`, `DJANGO_DEBUG`, `DJANGO_ALLOWED_HOSTS` | `development`, `false`, `127.0.0.1,localhost`. Giữ SessionAuthentication/CSRF và Vite proxy cùng origin. |
| `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_HOST`, `POSTGRES_PORT`, `DJANGO_SECRET_KEY` | Chọn PostgreSQL và thông tin riêng của môi trường synthetic, qua cơ chế nạp env riêng tư. |
| `DJANGO_MAILER_BACKEND`, `DJANGO_TRASH_PURGE_ENABLED`, `DJANGO_AI_FIXTURE_ENABLED` | `django.core.mail.backends.locmem.EmailBackend`, `false`, `false`. |
| `DJANGO_AI_LIVE_ENABLED`, `DJANGO_AI_PROVIDER`, `DJANGO_AI_GROQ_FREE_TIER_CONFIRMED` | `true` chỉ trong phiên được duyệt, `groq`, `true` sau khi Owner xác nhận Free. `GROQ_API_KEY` cung cấp riêng cho tiến trình này. |
| `DJANGO_AI_MODEL`, `DJANGO_AI_GROQ_MAX_INPUT_TOKENS`, `DJANGO_AI_GROQ_MAX_OUTPUT_TOKENS` | `openai/gpt-oss-120b`, `4096`, `1024`. |
| `DJANGO_AI_CONTROLLED_LIVE` | `false` ở chế độ website thông thường. Cờ `true` chặn Video và ràng buộc payload text theo smoke riêng. RBAC, idempotency, ngân sách và rolling quota của website vẫn được thực thi. |
| `DJANGO_AI_VIDEO_ENABLED`, `DJANGO_AI_VIDEO_MAX_FRAMES`, `DJANGO_AI_VISION_MODEL` | `true`, `1`, `qwen/qwen3.8-27b`. Xác nhận `max_frames_per_upload=1` từ OPTIONS trước upload. |
| `DJANGO_AI_VIDEO_DECODER_IMAGE`, `DJANGO_AI_VIDEO_DOCKER_PATH` | `sha256:f529c35eed942e689345ce3aa4cd82291b726f0cf142c183f79fe4aa70ab2f21`. Docker CLI nội bộ phải phân giải được từ PATH hoặc đường dẫn tuyệt đối đã xác minh. |
| `DJANGO_AI_VISION_MAX_INPUT_TOKENS`, `DJANGO_AI_VISION_MAX_OUTPUT_TOKENS` | `4096`, `512`. |
| `DJANGO_AI_GROQ_TOKENS_PER_MINUTE`, `DJANGO_AI_VISION_TOKENS_PER_MINUTE` | `6000`, `6000`. Kiểm tra quota request/ngày và token/ngày còn đủ manifest. |
| `DJANGO_AI_GLOBAL_REQUEST_LIMIT` | Đề xuất `4` cho database cô lập sạch, dùng giới hạn GLOBAL của governance hiện có. Nếu đã có bucket khác cấu hình, dừng để kiểm tra môi trường. |

Global bucket của Groq đếm chung các tính năng trên database đó, kiểm
soát tối đa bốn reservation. Giới hạn từng bước trong manifest dựa thêm
vào trình tự bấm, kết quả HTTP và đối soát ledger. Một người thao tác
tuần tự. Không chạy công cụ replay, song song hoặc tự động nhấn lại.

[Settings](../backend/config/settings.py) ·
[Synthesis và budget chung](../backend/apps/ai/governance.py) ·
[Điều kiện Vision](../backend/apps/ai/video_vision.py) ·
[Trần số frame](../backend/apps/ai/video_services.py)

### Khởi động sau khi các điều kiện đã đạt

Từ PowerShell dành riêng cho Django, dùng env process đã duyệt và xác
minh target PostgreSQL synthetic trước mọi lệnh. Giữ key ngoài command
line và log. Lệnh dưới giả định máy đã có venv và DB có đủ schema.

```powershell
Set-Location D:\da\HustlyTasker\backend
.\venv\Scripts\python.exe manage.py check
.\venv\Scripts\python.exe manage.py showmigrations --plan
.\venv\Scripts\python.exe manage.py shell -c "from django.conf import settings as s; print('text', s.AI_GROQ_MAX_INPUT_TOKENS, s.AI_GROQ_MAX_OUTPUT_TOKENS); print('vision', s.AI_VISION_MAX_INPUT_TOKENS, s.AI_VISION_MAX_OUTPUT_TOKENS); print('shared/vision TPM', s.AI_GROQ_TOKENS_PER_MINUTE, s.AI_VISION_TOKENS_PER_MINUTE)"
.\venv\Scripts\python.exe manage.py runserver 127.0.0.1:8001 --noreload
```

Từ terminal frontend riêng dùng proxy trỏ đúng backend cô lập.

```powershell
Set-Location D:\da\HustlyTasker\frontend
$env:DJANGO_API_TARGET = 'http://127.0.0.1:8001'
npm.cmd run dev -- --host 127.0.0.1 --port 5174 --strictPort
```

Mở `http://127.0.0.1:5174`. Kiểm tra `GET /api/health/` qua backend lẫn
Vite, đăng nhập actor synthetic, mở workspace đã duyệt và dùng
`OPTIONS` tại endpoint `task-proposals/` và `video-analyses/` để
kiểm tra readiness. Video phải báo `enabled=true` và
`max_frames_per_upload=1`. Mở Task fixture để kiểm tra bảng **Phân tích
phản hồi** nhận readiness AI từ workspace. Kiểm tra AI mode Groq và
cap thực tế từ tiến trình đang phục vụ, giữ các thao tác kiểm tra này
ngoài lượt provider.
[Vite proxy](../frontend/vite.config.ts) · [Hợp đồng API](API_DOCUMENTATION.md)

## 3. Manifest đưa Owner duyệt

| Slot | Hành động | Model qua Groq | Input | Output | Reservation |
| ---: | --- | --- | ---: | ---: | ---: |
| 1 | Text Generator, tạo đề xuất | `openai/gpt-oss-120b` | 4.096 | 1.024 | 5.120 |
| 2 | Video Generator, phân tích một frame | `qwen/qwen3.8-27b` | 4.096 | 512 | 4.608 |
| 3 | Video Generator, tổng hợp bản nháp | `openai/gpt-oss-120b` | 4.096 | 1.024 | 5.120 |
| 4 | Feedback Analyzer, phân tích một lần | `openai/gpt-oss-120b` | 4.096 | 1.024 | 5.120 |
| | **Tổng tối đa 4** | **3 text + 1 vision** | | | **19.968** |

Text Generator, video synthesis và Feedback Analyzer dùng cùng
`live_runtime()`. Không có cap riêng cho Text hoặc Feedback trong
source. Vision giữ policy Groq chung và thay cặp giới hạn input/output.
Kiểm tra lại effective caps của tiến trình cô lập trước khi mở phiên.
Nếu một slot lệch khỏi cặp giới hạn trong bảng, tính lại tổng reservation
và báo Owner để duyệt trước khi gửi. Reservation là số dùng theo policy.
Reported usage và giá tham chiếu được ghi riêng. Ngân sách thanh toán
đề xuất **0 USD** theo Free tier Owner xác nhận.

Chờ **ít nhất 61 giây giữa mọi lượt**, tính từ lúc lượt trước kết thúc
để dễ đối soát. Kiểm tra trước mỗi lần bấm còn quota theo tổ chức và
giới hạn 6.000 TPM của ứng dụng. Mọi lần đã chiếm lượt đều tính vào
phạm vi, kể cả lỗi. Không retry hoặc fallback. Khi có timeout, 429,
auth/CSRF, lỗi usage, `HELD` không giải thích được, model sai, frame
count sai hoặc reservation khác mức duyệt, dừng phiên và lưu bằng
chứng. Nếu Vision thiếu quan sát có căn cứ, bỏ slot synthesis và ghi
nhận Video chưa đạt. Không thay bằng upload mới.

[Text Generator dùng live runtime](../backend/apps/ai/durable_services.py) ·
[Feedback dùng live runtime](../backend/apps/ai/feedback_live.py) ·
[Video dùng policy Groq chung](../backend/apps/ai/video_vision.py)

## 4. Thao tác và tiêu chí nghiệm thu

### Text Generator

1. Đăng nhập actor Generator synthetic, mở **Công việc** trong workspace,
   chọn **Tạo công việc bằng AI** rồi **Dùng mô tả văn bản**.
2. Nhập vào **Mô tả yêu cầu (bắt buộc)** lời nhắc “Dựng đoạn giới thiệu
   20 giây cho sản phẩm giả lập, có tiêu đề mở đầu và phụ đề tiếng Việt.”
   Điền **Số công việc mong muốn** là `1`, để trống thời hạn.
3. Bấm **AI tạo đề xuất** một lần. Kiểm tra đúng một draft tiếng Việt,
   scope và model đúng, deadline không tự đặt, Task list chưa tăng.
4. Nhập `3,25` ở **Số giờ ước tính 1**, chọn **Kiểm tra và xác nhận**
   rồi **Xác nhận tạo công việc** một lần. Chọn **Mở công việc 1**, tải
   lại. Kiểm tra đúng một Task mới, estimate `3.25`, gốc `PENDING`,
   không tự gán thành viên. Confirm, mở và reload không tăng dispatch.

### Video Generator

1. Sau khi qua nhịp chờ, mở nhánh **Dùng video mẫu**. Chọn
   `.local_backups/HT-AI-MVP-VIDEO-ROLLOUT/decoder/synthetic-video.mp4` ở
   **Tệp video mẫu**. Xem preview, đánh dấu quyền chia sẻ khung hình
   với Groq, bấm **Phân tích video bằng AI** một lần.
2. Kiểm tra một frame có ID, timestamp và kết quả có quan sát trực tiếp.
   So sánh đúng timestamp với clip đã pin. Đánh dấu nhận xét sai,
   thiếu hoặc suy diễn. Giữ quan sát có căn cứ, bỏ nhận xét sai khỏi
   lựa chọn và giữ checkbox gợi ý ở trạng thái mặc định nếu chưa duyệt.
   Nếu không có quan sát đủ căn cứ, kết thúc phần Video ở đây.
3. Điền **Nội dung yêu cầu** bằng “Dựng MP4 640×360 dài 6 giây, giữ bố
   cục quan sát được ở khung đã chọn.” Đặt **Số công việc mong muốn**
   là `1`. Nếu UI báo partial, Owner chỉ chọn chấp nhận khi bằng chứng
   còn đủ cho draft trong phạm vi mẫu. Chờ đủ 61 giây và bấm **Tạo bản
   nháp công việc** một lần.
4. Kiểm tra draft có tiêu chí dẫn về đúng frame đã chọn và yêu cầu
   đã nhập. Không công nhận suy diễn font chính xác, FPS hoặc chuyển
   động liên tục từ một ảnh. Ghi estimate AI ban đầu, chỉnh thành
   `3,25` rồi confirm, mở Task và reload như phần Text. Task list
   tăng đúng một, `estimated_hours=3.25`, không Task con hoặc
   Assignment mới.

### Feedback Analyzer

1. Đổi sang actor Feedback synthetic và mở **Chi tiết công việc** của
   `Feedback analyzer_manager Task`. Ghi số bình luận trước, nhập
   “Ghi chú đối chiếu bản mẫu.” vào **Nội dung bình luận** để kiểm tra
   bản nháp đang nhập được giữ nguyên.
2. Mở bảng **Phân tích phản hồi**, chọn **Đánh giá bản nộp 1**.
   Có thể đối chiếu trực tiếp review synthetic “kiểm tra phụ đề trong
   ví dụ giả lập”. Sau khi chờ đủ 61 giây, bấm **Phân tích bằng AI**
   một lần. Kiểm tra trích dẫn nguyên văn nguồn được chọn và ghi nhận
   nơi kết quả bỏ sót hoặc suy diễn.
3. Chỉnh **Gợi ý 1** thành “Đối chiếu mốc hiển thị của phụ đề.” Bấm
   **Đưa gợi ý vào bình luận** và kiểm tra focus về composer, nội dung
   có ghi chú ban đầu và gợi ý đã chỉnh. Xác nhận số bình luận vẫn như
   ban đầu và Network không có POST `comments/`.
4. Bấm **Gửi bình luận** một lần. Kiểm tra đúng một POST bình luận
   HTTP 201, tải lại và xác minh văn bản cùng tác giả synthetic. Task,
   Deliverable và Review giữ nguyên. Thao tác chuyển và gửi bình
   luận không tăng số dispatch AI.

[Các nhãn và kiểm chứng Text/Feedback](../frontend/e2e/ai-mvp.spec.ts) ·
[Các nhãn và kiểm chứng Video](../frontend/e2e/video-analysis.spec.ts)

## 5. Chốt bằng chứng và nghiệm thu

- Dùng browser Network ghi mã trạng thái HTTP và thời điểm bấm. Giữ
  header xác thực, key, cookie và dữ liệu thô ngoài ảnh/log bàn giao.
- Đối chiếu ledger isolated trước/sau, ghi `feature`, model,
  `dispatched_at`, trạng thái, usage và tổng
  `input_token_limit + output_token_limit` theo slot. Hai slot text
  đầu dùng feature `task_plan`; phân biệt theo thứ tự, actor/scope, và
  endpoint Browser. Slot upload dùng `video_analysis`, slot Feedback
  dùng `feedback_analysis`. Đối chiếu cả lỗi với usage còn lại trên
  Groq Console nếu cần. `billed_cost=null` nghĩa là hóa đơn chưa được
  xác minh.
- Đóng tiến trình Django/Vite đã dùng cho nghiệm thu và dọn tài nguyên
  cô lập đã xác minh là của phiên. Ghi tổng từng slot, số Task tạo,
  số bình luận giữ trước/sau chuyển gợi ý và sau gửi, chất lượng đầu ra,
  cleanup và trạng thái development. Thao tác huỷ, kiểm tra quyền Viewer,
  reload và readback không được mở thêm slot.
- Chỉ chốt PASS website khi ba luồng thao tác và xác minh ở trên đạt,
  đủ bằng chứng, nằm trong bốn request và 19.968 token dự trữ. Trường
  hợp dừng giữa chừng ghi chính xác số slot, phần đạt và blocker. Kết
  quả Video chỉ đại diện cho nghiệm thu một khung. Phiên live website
  cần được Owner duyệt riêng sau khi có môi trường cô lập và cấu hình
  tương ứng.

Ví dụ đối soát bằng một phiên `psql` đã xác minh đang nối vào database
cô lập. Phiên viết dữ liệu của website tách riêng khỏi truy vấn này.

```sql
BEGIN READ ONLY;
SELECT current_database(), system_identifier FROM pg_control_system();
SELECT feature, provider, model, status, dispatched_at,
       input_token_limit, output_token_limit,
       input_token_limit + output_token_limit AS reserved_tokens,
       usage_status, input_tokens, output_tokens, estimated_cost, billed_cost
FROM public.ai_aidispatch
ORDER BY dispatched_at NULLS LAST;
SELECT status, count(*) FROM public.ai_aidispatchreservation GROUP BY status;
ROLLBACK;
```
