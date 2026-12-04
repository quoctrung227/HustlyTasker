# HT-AI-MVP — Ngân sách đầu vào synthesis và replay Vision

## Final practical completion — 2026-12-04

Khi validator từ chối nội dung ngoài brief, quản lý có thể dùng form thủ công, xem lại brief và bằng chứng trước khi lưu. Kết quả Synthesis live gần nhất vẫn FAIL. [MVP handover](AI_MVP.md#final-practical-completion--2026-12-04)

## Final live acceptance — 2026-12-04

Final live synthesis returned exactly one Vietnamese Task but added 30 FPS, H.264, bitrate and pixel measurements. The API rejected it before a proposal was available. The raw completion and two-slot accounting are retained. [Live evidence](AI_MVP.md#final-live-acceptance--2026-12-04)

The current one-frame acceptance rehearsal passed with fake transport and isolated PostgreSQL (exit 0). [Run status and receipts](AI_MVP.md#final-live-acceptance--2026-12-04)

## Video pipeline reliability hardening — 2026-12-04

Replay tám quan sát phát hiện bản prompt đầu vượt ngân sách đầu vào. Bản rút gọn giữ nguyên giới hạn encoder và qua 73/73 test Video cô lập. Ngôn ngữ và độ chính xác của bản nháp vẫn cần quản lý đánh giá trực tiếp. [Contract and acceptance criteria](AI_MVP.md#video-pipeline-reliability-hardening-2026-12-04)

**Checkpoint mới 04/12/2026.** Prompt Video Synthesis làm rõ ngôn ngữ đầu ra
và cấm thêm thông số ngoài brief. Encoder, kiểm tra grounding và replay đã
qua bộ PostgreSQL 55/55, Playwright 3/3 với fake transport và diễn tập cô
lập (exit 0). Run live `f38cb67765944896a1423b6b4365d24f` dừng ở Vision do
hai mô tả dài 496 ký tự, vượt giới hạn 240. Một lượt Qwen đã đối soát,
0 HELD, không dispatch synthesis. Kết quả trực tiếp của prompt mới vẫn
chưa có. [Kiểm thử, biên nhận và bàn giao](AI_MVP.md#video-synthesis-blocker-resolution-2026-12-04)

**Cập nhật 04/12/2026.** Nghiệm thu cuối đã dispatch đúng một lượt
synthesis với `count=1` và nhận đúng một Task. Replay xác minh giới hạn
đầu vào và cấu trúc đã qua, còn grounding chặn bitrate ngoài nguồn
trong mô tả. [Kết quả cuối và biên nhận](AI_MVP.md#final-acceptance-and-handover-2026-12-04)

**SYNTHESIS INPUT BUDGET FIX PASS — REAL VISION REPLAY PASS — READY FOR SYNTHESIS LIVE REVIEW.**

Ngày 02/12/2026, giờ Việt Nam. Phạm vi là kiểm thử offline sau run
`c7b00b8caa804db69e5a4a8291e7916f`. Phiên live đó giữ kết luận FAIL.
[Biên nhận và kết quả live ban đầu](AI_PHASE3B_CONTROLLED_LIVE_ACCEPTANCE_REPORT.md)

## Nguyên nhân và bản sửa

Groq adapter so sánh số byte của toàn bộ JSON UTF-8 cộng dự phòng 1.024
với giới hạn đầu vào 4.096 trước khi đặt chỗ cho dispatch. Đây là
kiểm tra bảo thủ nội bộ. Trong run live, 3.293 token do Groq báo và 13.824
token dự trữ thuộc ba lượt Vision. Synthesis chưa có usage provider.

Chỉ rút gọn chỉ dẫn hệ thống của synthesis, từ 603 xuống 317 byte. Chỉ
dẫn vẫn yêu cầu công việc phẳng bằng tiếng Việt, bỏ qua chỉ dẫn chèn
trong dữ liệu, dựa trên nguồn đã duyệt, giữ count và deadline, dẫn
`completion_refs` và không suy ra chi tiết kỹ thuật. Tách gợi ý và nội
dung chưa xác định, để estimated hours là null khi thiếu căn cứ. Schema
strict v2, enum nguồn, bộ lọc riêng tư, validation, quotas và governance
giữ nguyên.

Django gọi đúng encoder dispatch trước khi ghi hai digest của lần
synthesis. HTTP 400 `INPUT_TOO_LARGE` giữ nguyên kết quả Vision, không
khóa lựa chọn và không tạo reservation. Video Generator giữ phần đã
chọn cùng brief, đưa focus vào thông báo dùng `role="alert"` và hướng
dẫn giảm số nguồn hoặc rút ngắn brief. Người quản lý tự chỉnh và gửi lại.
[Service](../backend/apps/ai/video_services.py) ·
[Video Generator](../frontend/src/features/ai/VideoGenerator.tsx)

## Đo ngân sách trên dữ liệu đã lưu

| Trường hợp | Byte JSON UTF-8 | Cộng 1.024 | Encoder |
| --- | ---: | ---: | --- |
| 8 quan sát, prompt cũ | 3.339 | 4.363 | `INPUT_TOO_LARGE` |
| 8 quan sát, prompt gọn | 3.053 | 4.077 | Qua |
| 3 quan sát từ đủ F1/F2/F3, brief ban đầu | 2.135 | 3.159 | Qua |
| 3 quan sát, brief mở rộng đến ngưỡng | 3.072 | 4.096 | Qua |
| Như trên, thêm một byte | 3.073 | 4.097 | `INPUT_TOO_LARGE` |
| 8 quan sát, brief dài | 4.088 | 5.112 | `INPUT_TOO_LARGE` |

Ở lựa chọn tám quan sát, schema wire là 714 byte, gồm enum ref 59 byte.
JSON của quan sát là 1.316 byte, metadata là 63 byte và nội dung brief
là 76 byte. Các số này đo riêng từng phần. Kích thước wire còn có lớp
JSON bên ngoài, escaping và các trường còn lại. Digest data/schema của
lựa chọn tám quan sát khớp bản ghi live, kể cả sau khi rút gọn prompt.
`wire-budget.json` có SHA-256
`398ef9150619bcc64d6ebc6be8cb91027dc33a73fee54809c1a868de6ed6f0ef`.

## Replay và đối chiếu nội dung

Fixture trong `backend/apps/ai/testdata/groq_phase3b_vision/` là ba bản
sao byte-for-byte của receipt đã khử bí mật. Test xác minh SHA-256 rồi đưa
envelope Qwen đã lưu qua đường gọi Django bằng fake transport. Giữ nguyên
nội dung phản hồi, quan sát, usage và danh tính frame; không dùng kết
nối Groq/OpenAI. Bản lưu lịch sử vẫn ở thư mục run.

| Frame | SHA-256 fixture | Đối chiếu đã lưu |
| --- | --- | --- |
| F1 | `3006f1909d00f74234038b489da9dff8cf0f5cb89ad7525e97b2fe2d329c7305` | Actor thử nghiệm loại chỉ số 0 và 2 khỏi synthesis. Hai nhận xét về tỷ lệ vuông và nền teal/trắng vẫn có trong analysis. |
| F2 | `0a4377cebb86ef50c01c86d12e157b5e1aad0b6ad70c5ce86e0e5f05c9708005` | Giữ chữ, nền và ba thanh. Phản hồi bỏ sót vị trí bên phải, replay giữ nguyên. |
| F3 | `6c9710a73d9b4dda21b852efcdf534820680c52298a77984aead50dfa6ebe2af` | Giữ chữ, nền, viền ngọc lam và khối trung tâm. |

Hai ca API dùng test manager, Postgres cô lập và fixture decoder đã có.
Ca tám quan sát xác minh `data.frames` F1/F2/F3, enum O1–O8, MANAGER và
MEDIA, cùng tiêu chí fake GPT-OSS dẫn đúng nguồn. Confirm và replay giữ
một Task gốc `PENDING`, đọc lại 3,25 giờ, không tạo Assignment, Project
hay Subtask. Ca ngân sách kiểm tra brief dài, một byte trên trần và sát
trần, giữ analysis và khóa trống khi bị từ chối. Mẫu chuỗi đệm ban đầu
bị bộ lọc riêng tư che. Lần test đầu exit 1. Lần thứ hai exit 1 ở
throttle sau hai lần thử sát nhau. Bản test cuối dùng chuỗi synthetic
không trùng mẫu hex và cho đồng hồ test đi qua cửa sổ chờ 61 giây.

## Kiểm thử và hậu kiểm

- Django PostgreSQL cô lập **86/86**, exit **0**. Lệnh
  `scripts/test-backend.ps1 -TestLabel @('apps.ai.test_video_partial_replay','apps.ai.test_video_api','apps.ai.test_video_quality','apps.ai.test_video_quality_replay','apps.ai.test_groq_integration','apps.ai.test_groq_adapter')`.
  Django check, migration graph và model drift đạt. Log cuối là
  `backend-3.stdout.log`, `backend-3.stderr.log`, `backend-3.exit`.
- Vitest **52/52**, exit **0** với `src/pages/task-generator.test.tsx`
  và `src/services/api/video-analysis.test.ts`. TypeScript và Biome
  trên hai file chỉnh sửa đều exit **0**. Không chạy full regression
  hoặc Playwright.
- Hậu kiểm read-only exit **0**, PostgreSQL development giữ 48
  migrations, 35 bảng, plan trống, 0 `HELD` và 0 dispatch chưa đối
  soát. Fingerprint trước/sau, `.env` và 27 tệp bảo toàn đã đối chiếu
  đều khớp. Cả ba run Docker không còn container, network hay volume.
  Settlement F1 lịch sử giữ `UNVERIFIED`. `git diff --check` đạt.

Bằng chứng nằm trong
`.local_backups/HT-AI-MVP-PHASE3B/synthesis-budget-20261202-b37583fc/`.
SHA-256 của `postflight.json` là
`0ab940f8f1c53c264e87fb5428175542921131c74b46d887267bacfa7b87cac3`.

## Điều kiện để xem xét một lượt synthesis thật

Phiên này gửi 0 request thật. Guard đa khung hiện hành cần ledger Vision
trong chính cửa sổ và latch cũ đã đóng. Database của run live đã dọn.
Do đó hiện chưa có đường thực thi synthesis-only với các receipt đã
lưu qua launcher cũ.

Phương án tối thiểu để review riêng là đưa đúng ba envelope đã pin qua
replay Django vào một database cô lập mới và kiểm tra provenance cùng
digest selection như các ca offline này. Ràng buộc lượt thật vào đúng
payload đủ ngân sách, scoped analysis đã xác minh và chốt độc lập chỉ
cho phép một POST text. Diễn tập toàn bộ đường đó với fake transport
và egress bị chặn trước khi xin duyệt riêng. Manifest đề xuất dùng
`openai/gpt-oss-120b` qua Groq, 0 Vision, tối đa một text, giới hạn
4.096 input và 1.024 output, reserve 5.120, 6.000 TPM, ngân sách 0 USD.
Đường website có thể dùng action tạo bản nháp khi đã có analysis
chưa hết hạn, đúng scope trong môi trường cô lập. Upload mới sẽ gọi
Vision và nằm ngoài nghiệm thu synthesis-only.
