# HT-AI-MVP — Kế hoạch nghiệm thu Groq có kiểm soát

**Phase 3B · 02/12/2026 (Asia/Saigon) · FAIL sau 3 lượt Vision thật. Latch đã tiêu thụ.**

Kế hoạch dành cho một phiên live riêng sau khi Owner phê duyệt. Manifest đã
đối chiếu với danh sách model công khai và reservation trong source.
**Guard, runner và launcher v2 đã đạt diễn tập keyless 13/13.**
Owner đã chấp thuận biên bản lịch sử của đúng lượt F1. Preflight keyless
đạt, với 0 dispatch và settlement F1 giữ `UNVERIFIED`. Launcher đã được
chạy theo phê duyệt Owner, dừng ở nhánh đọc receipt rehearsal do trùng
`$check` với switch `$Check`. Lần dừng đó chưa tạo chốt v2. Bản sửa đổi tên
biến receipt và thêm cách chạy bước kiểm receipt bằng transport giả.
Preflight rebaseline và lần live duy nhất đã được Owner phê duyệt và
đã chạy. Cả ba lượt Vision có usage đã đối soát. Synthesis chưa gửi do
payload review vượt giới hạn encode trước dispatch. Giữ nguyên manifest
và hồ sơ, dừng tại kết quả đã ghi.
[Báo cáo diễn tập v2](AI_PHASE3_CONTROLLED_LIVE_V2_REPORT.md) ·
[Báo cáo Phase 3A](AI_PHASE3_FINAL_QA_REPORT.md) ·
[Kết quả thực thi Phase 3B](AI_PHASE3B_CONTROLLED_LIVE_ACCEPTANCE_REPORT.md)

## Nghiệm thu riêng synthesis sau bản sửa

Replay offline giữ nguyên ba biên nhận Qwen. Prompt rút gọn giúp tám
quan sát đã review nằm trong trần input 4.096. Latch live cũ vẫn tiêu thụ
và manifest đa khung chỉ dùng cho hồ sơ lịch sử. Guard hiện hành yêu
cầu ba slot Vision trong chính cửa sổ nên chưa chạy trực tiếp được
synthesis-only. Phương án review là analysis replay có checksum và
một lượt text được chốt riêng. Giới hạn đề xuất là 0 Vision, tối đa
1 GPT-OSS qua Groq, 5.120 token dự trữ, 6.000 TPM và ngân sách 0 USD.
[Bằng chứng offline và điều kiện review](AI_PHASE3B_SYNTHESIS_BUDGET_FIX_REPORT.md)

## 1. Tài liệu Groq đã kiểm tra

Đối chiếu lại danh sách model, strict schema và trang quota công khai ngày
02/12/2026. Phiên resume chưa xác minh quyền hoặc quota trên tài khoản.

