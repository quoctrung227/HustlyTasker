# HT-AI-MVP — Điều tra và xử lý blocker Video Vision

## Final practical completion — 2026-12-04

Quản lý chọn quan sát phù hợp hoặc nhập công việc thủ công khi thiếu bằng chứng. Việc lưu Task thủ công đã kiểm chứng qua trình duyệt trên PostgreSQL cô lập. [MVP handover](AI_MVP.md#final-practical-completion--2026-12-04)

## Final live acceptance — 2026-12-04

Current live F1 passed structure with four distinct observations, lengths 76/86/111/104. The reviewer selected the white uppercase title. Overall accuracy remains partial, particularly shape and placement. [Live evidence](AI_MVP.md#final-live-acceptance--2026-12-04)

The current one-frame acceptance rehearsal passed with fake transport and isolated PostgreSQL (exit 0). [Run status and receipts](AI_MVP.md#final-live-acceptance--2026-12-04)

## Video pipeline reliability hardening — 2026-12-04

Đã ghi giới hạn 0–7 mục, 1–240 ký tự và một nhận định riêng cho mỗi mục vào prompt. Validator chặn mô tả lặp giữa các nhãn. Nghiệm thu offline đạt 73/73, gồm cả replay lịch sử. Chất lượng nhận diện thực tế vẫn cần đối chiếu với ảnh. [Contract and acceptance criteria](AI_MVP.md#video-pipeline-reliability-hardening-2026-12-04)

**Cập nhật 04/12/2026.** Lượt F1 cuối đạt phạm vi ảnh tĩnh, có bằng chứng
đúng về chữ, màu, hình vuông vàng và bố cục trái/phải. Quản lý synthetic
giữ hai mục đã đối chiếu. Synthesis vẫn FAIL độc lập vì thêm bitrate
ngoài nguồn vào Task. [Biên nhận nghiệm thu cuối](AI_MVP.md#final-acceptance-and-handover-2026-12-04)

**PARTIAL — ĐÃ KHẮC PHỤC NHÃN QUAN SÁT — VISION CÒN SAI NỘI DUNG.**
Ngày 02/12/2026, giờ Việt Nam. Phạm vi một frame F1 từ clip synthetic
đã pin. Bằng chứng đạt của Feedback, Text Generator, Video Synthesis
và persistence giữ theo báo cáo trước.
[Checkpoint trước](AI_TARGETED_QUALITY_COMPLETION_REPORT.md)

## Lỗi 502 lịch sử

Run `a161f9035c34ee8e42b8dd24961eef2d` ghi API HTTP 502
`INVALID_PROVIDER_RESPONSE`. Ledger ghi `RECONCILED / REPORTED`,
893 input, 352 output, reserve 4.608 và 0 HELD. Adapter đọc usage
trước khi kiểm tra assistant choice, `finish_reason=stop` và
content. Validator tiếp tục kiểm tra JSON strict, định danh frame,
timestamp, enum, số mục và giới hạn nội dung. Các nhánh này có thể
trả cùng mã lỗi công khai. Biên nhận website lượt đó thiếu raw
completion và finish reason. **Nguyên nhân cụ thể của 502 lịch sử
chưa xác định.**

Prompt bốn nhóm mới trước phiên khác cách diễn đạt của các lượt F1
từng trả JSON hợp lệ. Biên nhận Phase 3B từng nhận đúng hai dòng chữ,
gạch vàng và hình vuông nhưng mô tả sai nền thành hai phần. Sự khác
biệt prompt và mẫu output đó không đủ để truy nguyên 502 lịch sử.
[Groq adapter](../backend/apps/ai/groq_adapter.py) ·
[Envelope F1 lịch sử](../backend/apps/ai/testdata/groq_phase3b_vision/provider-response-F1.json)

## Lượt chẩn đoán và bản sửa

Lượt `72da14b35c461cc383db8a32360ef8cb` giữ prompt đầu phiên.
Django nhận upload qua API có CSRF, PostgreSQL synthetic và FFmpeg
đã pin. Guard hiện có xác minh đúng digest clip và JPEG F1. Cơ chế
capture đã diễn tập lưu HTTP, latency, finish reason, stage/mã
validation và phần output đã lọc. Biên nhận giới hạn trường và độ
dài, không giữ API key, header, ảnh base64 hay dữ liệu riêng tư.
Ảnh chuẩn dùng riêng khi chấm, nằm ngoài prompt.

Groq HTTP 200, `finish_reason=stop`, Django HTTP 201. Cả sáu mục raw
gắn `category=VERIFY` cùng `certainty=OBSERVED`. Quality guard đưa
tất cả về `UNKNOWN`, nên **0 mục dùng được**. Model chép đúng hai
dòng chữ trắng và gạch vàng, nhưng mô tả sai nền teal chỉ nằm bên
trái, thêm dải trắng bên phải và đặt hình vuông sang trái. Lỗi nhãn
và các sai lệch nội dung có bằng chứng từ lượt chẩn đoán này.

Chỉ sửa prompt Vision theo lỗi đã thấy. Chi tiết rõ dùng OBSERVED
với TYPOGRAPHY, PALETTE, GRAPHICS hoặc OVERVIEW theo bốn nhóm. VERIFY
chỉ dùng với UNKNOWN. Prompt yêu cầu kiểm tra vị trí theo toàn khung.
Giữ nguyên xử lý của validator, schema, giới hạn 4.096/512, model và
quota. Kiểm tra sau sửa đủ điều kiện lượt hai vì có lỗi cụ thể, usage
lượt đầu đã settle và bản sửa đã PASS offline.
[Prompt và validator](../backend/apps/ai/video_vision.py) ·
[Test Vision](../backend/apps/ai/test_video_vision.py)

## Đối chiếu F1 sau sửa

Lượt `180019d9d81fd332f810e021855f2515` qua validation và trả một
mục `OBSERVED` ở mỗi category yêu cầu. Bốn mục đều có provenance F1.
[Ground truth F1](AI_PHASE3_LIVE_ACCEPTANCE_PLAN.md#4-tiêu-chí-nội-dung-sau-khi-đã-được-phê-duyệt)

| Nhóm | Chi tiết đúng | Sai lệch và cách duyệt |
| --- | --- | --- |
| Chữ | Tiêu đề **MỞ ĐẦU** lớn, trắng, in hoa, ở phía trái. Dòng phụ nhỏ hơn. | Model đọc **HUSTRYTASKER DEMO 01** thay cho **HUSTLYTASKER DEMO 01**. Kiểm tra lại trước khi dùng cả mục. |
| Màu | Nền teal, chữ trắng, hình vuông vàng. | Mục PALETTE phù hợp ảnh và có thể giữ nguyên. |
| Hình | Hình vuông vàng bên phải và gạch vàng ngay dưới tiêu đề. | Mục GRAPHICS thêm vùng trắng lớn phía dưới không có trong ảnh. Loại cả mục nếu dùng trực tiếp. |
| Vị trí và bố cục | Các chi tiết đúng về chữ bên trái và hình bên phải xuất hiện trong mục chữ và hình. | Mục OVERVIEW chia khung thành nửa trên teal và nửa dưới trắng, sai bố cục. Loại mục này. |

Độ phủ nhãn đạt **4/4 nhóm**, nhưng chỉ **1/4 mục** sạch để dùng ngay
khi duyệt theo cả mục. Vùng trắng bịa là sai lệch chính của bố cục.
Phạm vi một ảnh tĩnh chưa đạt nghiệm thu chất lượng đầy đủ dù lỗi nhãn
đã được xử lý. Cả hai lượt dùng riêng Vision. Không tạo proposal,
Task hay gửi synthesis.

## Kiểm thử, usage và bảo toàn

- Guard hiện có chạy keyless trên container tắt mạng, **15/15 PASS**,
  exit 0. Hai diễn tập dùng fake transport, FFmpeg và PostgreSQL
  synthetic, ghi đúng lỗi mô phỏng với `finish_reason=stop`,
  reconcile đầy đủ, exit 0. Diễn tập sau sửa khớp hash prompt mới.
- Hai suite `apps.ai.test_video_vision` và
  `apps.ai.test_video_quality_replay` **22/22 PASS**, exit 0.
  Ca mới xác minh VERIFY gắn OBSERVED vẫn về UNKNOWN. Django check
  và model drift đạt. Hai probe live exit 0 vì đã ghi đủ bằng chứng
  kỹ thuật. Không chạy full regression.
- `git diff --check` đạt. Sáu checksum SHA-256 của biên nhận khớp
  với bảng dưới và sáu liên kết tệp trong báo cáo đều truy cập được.

| Lượt | Groq / Django | Finish | Input / output | Thời gian provider | Reserve | Giá tham chiếu USD |
| --- | --- | --- | ---: | ---: | ---: | ---: |
| 1 | 200 / 201 | stop | 893 / 278 | 1.250 ms | 4.608 | 0,00182640 |
| 2 | 200 / 201 | stop | 892 / 276 | 2.052 ms | 4.608 | 0,00181760 |
| **Tổng 2/2** | | | **1.785 / 554** | | **9.216** | **0,00364400** |

Hai lượt `qwen/qwen3.8-27b` cách **218,954 giây** và dùng tổng
**2.339 token** thực báo cáo, dưới policy 6.000 TPM. Cả hai dispatch
`SUCCEEDED / REPORTED`, ba reservation theo scope của mỗi lượt đều
`SETTLED`, 0 HELD. `billed_cost=NULL`, chưa có số tiền thanh toán
độc lập. Hai lượt đã dùng hết.

Fingerprint development khớp trước/sau các run. Kiểm tra chỉ đọc
xác nhận đúng system ID, 48 migrations và 0 HELD. Các container,
bridge, cổng cô lập và decoder đã dọn. Hash `.env`, backup, dataset
50+50, receipt lịch sử được kiểm tra và biên nhận lượt đầu đều khớp.
Evaluation giữ mốc preflight, chưa chạy batch.

Source chỉ đổi `backend/apps/ai/video_vision.py` và
`backend/apps/ai/test_video_vision.py`. Handover và các tài liệu trạng
thái đã cập nhật. Dừng tại Owner Review Gate với kết quả Vision PARTIAL.

Biên nhận nằm dưới `.local_backups/HT-AI-MVP-VIDEO-RETEST/`.

| Thư mục và biên nhận | SHA-256 |
| --- | --- |
| `vision-live-72da14b35c461cc383db8a32360ef8cb/provider-response-F1.json` | `9264e58f375b9b87a648a05266c2ee3a232833cd4e17edf07b92935c698e593f` |
| `vision-live-72da14b35c461cc383db8a32360ef8cb/result.json` | `5f77c63b0a78cb4ed4a1db09b71e8c63a03d554f8c1576f5bf4e611b538031b7` |
| `vision-live-72da14b35c461cc383db8a32360ef8cb/wrapper.json` | `99ddda241a999d5dbf805b6f1ec6c317b1bc57992201506e15d38888bf2f09a4` |
| `vision-live-180019d9d81fd332f810e021855f2515/provider-response-F1.json` | `dbe08af327f1e456e38f540c703d5674eaefbff934a4eec0772c1f68d621ea84` |
| `vision-live-180019d9d81fd332f810e021855f2515/result.json` | `c682d74a54d67a05926585590b5af22751aeece39d51230ad12aecedcbb258b0` |
| `vision-live-180019d9d81fd332f810e021855f2515/wrapper.json` | `4a02ffe056cdb58ba8f4f18d627a948802c8f6d63d951698825f323d4847923a` |
