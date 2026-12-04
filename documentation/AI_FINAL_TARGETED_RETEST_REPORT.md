# HT-AI-MVP — Nghiệm thu lại Video và Feedback trên website

**FINAL WEBSITE ACCEPTANCE FAIL — FEATURE FREEZE — OWNER REVIEW GATE.**
Phiên Owner duyệt `0858bf8040a8b95b48af05914d734ddc` ngày 02/12/2026
đã đóng sau đúng ba lượt Groq Free.
[Bản sửa prompt đã kiểm thử offline](AI_FINAL_QUALITY_FIX_REPORT.md)

| Luồng | Kết quả | Chứng cứ |
| --- | --- | --- |
| Video Generator | **FAIL về chất lượng Vision. PASS ở synthesis và lưu Task trong phạm vi kiểu chữ F1 đã duyệt.** | Qwen vẫn gộp nhiều thuộc tính và bỏ sót phần lớn nội dung hình. UI chọn hoặc bỏ từng mục. GPT-OSS hoàn thành bản nháp từ một mục đủ căn cứ và brief. |
| Feedback Analyzer | **FAIL về nội dung. Bước lưu bình luận BLOCKED theo tiêu chí.** | Cả hai trích dẫn chính xác. Model xem nội dung sau nhãn synthetic là thiếu dữ liệu và bỏ qua phụ đề, âm thanh. |
| Text Generator | **PASS lịch sử.** | Không phát lại trong phiên này. [Nghiệm thu trước](AI_FINAL_WEBSITE_ACCEPTANCE_REPORT.md) |

## Video Generator

Chrome chạy React qua Vite ở `127.0.0.1:5174` và Django ở
`127.0.0.1:8001`. Trình duyệt đăng nhập tài khoản synthetic,
upload clip đã pin và xác nhận quyền chia sẻ. Qwen nhận một JPEG
F1 tại 0 ms. API trả 201 và React hiển thị cùng kết quả sau reload.
Không có Task hoặc proposal ngay sau Vision.

| Mục thực tế | Đối chiếu ảnh F1 và quyết định |
| --- | --- |
| “Phông chữ sans-serif, màu trắng.” | Hai thuộc tính đúng trong ảnh. Model gộp kiểu chữ và màu thành một mục, chưa đạt yêu cầu độc lập. Giữ nguyên mục làm bằng chứng cho phạm vi kiểu chữ. |
| “Phông chữ sans-serif, in hoa, màu trắng, cỡ nhỏ hơn.” | Chữ phụ ở góc trái dưới đúng là nhỏ hơn tiêu đề và có các thuộc tính nêu trên. Câu không chỉ rõ dòng chữ hay vật so sánh, đồng thời gộp nhiều nhận định. Loại mục này trước tổng hợp. |

