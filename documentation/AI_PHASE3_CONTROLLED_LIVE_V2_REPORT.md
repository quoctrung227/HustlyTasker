# HT-AI-MVP — Diễn tập chốt controlled live v2, Phase 3A

Ngày 02/12/2026, giờ Việt Nam. Phạm vi được Owner duyệt gồm chốt, runner,
launcher và diễn tập offline. Nền ứng dụng ở `main` / `8fda401` với kết
quả Phase 3A đã lưu gồm 1.320 Django, 1.338 Vitest và 91 ca Playwright đã
chọn. Đợt này giữ runtime Django/React và sử dụng lại bằng chứng đó.
[QA ứng dụng](AI_PHASE3_FINAL_QA_REPORT.md)

## Kết quả live Phase 3B — 02/12/2026

Preflight dùng hash launcher đã sửa và 12 bộ biên nhận đã đối chiếu,
test 34/34 và keyless preflight exit 0. Run live
`c7b00b8caa804db69e5a4a8291e7916f` đối soát đủ ba lượt Vision.
Synthesis trả 400 `INPUT_TOO_LARGE` trước reserve. Chốt đã tiêu thụ,
ledger đóng. Kết quả FAKE trước đó vẫn chứng minh confirm/replay 3,25
giờ trong chế độ offline. [Kết quả và nguyên nhân live](AI_PHASE3B_CONTROLLED_LIVE_ACCEPTANCE_REPORT.md)

## Checkpoint launcher Phase 3B — 02/12/2026

Hash launcher sau khi sửa xung đột scope là
`12b66f0915c0852abbc2649fb39dc15cc7a6648baf18e33c501f4cdb68f0ac95`.
Launcher hỗ trợ `-Mode Fake -Scenario success -VerifyLiveReceipts` để
chạy cùng bước đọc biên nhận với live, sau đó tiếp tục bằng transport giả.
Test scope tái hiện đúng lỗi ép kiểu với launcher cũ (exit 1), bộ test
launcher sửa đạt 19/19 (exit 0). Bộ 11 receipt cần thiết đã được tái tạo
với hash mới. Lượt `87eb3aead76e4d9f9575b50d461fab1c` qua nhánh đọc
receipt và bootstrap, exit 0/0/0, 4 lượt fake và 18.944 token dự trữ.
Bảng hash và receipt Phase 3A phía dưới ghi checkpoint cũ.
[Bằng chứng Phase 3B](AI_PHASE3B_CONTROLLED_LIVE_ACCEPTANCE_REPORT.md)

## Nguyên nhân và phạm vi thay đổi

Chốt cũ chỉ nhận synthesis v1 với schema cố định. Contract hiện tại
dùng v2, sinh enum `completion_refs` từ nguồn đã duyệt. `data.frames`
chỉ chứa khung đã được chọn. Cấu trúc hợp lệ có `observations: []` có
thể được đối soát usage, sau đó ghi nhận thiếu bằng chứng.

- `scripts/ai_video_multiframe_live_guard.py` kiểm tra hợp đồng trên
  đường POST thực tế của adapter và giữ ledger một lần.
- `scripts/ai_video_multiframe_live.py` chạy cùng đường Django cho cả
  fake và live đã duyệt, đối chiếu receipt của Django theo scope
  actor/Profile/Workspace và idempotency key của từng khung. Diễn tập
  chặn kết nối Python ra ngoài đích PostgreSQL loopback riêng, dùng
  transport giả và không nhận key. FFmpeg thật chạy với `--network none`.
- `scripts/run-ai-video-multiframe-live-v2.ps1` dựng PostgreSQL tmpfs
  riêng, xác minh identity, quản lý latch và ghi receipt ngoài Git.
- `scripts/test_ai_video_multiframe_live_guard.py` và
  `scripts/test-ai-video-multiframe-live-v2.ps1` kiểm chứng các đường từ
  chối. Chốt và test một khung lịch sử được giữ lại.

## Contract và các điểm dừng

Manifest vẫn là `qwen/qwen3.8-27b` cho F1/F2/F3, một JPEG mỗi POST, và
`openai/gpt-oss-120b` cho tối đa một synthesis trên cùng endpoint Groq.
Vision dùng `hustlytasker_video_frame_v1`, pin clip và SHA-256 JPEG ở các
mốc 0, 3.000 và 4.800 ms. Synthesis dùng
`hustlytasker_video_task_plan_v2`. Guard dựng lại schema từ payload,
đối chiếu nguồn trực tiếp, gợi ý được duyệt và map frame, rồi khóa hash
của payload và schema trước dispatch.

Lượt thiếu bằng chứng có đối soát không tham gia synthesis. Lỗi nội
dung chỉ mở khung kế sau khi ledger ứng dụng đã đối soát đúng usage.
Synthesis cần quan sát trực tiếp được chọn và đồng ý rõ nếu partial,
kể cả partial do `frame_warnings`. Timeout, 429, lỗi xác thực hoặc
usage sai dừng gửi mới. Guard dùng hai đồng hồ để kiểm tra cách nhau
ít nhất 61 giây và giữ tối đa bốn lần thử kể cả lỗi. Giới hạn 6.000 TPM,
reservation 4.608 mỗi Vision và 5.120 synthesis, tối đa 18.944 token.
Cửa sổ fake tăng cả đồng hồ guard và Django theo bước 61 giây.

