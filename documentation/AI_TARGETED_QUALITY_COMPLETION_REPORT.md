# HT-AI-MVP — Nghiệm thu chất lượng có giới hạn

**PARTIAL — FEEDBACK PASS — VISION FAIL — FEATURE FREEZE — OWNER REVIEW.**
Ngày 02/12/2026. Phiên Owner duyệt
`a161f9035c34ee8e42b8dd24961eef2d` đã dùng đúng hai lượt Groq Free.
Cả hai chức năng AI được giữ theo quyết định của Owner.

## Kết quả website

| Luồng | Kết quả |
| --- | --- |
| Feedback Analyzer | **PASS** với hai nguồn mới và focus trống. GPT-OSS nhận đúng phụ đề chậm ở giây 12–18 và nhạc nền át giọng ở giây 25. Trích nguyên văn `S1` và `S2`, mỗi trích dẫn gắn đúng vấn đề. Đề xuất đồng bộ phụ đề và giảm nhạc, để ngỏ độ trễ và mức âm lượng chưa biết. |
| Video Vision | **FAIL khi xác thực đầu ra.** Upload clip đã pin cho một frame F1. Django trả HTTP 502 `INVALID_PROVIDER_RESPONSE`. Usage hợp lệ, đã đối soát. Kết quả bị từ chối không xuất hiện trong UI hoặc database, nên chưa chấm được độ phủ chữ, màu, hình và bố cục. |
| Text Generator, Video synthesis và Task persistence | Giữ bằng chứng đạt trước đó. Phiên này không phát lại các luồng đó. [Nghiệm thu trước](AI_FINAL_TARGETED_RETEST_REPORT.md) |

Preflight keyless so sánh đúng hai câu Owner đưa với payload từ encoder
hiện có, gồm `"focus": ""`. Payload dùng 3.685 theo cách tính bảo thủ
của encoder với trần 4.096. Feedback giữ nguyên prompt. Kết quả PASS
chỉ xác minh trường hợp hai nguồn cụ thể này. Hai lần FAIL trước với
các câu ngắn có nhãn synthetic vẫn được lưu làm bằng chứng riêng.

Trên React, chuyển gợi ý live vào ô soạn và chỉnh nội dung. Kiểm tra số
bình luận và fingerprint nghiệp vụ trước khi bấm Gửi đều khớp. Bấm nút
Gửi đúng một lần, HTTP 201. Bình luận
`92097623-79a3-4f4b-8893-e79af3bff838` đọc lại đúng nội dung sau reload,
số mục theo API tăng **2 → 3**. Task, Review và Deliverable vẫn cùng
fingerprint. Chỉ browser nghiệm thu thực hiện thao tác ghi này.

## Vision và kiểm thử

Biên nhận mới nhất trước phiên cho thấy Qwen tập trung vào chữ.
Envelope F1 gốc trong Phase 3B từng nhận được hai dòng chữ, gạch vàng
và hình vuông, đồng thời mô tả sai nền teal thành hai phần. Phiên
này siết phạm vi chỉ dẫn theo thứ tự chữ đọc được, màu chính, hình
hoặc vật thể, vị trí và bố cục. Giữ schema, validator, output cap 512
và cơ chế duyệt bằng chứng. Prompt chỉ chứa hướng dẫn chung về ảnh
tĩnh. Nội dung ảnh chuẩn chỉ dùng để chấm sau khi nhận kết quả.
[Prompt Vision](../backend/apps/ai/video_vision.py) ·
[Envelope F1 lịch sử](../backend/apps/ai/testdata/groq_phase3b_vision/provider-response-F1.json)

Encoder Vision tại F1 dùng **4.010/4.096** theo phép tính có allowance
ảnh và framing. Replay keyless giữ nguyên các mục F1 lịch sử. Hai suite
`test_video_vision` và `test_video_quality_replay` đạt **21/21** trên
PostgreSQL cô lập, exit 0. Test cập nhật trong
[test Vision](../backend/apps/ai/test_video_vision.py).

Lượt Vision mới ở trạng thái `RECONCILED / REPORTED`, **0 HELD**,
với một analysis FAILED, 0 proposal và 0 Task trong workspace Generator.
API chỉ trả mã lỗi chung, receipt không giữ raw envelope của nội dung
bị từ chối. Chưa xác định được trường nào sai, nguyên nhân cụ thể của
lỗi 502 hay chất lượng bốn nhóm. Đây là lỗi ở bước kiểm tra phản hồi,
chưa đủ bằng chứng quy kết năng lực nhận dạng của model. Không đổi prompt
thêm và không gọi lại.

| Lượt | Model Groq | HTTP website / thời gian | Thời gian ledger | Input / output | Reserve | Giá tham chiếu USD |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| Vision | `qwen/qwen3.8-27b` | 502 / 4.124 ms | 1.306 ms | 893 / 352 | 4.608 | 0,00212240 |
| Feedback | `openai/gpt-oss-120b` | 200 / 2.681 ms | 2.184 ms | 665 / 593 | 5.120 | 0,00045555 |
| **Tổng 2/2** | | | | **1.558 / 945** | **9.728** | **0,00257795** |

