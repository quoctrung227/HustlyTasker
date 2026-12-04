# HT-AI-MVP — Báo cáo nghiệm thu website

**FINAL WEBSITE ACCEPTANCE FAIL — FEATURE FREEZE.** Ngày 02/12/2026,
giờ Việt Nam. Phiên duy nhất `c7ed5402e72242af8398c6aecd05f6d5`
kết thúc sau ba lượt Groq Free. [Manifest Owner đã duyệt](AI_FINAL_WEBSITE_ACCEPTANCE_PLAN.md)

| Luồng | Kết quả | Bằng chứng chính |
| --- | --- | --- |
| Text Generator | **PASS** | Bản nháp live đạt nội dung. Xác nhận bằng React lưu một Task `PENDING` với 3,25 giờ. Đọc lại qua React, API và PostgreSQL. Replay xác nhận trả cùng ID. |
| Video Generator | **FAIL — chất lượng Vision** | FFmpeg và Qwen phân tích F1 tại 0 ms. Cả hai quan sát có thể chọn đều chứa chi tiết sai hoặc thiếu căn cứ. Sau khi bỏ hai mục, React khóa nút tổng hợp. **Synthesis v2, `completion_refs` và lưu Task từ video live: BLOCKED.** |
| Feedback Analyzer | **FAIL — chất lượng phân tích** | Hai trích dẫn khớp nguyên văn. Tóm tắt cho rằng dữ liệu trống và bỏ qua nội dung của cả hai nguồn. Bước soạn và gửi đúng một bình luận đạt trong kiểm tra bổ sung bằng phản hồi đã lưu. |

## Môi trường và phạm vi

- Git `main` tại `8fda401`, working tree có thay đổi từ trước. Phiên này
  chỉ cập nhật tài liệu. Tái sử dụng Playwright Chrome, React/Vite, Django,
  PostgreSQL, bộ seed synthetic và decoder FFmpeg đã pin.
- React tại `127.0.0.1:5174`, Vite proxy về Django `127.0.0.1:8001`.
  PostgreSQL synthetic tại `127.0.0.1:60760` trên bridge riêng,
  DB `ht_video_acceptance_c7ed5402e72242af8398c6aecd05f6d5`,
  system ID `7714658654771568685`, khác development. Bootstrap áp dụng
  48 migrations hiện có trên DB synthetic, sau đó seed 31 tài khoản
  synthetic. Health qua cả Django và Vite đạt. Viewer nhận OPTIONS 403
  và không có link Generator. Tài khoản quản lý dùng SessionAuthentication
  và CSRF trên các POST thật.
- Chỉ Django nghiệm thu nhận key Groq. Text, synthesis và Feedback có
  cap 4.096 input và 1.024 output. Vision có cap 4.096 input, 512 output
  và đúng một frame mỗi upload. Giới hạn GLOBAL là bốn request.
  Rolling quota giữ 6.000 TPM. Owner xác nhận Free tier, quyền trên hai
  model, quota và không có lượt Groq đồng thời.
- Clip synthetic SHA-256
  `337794282162c037c97b1dbc3717ba0788fca91109d9c2cb8dfa39e7cc6be633`.
  Decoder image pin
  `sha256:f529c35eed942e689345ce3aa4cd82291b726f0cf142c183f79fe4aa70ab2f21`.

## Chấm nội dung và kiểm tra nghiệp vụ

### Văn bản

GPT-OSS trả đúng một công việc gốc, tiêu đề **Tạo đoạn giới thiệu 20 giây
cho sản phẩm giả lập**, priority `MEDIUM`, deadline và số giờ ban đầu
`null`. Mô tả giữ ba tiêu chí của brief gồm tiêu đề mở đầu, phụ đề tiếng
Việt và thời lượng đúng 20 giây. Phần nguồn tài nguyên và thời hạn được
ghi ở giả định hoặc cảnh báo. Số Task trước và sau khi tạo bản nháp
đều bằng 0.

Đổi số giờ thành 3,25 trên React, bấm xác nhận và nhận HTTP 201.
Task `716965be-51d7-46f5-a1f3-586cd28a6c9c` có
`estimated_hours="3.25"`, trạng thái `PENDING`, `parent_id=null`
và `active_assignment=null`. Reload đề xuất và trang Task đều hiển thị
3,25 giờ. Kiểm tra bổ sung bằng cùng request và idempotency key qua
Playwright API nhận HTTP 200, cùng ID và số Task vẫn là một.

### Video