## Bằng chứng trước và sau khi sửa launcher

Lượt launcher đầu `6ef7348e69a44aa68fa9c7ee72e1569a` dừng trước
worker vì Docker Desktop không publish cổng của bridge `--internal`.
Đã dùng bridge riêng bind PostgreSQL vào loopback, kiểm tra lại bind
và tách chặn mạng fake ở tiến trình Python. Lượt kế
`988c8de72c4340dfb36abcb4e92f5711` bootstrap exit 0 nhưng Django dừng
trước dispatch. Đã đưa đồng hồ fake lên trước Django init để giữ thứ
tự timestamp của các default field và thời điểm chuyển trạng thái.
Hai lượt cũ dọn tài nguyên và khớp fingerprint development.
Lượt `f2cd98b35aa64f1ea4059f136927af73` đã gửi 4 lượt fake rồi
gặp HTTP 429 khi replay trong vài giây thực. Đồng hồ throttle DRF
chưa theo thời gian của guard và governance. Đã đồng bộ timer trong
runner fake, giữ nguyên rate và cache enforcement trong ứng dụng.

Kết quả guard hiện có 38/38 trong Docker keyless `--network none`,
gồm 23 test multiframe v2 và 15 test chốt một khung. Kết quả launcher
qua AST 17/17, gồm kiểm tra approval, các hash, tamper receipt, một lần
tạo latch và các kiểu counter. Cả hai suite exit 0.

## Hash của bộ đã diễn tập

| Thành phần | SHA-256 |
| --- | --- |
| Guard | `6cecfedf7632682491f35611a4cb45e0ceeada4021c66b912bfb6a8e5ce7124f` |
| Runner | `606fe8492629df913dbddedeb4370b4e718b5574eeb7ec90f839b23221e46173` |
| Launcher | `4a920dd14d7a1d543c5cc82f55c0920770ace365f27f0fd5547e10c1d7a9f673` |
| MP4 synthetic | `337794282162c037c97b1dbc3717ba0788fca91109d9c2cb8dfa39e7cc6be633` |
| Tập input/runtime phụ thuộc | `e9aaf35984576bd6b06993e5a1f45cf3231dc70b65f31f83e52983d8ec7c1e93` |

Lượt full `f2ffe398526345bbbe1d2ee2c523f1a2` chọn F1/F3 cho
synthesis dù Vision có quan sát ở cả ba khung. Schema cho phép
`O1,O2,P1,MANAGER,MEDIA`. Digest payload và schema được duyệt là
`72245794417397eac47fe2ce65fe38971dcc2290ce5b6d70dc8c7691e1254f02`.
Kết quả confirm và readback có một Task gốc `PENDING`, 3,25 giờ và
0 Assignment/Project/Subtask. Replay trả cùng dữ liệu, không có dispatch
mới. Receipt `result.json` có SHA-256
`bcb0e9e2c223f29d39a6f4789292a8620594efe5e382fb1ff80841ab0a31a5ef`.

## Kết quả end-to-end

Mọi dòng chạy launcher mới với PostgreSQL disposable và FFmpeg thật.
`PARTIAL`, `NO_EVIDENCE` và `EXPECTED_STOP` là kết quả mong đợi được
kiểm tra trong runner. Exit launcher/bootstrap/worker đều **0/0/0**.

| Kịch bản | Run ID | Kết quả | Dispatch fake | Token dự trữ |
| --- | --- | --- | ---: | ---: |
| `success` | `f2ffe398526345bbbe1d2ee2c523f1a2` | Full, chọn F1/F3 rồi confirm/readback | 4 | 18.944 |
| `partial-f1` | `d59375fc892e4a7ab554a2a3720b1370` | F1 thiếu bằng chứng, F2 có warning; consent bắt buộc | 4 | 18.944 |
| `partial-f2` | `07a5783e154c4595a0fceaf4cbb5be74` | F2 lỗi nội dung, F1/F3 giữ nguyên | 4 | 18.944 |
| `partial-f3` | `f520584880884f27adcde6edbd2192f8` | F3 mô tả rỗng, chỉ dùng F1/F2 | 4 | 18.944 |
| `partial-two` | `f275300a881f48f7ba9ad91d755bf7bb` | F1/F3 thiếu bằng chứng; chỉ dùng F2 đã duyệt | 4 | 18.944 |
| `all-empty` | `b8e76aa5f6904c8b8510cf72064d9b08` | Không có bằng chứng, không tổng hợp | 3 | 13.824 |
| `malformed` | `aac45ec35b88468f809955395b83a722` | Ba lỗi nội dung có usage, HTTP 502, không tổng hợp | 3 | 13.824 |
| `timeout` | `f2f679e511364c3b831cda04f7a69dd6` | HTTP 504, giữ reservation chưa đối soát, dừng ở F1 | 1 | 4.608 |
| `rate-limit` | `543656bf5d37445c941078a605823cae` | HTTP 429 và Retry-After, dừng ở F1 | 1 | 4.608 |
| `auth` | `7b12cc08f76d4b538b41d3992e891417` | Provider giả trả 401, API trả 503, dừng ở F1 | 1 | 4.608 |
| `invalid-usage` | `4ea1f5829e374bca8a4a4e06b7a637c0` | Tổng token sai, HTTP 502, dừng ở F1 | 1 | 4.608 |
| `replay-partial` | `5da7a369e19c48e9940daf9cdc030964` | Replay fixture F3 lỗi nội dung, partial | 4 | 18.944 |
| `replay-first` | `08194d101db441fda856c25b24c5d90e` | Replay fixture F1 rỗng, partial | 4 | 18.944 |
| **Tổng 13/13** | | **0 request thật trong ma trận** | **38** | **178.688** |

