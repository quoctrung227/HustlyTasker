# HT-AI-MVP — Đối soát lịch sử Phase 3B

**HT-AI-MVP — HISTORICAL EXCEPTION ACCEPTED — CONTROLLED LIVE V2 PREFLIGHT PASS — READY FOR OWNER LIVE APPROVAL**

Ngày 02/12/2026, giờ Việt Nam. Kiểm tra chỉ đọc xác nhận **trường hợp C**.
Cluster PostgreSQL dùng một lần của lượt F1 đã bị dọn và không còn giữ
reservation có hiệu lực. Hồ sơ lưu trữ thiếu bằng chứng để xác nhận
settlement giao dịch lịch sử. Phase 3B vẫn có **0 request Groq/OpenAI thật**.

## Biên bản Owner chấp thuận

Owner chấp thuận phương án C ngày 02/12/2026 cho đúng F1 của run
`8ce902fea95946be96de706105b1ee09` lúc 13:01:29 ngày 28/11/2026, giờ Việt Nam.
Biên bản ghi một lượt Groq, HTTP provider 200, HTTP ứng dụng 502, usage
908/355/1.263 và reservation lịch sử bảo thủ 4.608 token. Settlement giữ
`UNVERIFIED`. Không phát sinh bút toán, billed cost, UUID, điều chỉnh quota
hoặc hoàn trả token. Bản ghi riêng có SHA-256
`a0566e6ad1de0d22cee9fc1b3258156233c14d2fa68a26362a8ecafaa3b35c46`.
[Biên bản JSON và checksum nguồn](AI_PHASE3B_HISTORICAL_F1_EXCEPTION.json)

## Preflight keyless và kiểm thử closeout

Preflight riêng nhận đúng một biên bản bằng run ID, slot, phê duyệt,
SHA-256 nội dung chuẩn hóa LF và bốn checksum nguồn gốc. Nó xác minh
cleanup của PostgreSQL tmpfs cũ, chốt v2 chưa tồn tại và đọc ledger
development trong giao dịch `READ ONLY`. Run video khác vẫn cần bằng
chứng settlement riêng. Launcher, runner và guard đã diễn tập giữ nguyên
checksum. Kiểm tra timeout, usage không hợp lệ và dispatch sau lỗi giữ
nguyên tại guard v2.
[Preflight](../scripts/check-ai-video-multiframe-live-v2-preflight.ps1) ·
[Test](../scripts/test-ai-video-multiframe-live-v2-preflight.ps1)