Qwen nhận một JPEG F1 tại 0 ms từ clip MP4 640 × 360 dài sáu giây.
Django lưu kết quả `SUCCEEDED` đọc lại được qua GET HTTP 200. Đối chiếu
ảnh F1 với [ground truth](AI_PHASE3_LIVE_ACCEPTANCE_PLAN.md#4-tiêu-chí-nội-dung-sau-khi-đã-được-phê-duyệt).

| Quan sát | Đối chiếu |
| --- | --- |
| `TRANSITIONS / OBSERVED` | Có chữ và hình vuông. Cụm “trường 'tiếngViệt'” không xuất hiện trong ảnh. Nhận xét về kích thước tương đối thiếu điểm đối chiếu, và một ảnh tĩnh không chứng minh chuyển cảnh. Loại cả mục. |
| `TYPOGRAPHY / OBSERVED` | Đọc đúng **MỞ ĐẦU**, nhưng liệt kê sai ký tự **Ù** và mô tả nhầm chữ trên ảnh thành khóa dữ liệu. Loại cả mục. |
| `VERIFY / UNKNOWN` | Ghi nhận thiếu khung sau để kết luận thay đổi kích thước. UI hiển thị riêng và không cho chọn làm yêu cầu. |

Qwen bỏ sót nền teal, chữ trắng đậm, gạch chân vàng, hình vuông vàng bên
phải và dòng **HUSTLYTASKER DEMO 01**. Sau khi bỏ hai quan sát có thể chọn,
nút tạo bản nháp bị vô hiệu hóa. Ledger và hàng phân tích xác nhận không
có claim synthesis, proposal hoặc Task video. Không có partial acceptance
vì phạm vi đã duyệt là một frame và không còn quan sát đủ căn cứ để chọn.

### Feedback

Hai nguồn đã chọn là review về phụ đề (`S1`) và bình luận về âm thanh
(`S2`). GPT-OSS trả HTTP 200, hợp đồng `ai.feedback.v2`, với hai câu
trích dẫn khớp nguyên văn. Tuy nhiên, tóm tắt gọi đầu vào là “một đối
tượng JSON trống”, nhóm vấn đề `CONTENT` chỉ nêu thiếu `focus` và gợi
ý yêu cầu điền trường tùy chọn ấy. Kết quả không phân tích phụ đề hoặc
âm thanh, nên chất lượng nội dung không đạt dù các trích dẫn qua validation.

Kiểm tra bổ sung dùng Playwright phát lại nguyên phản hồi đã lưu cho
React, với 0 lượt provider bổ sung. Chỉnh gợi ý thành
“Đối chiếu mốc hiển thị của phụ đề và kiểm tra âm lượng trong bản mẫu.”
**Đưa gợi ý vào bình luận** giữ nội dung đã gõ, chuyển focus đến ô soạn và
không lưu. **Gửi bình luận** gọi API Django thật một lần, HTTP 201.
Sau reload, bình luận `25df56cb-be5d-45c8-b3ac-b2859a5ce54a`
xuất hiện đúng một lần. Số bình luận theo API tăng 2 → 3. Task, Review
và Deliverable có thời điểm sửa cuối trước lượt phân tích live và giữ
cùng fingerprint qua bước soạn và gửi.

## Đối soát dispatch

| Slot | Model qua Groq | HTTP website | Thời gian ledger | Input | Output | Reserve | Giá tham chiếu USD |
| ---: | --- | --- | ---: | ---: | ---: | ---: | ---: |
| 1 | `openai/gpt-oss-120b` | POST 201, 1.661 ms | 1.444 ms | 555 | 330 | 5.120 | 0,00028125 |
| 2 | `qwen/qwen3.8-27b` | GET đọc lại 200 | 1.164 ms | 893 | 224 | 4.608 | 0,00161040 |
| 3 | Synthesis | BLOCKED trước thao tác | | 0 | 0 | 0 | |
| 4 | `openai/gpt-oss-120b` | POST 200, 1.962 ms | 1.465 ms | 647 | 428 | 5.120 | 0,00035385 |
| | **Tổng 3/4 lượt** | | | **2.095** | **982** | **14.848/19.968** | **0,00224550** |

Thời gian ledger tính từ `dispatched_at` đến `completed_at`, gồm
xử lý ở backend. Trình duyệt đo thời gian thao tác và phản hồi HTTP.
Raw provider HTTP, latency mạng riêng và breakdown reasoning không
được lưu trong biên nhận website. Báo cáo dùng output do ledger ghi nhận,
không cộng thêm reasoning. Cả ba dispatch `SUCCEEDED / REPORTED` với
3.077 token báo cáo. Khoảng cách giữa các dispatch là 150,121 giây và
175,959 giây. GLOBAL đếm ba. Mỗi scope GLOBAL, PROFILE, USER có ba
reservation `SETTLED`. Có 0 `HELD` và 0 bucket đang hoạt động.
Billed cost của cả ba là `NULL`. Free tier do Owner xác nhận, kỳ thử có
ngân sách 0 USD và số tiền thanh toán thực tế chưa có bằng chứng độc lập.

Lượt Vision đã thực hiện qua nút upload của React. Công cụ thu biên nhận
POST bị lỗi đọc JSON nhiều dòng từ `psql` sau khi nhận phản hồi.
Kết quả được phục hồi qua ledger và GET trong cùng DB, không gửi lại
video. Mã và độ trễ POST Vision không có trong biên nhận. Ở Feedback,
lần tìm nút theo tên chế độ mô phỏng không bấm được, sau đó phép kiểm
tra ban đầu đếm sai số hàng reservation. Chỉ chính thức bấm nút live
sau khi xác minh cả ba scope vẫn có đúng hai reservation đã settle và
chưa có dispatch Feedback.

## Bảo toàn và bằng chứng

- Development `hustlytasker_db`, system ID `7671936116369391654`,
  giữ 48 migrations, 35 bảng và fingerprint schema, dữ liệu, migration,
  index, constraint và sequence. Đọc lại cho kết quả migration plan
  trống, Django check đạt, không model drift và 0 `HELD` bất thường.
- Hash `.env`, backup được đối chiếu và 25 file bằng chứng lịch sử khớp.
  Kết quả Phase 3B lịch sử vẫn FAIL. Settlement lịch sử F1 vẫn UNVERIFIED.
  Đã đóng tiến trình Django có key và Vite, thu hồi PostgreSQL, bridge
  và thông tin đăng nhập synthetic dùng một lần. Không còn listener
  ở ba cổng nghiệm thu và tài nguyên Docker thuộc phiên. Rủi ro SMTP
  đã ghi trước đó vẫn tồn tại.
- Bootstrap, seed, health và kết thúc môi trường có exit 0. Text confirm,
  replay và reload đạt. Browser script hợp nhất Text/Vision exit 1 do
  đọc ledger nhiều dòng, lần đọc lại Vision và kiểm tra bỏ hai quan sát
  exit 0. Hai bước chuẩn bị Feedback dừng trước dispatch, exit 1. Lượt
  chủ động chấm Feedback live exit 1 vì nội dung bỏ sót hai nguồn.
  Kiểm tra bổ sung thao tác bình luận và ledger closeout exit 0. Kiểm tra
  Django chỉ đọc trên development và `git diff --check` exit 0.
  Đối chiếu chín SHA-256 dưới đây exit 0. Không chạy lại full regression.
- Lần khởi tạo hạ tầng trước phiên `061e2fbec2cf4360bb20f8dbaedeb029`
  dừng exit 1 ở bước kiểm tra mounts của PowerShell, trước provider.
  Biên nhận của lần đó được giữ riêng. Chỉ có một phiên website live.

Biên nhận, các ảnh Task và F1, ảnh kết quả Feedback phát lại và ảnh bình
luận đã lưu nằm trong thư mục riêng được Git bỏ qua
`.local_backups/HT-AI-MVP-FINAL-WEBSITE/c7ed5402e72242af8398c6aecd05f6d5/`.

| Biên nhận | SHA-256 |
| --- | --- |
| `ready.json` | `20cb96d3dcc16a7be23dc1978463e767ddda664bea1c735470438e47df236a1a` |
| `slot-1-response.json` | `5e6882f502e31cb97d6bfbd762d133b9621d9c905cc9fee2de9001af0d476ca9` |
| `text-accepted.json` | `62a1b5efdb90fc969aed1ea6c296f9cb3fc141612c79b351247d3f1b092b3a9e` |
| `slot-2-readback.json` | `d916c869d56d2bcfd42d78226054e0c88c6b197696375be077a6bf79d1b81b06` |
| `video-quality-review.json` | `1c2c21b1d328f91820bed265f64c628f267a71a21ca8d0aafa88e23281ba90c1` |
| `slot-4-response.json` | `fd4a1f4f3debbf3e214f257e147864dd4805d7496105b381188eb6bfa982a9bd` |
| `feedback-composer-verified.json` | `6cc9bd0cd13c63fa458aef7b20bcf01f8c5aa5c5013760eb6f03c46aed68e01b` |
| `ledger-final.json` | `7e0386b34350283679460a1906547e4f80dcebe880d4a6e4044e4ca0cea0a41a` |
| `postflight.json` | `c198243b4a19c1a302313ee96bbae2ae72da8d96c765719dad99884793b5dc44` |

**Owner Review Gate.** Phiên đã đóng. Xem ba kết luận riêng ở trên và
giữ feature freeze. Khả năng synthesis video live, chất lượng Vision
qua nhiều khung và evaluation 50+50 tình huống chưa được xác minh trong
phiên này. Dataset Owner vẫn chưa có trong repository.