Hai dispatch cách **93,094 giây**, trần 6.000 TPM, tổng usage provider
**2.503 token** và **0 HELD** sau đối soát. Thời gian ledger gồm phần
xử lý backend. Lượt thử đi qua Groq Free theo phạm vi Owner duyệt.
`billed_cost=NULL` ở cả hai dòng, chưa có bằng chứng thanh toán độc lập.

## Evaluation 50+50

Đã đọc bộ gốc trong
`D:\da\HustlyTasker\.local_backups\HT-AI-MVP-EVALUATION\dataset-v1`.
Kiểm tra keyless, chặn mạng, exit 0. Cả **5/5** checksum khớp
`SHA256SUMS.txt`. Mã SHA-256 của chính manifest checksum là
`1c3013b37fa9a9158121288494d8dd55bbdc9df220a1208b8feb2390657111ac`.
Reference có đúng 100 ID tương ứng.

| Bộ input | Validator evaluator | Encoder Groq, gồm framing |
| --- | ---: | ---: |
| `generator-cases.json` | 50/50 | 50/50, 3.302–3.415/4.096 |
| `feedback-cases.json` | 50/50 | 50/50, 3.446–3.609/4.096 |

Sẵn sàng về input. Dataset hiện là `DRAFT_PENDING_OWNER_REVIEW`.
Kiểm thử keyless xác nhận adapter có thể lấy nguyên chuỗi
`ProviderResult.raw_json` sau khi phản hồi qua validation, để ghi
vào `raw_output` cùng ID ca, usage và latency cho evaluator. API
website trả payload đã xử lý. Adapter không trả chuỗi raw cho phản
hồi bị từ chối qua đường này. Nếu không có raw thật cho một attempt,
evaluator cho phép `raw_output: null` và ghi `no_output`. Không
chuyển object UI ngược thành raw. Reference chỉ phục vụ chấm điểm,
không truyền vào encoder. Không có `actual_hours_by_ref`, chưa có
căn cứ tính MAE. Không tạo lại dataset, kết quả, điểm hoặc actual hours.
Chạy batch live vẫn cần Owner duyệt dataset và phạm vi thu kết quả riêng.
[Evaluator hiện có](../scripts/evaluate_ai_mvp.py)

## Bảo toàn và bàn giao

- Bootstrap áp dụng 48 migrations hiện có chỉ trên PostgreSQL synthetic,
  system ID `7714680293951279150`. Chrome qua Vite/Django loopback,
  Viewer bị từ chối và POST kiểm tra CSRF. Vision test browser exit 1
  vì POST thực tế là 502. Feedback browser, persistence, đối soát và
  cleanup exit 0. Không chạy full regression hoặc batch evaluation.
- Development dừng suốt phiên nghiệm thu. Nhận diện container, volume
  và PostgreSQL system ID khớp. Checksum vật lý volume qua mount chỉ
  đọc trước/sau khớp `5bbd4b20c1c3434f56d0a6eec8aeaaa1ca20f54b926c6ca81243abb4e35f4a12`.
  Gate ban đầu dùng snapshot SQL dừng trước bootstrap vì container
  offline. Mốc SQL 48 migrations và 0 HELD của development thuộc phiên
  trước. Phiên nghiệm thu không khởi động database để đo lại mốc đó.
  Khi khôi phục tiến độ, container này đang chạy và thời điểm start
  sau biên nhận đóng phiên. Truy vấn chỉ đọc xác nhận đúng system ID,
  48 migrations, 0 HELD và 0 dispatch chưa đối soát.
- Dọn PostgreSQL synthetic, bridge, Django/Vite, decoder, fixture
  credential và tài nguyên test. Cả 75 fingerprint của dataset và
  bằng chứng đã chọn đều khớp, cùng `.env` và backup. `git diff --check`
  đạt. Giữ các kết quả lịch sử.
- Source chỉ đổi prompt Vision và assertion test. Cập nhật báo cáo
  này, HANDOVER, PROGRESS, AI_MVP, CHANGELOG, roadmap và trạng thái
  yêu cầu. Dừng tại Owner Review Gate với hai lượt đã tiêu thụ.
  Lần khôi phục chỉ kiểm tra biên nhận, checksum và tài nguyên, gửi
  0 request mới và không chạy lại suite.

Biên nhận được giữ tại
`.local_backups/HT-AI-MVP-FINAL-WEBSITE/a161f9035c34ee8e42b8dd24961eef2d/`.

| Biên nhận | SHA-256 |
| --- | --- |
| `slot-1-response.json` | `2d529e3996f156f5381f3334230a49ec3cb3d857fd6eef54dafe2a7165104c10` |
| `slot-2-response.json` | `cba516d8c8ffb8504f328570b24103b7a88a94d0bcb71858b649269e35077198` |
| `feedback-accepted.json` | `3cb0f368ec0c1357c1f7505ba79c2503ad2fcf479692e138bc1ff7d1123b51c6` |
| `browser-closeout.json` | `f41b631a47b3c3b418e43bf0f3509874be95ffecb990c9cdbe982990edf3cd86` |
| `postflight.json` | `f770af17e0355bc649ae235b2daeaa5dde2214961fb242de27c47585d2edc72c` |