Số token tổng là lượng dự trữ mô phỏng của 13 cửa sổ tách biệt. Mỗi cửa sổ
giữ trần 18.944. Bộ guard còn kiểm chứng payload đổi sau duyệt, schema,
model, endpoint, JPEG và timestamp sai, thiếu settlement, claim đồng thời,
replay, request thứ năm và dispatch quá gần. Cả runner/latch thật tương
lai giữ đồng hồ hệ thống và tối thiểu 61 giây. Test dùng đồng hồ ảo đồng
bộ để kiểm chứng ngưỡng mà vẫn giữ các kiểm tra quota và throttle.

Lệnh offline đã chạy, dùng `-Scenario` tương ứng mỗi dòng.

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\scripts\test-ai-video-multiframe-live-v2.ps1
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\scripts\run-ai-video-multiframe-live-v2.ps1 -Mode Fake -Scenario success
```

Lệnh Python của unit test trong Docker keyless, source mount read-only,
`--network none` và test settings.

```text
python -B -m unittest -v test_ai_video_multiframe_live_guard test_ai_video_acceptance_guard
```

Log guard ở
`.local_backups/HT-AI-MVP-PHASE3-V2-GUARD-UNIT-cd1074936b9e48688e6d25eb75cc6f2f/`.
Log launcher unit ở thư mục QA với tên
`launcher-unit-53b799f4baa344e9bc7cec2ddd35a7a8.*`.
Ma trận và hash từng kết quả/ledger ở
`.local_backups/HT-AI-MVP-VIDEO-MULTIFRAME-V2-QA/matrix-4dd1e8f3630f4addb2b502b31523440a/results.json`.
Receipt riêng, phản hồi synthetic và SQLite ledger ở
`.local_backups/HT-AI-MVP-VIDEO-MULTIFRAME-V2/fake-<run-id>/`.

## Database, chốt và cleanup

Hậu kiểm exit 0. `hustlytasker_db` vẫn là PostgreSQL 16.14,
system ID `7671936116369391654`, 35 bảng, 48 migrations, plan rỗng,
Django check đạt và không có model drift. Snapshot đầu
`video-phase3-guard-v2-before-e9759935ec664be793326ef4b95995a6` và cuối
`video-phase3-guard-v2-after-0bc3252ac1ad458d995cca84963dd490` khớp về
schema, constraints, indexes, sequences, dữ liệu và migration history.
Toàn bộ 27 tệp latch/receipt lịch sử đã kiểm kê khớp SHA-256. `.env`
khớp fingerprint. Không ghi development. Bootstrap migration chỉ chạy
trong database PostgreSQL dùng một lần sau bước kiểm tra identity.

13 latch diễn tập là các tệp riêng theo run ID. Đường dẫn tương lai
`multiframe-v2-live-once.json` chưa có tệp. Launcher chỉ tạo độc quyền
đường dẫn đó sau phê duyệt live riêng và khi đủ receipt đã pin. Hậu kiểm
xác minh checksum của 13 cặp kết quả/ledger, 0 container/network/volume,
0 worker hoặc cổng kiểm thử còn mở và thư mục worker tạm đã được dọn.
Xem `preservation-after.json` trong thư mục QA.

Ma trận chốt có 38 dispatch fake. Cộng cả lượt chẩn đoán replay HTTP 429,
launcher ghi nhận 42 lượt fake. Suite unit chạy mock trong container
không mạng. Tất cả các lượt thực thi gửi **0 request Groq/OpenAI thật**.

## Owner Review Gate

**HT-AI-MVP — PHASE 3A FINAL OFFLINE QA PASS — CONTROLLED LIVE V2 READY — AWAITING OWNER APPROVAL**

Cần Owner phê duyệt riêng với đúng các hash, Free tier, quyền hai model,
quota từng model và quota dùng chung, không có tiến trình gọi đồng thời,
trần bốn lượt và ngân sách 0 USD. Chất lượng nội dung live và nghiệm thu
website của Owner vẫn chờ. Bộ evaluation 100 tình huống vẫn BLOCKED vì
thiếu dataset Owner. [Kế hoạch và điều kiện phiên live](AI_PHASE3_LIVE_ACCEPTANCE_PLAN.md)