Qwen không lặp lại lỗi mô tả trường JSON. Các chi tiết bỏ sót gồm
chữ **MỞ ĐẦU**, **HUSTLYTASKER DEMO 01**, chữ đậm, nền teal, gạch vàng
và hình vuông vàng bên phải. Hai mục đều được gắn `TYPOGRAPHY / OBSERVED`.
Một ảnh tĩnh chỉ chứng minh nội dung thấy ở F1.
[Ground truth F1](AI_PHASE3_LIVE_ACCEPTANCE_PLAN.md#4-tiêu-chí-nội-dung-sau-khi-đã-được-phê-duyệt)

UI cho bỏ mục thứ hai riêng và giữ mục đầu. Bỏ cả hai thì nút tạo bản
nháp bị khóa. Quản lý synthetic chọn lại mục đầu và thêm brief
“Dựng MP4 640×360 dài 6 giây. Chỉ áp dụng kiểu chữ đã duyệt từ F1.”
Kết quả có đúng một frame đã xử lý theo cấu hình nên không có bước
chấp thuận partial. Payload synthesis gửi đúng một mục `OBSERVED`
thuộc F1, một Task và brief này. Không có gợi ý được duyệt.

GPT-OSS trả bản nháp **Tạo video MP4 640×360, độ dài 6 giây**, priority
`MEDIUM`, deadline `null`, số giờ gốc **2**. Mô tả bám thông số trong
brief và đề xuất áp dụng kiểu chữ trắng sans-serif vào video đích.
Tiêu chí hoàn thành hiển thị `Khớp với quan sát F1 «Phông chữ sans-serif, màu trắng.»`.
Synthesis v2 kiểm tra `completion_refs` thuộc tập nguồn được chọn và
phải có ít nhất một ref quan sát. Django biến ref đó thành tiêu chí
trước khi lưu nên receipt website có tiêu chí đã phân giải, còn mảng
refs gốc nằm trong phản hồi Groq mà website không lưu.
[Validation synthesis](../backend/apps/ai/video_quality.py)

Kiểm tra đọc lại liên kết analysis/proposal và xác minh Workspace
còn **0 Task** trước xác nhận. Sửa số giờ thành 3,25 trên React và
xác nhận, HTTP 201. Task `4405e721-d7a5-4b4e-9255-7b4a7b7bf5dd`
lưu `PENDING`, `estimated_hours="3.25"`, `parent_id=null` và
`active_assignment=null`. PostgreSQL có đúng **1 Task gốc**, **0**
Task con và **0** Assignment cho Task này. Bản nháp là Task phẳng;
luồng xác nhận đi qua API Task hiện hữu và không có thao tác Project.
React và GET HTTP 200 đọc lại đúng 3,25 giờ sau reload. Gửi lại
request xác nhận với cùng idempotency key qua Playwright API nhận
HTTP 200 và cùng ID, số Task vẫn là một.

## Feedback Analyzer

Chọn đúng hai nguồn ngắn về phụ đề và âm thanh như lần nghiệm thu trước,
với ô focus trống. POST trả HTTP 200 và giữ hợp đồng `ai.feedback.v2`.
`S1` trích nguyên câu “ANALYZER_SYNTHETIC_REVIEW: kiểm tra phụ đề trong
ví dụ giả lập.” `S2` trích nguyên câu “ANALYZER_SYNTHETIC_DISCUSSION:
nhận xét minh họa về âm thanh.”

Kết quả lần này không quy lỗi cho focus. Tóm tắt và vấn đề duy nhất
lại nói hai nguồn chỉ có nhãn synthetic. Gợi ý `URGENT` yêu cầu cung
cấp văn bản khác, thay vì đưa ra hành động hợp lý ở mức chi tiết có
trong nguồn. Hai câu có nội dung cụ thể về chủ đề, dù không chứa
timestamp hay tiêu chí kỹ thuật để suy ra lỗi chi tiết. Trích dẫn
khớp nguyên văn nhưng không chứng minh kết luận “chỉ chứa nhãn”.
Chất lượng phân tích FAIL.

Browser giữ trang kết quả để duyệt nội dung và đóng nhánh trước khi
đưa gợi ý vào ô soạn hoặc bấm Gửi bình luận. Không có POST tạo bình
luận. PostgreSQL cô lập giữ **2** hàng bình luận fixture, gồm một
tombstone. Fingerprint Task, Review và Deliverable khớp trước/sau
lượt phân tích. Lần kiểm tra thao tác bình luận bằng phản hồi đã lưu
thuộc phiên trước và vẫn là bằng chứng riêng.

## Dispatch và token

| Bước | Model qua Groq | HTTP website / thời gian | Ledger | Input | Output | Reserve | Giá tham chiếu USD |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| Vision | `qwen/qwen3.8-27b` | POST 201 / 3.929 ms | 994 ms | 896 | 91 | 4.608 | 0,00108080 |
| Synthesis | `openai/gpt-oss-120b` | POST 201 / 1.614 ms | 1.255 ms | 425 | 217 | 5.120 | 0,00019395 |
| Feedback | `openai/gpt-oss-120b` | POST 200 / 2.476 ms | 1.840 ms | 648 | 453 | 5.120 | 0,00036900 |
| **Tổng 3/3 lượt** | | | | **1.969** | **761** | **14.848** | **0,00164375** |

Hai khoảng cách giữa dispatch là **71,998 giây** và **87,822 giây**.
Ứng dụng giữ trần **6.000 TPM**, input cap 4.096 cho cả ba lượt,
output cap 512 cho Vision và 1.024 cho hai lượt GPT-OSS. Tổng token
provider báo là **2.730**. Ba dispatch `SUCCEEDED / REPORTED`, mỗi
scope GLOBAL, PROFILE và USER có ba reservation `SETTLED`. Có **0**
`HELD` và **0** bucket đang hoạt động. Không có request retry, fallback,
OpenAI hay Text Generator trong phiên này.

Thời gian ledger tính từ dispatch đến ghi kết quả. Website không thu
HTTP và latency mạng riêng của provider. Groq Free do Owner xác nhận.
Ngân sách là 0 USD, `billed_cost=NULL` và số tiền thanh toán thực tế
chưa có bằng chứng độc lập. Giá trong bảng là số tham chiếu.

## Phạm vi, bảo toàn và kết quả kiểm tra

- Đã dùng lại bootstrap PostgreSQL, FFmpeg đã pin, fixture browser và
  luồng website sẵn có. Chỉ PostgreSQL synthetic
  `ht_video_acceptance_0858bf8040a8b95b48af05914d734ddc`, system ID
  `7714668463575547949`, nhận 48 migrations. History khớp development
  và Django xác nhận plan trống trên schema test. Seed 31 tài khoản
  synthetic trước live. Viewer bị từ chối OPTIONS 403. Các POST live
  đi qua origin Vite và có CSRF. Giới hạn GLOBAL của database test là 3.
- Browser Vision, xác nhận/đọc lại Task, kiểm tra Feedback trước khi
  đóng nhánh và đối soát final đều exit 0. Lượt synthesis đã gửi đúng
  một lần và có đầy đủ receipt. Kiểm tra sau POST ban đầu exit 1 vì
  mã kiểm tra đòi `approved_suggestions=[]`, trong khi React bỏ trường
  rỗng. Đọc lại kết quả hiện hữu xác minh không có gợi ý được duyệt. Không
  gửi lại synthesis. Chuẩn bị `bc81265a0be2be7774d2f083c4185924` dừng
  exit 1 do kiểm tra PID chưa đủ trường, trước khi tạo DB hoặc dispatch.
  Phiên thực tế dùng đúng một bộ tiến trình nghiệm thu.
- Hậu kiểm exit 0, đã dừng Django/Vite nghiệm thu, thu hồi DB, bridge
  và credential fixture, không còn listener nghiệm thu hoặc decoder
  test. Các tiến trình development 8000/5173 đã có trước vẫn hoạt động.
  `.env`, backup và 52 file bằng chứng lịch sử được đối chiếu khớp.
- Development giữ **48 migrations**, **35 bảng**, plan trống,
  **0 HELD** và cùng số AI dispatch. Fingerprint schema, migration
  history, sequences và các bảng nghiệp vụ/AI khớp. Fingerprint toàn
  DB lệch ở `accounts_user` và `django_session`, số hàng tương ứng
  vẫn là 5 và 4. Trong đúng cửa sổ hai snapshot phát hiện một
  `last_login` mới, phù hợp với thay đổi tài khoản và phiên đăng nhập
  của môi trường development đang hoạt động. Không xác định được
  tiến trình đã ghi từ snapshot tổng hợp. Mọi lệnh của phiên này tới
  development là chỉ đọc. Đăng nhập và mutation nghiệm thu đều có đích
  loopback cô lập với system ID riêng.
- Phiên này chỉ cập nhật tài liệu. Tận dụng 75/75 kiểm thử backend
  của bản sửa prompt và bằng chứng lịch sử, không chạy full regression.
  `git diff --check` exit 0.

Biên nhận và ảnh synthetic nằm trong thư mục riêng được Git bỏ qua
`.local_backups/HT-AI-MVP-FINAL-WEBSITE/0858bf8040a8b95b48af05914d734ddc/`.
Hai snapshot development nằm trong `.local_backups/HT-AI-MVP-VIDEO-ROLLOUT/`
với tiền tố `video-final-website-0858bf8040a8b95b48af05914d734ddc`.

| Biên nhận | SHA-256 |
| --- | --- |
| `ready.json` | `be61b50dabdc16810591fbf2068924646abee4488aba20724c633db5861ce8ba` |
| `slot-1-response.json` | `caca3c3d40e1f742bb3a4e6b54d56c6c644e56676f4087adc208bc435f12cde7` |
| `slot-2-response.json` | `28241028e357cebfb6fba9958e1426460d9c0585db0a8c558ea5c1a315f1e6db` |
| `slot-3-response.json` | `a6790ea1f9af09a67059800986565949ee80a62e15fe85f225ea45a8eb13c435` |
| `vision-quality-review.json` | `5de6d3a1641a8036b01dae7f06fb8f0c39455a7edd5709156be5c7e9da7e062a` |
| `video-accepted.json` | `e705298d252a5f14525c43cddf27aac4168528a9260f94bfcc15ce18f7b3c0ef` |
| `feedback-quality-fail-unchanged.json` | `c11b59acd2231f40f72996304fb1f6463d863a6bc38dd103035499626fa2773e` |
| `browser-closeout.json` | `e6726cb2433bd11347f044520b8a8867669e3a9a57c36a96d76db167dffb592c` |
| `postflight.json` | `3d3a3e26f15c0ba58d09fc60a0365f53589539099c5563c36cdb157f9bacec51` |
| `development-fingerprint-diff.json` | `fa37c86980c39951ab17c50ec4e72cfbfc09d1196f2b3702be05f0d0aeb23c50` |

## Phạm vi đề xuất cho MVP

Giữ Text Generator trong phạm vi đã PASS. Video có thể dùng thử như
trợ lý dựng bản nháp từ những quan sát ảnh tĩnh được quản lý kiểm
chứng. Luồng chọn nguồn, synthesis có provenance và lưu Task đã chạy
đúng trong phép thử hẹp này. Độ phủ Vision và việc gộp nhiều thuộc tính
còn hạn chế chất lượng. Với Feedback, tiếp tục dùng Review và bình
luận thủ công cho tới khi Owner chấp nhận chất lượng phân tích. Kết
quả cho thấy validator đã đối chiếu trích dẫn đúng, còn model chưa
hiểu nội dung được trích dẫn. Không phát hiện mất nguồn, lỗi lưu Task
hay đột biến dữ liệu ngoài thao tác trong môi trường cô lập.

**Owner Review Gate.** Giữ kết quả FAIL và các biên nhận lịch sử.
Phiên đã đóng, không còn lượt live được phép. Evaluation 50+50 vẫn
BLOCKED vì thiếu dataset Owner.