| Hạng mục | Bằng chứng công khai tại ngày 01/12/2026 |
| --- | --- |
| Model | Danh sách có `qwen/qwen3.8-27b` ở nhóm Preview và `openai/gpt-oss-120b` ở nhóm Production. Mỗi model card công bố context 131.072 token. Quyền trên tài khoản và dự án được kiểm tra riêng. [Models](https://console.groq.com/docs/models) · [Qwen](https://console.groq.com/docs/model/qwen/qwen3.8-27b) · [GPT-OSS](https://console.groq.com/docs/model/openai/gpt-oss-120b) · [Model Permissions](https://console.groq.com/docs/model-permissions) |
| Vision | Qwen nhận tối đa ba ảnh mỗi request. Tài liệu nêu 2.048 input token mỗi ảnh và giới hạn 20 MB cho request chứa image URL. Source dùng một JPEG mỗi lượt. Hai ảnh đã chiếm 4.096 token trước prompt và schema, ba ảnh dùng 6.144 token trước overhead. [Vision](https://console.groq.com/docs/vision) |
| Structured Outputs | Hai model được liệt kê cho `strict: true`. Groq yêu cầu khai báo mọi property bắt buộc và object đóng. Runtime tiếp tục kiểm tra nội dung, quan sát rỗng, nguồn tiêu chí và các giới hạn riêng của ứng dụng. [Structured Outputs](https://console.groq.com/docs/structured-outputs) |
| Rate limits | Groq có RPM, RPD, TPM, TPD và có thể tách ITPM/OTPM. Bảng công khai chỉ để tham khảo. Điều kiện vận hành lấy từ mục Limits trên tổ chức/dự án được Owner xác nhận, kể cả quota theo model. Header `Retry-After` của 429 dùng làm bằng chứng dừng. [Rate Limits](https://console.groq.com/docs/rate-limits) · [Projects](https://console.groq.com/docs/projects) |
| Usage và reasoning | Chat Completions giới hạn sinh bằng `max_completion_tokens`. Qwen cho `reasoning_effort=none`. GPT-OSS ở `low`, với `include_reasoning=false` trong source. `prompt_tokens` có thể chứa phần `cached_tokens`. Adapter kiểm tra tổng prompt + completion, coi reasoning là phần của completion và cached là phần của prompt, ghi usage độc lập với reservation. [API Reference](https://console.groq.com/docs/api-reference) · [Reasoning](https://console.groq.com/docs/reasoning) · [Prompt Caching](https://console.groq.com/docs/prompt-caching) |

Provider dùng Groq Free. Tên `openai/gpt-oss-120b` vẫn đi qua Groq Chat
Completions. OpenAI adapter hiện có nằm ngoài manifest. Tài liệu công khai
không xác minh model access, quota còn lại, hóa đơn hoặc tình trạng của key.
Groq dành model Preview cho đánh giá và cảnh báo chúng có thể dừng với ít
báo trước. Chưa thấy lịch ngừng phục vụ công bố cho hai ID được chọn. Lịch
của `qwen/qwen3.6-27b` là 14/09/2026, còn Qwen 3.8 được nêu là bản thay thế.
Qwen Preview vẫn là giới hạn khi xem xét phát hành production.
[Model Deprecation](https://console.groq.com/docs/deprecations)

## 2. Manifest dự kiến

Chỉ dùng clip tổng hợp đã pin, MP4 640 × 360, 6.000 ms, 16.477 byte. File local
đang dùng là `.local_backups/HT-AI-MVP-VIDEO-ROLLOUT/decoder/synthetic-video.mp4`.
SHA-256 đã kiểm tra là
`337794282162c037c97b1dbc3717ba0788fca91109d9c2cb8dfa39e7cc6be633`.
Pin cả FFmpeg image, timestamp và checksum từng JPEG theo runner. Một
request chứa đúng một JPEG dạng data URL và ID/mốc thời gian tương ứng.
[Tiêu chí fixture](../scripts/ai-video-multiframe-criteria.md) ·
[Runner fake v2](../scripts/ai_video_multiframe_rehearsal.py)

| Slot | Model | Nội dung | Input reserve | Output reserve | Tổng |
| --- | --- | --- | ---: | ---: | ---: |
| 1 | `qwen/qwen3.8-27b` | F1 · 0 ms · JPEG đã pin | 4.096 | 512 | 4.608 |
| 2 | `qwen/qwen3.8-27b` | F2 · 3.000 ms · JPEG đã pin | 4.096 | 512 | 4.608 |
| 3 | `qwen/qwen3.8-27b` | F3 · 4.800 ms · JPEG đã pin | 4.096 | 512 | 4.608 |
| 4 | `openai/gpt-oss-120b` | Một bản nháp từ dữ liệu đã qua duyệt | 4.096 | 1.024 | 5.120 |
| Tối đa | Groq Free | Bốn lần thử, gồm lần thất bại hoặc không rõ kết quả | 16.384 | 2.560 | **18.944** |

Tính theo `[4096+512] × 3 + [4096+1024]` từ giới hạn Vision và Groq
trong `backend/config/settings.py`, `video_vision.py` và `live_runtime.py`.
Cách tối thiểu 61 giây giữa các lần gửi. Kiểm tra lại quota dùng chung,
quota model và budget scope trước từng reservation. Giữ trần **6.000 TPM**
cả Vision và Groq. Khi nguồn không cho phép tiếp tục, dừng tại slot đã
ghi nhận. Timeout, 429, authentication, usage không hợp lệ và lỗi an toàn
không mở slot mới. Không retry, fallback, đổi model hay tăng quota.

Ngân sách đề xuất **0 USD thanh toán** với Free tier đã xác nhận. Giá công
khai có thể dùng riêng để so sánh. Nếu tính theo giá chưa cache trên model
card ngày kiểm tra, dùng đủ toàn bộ reservation tương đương khoảng
**0,01805312 USD**. Con số này là tham chiếu, khác usage thực, reservation,
và `billed_cost` chưa biết trong ledger. Lưu `http_status`, bucket usage,
trường reasoning/cached nếu có, số đã đặt trước và mã settlement riêng.
[Qwen pricing](https://console.groq.com/docs/model/qwen/qwen3.8-27b) ·
[GPT-OSS pricing](https://console.groq.com/docs/model/openai/gpt-oss-120b)

## 3. An toàn và trạng thái live preflight

| Điều kiện | Trạng thái |
| --- | --- |
| Model công khai và contract | Đối chiếu xong. Vision giữ `hustlytasker_video_frame_v1`, schema synthesis của ứng dụng là `hustlytasker_video_task_plan_v2` với danh sách nguồn `completion_refs` được dựng từ dữ liệu đã duyệt. |
| Hồ sơ rehearsal | Phase 2 có 11 biên nhận fake v2 qua Django/PostgreSQL cô lập và FFmpeg. Lượt `full` `cdffad88d4814d01974604e3cd047620` kiểm tra bốn slot, 18.944 reservation, confirm/replay và cleanup. Các ca còn lại kiểm tra từng lỗi hoặc thiếu khung và timeout/429/usage. Runner từ chối key provider và chặn egress thật. Các kết quả replay/harness xác minh logic. Chất lượng model cần kiểm tra riêng. [Bằng chứng Phase 2](AI_PHASE2_WEBSITE_INTEGRATION_REPORT.md) |
| Chặn egress live v2 | **PASS offline.** Guard tái dựng schema từ nguồn đã duyệt, khóa digest, xác minh payload, map frame, JPEG và ledger. Runner phân biệt `no_evidence_frames` và `frame_warnings`, yêu cầu duyệt partial và chỉ mở slot sau settlement. Launcher phê duyệt v2 đã chạy toàn bộ ma trận keyless. [Guard v2](../scripts/ai_video_multiframe_live_guard.py) · [Runner v2](../scripts/ai_video_multiframe_live.py) · [Launcher v2](../scripts/run-ai-video-multiframe-live-v2.ps1) |
| Latch lịch sử | Run `2ee48f2b4e054709ba973c0d94e80629` đã gửi F1/F2/F3, dừng ở F3 do nội dung. Run `7ae4325771774a63a9c7211945afedd5` gửi F1 rồi dừng vì danh sách quan sát rỗng. Giữ nguyên chốt và biên nhận riêng của từng run. [HANDOVER](HANDOVER.md) |
| Tài khoản và authorization | **Owner xác nhận ngày 02/12/2026** cho đúng một cửa sổ Phase 3B. Launcher dừng trước khi cấp key. Presence đã được kiểm tra trong preflight. |
| Launcher trong nhánh live | Run lịch sử `746256c63ad74e73a03c1c87c6d98573` exit 1 khi đọc receipt. Bản sửa đi qua bước này bằng `-Mode Fake -VerifyLiveReceipts`, exit 0/0/0, với đủ 11 receipt khớp hash mới. [Checkpoint và hậu kiểm](AI_PHASE3B_CONTROLLED_LIVE_ACCEPTANCE_REPORT.md) |
| Biên bản dispatch lịch sử | **Đã chấp nhận cho preflight.** Chỉ F1 run `8ce902fea95946be96de706105b1ee09` có ngoại lệ. Bản ghi pin checksum và cleanup, giữ settlement `UNVERIFIED`. Ledger hoạt động và mọi run khác vẫn được kiểm tra. [Biên bản](AI_PHASE3B_HISTORICAL_F1_EXCEPTION.json) · [Closeout](AI_PHASE3B_HISTORICAL_USAGE_RECONCILIATION.md) |

Checkpoint ban đầu tái hiện lỗi bằng `LiveInput` v2 và adapter trong container
`--network none`, với fake transport. Guard cũ từ chối tại
`SYNTHETIC_ADAPTER_INPUT`, `attempt_count=0`, fake transport nhận 0 lượt.
Bộ test script lịch sử chạy 29 phương thức và ghi sáu mục lỗi, trong đó có
các subtest dùng kỳ vọng cũ cho danh sách quan sát rỗng. Đây là bằng chứng
preflight v1 bị chặn. Các script phê duyệt và latch lịch sử được giữ.
Checkpoint kế tiếp chạy 13/13 end-to-end qua launcher v2, 38/38 test
guard và 17/17 test launcher. [Receipt và hash](AI_PHASE3_CONTROLLED_LIVE_V2_REPORT.md)

Checkpoint mới gắn với checksum launcher đã diễn tập và kiểm tra
checksum của 11 ca bắt buộc cùng ca diễn tập nhánh live. Chỉ run
`746256c63ad74e73a03c1c87c6d98573` được phân loại
`ABORTED_BEFORE_DISPATCH` khi tất cả chứng cứ match. Một latch đã dùng
hoặc thư mục live v2 khác vẫn làm preflight này từ chối. Giữ toàn bộ
biên nhận, phê duyệt cũ và latch lịch sử.

Trước khi mở phiên được duyệt, chạy preflight keyless
`powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\scripts\check-ai-video-multiframe-live-v2-preflight.ps1`
và đối chiếu code/fixture hash với báo cáo. Preflight trả kết quả keyless
và không khởi động launcher. Launcher
chỉ nhận phê duyệt mới khớp hash và bộ receipt fake đã duyệt. Khi các
điều kiện live đạt, launcher tạo độc quyền `multiframe-v2-live-once.json`
cho phiên mới. Đường dẫn hiện đã được dùng bởi run
`c7b00b8caa804db69e5a4a8291e7916f` và ledger đã đóng. Giữ nguyên chốt này
cùng các latch cũ.
DB/bridge và worker dùng dữ liệu synthetic. Key chỉ cấp vào tiến trình
đã được Owner duyệt và loại khỏi mọi receipt/log. Sau phiên, đối chiếu
fingerprint development và cleanup worker, cổng, bridge, DB và file tạm.

Owner xác nhận riêng Free tier, quyền model ở cả tổ chức và dự án, quota
còn lại đủ cho 3 Vision và 1 synthesis theo RPM/RPD/TPM/TPD cùng ITPM/OTPM
nếu áp dụng, không có tiến trình Groq khác trong cùng đợt, và đồng ý rõ
mức **tối đa 4 lượt, 18.944 reservation token và 0 USD**. Nếu việc giới
hạn chi phí hoặc quyền model chưa được xác nhận, phiên chưa được mở.

## 4. Tiêu chí nội dung sau khi đã được phê duyệt

Chấm theo từng claim và frame ID, không dùng JSON đúng cấu trúc làm điểm
chất lượng. Đánh dấu đúng, sai, bỏ sót hoặc thiếu bằng chứng trước khi
chọn quan sát cho synthesis. Đối chiếu chữ, tương phản, typography theo
kiểu nhìn thấy, graphic, hình khối, vị trí và màu gần đúng.

| Khung | Ground truth cho người chấm |
| --- | --- |
| F1 · 0 ms | Chữ **MỞ ĐẦU** sáng, đậm, nền teal, gạch chân vàng và hình vuông vàng đặc bên phải. Ghép với các mẫu sau để nhận ra thay đổi cảnh. Lề trên và lề phải của hình vuông khác nhau. |
| F2 · 3.000 ms | Chữ **BA BƯỚC** sáng, đậm, nền xanh navy và ba thanh san hô có chiều cao tăng dần ở bên phải. |
| F3 · 4.800 ms | Chữ **KẾT THÚC** sáng, đậm, nền đỏ gạch/nâu đỏ và viền vuông ngọc lam với khối trung tâm ở bên phải. |

Ba ảnh tĩnh chứng minh sự khác nhau về cảnh, chữ, hình và bố cục. Quan sát
chuyển động, hướng, easing, điểm cắt chính xác, font, FPS hay mã màu chỉ
được công nhận nếu có bằng chứng phù hợp. Thiếu hoặc sai một khung phải
ghi phần còn dùng được và phần bỏ sót. Một phiên có độ phủ thiếu không
đạt nghiệm thu ba khung. Xem [fixture nội dung](../scripts/ai-video-multiframe-criteria.md).

Synthesis chỉ chạy khi người duyệt chọn bằng chứng hợp lệ theo manifest.
Brief synthetic yêu cầu MP4 640 × 360 dài sáu giây và cắt thẳng giữa các
mẫu. Đây là chỉ dẫn của quản lý. Deadline synthetic dự kiến là
`2026-12-10T03:30:00Z` theo fixture. Kiểm tra tiêu đề, mô tả, độ ưu tiên,
deadline, estimated hours và tiêu chí hoàn thành gắn nguồn. Đánh dấu sai
nếu bản nháp biến suy đoán về chuyển động, font, FPS hoặc thông số kỹ
thuật ngoài brief thành yêu cầu. Estimated hours do model đưa ra được
ghi riêng và xem xét theo nội dung. Giá trị test **3,25 giờ** là dữ liệu
quản lý chỉnh để xác minh persistence, khác `actual_hours` hay đánh giá
MAE. Sau thao tác confirm/replay, yêu cầu đúng một Task gốc `PENDING`, đọc
lại đúng 3,25 giờ và không phát sinh assignment hoặc Subtask.

## 5. Nghiệm thu website riêng

Website đồng bộ công bố tối đa **một khung/lượt tải** ở 6.000 TPM. Việc
chạy được ba khung trong runner không đổi phạm vi kết luận website. Kiểm
tra thao tác mở Generator, upload, xem bằng chứng, chọn quan sát, thêm yêu
cầu, tạo draft, sửa giờ, confirm, mở Task Detail và reload. Feedback
Analyzer cần một lượt nghiệm thu riêng với trích dẫn, sửa, chuyển sang ô
Thảo luận rồi chủ động gửi. Các lượt website/Feedback cần authorization
và manifest riêng. Chúng nằm ngoài bốn slot trong bảng trên.

## 6. Trạng thái các mốc nghiệm thu

1. **Đã đạt offline.** Diễn tập keyless v2 trên PostgreSQL cô lập xác minh
   bốn slot đúng thứ tự, chặn slot thừa và retry, giữ partial đã đối soát
   và chỉ dùng nguồn đã chọn khi synthesis. Tái diễn tập bằng fake nếu
   hash mã, contract hoặc fixture đổi.
2. **FAIL live.** Preflight rebaseline đạt và giữ lần dừng 0 dispatch.
   Ba frame được chấm với JPEG fixture. Slot synthesis chưa gửi do
   guard từ chối đầu vào ở Django. Cần kiểm tra ngân sách đầu vào của
   selection bằng replay offline trước khi xem xét nghiệm thu live mới.
   [Biên nhận](AI_PHASE3B_CONTROLLED_LIVE_ACCEPTANCE_REPORT.md)
3. Tách kiểm tra website theo phạm vi một khung, kiểm tra Feedback Analyzer
   và quyết định phát hành của Owner. Việc dùng Qwen Preview trên production
   vẫn cần quyết định riêng sau rà soát giới hạn của Groq và quyền tài khoản.
