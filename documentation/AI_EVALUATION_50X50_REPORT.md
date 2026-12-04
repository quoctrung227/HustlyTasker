# HT-AI-MVP — Vision và Evaluation 50+50

## Final live acceptance — 2026-12-04

The final independent Video window closed after two dispatches and 0 HELD. Its failed synthesis is outside the 100-case Evaluation and does not revise Owner scores or MAE. [Live evidence](AI_MVP.md#final-live-acceptance--2026-12-04)

The separate Video acceptance window does not consume Evaluation slots. The original Evaluation has 100 Owner-reviewed cases, 100 valid contracts, 68 valid citations and 102 settled dispatches. MAE is unavailable without paired actual hours.

## Chốt điểm Owner 100/100 — 04/12/2026

Đã đối chiếu checksum dataset, archive và hai bộ kết quả gốc. Toàn bộ 100
raw output khớp biên nhận từng ca. Giữ nguyên 90 điểm đã có, nhập đúng 10
điểm Owner vừa phê duyệt cho G046–G050 và F046–F050. Provenance
**ChatGPT-assisted, Owner-approved**. Evaluator offline exit 0. Cả bốn
điểm trung bình khớp kỳ vọng.

| Luồng | Đã chấm | Relevance / 2 | Accuracy / 2 | Ca có nhận định thiếu căn cứ |
| --- | ---: | ---: | ---: | ---: |
| Text Generator | 50/50 | 1,86 | 1,90 | 4/50 |
| Feedback Analyzer | 50/50 | 1,54 | 1,66 | 7/50 |

Hợp đồng ứng dụng **100/100**, trích dẫn nguyên văn **68/68**, MAE **N/A**.
F017 nêu tiếng nền át lời trong phần tóm tắt nhưng bỏ sót vấn đề này khỏi
`issues`. F050 có nguồn xác nhận bản dựng đã duyệt và không cần chỉnh
sửa nên `issues` rỗng phù hợp. Evaluation vẫn 102/102 dispatch đã settle,
0 HELD, và không phát sinh request mới.

Bộ bàn giao nằm trong
`.local_backups/HT-AI-MVP-EVALUATION/live-9a4346ded9d6451787ae94df0e795dd1/owner-reviewed-100/`.

| Tệp | SHA-256 |
| --- | --- |
| `generator-results.json` | `bbdb626645692488c28ec132efeb37e02a064f6360dbf800a9ec1466388dff59` |
| `feedback-results.json` | `1d37df8465dd800423d7b58de1b14ffd6735eb9d60dfc9ce6749d090c5c78d7d` |
| `evaluation.json` | `88032489165d29f4f0061c074877aac81a12b83e3e673085dab5e91998e1e434` |
| `review-provenance.json` | `58c59777655eafcfbf6309c4facfc6ef855aec28913fd321e6dc9c6a8e10de85` |

## Checkpoint lịch sử — chốt thu thập 100/100

**Thu thập hoàn tất. Chờ chấm 10 ca cuối.** Run
`9a4346ded9d6451787ae94df0e795dd1` được restore từ archive đã pin vào
PostgreSQL synthetic 16.14, system ID `7715305319961878573`. Restore
khớp 92 dispatch, 276 reservation SETTLED, 0 HELD, đúng actor/tenant
và 48 migrations. Dataset khớp checksum. 90 raw output và toàn bộ
90 điểm **ChatGPT-assisted, Owner-approved** được giữ nguyên. G046–G050
và F046–F050 đều qua JSON và kiểm tra nghiệp vụ. Giữ nguyên
Text Generator, Feedback Analyzer, model, encoder và validator của run.
Không chấm điểm 10 ca mới. MAE N/A vì không có cặp actual_hours hợp lệ.

| Luồng | Ca qua hợp đồng | Latency trung bình | Input / output | Giá tham chiếu USD |
| --- | ---: | ---: | ---: | ---: |
| Text Generator | 50/50 | 1.338,12 ms | 27.017 / 15.637 | 0,01343475 |
| Feedback Analyzer | 50/50 | 1.737,22 ms | 30.807 / 22.931 | 0,01837965 |

Feedback có **68/68 trích dẫn nguyên văn khớp đúng nguồn**, trong 48/50
ca có dẫn chứng. F017 và F050 trả danh sách vấn đề rỗng, hợp lệ theo
validator và vẫn cần đánh giá chất lượng. Điểm của 90 ca giữ nguyên bảng
Owner bên dưới. Chất lượng 10 ca còn lại chưa có điểm.

Owner xác nhận Free tier, quyền model, quota và không có dispatch đồng thời.
Preflight có 61.899 token nội bộ còn lại trong cửa sổ 24 giờ. Đúng
10 request mới dùng 5.810 input và 4.214 output token, giá tham chiếu
0,00339990 USD, giãn ít nhất 62,75 giây. Groq trả 200 cả 10 lượt.
Generator API trả 201 và Feedback API trả 200. Lượt cuối báo còn 990
request/ngày và 6.562 token trong cửa sổ phút tại thời điểm phản hồi.
Trần ứng dụng vẫn 6.000 TPM. Ledger gốc gồm cả hai lượt Vision
lịch sử đã chạm 102/102 ở GLOBAL, PROFILE và USER, 0 HELD.
`billed_cost=NULL` là chưa có số tiền thực trả được xác minh.

Evaluator, worker và wrapper đều exit 0. Các file dưới đây nằm trong
`.local_backups/HT-AI-MVP-EVALUATION/live-9a4346ded9d6451787ae94df0e795dd1/resume-final-010/`.
Mỗi lượt có biên nhận bắt đầu, dispatch và kết quả, giữ nguyên cả ca thiếu
vấn đề. `owner-reviewed-090/` và các archive trước giữ nguyên.

| Tệp | SHA-256 |
| --- | --- |
| `generator-results.json` | `5d8a05e56652a48ad4b28346f77fa8388c80363b7760a921836f8b896873a2f4` |
| `feedback-results.json` | `646504048313e364225c424083bb1f9c05acb71519df75dafda1f256b7a81fa1` |
| `evaluation.json` | `3a55e518a02a417520abc75665dacee5c0c3e85ff4bc4c285167c2c09cd99b50` |
| `synthetic-evaluation-ledger.dump` | `49560d72c6a8ada54dab36cb78f5e0c17ba4f823d7ff9ba4b44d8dba809cb1b6` |

`wrapper.json` xác nhận cleanup PostgreSQL và bridge. Fingerprint
development khớp trước/sau Evaluation, 48 migrations, 0 HELD. Sau
cleanup, Video được bật trên development theo phê duyệt. Hai lượt Video
có run riêng và không đi vào Evaluation. [Readiness và nghiệm thu Video](AI_MVP.md#consolidated-acceptance-2026-12-04)

## Checkpoint lịch sử — 90 ca, cửa sổ quota chưa mở

**PARTIAL — ĐÃ NHẬP 90 ĐIỂM OWNER, 10 CA CHỜ QUOTA — 03/12/2026.**
Run `9a4346ded9d6451787ae94df0e795dd1` đã settle **92/102
dispatch**, gồm hai lượt Vision từ lô 1. Phiên resume gửi 72 lượt
GPT-OSS mới, từ G010/F010 đến G045/F045. Worker dừng trước G046
vì cửa sổ 24 giờ còn **4.416 token**, dưới reserve **5.120**.
Còn **10 ca**, gồm G046–G050 và F046–F050. Vision giữ PARTIAL.

## Nhập điểm cho 90 ca — 03/12/2026

Đã nhập `HT_AI_Evaluation_90_Owner_Approved.json`, SHA-256
`95bf52d70bf513e634a68338a99784fec67a51bc98fbf145b00c2f1b86d5cea7`.
Đối chiếu SHA-256 của manifest tổng, 5 tệp dataset, hai
manifest ca, tiêu chí tham chiếu và các export gốc.
Cả **90/90** SHA-256 UTF-8 của `raw_output` khớp biên nhận
từng ca. Giữ nguyên **18 điểm cũ**, thêm **72 điểm** vào bản
riêng, với provenance **ChatGPT-assisted, Owner-approved**.
Evaluator exit 0. Số liệu hợp đồng, latency và usage của 90
ca khớp bản lịch sử, MAE N/A.

| Luồng | Đã chấm | Relevance TB / 2 | Accuracy TB / 2 | Có nhận định thiếu căn cứ |
| --- | ---: | ---: | ---: | ---: |
| Generator | 45 | 1,889 | 1,911 | 4 |
| Feedback | 45 | 1,533 | 1,644 | 7 |

Các export có điểm nằm trong `owner-reviewed-090/` dưới chính
run `9a4346ded9d6451787ae94df0e795dd1`. Kết quả gốc và
biên nhận cũ giữ nguyên.

| Tệp | SHA-256 |
| --- | --- |
| `generator-results.json` | `ef0be64e268929a3b7b7550b4fda5d6704ac2f52737cecfe1b676369c449d209` |
| `feedback-results.json` | `929718a781abe8cc0754dd3b2c85cdcaf00fcadbc4bfee78dd94f5214f00b981` |
| `evaluation.json` | `079693d7d1ac16fc771fe987d81c1659b5153d057fafeca09b3006de2d80a7b1` |
| `review-provenance.json` | `6618c73a161e1c2b84bd9f80e764b97747b08e3d95785539f7df6178b1e25a6e` |

Tại **13:23:15 giờ Việt Nam**, restore keyless từ archive mới
nhất vẫn khớp 92/102 dispatch, 276 reservation SETTLED, một
scope và 0 HELD/unresolved. Ledger còn **4.416 token**, dưới
reserve **5.120** cho G046. Phiên này gửi **0 request**.
Mốc sớm nhất cho một lượt là khoảng 00:24:52 ngày 04/12/2026.
Sau 00:45, dự kiến có 31.172 token nếu usage giữ nguyên.
Kiểm tra quota nội bộ và Groq Free trước mỗi lượt. Khi tiếp
tục, dùng archive ở `resume-after-020/` và ba export cơ sở
mới từ `owner-reviewed-090/`. Giữ 90 điểm và để 10 ca mới
chưa chấm trong bộ 50+50.

Lúc 13:30:22 giờ Việt Nam cùng ngày, checksum của archive,
biên nhận restore đã xác minh và bản 90 điểm đều khớp. Không
có biên nhận dispatch mới. Cửa sổ chưa đến mốc giải phóng
token đầu tiên, nên số dư vẫn 4.416 và lượt này gửi 0 request.
Điều kiện kiểm tra Groq Free trước live vẫn chờ quota nội bộ
mở lại. Dùng biên nhận restore hiện có, chưa cần restore lần
nữa cho tới khi có thể thực hiện các ca còn lại.

Biên nhận restore `resume-after-020/owner-090-quota-check-1edd85b50ef841d9a59e447225fae49a.json`
có SHA-256 `559534ae1d68c2fe3acfa78b0ee0bed14aff418a05a8c340053f57d2be54e834`.
Cleanup đạt. Development vẫn 48 migrations, fingerprint 35 bảng
và checksum `.env` khớp. Decoder pin đã xác nhận có local.
[Cấu hình bàn giao nút Dùng video mẫu](AI_MVP.md#development-video-activation)

## Kiểm tra readiness cho 10 ca cuối — 03/12/2026

Đã khôi phục archive mới nhất trong `resume-after-020/` trên
PostgreSQL scratch tắt mạng. Restore exit 0, khớp 92 dispatch ID,
276 reservation SETTLED, một actor/profile/workspace và 0
HELD/unresolved. Cả ba bộ đếm vẫn 92/102. Tại **12:38:52 giờ
Việt Nam**, rolling 24 giờ vẫn sử dụng **95.584/100.000 token**.
Headroom **4.416** thấp hơn **5.120** cần cho G046, nên lượt
resume này gửi **0 request**.

Theo timestamp trong ledger, nếu không có usage khác thì lượt
sớm nhất có đủ reserve từ khoảng **00:24:52 ngày 04/12/2026**,
khi F2 ra khỏi cửa sổ và headroom tăng lên **9.024**. Khi cả
lô đầu hết cửa sổ sau **00:45**, headroom dự kiến là **31.172**.
Xác nhận quota nội bộ và Groq Free trước dispatch, rồi tiếp
tục cùng ledger theo thứ tự G046/F046 đến G050/F050, kiểm tra
lại từng lượt.

Biên nhận trong `resume-after-020/` là
`final-10-quota-check-6d4e8b9a91094687b2d6c96aa8e45ee5.json`
với SHA-256 `0bd933a68d7d8b20df89fbe9a161b8adcff6c018f2063b41c60b64eec3298bfe`.
Đã đối chiếu hash archive, dataset, 90 kết quả và 18 điểm Owner.
Development vẫn có 48 migrations, cùng fingerprint và checksum
`.env`. Container scratch đã được dọn.

## Kết quả tích lũy sau resume, trước khi nhập 72 điểm bổ sung

Evaluator chạy trên kết quả thật, exit 0. Cả 90 ca văn bản
đều qua kiểm tra JSON và hợp đồng. Các phản hồi mới đều nhận
Groq HTTP 200. Django trả 201 cho Generator và 200 cho Feedback.
Feedback có **60/60 trích dẫn** khớp nguyên văn đúng nguồn trong
44/45 ca có dẫn chứng. F017 trả danh sách vấn đề rỗng và qua
validator. 18 điểm Owner ban đầu được giữ nguyên, 72 ca mới
chưa chấm chất lượng. MAE N/A.

| Luồng | Đã chạy | Qua hợp đồng | Latency TB | Input / output | USD tham chiếu |
| --- | ---: | ---: | ---: | ---: | ---: |
| GPT-OSS Generator | 45/50 | 45/45 | 1.341,27 ms | 24.368 / 14.065 | 0,01209420 |
| GPT-OSS Feedback | 45/50 | 45/45 | 1.740,69 ms | 27.646 / 20.289 | 0,01632030 |
| Qwen Vision, lịch sử | 2/2 | 2/2 | 1.867 ms | 1.790 / 598 | 0,00382400 |
| **Tổng** | **92/102** | **92/92** | | **53.804 / 34.952** | **0,03223850** |

72 lượt mới báo **68.828 token** gồm 41.551 input và 27.277
output, chi phí tham chiếu 0,02259885 USD. Lũy kế **88.756
token** gồm 3.964 reasoning token đã nằm trong output, không
cộng lại. `billed_cost=NULL` cho cả run, chưa xác minh phí thực
trả. Khoảng cách giữa dispatch ngắn nhất **62,171 giây**.

Ledger dùng **95.584/100.000** token trong cửa sổ ngày, tính
cả reservation bảo thủ cho hai lượt Vision. Bộ đếm lifetime
GLOBAL, PROFILE và USER đều là **92/102**. Header của F045
báo Groq còn 928 lượt/ngày và 6.987 token trong cửa sổ phút
tại thời điểm trả lời. App giữ 6.000 TPM. Nguyên nhân dừng
là rolling token/ngày của ứng dụng, mã `APP_ROLLING_LIMIT`.
Ca F045 được gửi lúc 12:27:09 ngày 03/12, giờ Việt Nam.

## Artefact, bảo toàn và bước tiếp theo

Kết quả nằm dưới `resume-after-020/` trong chính thư mục live.
Mỗi ca có biên nhận `*-started.json`, `*-dispatch.json` và
`*-result.json`. Đã đối chiếu 72 ca mới với kết quả tổng hợp
và xác minh 18 mục có `owner_review` khớp bộ đã duyệt.

| Tệp trong `resume-after-020/` | SHA-256 |
| --- | --- |
| `generator-results.json` | `d28e5d7db8d19590dc18fc2563692f40c4ede7451f9d37459b8961c5c75b6bc0` |
| `feedback-results.json` | `14e0e98fd58d0b2894f4094ba3f230e66856dba759608c8b6c91ea7a65c97b83` |
| `evaluation.json` | `380d15981cb8a9e5d59d159c83f65dc7311b765237ab61f735f96fdcd43812c5` |
| `synthetic-evaluation-ledger.dump` | `18c382f03035995bb1f2fe9bc57ce810bd86bde4fa48aa8e1bc1d6f3c96358f6` |

Worker và wrapper đều exit 0. Restore archive mới trên
PostgreSQL scratch tắt mạng exit 0, khớp 92 dispatch ID,
276 reservation SETTLED, 0 HELD, 0 unresolved và đúng một
actor/profile/workspace. Biên nhận
`ledger-restore-fea2daf934e344d38bdf8b2eac1bae78.json`.
Cả worker lẫn tài nguyên cô lập đã dọn. Development vẫn 48
migrations và fingerprint 35 bảng khớp trước/sau. Checksum
`.env`, dataset, archive cũ và bản 18 điểm Owner đều khớp.
Phiên này chỉ cập nhật tài liệu và artefact của Evaluation.

Lần tiếp theo khôi phục **archive mới** từ `resume-after-020/`.
Đối chiếu biên nhận của cả hai lô, xác minh 92/102 và 0 HELD,
chỉ gửi G046/F046 trở đi. Sau **00:45 ngày 04/12/2026** giờ
Việt Nam, lô 1 đã ra khỏi cửa sổ 24 giờ. Kiểm tra lại số dư
token và trạng thái Groq trước mỗi lượt. Giữ 90 điểm đã duyệt
từ `owner-reviewed-090/` khi tổng hợp 10 ca còn lại.

## Checkpoint lịch sử trước khi tiếp tục live

Lô thật `9a4346ded9d6451787ae94df0e795dd1` đã dùng **20/102 lượt**.
Vision đã kiểm tra F2/F3 và dừng ở mức PARTIAL. Evaluation đã có
**18/100 ca thật**, cả 18 đã có điểm Owner. Còn 41 Generator và
41 Feedback. Cả 20 dispatch đã settle và lượt resume dùng 0 request.

Owner đã duyệt dataset và phạm vi tối đa 102 lượt. Kết quả PASS
trước đây của Text Generator, Feedback Analyzer, Video Synthesis và
persistence vẫn áp dụng cho các đường chạy đã kiểm chứng. Vision F1
giữ kết luận PARTIAL. Tác vụ này giữ nguyên prompt, model, schema và
validator. [Biên nhận F1](AI_VISION_BLOCKER_RESOLUTION_REPORT.md)

## Override API theo ngày cho Evaluation

`backend/config/settings.py` sử dụng parser `_env_int` sẵn có
cho `DJANGO_AI_EVALUATION_API_REQUESTS_PER_DAY`. Chỉ tiến
trình development nối PostgreSQL synthetic với database
`ht_ai_evaluation_<32 ký tự hex>`, role `ht_ai_evaluation`,
loopback `127.0.0.1`, cổng riêng khác 5432 và Video tắt mới
đọc biến này. Giá trị hợp lệ từ 20 đến 102. Development
thông thường và production giữ 20/ngày. API dùng cùng scope,
cache và cửa sổ 24 giờ qua `FixtureGenerationDayThrottle`.
Trần 3/phút vẫn áp dụng. [Settings](../backend/config/settings.py) ·
[Throttle](../backend/apps/ai/api.py)

Lệnh mục tiêu dưới đây chạy trên PostgreSQL test cô lập.
Kết quả **5/5 PASS**, exit 0, Django check và model drift PASS,
run test `e5b3344aae974848a98ac66300dbebf4` đã cleanup.
Kiểm thử chứng minh mặc định, profile cấu hình được phép,
giới hạn giá trị, lượt 103 bị chặn và cửa sổ 24 giờ mở lại.
Các giới hạn AI khác được đối chiếu nguyên giá trị. Hai test
API hiện có xác minh minute throttle và chia sẻ cache.

```powershell
& ./scripts/test-backend.ps1 -TestLabel @(
  'apps.ai.test_api.EvaluationGenerationThrottleTests',
  'apps.ai.test_api.DurableProposalApiTests.test_generation_minute_limit_is_process_cache_throttle',
  'apps.ai.test_feedback_api.FeedbackAnalysisApiTests.test_generation_and_analysis_share_quota_but_options_consume_none'
)
```

Ledger gốc đã restore vào PostgreSQL synthetic tắt mạng và
khớp 20 dispatch, 60 reservation SETTLED, 0 HELD, 0 unresolved,
cùng actor/profile/workspace và cả ba counter 20/102.
Biên nhận `quota-resume-check-e355ead02859438f94fe0116be89f314-verified.json`
có SHA-256 `42284732c95b43a1446854f107a1c2a8a69bff7de5f6e58b6eb6cfaae597de14`.
Lần kiểm tra scratch đầu đánh giá sai danh sách mount rỗng
trước khi start. Đã kiểm tra cấu hình Docker và dùng chính
container đó để restore thành công, rồi cleanup. Cả hai biên
nhận được giữ. Development vẫn có 48 migrations và cùng
fingerprint 35 bảng, checksum `.env` khớp.

Đã dùng **0 request mới**. Tại preflight, ứng dụng tính 26.756
token trong cửa sổ 100.000 token/ngày, còn **73.244 token** cho
cửa sổ hiện tại. Mỗi lượt GPT-OSS vẫn cần 5.120 token dự trữ,
giãn ít nhất 61 giây và chịu trần 6.000 TPM. Snapshot header
của lô cũ chưa xác nhận quota hiện tại của tổ chức. Đang chờ
thông tin Free tier, model access, số dư ngày/phút và usage
đồng thời trước lần dispatch kế tiếp.
[Groq rate limits](https://console.groq.com/docs/rate-limits)

Evaluator offline chạy lại exit 0, tạo kết quả trùng từng byte
với `owner-reviewed/evaluation.json`. Kiểm tra đủ 5/5 checksum
dataset, hash archive, raw results và 18 điểm Owner.
Kết quả giữ **18/18 qua hợp đồng**, **13/13 trích dẫn**, MAE N/A.
Usage lũy kế **19.928 token** và **0,00963965 USD** tham chiếu.

## Resume và điểm Owner ngày 03/12/2026

Trước khi source có override, tại 10:51 giờ Việt Nam, đã đối
chiếu marker, 20 biên nhận bắt
đầu và 20 biên nhận kết quả của cùng run. Cả 20 lượt vẫn nằm
trong cửa sổ 24 giờ. `FixtureGenerationDayThrottle.rate` trong
`backend/apps/ai/api.py` đặt trực tiếp `20/day` cho API dùng
chung. DRF chỉ đọc `DEFAULT_THROTTLE_RATES` khi lớp chưa có
`rate`. Biến `DJANGO_AI_GROQ_REQUESTS_PER_DAY` kiểm soát
rolling quota provider trong ứng dụng, còn
`DJANGO_AI_USER_REQUEST_LIMIT` kiểm soát lifetime. Hai biến
không đổi giới hạn API. Phạm vi đã duyệt giữ trần API này.
Lượt đầu đủ tuổi 24 giờ sau 00:24:51 ngày 04/12/2026.
Một cửa sổ đủ 20 lượt có thể dùng sau 00:45, giờ Việt Nam,
nếu quota Groq còn đủ.
[Throttle](../backend/apps/ai/api.py)

Ledger được khôi phục từ archive đã pin vào PostgreSQL scratch
tắt mạng. Restore exit 0, system ID `7714921087416082478`.
Đủ 20 dispatch ID đúng biên nhận, 60 reservation SETTLED,
0 HELD, 0 unresolved và đúng một actor/profile/workspace.
Cả ba bộ đếm vẫn 20/102. Biên nhận
`ledger-resume-check-4d284bb0679f46f0a048465707d2dae8.json`
có SHA-256
`0ef4544b3594bcd173095bf564a3143fde3a239560c605b571889186b3a4867e`.
Container scratch đã dọn, không có worker còn chạy.

Đã ghi đúng 18 bộ điểm vào `owner_review` theo schema hiện có.
Provenance là **ChatGPT-assisted, Owner-approved**. Kiểm tra
hợp đồng, latency, usage và raw output khớp bộ gốc. Evaluator
chạy offline ở chế độ `live` trên bản có điểm, exit 0.

| Luồng | Đã chấm | Relevance trung bình / 2 | Accuracy trung bình / 2 | Có unsupported claims |
| --- | ---: | ---: | ---: | --- |
| Generator | 9/9 | 2,00 | 1,89 | 1/9 · G006 |
| Feedback | 9/9 | 1,56 | 1,67 | 1/9 · F003 |

Kết quả nằm trong `owner-reviewed/` của chính thư mục live.
Biên nhận, ba tệp kết quả gốc và archive giữ nguyên checksum.
Dataset đủ 5/5 checksum. Tệp provenance lưu giá trị từng ca
cùng hash đầu vào và kết quả.

| Tệp trong `owner-reviewed/` | SHA-256 |
| --- | --- |
| `generator-results.json` | `e91b2b06fcae7ead487423dbb6427c186d178b6f1920118d3cdd4651eda388a3` |
| `feedback-results.json` | `4b6847d677231ce226b669c252b70bc6bb4c7c20aa272bb3d312c3d624a0dd6b` |
| `evaluation.json` | `39d2ee2bb9b3a95388aa736c37b71342b947050768d4d21d866e6cc6397361b1` |
| `review-provenance.json` | `f7321b22e87939e33ded2a27c385e244e95d46e0de79bb3111bb4ca0149b30fa` |

Kết quả cơ học giữ **18/18** qua hợp đồng và **13/13** trích dẫn
khớp. Usage, latency và chi phí tham chiếu lũy kế giữ số liệu
lô 1 bên dưới. MAE N/A. Fingerprint 35 bảng development và
checksum `.env` khớp trước/sau, 48 migrations và 0 HELD.
Phiên này chỉ thêm bản có điểm, biên nhận restore và tài liệu.

## Checkpoint tiếp tục ngày 03/12/2026

Owner xác nhận Groq Free, quyền hai model, quota khả dụng và không
có usage đồng thời. Trước khi mở lô, kiểm tra 0 thư mục live, 0
worker và fingerprint development khớp. Đã đặt GLOBAL, PROFILE
và USER thành **102** bằng biến môi trường của tiến trình
Evaluation cô lập. Các giới hạn rolling và API giữ nguyên.
API chia sẻ giới hạn **20 lượt/ngày** theo user giữa Vision,
Generator và Feedback. Lô đầu tối đa 20 lượt gồm F2, F3 rồi
xen kẽ 9 Generator và 9 Feedback. Một scope và ledger được dùng
xuyên suốt. Kết thúc lô giữ archive của ledger để tiếp tục sau
khi cửa sổ ngày mở lại.

Biên nhận lô tại
`.local_backups/HT-AI-MVP-EVALUATION/live-9a4346ded9d6451787ae94df0e795dd1/`.
Mỗi lượt có marker ghi bền vững trước dispatch và tệp kết quả riêng.
Lô đã chốt và worker đã dừng.

## Kết quả Evaluation lô 1 trước khi thêm điểm Owner

`scripts/evaluate_ai_mvp.py` chạy ở chế độ `live`, exit 0.
Cả 18 output đều đọc được dưới dạng JSON và qua hợp đồng ứng dụng.
Feedback có **13/13 trích dẫn khớp nguyên văn đúng nguồn** trên
9/9 ca có dẫn chứng. Kiểm tra cơ học chưa chấm relevance,
accuracy hoặc unsupported_claims. Không ca nào bị bỏ khỏi
biên nhận. Owner chưa chấm ca nào. MAE N/A.

| Luồng | Ca thật / manifest | JSON và hợp đồng | Latency trung bình | Input / output | USD tham chiếu |
| --- | ---: | ---: | ---: | ---: | ---: |
| Qwen Vision | 2/2 | 2/2 | 1.867 ms | 1.790 / 598 | 0,00382400 |
| GPT-OSS Generator | 9/50 | 9/9 | 1.408 ms | 4.906 / 2.932 | 0,00249510 |
| GPT-OSS Feedback | 9/50 | 9/9 | 1.633,7 ms | 5.557 / 4.145 | 0,00332055 |
| Tổng | 20/102 | 20/20 | | 12.253 / 7.675 | 0,00963965 |

Cả 20 HTTP provider là 200. Django trả 201 cho Vision và
Generator, 200 cho Feedback. Usage thực báo cáo **19.928 token**,
gồm 809 reasoning token đã nằm trong output. Tổng reserve theo lượt
là 101.376 và rolling day đã hạch toán 26.756/100.000 trong lô.
Khoảng cách ngắn nhất giữa dispatch là 62,577 giây. Groq cuối
nhánh Vision báo còn 998 lượt/ngày và 5.367 token trong cửa sổ
phút. Cuối nhánh GPT-OSS báo còn 982 lượt/ngày và 6.845 token
trong cửa sổ phút. Đây là snapshot phía provider. Ứng dụng vẫn
giữ 6.000 TPM, 0/20 lượt HTTP còn lại
trong cửa sổ hiện tại, 82/102 lượt lifetime còn lại ở cả ba scope.
`billed_cost=NULL` cho toàn bộ lô, phí thanh toán chưa được xác minh.

| Tệp trong thư mục live | SHA-256 |
| --- | --- |
| `generator-results.json` | `157387cb22cee636a20f42b8f93730912786edda6cafa01cb9e725f2776a97d8` |
| `feedback-results.json` | `e7e15db44de87be2c62217edfe9e08c7df0e04ead78a00099a34f8f193689dc2` |
| `evaluation.json` | `2adf03b5f703de23f0b8128582c9dcee23031745afc53a6301cd5b8197355bce` |
| `wrapper.json` | `00a590d3070af53849e1d02068397d0bf4bbd7ac6c8e396072c2d252a3277435` |
| `synthetic-evaluation-ledger.dump` | `dfb4cea57fb2250e7e8cb3fe3948b25490c42db03a1c0529311bb7e76b9cce88` |

Bootstrap, worker, evaluator và wrapper đều exit 0. Ledger custom
archive 181.863 byte, đã restore thật trên PostgreSQL cô lập tắt
mạng, exit 0. Kiểm tra đối chiếu đủ 20 dispatch ID, 60 reservation,
0 HELD, 0 chưa giải quyết và đúng 20/102 ở GLOBAL/PROFILE/USER.
Biên nhận
`ledger-restore-95f16a230da0475a846374fe7d9806af.json`.
Hai môi trường cô lập đã cleanup. Fingerprint 35 bảng development
khớp trước/sau. Development vẫn có 48 migration, plan trống,
0 HELD và các lifetime cap 60/30/20.

## Vision F2 và F3

Dùng cùng prompt và validator hiện tại, không đưa ground truth vào
payload. Hai lượt Groq đều HTTP 200, Django HTTP 201, strict JSON
qua validation, usage đã settle. Khoảng cách hai lượt 63,784 giây.
Đánh giá chấp nhận quan sát nguyên mục nếu các nhận định cốt lõi
đúng và mục không chứa khẳng định sai về vị trí hoặc nền.

| Khung | Chữ chính | Màu chính | Hình | Vị trí và bố cục | Dùng nguyên mục |
| --- | --- | --- | --- | --- | ---: |
| F2 · 3.000 ms | Đúng chữ trắng lớn bên trái và dòng phụ, sai `BA BUỐC` so với `BA BƯỚC` | Đúng navy và san hô, thêm dải trắng không có trong ảnh | Đúng ba thanh đứng tăng dần bên phải | Hiểu đúng vị trí tương đối ở mục hình, mục tổng quan chia khung sai và được xử lý thành VERIFY/UNKNOWN | 1/4 |
| F3 · 4.800 ms | Chép đúng `KẾT THÚC`, đặt chữ sai bên phải trong mục typography | Đúng nền nâu đỏ, chữ trắng và điểm nhấn ngọc lam | Đúng hình vuông viền chứa hình vuông đặc, sai nhận định sát cạnh trên | Mục tổng quan xác định đúng chữ trái, hình phải và nền nâu đỏ | 2/4 |

Kết luận Vision **PARTIAL**, dùng được **3/8** mục nguyên trạng.
Chỉ giữ các mục có căn cứ cho luồng quản lý duyệt cùng brief.
Lô này dừng nhánh Vision sau F3 và không gọi synthesis.

| Khung | Input / output | Latency | Reserve | USD tham chiếu |
| --- | ---: | ---: | ---: | ---: |
| F2 | 895 / 272 | 2.000 ms | 4.608 | 0,00180400 |
| F3 | 895 / 326 | 1.734 ms | 4.608 | 0,00202000 |

Qwen báo 2.388 token tổng. Governance vẫn hạch toán bảo thủ
9.216 token cho cửa sổ quota do input từng lượt dưới allowance
ảnh. `billed_cost=NULL` theo ledger, chi phí tham chiếu hai lượt
là 0,00382400 USD. Hai biên nhận lưu nguyên raw synthetic an toàn.

## Readiness Video development trước khi kích hoạt

Kiểm tra Django chỉ đọc trả `AI_DISABLED` với cấu hình hiện tại.
DB đúng identity, 48 migrations, `ai.0005_video_analysis` đã applied
và plan trống. Key Groq hiện diện, text live báo sẵn sàng, decoder
pin đã có local. Thử riêng trong tiến trình chỉ đọc với
`DJANGO_AI_VIDEO_ENABLED=true` và decoder pin trả `enabled=true`,
`max_frames_per_upload=1` ở 6.000 TPM, giới hạn 50 MiB và 120 giây.
Đây là kiểm tra phụ thuộc runtime, không gửi provider và không sửa
`.env`.

Sau nghiệm thu, Owner có thể đặt hai biến còn thiếu trong cấu hình
development được Git bỏ qua, rồi dùng launcher backend hiện có.

```dotenv
DJANGO_AI_VIDEO_ENABLED=true
DJANGO_AI_VIDEO_DECODER_IMAGE=sha256:f529c35eed942e689345ce3aa4cd82291b726f0cf142c183f79fe4aa70ab2f21
```

Cấu hình thực hiện đã có `DJANGO_AI_PROVIDER=groq`,
`DJANGO_AI_MODEL=openai/gpt-oss-120b`, `DJANGO_AI_LIVE_ENABLED=true`,
`DJANGO_AI_CONTROLLED_LIVE=false` và
`DJANGO_AI_GROQ_FREE_TIER_CONFIRMED=true`. `GROQ_API_KEY` hiện diện
và `DJANGO_AI_VISION_MODEL` mặc định đúng `qwen/qwen3.8-27b`.
Giữ trần 6.000 TPM. Launcher là `scripts/start-backend-dev.ps1`.
Trong workspace có quyền quản lý Task, mở Trợ lý tạo công việc
và chọn **Dùng video mẫu**. Duyệt các quan sát, loại mục sai và
thêm brief của quản lý. Giới hạn chất lượng F2/F3 vẫn áp dụng.
[Cấu hình Video](AI_MVP.md)

## Dataset và thước đo

Dataset gốc nằm tại
`D:\da\HustlyTasker\.local_backups\HT-AI-MVP-EVALUATION\dataset-v1`.
Đối chiếu **5/5** SHA-256, gồm hai tập ca và tiêu chí tham chiếu.
SHA-256 của `SHA256SUMS.txt` là
`1c3013b37fa9a9158121288494d8dd55bbdc9df220a1208b8feb2390657111ac`.
Cả hai tập có 50 ID duy nhất, khớp 100/100 ID tham chiếu.
Encoder hiện tại nhận 50/50 ca Generator
ở 3.302–3.415 và 50/50 ca Feedback ở 3.446–3.609 theo phép chặn
kích thước wire cộng framing. Trần input là 4.096, output là 1.024.
`reference-criteria.json` chỉ dùng cho người chấm.

Evaluator keyless đạt **4/4**, tiến trình exit 0. Lần chạy evaluator
trên hai tập kết quả rỗng exit 0, đếm 100 ca `missing_result`.
Đây là biên nhận preflight. Giá trị validity, citation, latency,
token và chi phí live chưa có mẫu. MAE **N/A**, không có cặp số giờ
thực tế. Điểm relevance, accuracy và unsupported_claims dành cho
Owner và người kiểm duyệt.
[Evaluator](../scripts/evaluate_ai_mvp.py)

## Vision

FFmpeg offline kiểm tra đúng clip pin
`337794282162c037c97b1dbc3717ba0788fca91109d9c2cb8dfa39e7cc6be633`
và đúng hai JPEG của manifest. Encoder Qwen nhận cả hai khung,
exit 0. Ground truth dùng để kiểm duyệt tại chỗ.

| Khung | Mốc | SHA-256 của JPEG | Chất lượng live |
| --- | ---: | --- | --- |
| F2 | 3.000 ms | `b3c399383fd6d0b11cea0b2d977ec41b82a7a747c63a87787e4f5866339d1538` | Chưa có mẫu mới |
| F3 | 4.800 ms | `0ad69fa8ff1f8cc489bae42204c1b01e7dbbfe26f56c6696d013b8d59f2f6d9b` | Chưa có mẫu mới |

[Ground truth và tiêu chí nội dung](AI_PHASE3_LIVE_ACCEPTANCE_PLAN.md)

## Quota và kế hoạch trước khi Owner duyệt tiếp tục

Trần lifetime hiện tại là **60 GLOBAL / 30 PROFILE / 20 USER**,
dùng chung cho hai model và các chức năng trong `GROQ_LIVE`.
API giới hạn chung 3 lượt/phút và 20 lượt/ngày theo user.
Với một scope synthetic, tối đa tổng cộng 20 lượt mới nếu các cửa
sổ rolling và Groq Console cho phép. Phương án là F2/F3, sau đó xen
kẽ Generator và Feedback theo thứ tự trong hai manifest, tối đa
9+9 nếu dùng hai lượt Vision. Tổng reserve tối đa theo phương án
là 101.376 token. Mỗi lượt vẫn kiểm tra rolling theo số token đã
hạch toán và lượng reserve kế tiếp, nên trần rolling có thể dừng
lô trước lifetime.

| Cửa sổ ứng dụng | Requests/phút và ngày | Token/phút và ngày | Reserve/lượt |
| --- | --- | --- | ---: |
| Groq dùng chung | 20 / 500 | 6.000 / 100.000 | 4.608 Vision, 5.120 text |
| Qwen Vision riêng | 10 / 100 | 6.000 / 50.000 | 4.608 |

Giãn ít nhất 61 giây giữa mọi lần dispatch. Giá tham chiếu,
accounting trong ứng dụng và tiền thực trả được ghi riêng.
Groq công bố hạn mức tham khảo và chỉ dẫn xem hạn mức tổ chức
trong Console. Project dùng key của đợt này cần xác nhận Free tier,
quyền hai model, quota còn lại và không có usage đồng thời trước
khi mở lô. Đã xác minh key hiện diện và không thấy worker local.
Không có phiên trình duyệt kết nối để xác minh Groq Console.
Yêu cầu xác minh tổ chức, project và quota hiện tại đã gửi Owner.
Hạn mức công khai và xác nhận của những phiên cũ chưa xác minh được
số dư của đợt đánh giá này.
[Groq rate limits](https://console.groq.com/docs/rate-limits)

## Biên nhận và bảo toàn trước khi Owner duyệt tiếp tục

Thư mục biên nhận keyless là
`.local_backups/HT-AI-MVP-EVALUATION/preflight-33cd9fa72be867fe/`.
`coverage-before-live.json` có SHA-256
`7c95a28146be67a4922cb0687d6e1d0a6b143040190e36188f043a9ebc4db099`.
Các file `*-results-empty.json` chỉ là đầu vào preflight, với
danh sách kết quả rỗng.

Truy vấn development chỉ đọc xác nhận PostgreSQL 16.14, đúng system
ID `7671936116369391654`, 48 migrations, 0 HELD, 0 dispatch chưa
giải quyết, 3 dispatch lịch sử và 0 lượt Groq trong 24 giờ qua ở
ledger development. Fingerprint đọc 35 bảng là
`7b40c90af043262670e4acdb0d14825435c89430e1e04ab372562ef1be6855c5`.
Key đã hiện diện qua parser launcher chỉ báo trạng thái. Cấu hình
development hiện có cờ live, kiểm tra tiến trình tại mốc preflight
ghi nhận 0 backend hoặc worker liên quan. Recorder đánh giá dùng
database synthetic riêng.

Diễn tập keyless `cb12f247e5564d8b87d20b4c5fa68bb6` dùng
FFmpeg thật, Django session/CSRF, mock, egress giới hạn và PostgreSQL
tmpfs với system ID `7714755273123594285` trên loopback 54152.
Bootstrap exit 0, worker exit 0, wrapper exit 0. F2, G001 và F001
đi qua API thật tương ứng HTTP 201 / 201 / 200 với phản hồi giả.
Ba dispatch synthetic được settle. Từng ca có file đánh dấu trước
dispatch và file kết quả riêng. Evaluator nhận 1 ca mock mỗi bộ,
đều đạt validator, bao gồm dẫn chứng đúng nguồn ở ca Feedback giả.
Biên nhận này chỉ chứng minh đường đi qua API và công cụ đo.

Thư mục diễn tập riêng
`.local_backups/HT-AI-MVP-EVALUATION/fake-cb12f247e5564d8b87d20b4c5fa68bb6/`.
`wrapper.json` có SHA-256
`7f000f8ae3cef5b157bd827d8aa8e93c71552e1bbd956b3444fd76261277c764`.
`evaluation.json` trong thư mục đó là báo cáo chế độ `mock`.
Mã điều phối tạm `session-worker.py` của lần diễn tập nằm cùng
biên nhận, ngoài Git, SHA-256
`73a9365fa4cefbfd305f954f502b40e1337e797f9f4d9d072af7f469f024e2ae`.

Postflight exit 0. Fingerprint 35 bảng development khớp, 48
migrations và 0 HELD. Cleanup xác nhận 0 container, bridge, volume
và worker thuộc lần chạy. Chưa tạo thư mục live hay đánh dấu case
live. `git diff --check` đạt. Đợt này chỉ thay đổi tài liệu và
tạo biên nhận offline.

## Tiếp tục sau khi xác nhận quota Groq

Dùng cùng archive đã pin và giữ marker của run
`9a4346ded9d6451787ae94df0e795dd1`. Thiết lập riêng cho tiến
trình text Evaluation với `DJANGO_AI_EVALUATION_API_REQUESTS_PER_DAY=102`
và database synthetic `ht_ai_evaluation_9a4346ded9d6451787ae94df0e795dd1`
trỏ loopback vào cổng riêng của PostgreSQL đã xác minh cô lập.
Khôi phục cùng ledger và scope, đếm cả 20 lượt đã thực hiện
trong cửa sổ nếu còn hiệu lực. Kế tiếp là G010/F010. Lấy giới
hạn còn lại nhỏ nhất giữa manifest, ledger, cửa sổ API và
Groq. Dừng khi rolling token/ngày không đủ cho lượt tiếp theo
hoặc khi có lỗi an toàn. Đối chiếu hóa đơn độc lập nếu cần báo
chi phí thực trả.

### Kế hoạch lịch sử khi API còn cố định 20/ngày

Lô 1 gửi lượt đầu lúc 00:24:51 và lượt cuối lúc 00:44:49 ngày
03/12/2026, giờ Việt Nam. Một lô đủ 20 slot chỉ nên bắt đầu
sau 00:45 ngày 04/12/2026, sau khi kiểm lại rolling window và
quota hiện tại. Throttle API dùng bộ nhớ tiến trình, nên khi
khởi động lại phải đếm biên nhận trong 24 giờ trước, ghi nhận
cả lượt lỗi. Khôi phục archive vào PostgreSQL synthetic đã xác
minh cô lập, giữ nguyên user/profile/workspace, mọi dispatch và
ba bộ đếm 20/102. Kiểm tra SHA-256 và 0 unresolved trước khi
tiếp tục. Giữ marker của lô cũ để chặn việc vô tình mở ledger
mới. Chỉ lấy các ID chưa có dispatch, bắt đầu từ G010/F010,
giãn ít nhất 61 giây và cập nhật checkpoint sau mỗi ca. Dùng
giới hạn còn lại nhỏ nhất giữa manifest, ledger, API và Groq.

Chỉ đưa kết quả từ lần chạy thật vào evaluator chế độ `live`.
Tệp chi tiết từng ca giữ model thực tế, HTTP, latency, usage và
trạng thái settlement. Hai tệp tổng hợp dành cho evaluator dùng
schema hiện có. Khi tổng hợp lô tiếp, giữ nguyên 90 trường
`owner_review` từ `owner-reviewed-090/`, để các ca mới chưa có điểm. Dùng
`OWNER_REVIEW.md` và `reference-criteria.json` cho việc chấm.
Evaluation đầy đủ còn 82 ca, G010–G050 và F010–F050.