| Kiểm chứng | Kết quả |
| --- | --- |
| Test trọng tâm | 15/15, exit 0. Sai ID/khung/checksum, thiếu phê duyệt, thiếu cleanup, run khác chưa đối soát, dispatch hoặc bucket còn hoạt động đều bị chặn. Truy vấn thật trên PostgreSQL disposable không mạng đọc một hàng `HELD` và preflight từ chối. Cleanup PASS. |
| Preflight keyless | `KEYLESS_PREFLIGHT_PASS`, exit 0. Bốn run video được kiểm tra, development có 0 `HELD`, 0 dispatch chưa đối soát và 0 bucket hoạt động. Settlement F1 vẫn `UNVERIFIED`. |
| Hậu kiểm | Exit 0. 48 migrations, 35 bảng, fingerprint development khớp trước/sau. Backup, `.env`, 27 tệp lịch sử và 13 cặp receipt/ledger diễn tập khớp. Container fixture còn lại bằng 0. |
| Bảo toàn manifest | Guard/runner/launcher/MP4 và hash phụ thuộc `e9aaf35984576bd6b06993e5a1f45cf3231dc70b65f31f83e52983d8ec7c1e93` vẫn khớp Phase 3A. Giữ 4 lượt, 18.944 token, 6.000 TPM, 61 giây và 0 USD. |

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\scripts\test-ai-video-multiframe-live-v2-preflight.ps1 -WithPostgres
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\scripts\check-ai-video-multiframe-live-v2-preflight.ps1
```

Log và `exit-codes.json` nằm trong
`.local_backups/HT-AI-MVP-PHASE3B/closeout-verified-a701d51ca08c48ffa33c9fcfbd75db28/`.
SHA-256 của `tests.stdout.log` là
`da1491fdc0bd62504674616b7c8f21b644152c31d5c5d4259967a6fb5e295337`
và của `preflight.stdout.log` là
`68bb697a8fc840334abdb6a45269a8d3ba6bde86e2d748019a25dfbfc17204cf`.
Hậu kiểm ghi ở `preservation.json`. Lượt thử trước đó đã dọn container
sau lỗi truyền template inspect qua PowerShell. Lượt cuối sửa cách đọc
metadata Docker và chạy hết 15 ca. Không chạy lại full regression.

## Định danh và usage

| Thuộc tính | Bằng chứng |
| --- | --- |
| Run, mode, slot | `8ce902fea95946be96de706105b1ee09`, `live`, attempt số 1, F1 tại 0 ms. Run ID khớp trong latch, metadata SQLite, result, wrapper và approval lịch sử. |
| Thời điểm claim | 28/11/2026 13:01:29.838159 giờ Việt Nam, `2026-11-28T06:01:29.838159Z`. Latch được tạo lúc `06:01:22.8167774Z`. |
| Model và phản hồi | Groq `qwen/qwen3.8-27b`, HTTP 200, 1.247 ms. Ứng dụng trả HTTP 502 `INVALID_PROVIDER_RESPONSE`. |
| Usage | Receipt và SQLite cùng ghi 908 input và 355 output token. Tổng 1.263 khớp số Owner cung cấp và phép cộng từ hai trường đã lưu. SQLite cũ không có cột `total_tokens`. Envelope provider gốc, cached token và số reasoning thực tế không được lưu. |
| Reservation | Chốt ghi 4.608 token cho một lần gửi, gồm trần 4.096 input và 512 output. Ledger có đúng một attempt `failed` và lý do đóng `provider_attempt_failed`. |
| Deployment gốc | PostgreSQL 16.14 dùng một lần, `ht_video_acceptance_8ce902fea95946be96de706105b1ee09`, system ID `7713098444570587181`, 48 migrations. PostgreSQL chạy trên tmpfs. |
| ID giao dịch và quyết toán | UUID `AiDispatch`, UUID các `AiDispatchReservation`, ID request của provider, settlement digest và hóa đơn thực tế đều chưa tìm thấy. Số attempt SQLite chỉ định danh lượt trong chốt. |

Nguồn gốc là `.local_backups/HT-AI-MVP-VIDEO-LIVE/live-8ce902fea95946be96de706105b1ee09/`.
Một lượt F1 khác trong run `245cf0f2086242b2b887e8cc45f32a1a` báo 908/303
và có settlement riêng. Run `7ae4325771774a63a9c7211945afedd5` cũng có
settlement riêng. Fixture kiểm thử mô phỏng 908/355 và tổng 1.263 là bằng
chứng hồi quy của bản sửa accounting. [Kết quả lịch sử và bản sửa](AI_MVP.md#vision-usage-contract-after-the-accounting-fix)

## Nguồn đã đối chiếu

| Nguồn | SHA-256 và vai trò |
| --- | --- |
| `live-…/dispatch.sqlite` | `76ceb71ce48165dd5d75b2f06c3209d4f9b0c0ac16c86372f6b82a91e338e095` · hàng attempt và chốt đã đóng. Schema chỉ có `metadata` và `attempts`. |
| `live-…/result.json` | `66ee0d67cf11eb8f52f99e95ccab339b397c7ebcf8e244567cfb13f7e2bdd836` · khớp toàn bộ trường attempt được đối chiếu, ứng dụng HTTP 502, không có trường governance. |
| `live-…/wrapper.json` | `8b1bcbcfeac9bdd9a1207ad1c45a98040631e8a538b73cf615f271f746b5aa59` · identity, worker exit 2, cleanup PASS, trước/sau cùng fingerprint. `child_diagnostics` rỗng. |
| `live-…/live-approval.json` | `e9fbbe54d4084d934336e53a753a028eb66bba80fd04f6f9f4a8497e63dc6432` · run ID và system ID của lượt gốc. |
| `HT-AI-MVP-VIDEO-LIVE/video-live-once.json` | `7d2c46e27e5aa7705a45090d4ece6a1922027a17318f169113ee98666ff6e8e0` · latch đã dùng của run cũ. |
| `HT-AI-MVP-VIDEO-LIVE/run.ps1` | `250624b839a451258d49b5039a7b82ae6721d914dd235c2113e3f0d036102d9c` · khớp wrapper, xác minh tmpfs, capture worker có giới hạn và dọn PostgreSQL/bridge đúng ID. |
| `HT-AI-MVP-VIDEO-ROLLOUT/acceptance-8ce902fea95946be96de706105b1ee09-process.json` | `1888f33d18e51515ae02e6439122f9c453c74d6ce905a1b70c46887265eaf50d` · kiểm tra development exit 0, `rollout_live=false`. |
| `HT-AI-MVP-VIDEO-TOKEN-FIX/development-before.json` và `development-after.json` | `999754ffe341a17a0d2d9edddd6f440f98271c2d261baf9f75d2ede3285d7ded` và `daa43b030672e634de7a911a201c8eafd095e6efbeea7f987c1edfcf4d549078` · cùng system ID development và cùng tập hash biên nhận cũ. |
| `HT-AI-MVP-VIDEO-20261128/source-checkpoint.json` | `d422d47c61448ea5d02ae2121e0b97d886a766279cc8cb2708ebafcb74a4d5b9` · checkpoint trạng thái source, không có snapshot transaction. |
| Backup ngoài repo `hustlytasker_development_20261128T053845Z.dump` | `6b369530458a49988c80baf8e38fbd111af5faac961881f0bcd90f522f7206f7` · 172.322 byte, tạo trước lượt F1, receipt chỉ tới `hustlytasker_db` và system ID development. |

Đã tìm đúng run ID, timestamp, system ID và container ID trong JSON, log và
checkpoint thuộc các thư mục video, retest, token-fix, rollout, Phase 3B
trong `.local_backups`. Cùng phép tìm trong metadata/log của backup ngoài
repo không tìm thấy bundle của PostgreSQL F1. Ba snapshot trong run gốc
`development-before.json`, `development-before-dispatch.json` và
`development-after.json` cùng SHA-256
`97f2a2d41b439bdf2ef7b64dc5fd470b83126384683fef4d827bfeb0ddcd14af`.
Các snapshot này thuộc development. Lượt tìm rộng gặp một số thư mục
kiểm tra ACL và backup tháng 10 bị hạn chế quyền đọc. Các nguồn theo đúng
ID và giai đoạn lịch sử nêu trên đã đọc được.

Launcher lịch sử chỉ lưu kết quả worker đã lọc. Không tìm thấy raw log
worker hoặc DB dump của chính cluster tạm. Commit `bbab10a` có governance
trước rollout nhưng thiếu các module video/runner tại thời điểm F1.
Wrapper cũ pin SHA-256 runner
`ccf4605159fe9b39e14b310f04094585bf843936e64ae2a22c98591e527bdb60`
và guard `7639d794ad495b64c583c69c1c84faeacc6e96ef2e4b87aff5bd3e1783963f9d`.
Các phiên bản đó không còn ở đường dẫn source hiện tại. HANDOVER lúc chạy
ghi adapter từ chối input dưới 2.048. Source và các test ở `8fda401` cho
thấy cách sửa về sau, giữ 908/355 nếu hợp lệ và tính 4.608 cho các cửa sổ
quota khi số input thấp. Việc đọc test hiện có chỉ xác minh quy tắc, không
suy ra kết quả DB của run cũ. [Governance](../backend/apps/ai/governance.py) ·
[Test Vision](../backend/apps/ai/test_video_vision.py)

## Trạng thái reservation và phạm vi quota

- **C có bằng chứng trực tiếp.** Wrapper ghi cleanup PASS. Lượt kiểm tra
  Docker hiện tại theo tên, label và ID trả về 0 container/bridge thuộc
  run. Số volume theo label và listener cổng 64918 cũng bằng 0. PostgreSQL
  cũ dùng tmpfs nên không còn PostgreSQL ledger hoạt động của run.
- **A chưa xác minh.** HTTP 200 xác định có phản hồi provider. HTTP 502
  xác định ứng dụng từ chối. Các trường giao dịch cần để chứng minh
  settlement không có trong hồ sơ.
- **B bị loại trong phạm vi đã kiểm tra.** Không còn cluster của run hoặc
  hold đang hoạt động trong các ledger cục bộ được đối chiếu.
- **D áp dụng cho riêng trạng thái giao dịch trước cleanup.** Thiếu hàng
  PostgreSQL gốc để biết kết quả settlement lúc đó. Bằng chứng về cluster,
  tài nguyên và hold hiện tại đủ để phân loại toàn vụ là C.
- **Ledger hiện tại tách biệt.** `hustlytasker_db`, system ID
  `7671936116369391654`, có 48 migrations, 35 bảng, 0 reservation `HELD`,
  0 dispatch `RESERVED/DISPATCHING/OUTCOME_UNKNOWN` và 0 bucket có hold
  đang hoạt động. Có ba dispatch `GROQ_LIVE / SUCCEEDED / REPORTED`.
  Các bucket `GLOBAL`, `PROFILE`, `USER` của development đều
  `active_count=0` và `reserved_amount=0`. ID bucket của cluster cũ
  không được lưu. Bucket GLOBAL của governance nằm trong từng database.
- **Ảnh hưởng tới v2.** Claim cũ đã ngoài cửa sổ rolling 1 phút và 24 giờ
  của ứng dụng tại thời điểm đọc ngày 02/12. Không có hold từ cluster cũ
  để đưa vào ledger mới. Quota và hóa đơn trên hệ thống Groq ngoài phạm
  vi bằng chứng cục bộ. Khi Owner xem xét phiên mới, manifest tiếp tục
  giữ 4 lượt, 18.944 token dự trữ, 6.000 TPM, cách ít nhất 61 giây và 0 USD.

## Các phương án đã trình Owner trước closeout

1. Ưu tiên bổ sung receipt settlement có thể đối chiếu với đúng run/slot,
   database, thời điểm và model. Nếu có export usage từ Groq, lưu nguồn
   và checksum, xác minh đối sánh đủ chặt. Export chỉ xác nhận dữ liệu
   phía provider, còn settlement ứng dụng cần bằng chứng của giao dịch đó.
2. Nếu không thể khôi phục hồ sơ gốc, Owner có thể quyết định chấp nhận
   một biên bản đối soát lịch sử riêng cho trường hợp C. Hạch toán bảo
   thủ trong biên bản là **một lần gửi và 4.608 token dự trữ**, giữ riêng
   usage thô 908/355, không ghi khoản thực trả hoặc suy ra trạng thái
   `RECONCILED`. Không đưa con số 4.608 vào cửa sổ mới. Phương án này cần
   Owner phê duyệt rõ là đủ để đáp ứng điều kiện hồ sơ khi xem xét v2.
3. Nếu cần cơ chế lưu biên bản có cấu trúc, thiết kế tối thiểu là hồ sơ
   bổ sung chỉ ghi nối tiếp ngoài live ledger, gắn run/slot, system ID,
   thời điểm, model, hash bằng chứng, trạng thái thiếu settlement và
   phê duyệt của Owner. Kiểm thử bắt buộc gồm từ chối sai định danh,
   phát hiện cùng lượt nhập lặp, bảo toàn khi có hold/cluster đang hoạt
   động, giữ usage/phí chưa biết, và chứng minh không sửa latch, ledger,
   quota hoặc gọi provider. Thiết kế này chưa triển khai. API
   `reconcile_dispatch` hiện giới hạn ở `OPENAI_OFFLINE`.

## Kiểm chứng và bảo toàn

Python SQLite `mode=ro&immutable=1` với `query_only`, `quick_check=ok`
và đối chiếu ledger/result đạt, exit 0. Docker inventory, PostgreSQL
`READ ONLY` và đối chiếu fingerprint development với hậu kiểm Phase 3B
đạt, exit 0. SHA-256 của 27 tệp lịch sử, backup và `.env` khớp.
Chốt live v2 vẫn chưa tồn tại. Runtime Django/React, migration và guard
v2 giữ nguyên. Owner đã chấp nhận biên bản lịch sử cho mục đích preflight.
Settlement giao dịch lịch sử vẫn chưa có chứng từ. Dừng tại **Owner
Review Gate** để chờ phê duyệt live riêng.
[Báo cáo Phase 3B](AI_PHASE3B_CONTROLLED_LIVE_ACCEPTANCE_REPORT.md)
