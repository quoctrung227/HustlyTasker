# HT-AI-MVP — Phase 3B Controlled Live V2 Acceptance

**HT-AI-MVP — PHASE 3B CONTROLLED LIVE V2 FAIL — SYNTHESIS REJECTED BEFORE DISPATCH.** Ngày 02/12/2026, giờ Việt Nam.

Bản sửa sau phiên live giữ nguyên kết quả lịch sử và replay offline ba
phản hồi Vision. Payload tám quan sát qua bước encode với giới hạn hiện
có. [Báo cáo sửa ngân sách và replay](AI_PHASE3B_SYNTHESIS_BUDGET_FIX_REPORT.md)

## Rebaseline và kết quả phiên duy nhất

Preflight rebaseline pin launcher
`12b66f0915c0852abbc2649fb39dc15cc7a6648baf18e33c501f4cdb68f0ac95`,
guard, runner, fixture và runtime inputs đã diễn tập. Kiểm tra lại 11
ca bắt buộc và ca `87eb3aead76e4d9f9575b50d461fab1c` theo SHA-256
của wrapper, result và SQLite. Test preflight **34/34**, exit **0**,
gồm fixture PostgreSQL keyless có `HELD` thực và các ca tamper. Keyless
preflight exit **0**. Lần chạy test đầu dừng exit 1 vì một kỳ vọng sai
chữ hoa trong thông báo lỗi, được sửa trước lần test cuối.
`git diff --check` exit 0. Không chạy lại full regression.

Chỉ run `746256c63ad74e73a03c1c87c6d98573` được phân loại
`ABORTED_BEFORE_DISPATCH`. Wrapper, hậu kiểm, approval và hai snapshot
khớp SHA-256. Thư mục chỉ chứa ba biên nhận; lỗi cũ xảy ra trước bước
tạo PostgreSQL thử, tạo latch hay cấp key cho worker. Có 0 request và 0
reservation. Thư mục run giữ nguyên. Approval cũ được chuyển nguyên byte
trong cùng thư mục riêng sang
`owner-live-v2-approval.aborted-746256c63ad74e73a03c1c87c6d98573.json`
để launcher nhận approval mới gắn với hash đã diễn tập. Ngoại lệ lịch sử
cho F1 của run `8ce902fea95946be96de706105b1ee09` giữ `UNVERIFIED`.

Run live duy nhất `c7b00b8caa804db69e5a4a8291e7916f` khởi tạo
PostgreSQL tmpfs riêng, bootstrap exit **0**. API Django video trả **201**
và có đủ ba khung đã qua schema. Kết quả Groq được đối chiếu với JPEG
trích offline từ clip đã pin, theo bảng ground truth trong kế hoạch.

| Khung | HTTP / latency | Prompt / completion / total | Reservation | Đối chiếu nội dung |
| --- | --- | --- | ---: | --- |
| F1 · 0 ms | 200 / 1.461 ms | 893 / 291 / 1.184 | 4.608 | Đúng tiêu đề, dòng phụ, gạch chân vàng và vuông vàng bên phải. Sai nền chia teal/trắng, vì nền teal liên tục. Ước lượng vuông 15% chiều rộng thấp hơn giá trị xấp xỉ 19%. Loại hai nhận xét có thông tin sai. |
| F2 · 3.000 ms | 200 / 679 ms | 896 / 108 / 1.004 | 4.608 | Đúng nền xanh đậm, hai dòng chữ và ba thanh san hô tăng dần. Mô tả màu cam là gần đúng; chưa nêu vị trí phải hoặc mô tả thêm typography. |
| F3 · 4.800 ms | 200 / 1.120 ms | 896 / 209 / 1.105 | 4.608 | Đúng nền nâu đỏ, hai dòng chữ, viền vuông ngọc lam và khối đặc cùng màu ở bên phải. |
| Synthesis | Django 400 `INPUT_TOO_LARGE` | — | 0 | Dừng ở bước encode, trước tạo reservation hoặc gọi GPT-OSS. |

Khoảng cách thực tế giữa các lần claim là **62,692 giây** và **61,917
giây**. Ba lượt được đối soát `SUCCEEDED/REPORTED`, tổng 2.685 input,
608 output, 3.293 token provider báo và 13.824 token reservation. Giá
tham chiếu ghi bởi ứng dụng là **0,00458 USD**. `billed_cost=null` ở
cả ba lượt, chưa xác minh hóa đơn. Owner xác nhận Free tier.

Review của đợt kiểm thử giữ các chỉ số `1,3,4,5,6,7,8,9` dựa trên JPEG
thực. Không chọn gợi ý và giữ nguyên brief synthetic cùng deadline đã pin.
`data.frames` có F1/F2/F3, schema
`hustlytasker_video_task_plan_v2` sinh enum O1–O8, MANAGER và MEDIA.
Đây là hợp đồng đầu vào đã khóa, chưa có đầu ra để kiểm tra các ref thực
tế. Không lưu draft hay tạo Task; confirm/readback/replay 3,25 giờ chỉ
có bằng chứng offline.

Tái hiện bằng đúng digest synthesis `a22cfc2cce3e2a3e4846bdb85e0dcda0baeec949acac579a7bcd486d4ec663b6`
cho thấy lựa chọn tám quan sát tạo **3.339 byte**, cộng margin **1.024**
thành **4.363**, vượt ngưỡng **4.096** trước reserve. Launcher exit **1**,
worker exit **2**. Đối chứng offline bằng ba nhận xét `1,5,7` vẫn
phủ ba khung và cho 3.445 sau margin. Đây chỉ là bằng chứng encode
offline, không dùng để mở lại phiên live. Lỗi này cần được phát hiện
trước khi khóa selection cho một nghiệm thu tương lai.
[Giới hạn trong encoder](../backend/apps/ai/groq_adapter.py#L228) ·
[Encode trước reserve](../backend/apps/ai/governance.py#L725)

Ledger đóng với `workflow_failed`. Latch giữ nguyên, 0 retry/fallback
và không có phiên thứ hai. Hậu kiểm chỉ đọc exit **0**, 48 migrations,
35 bảng, plan `[]`, 0 `HELD`, 0 dispatch chưa đối soát và fingerprint
`555392b34064ebed2f3ede6606e26838633a0cd9d40f0c98bec4cf1d78290cb8`
khớp. 367 tệp lịch sử, `.env` và backup khớp SHA-256. Cleanup `PASS`
và 0 worker, container, network hay volume test còn lại.

Biên nhận live ở `.local_backups/HT-AI-MVP-VIDEO-MULTIFRAME-V2/live-c7b00b8caa804db69e5a4a8291e7916f/`.
Bộ test, ảnh ground truth, preflight, log và hậu kiểm ở
`.local_backups/HT-AI-MVP-PHASE3B/rebaseline-20261202-c274c9aa/`.

| Bằng chứng | SHA-256 |
| --- | --- |
| `keyless.stdout.log` | `17243445a1d483a8b5d3883c84c8a8b025ebca3ce1561e664c9f885fd9dc8a94` |
| `prelaunch.json` | `b092296482d5b3af4a3e46bf682a0b2f8a8e0649b72c09ebefa328197fe4c5df` |
| `wrapper.json` | `21a602c007e08a71c5767981bf7c855114d222b383095c2c0c09c4cc43c7a333` |
| `result.json` | `788b2bec2a06bc1a4abed7d61e8870dbc7a068c724115197bc5afb6a99cd8036` |
| `dispatch-guard.sqlite3` | `e872dec35f23276447539a2836721785bb7caeb2f3edea2dd1208cfadbe23341` |
| `multiframe-v2-live-once.json` | `ceeaf89057a93c6cbf7f09330e2161a40798b6043fcf35c8cdb3028cb19b84e4` |
| `synthesis-offline-replay.json` | `64cc0ca479a3846758d8dc962a6393df2b187ba9848c0f8a8ef576c3301a2570` |
| `postflight.json` | `a67dd3fa8a2e6f4233dc295779a6fe66fdf17abf69f9dc5f854eb75d3cfd7fd6` |

## Checkpoint lịch sử sửa launcher và kiểm thử offline

Owner phê duyệt sửa lỗi và kiểm thử offline. Trong launcher v2, biến đọc
biên nhận đổi từ `$check` thành `$preflightReceipt`. Rà soát scope tìm
thấy thêm `$port` trùng tham số `[int]$Port` của launcher Django. Cổng
PostgreSQL disposable dùng tên `$loopbackPort`. Sau hai thay đổi, phần
giao giữa các biến gán trong entrypoint và phần được dot-source chỉ còn
`ErrorActionPreference`, được cả hai bên đặt thành `Stop`. Launcher Django,
guard, runner, model, manifest và runtime Django/React giữ nguyên.

Test trong `scripts/test-ai-video-multiframe-live-v2.ps1` chạy vòng lặp
đọc receipt thực tế trong scope nạp đúng chuỗi script Django. Bản cũ
trả lỗi `PSCustomObject` → `SwitchParameter`, exit **1**. Bản sửa đạt
**19/19**, exit **0**, bao gồm kiểm tra switch rehearsal chỉ dùng được với
Fake và từ chối tệp phê duyệt live trong chế độ này.
[Launcher](../scripts/run-ai-video-multiframe-live-v2.ps1#L316) ·
[Test scope](../scripts/test-ai-video-multiframe-live-v2.ps1#L75)

Chạy `-Mode Fake -Scenario success -VerifyLiveReceipts` đi qua cùng vòng
đọc receipt, ACL và đối chiếu checksum với nhánh live. Negative run
`11b8c744b35d4fd784da8a4b027f894c` có receipt chỉ khớp hash cũ nên dừng
trước bootstrap, exit **1** dự kiến, cleanup `PASS`. Sau đó chạy lại
**11/11** kịch bản mà live yêu cầu, với hash mới. Tất cả exit **0/0/0**
(launcher/bootstrap/worker). Lượt kiểm chứng cuối
`87eb3aead76e4d9f9575b50d461fab1c` ghi `live_receipts_verified=true` và
exit **0/0/0**. Bước kiểm receipt diễn ra trước khi tạo PostgreSQL tmpfs
qua cổng loopback riêng. Python worker chỉ được phép kết nối đích
PostgreSQL này, dùng fake transport và FFmpeg thật. Lượt cuối mô phỏng
4 dispatch và dự trữ 18.944 token. Confirm/readback giữ 3,25 giờ ở đúng
một Task gốc `PENDING`. Replay trả cùng kết quả, không tạo thêm Task hay
dispatch. Không có Assignment, Project hoặc Subtask.

SHA-256 launcher mới là
`12b66f0915c0852abbc2649fb39dc15cc7a6648baf18e33c501f4cdb68f0ac95`.
Biên nhận của lượt cuối nằm trong
`.local_backups/HT-AI-MVP-VIDEO-MULTIFRAME-V2/fake-87eb3aead76e4d9f9575b50d461fab1c/`.

| Bằng chứng mới | SHA-256 |
| --- | --- |
| `wrapper.json` | `336471417ce6c3b0ac8e1ec3092caaf6b21485494874459323fea77dfaff5154` |
| `result.json` | `459fa1e5c3e1561bff031270837d397d5d189bac86fd7c10735b3d116da67514` |
| `dispatch-guard.sqlite3` | `cf6a7749a260b97f9cb764e386ab44f0365426041329bd2d339c35b57ffe1663` |
| `rehearsal-verification.json` | `59c6c32269e6efc0bd384ec91ec7cf5d2f16587b089d71506a2b79d0aa0509d6` |

`rehearsal-verification.json`, exit codes và log regression trước/sau ở
`.local_backups/HT-AI-MVP-PHASE3B/launcher-fix-20261202-a1d978c7/`.
Hậu kiểm exit **0** gồm Django check, plan `[]`, migration drift check,
48 migrations, 35 bảng, fingerprint trước/sau khớp
`555392b34064ebed2f3ede6606e26838633a0cd9d40f0c98bec4cf1d78290cb8`.
206 tệp bằng chứng lịch sử, backup và `.env` khớp checksum. Hậu kiểm
dùng tiến trình với live tắt. Cờ live đã lưu trong `.env` vẫn giữ giá
trị trước đó. Tổng 0 request Groq/OpenAI thật, 0 latch live mới, 0 worker
và 0 tài nguyên Docker còn lại theo nhãn test. Settlement F1 lịch sử
giữ `UNVERIFIED`. Không chạy full regression. `git diff --check` exit 0.

## Lần thực thi trước khi sửa launcher

Preflight keyless cuối trả `KEYLESS_PREFLIGHT_PASS`, exit 0. Source, MP4,
13 cặp receipt/ledger rehearsal và 27 tệp lịch sử khớp SHA-256. Development
có 48 migrations, 35 bảng, plan `[]`, 0 reservation `HELD` và 0 dispatch
chưa đối soát. Ngoại lệ biên bản F1 lịch sử đã được áp dụng đúng một lượt.
Settlement của lượt đó vẫn `UNVERIFIED`.
[Closeout lịch sử](AI_PHASE3B_HISTORICAL_USAGE_RECONCILIATION.md)

Launcher nguyên bản được chạy một lần ở chế độ `Live`. Run
`746256c63ad74e73a03c1c87c6d98573` trả `STOPPED`, exit 1 và cleanup
`PASS`. Lỗi xảy ra khi đọc receipt rehearsal. PowerShell không phân biệt
hoa thường nên việc gán `PSCustomObject` vào `$check` đụng biến
`[switch]$Check` từ launcher Django được dot-source trong cùng scope.
Tái hiện bằng đúng chuỗi dot-source trả lại cùng lỗi ép kiểu, exit 0.
[Nhánh đọc receipt trong launcher v2](../scripts/run-ai-video-multiframe-live-v2.ps1#L316) ·
[Khai báo switch](../scripts/start-backend-dev.ps1#L5)

Lỗi xảy ra trước khi cấp key cho worker, tạo PostgreSQL cô lập, tạo latch
hoặc gửi request. Các slot F1, F2, F3 và synthesis đều chưa gửi. Số request
Groq/OpenAI và reservation mới đều bằng 0. Chưa có HTTP status, latency,
reported usage, chi phí thực trả, đầu ra để chấm chất lượng hay bằng chứng
live cho confirm/replay 3,25 giờ. Không mở lại launcher sau lỗi.

Hậu kiểm chỉ đọc exit 0. Hai fingerprint development của wrapper cùng là
`555392b34064ebed2f3ede6606e26838633a0cd9d40f0c98bec4cf1d78290cb8`.
Snapshot hậu kiểm độc lập
`video-phase3b-live-stopped-b8bf85fa6159492db7bf82ef9ad0c15b` khớp baseline
`video-phase3b-live-baseline-6ca5d70f42c04642885c758e37da7547`. Development giữ
48 migrations, 35 bảng và plan trống. `.env`, backup và 27 tệp lịch sử khớp
checksum. Không có worker hoặc Docker resource thuộc hai nhãn test đã kiểm
tra. Latch `multiframe-v2-live-once.json` vẫn chưa tồn tại.

| Bằng chứng cục bộ | SHA-256 |
| --- | --- |
| `.local_backups/HT-AI-MVP-VIDEO-MULTIFRAME-V2/live-746256c63ad74e73a03c1c87c6d98573/wrapper.json` | `122babfa0b3276887f37fd85dabab50092e66a4997401e6d883c8c7f33ef2bd1` |
| Approval ở đường dẫn canonical tại lần dừng, nay lưu dưới tên `owner-live-v2-approval.aborted-746256c63ad74e73a03c1c87c6d98573.json` | `81be6ab64c024792a6ad7cd4904e4feb52f374407365a53e3bb92216ff18d78e` |
| `.local_backups/HT-AI-MVP-PHASE3B/execution-e775e951f25943d88a23224325ea122a/preservation.json` | `5534159ac6ba20ad2db1d24a93f4a2c7b91f8a943dc3f5232a249f42f2f7e9f2` |

`launcher.stdout.log`, `launcher.stderr.log` và `launcher.exit` nằm cùng
thư mục với `preservation.json`. Full regression không chạy lại. Phiên này
chỉ cập nhật tài liệu và lưu bằng chứng cục bộ ngoài Git.

## Phạm vi Owner đã phê duyệt

Owner xác nhận đúng project Groq Free, quyền dùng hai model, hạn mức còn đủ
và không có lượt gọi đồng thời. Hạn mức tổ chức Owner cung cấp cho mỗi model
là 30 RPM, 1.000 RPD, 8.000 TPM và 200.000 TPD. Phê duyệt có hiệu lực cho
một cửa sổ synthetic, tối đa 4 lượt tính cả lỗi, 18.944 token dự trữ,
6.000 TPM nội bộ, giãn ít nhất 61 giây thực và ngân sách thanh toán 0 USD.

| Lượt dự kiến | Model qua Groq | Dữ liệu | Token dự trữ dự kiến |
| --- | --- | --- | ---: |
| F1 | `qwen/qwen3.8-27b` | Một JPEG, 0 ms | 4.608 |
| F2 | `qwen/qwen3.8-27b` | Một JPEG, 3.000 ms | 4.608 |
| F3 | `qwen/qwen3.8-27b` | Một JPEG, 4.800 ms | 4.608 |
| Synthesis | `openai/gpt-oss-120b` | `hustlytasker_video_task_plan_v2`, brief và deadline synthetic đã pin | 5.120 |

## Preflight ban đầu trước closeout lịch sử

| Hạng mục | Bằng chứng |
| --- | --- |
| Source | `main`, HEAD `8fda401`. Guard, runner, launcher, MP4 và hash phụ thuộc đều khớp Phase 3A. |
| Diễn tập | 13/13 cặp receipt/ledger đã đối chiếu lại SHA-256. Dùng lại bằng chứng guard 38/38, launcher 17/17, Django 1.320/1.320, Vitest 1.338/1.338 và Playwright 91/91 đã chọn. |
| Clip và decoder | MP4 synthetic và image FFmpeg pin đều khớp. Checksum từng JPEG đã được guard kiểm tra trong rehearsal. Phase 3B dừng trước giải mã và POST. |
| Cấu hình | Groq key hiện diện. Chỉ ghi presence. Không khởi động worker live hoặc cấp key. Không phát hiện tiến trình Groq/app cục bộ đang chạy. |
| Development | PostgreSQL 16.14, `hustlytasker_db`, system ID `7671936116369391654`, 35 bảng, 48 migrations và plan rỗng. Django check và model drift exit 0. Các dispatch development hiện có đều là `SUCCEEDED/REPORTED` (3). |
| Latch và biên nhận | 27 tệp lịch sử khớp SHA-256. Không có cửa sổ v2 đang chạy, chốt `multiframe-v2-live-once.json` chưa tồn tại. |
| Settlement lịch sử | **BLOCKED.** Không tìm thấy bằng chứng settlement của lượt F1 trong run `8ce902fea95946be96de706105b1ee09`. |

| Artifact | SHA-256 |
| --- | --- |
| Guard | `6cecfedf7632682491f35611a4cb45e0ceeada4021c66b912bfb6a8e5ce7124f` |
| Runner | `606fe8492629df913dbddedeb4370b4e718b5574eeb7ec90f839b23221e46173` |
| Launcher | `4a920dd14d7a1d543c5cc82f55c0920770ace365f27f0fd5547e10c1d7a9f673` |
| MP4 synthetic | `337794282162c037c97b1dbc3717ba0788fca91109d9c2cb8dfa39e7cc6be633` |
| Input và phụ thuộc | `e9aaf35984576bd6b06993e5a1f45cf3231dc70b65f31f83e52983d8ec7c1e93` |

[Bằng chứng Phase 3A](AI_PHASE3_CONTROLLED_LIVE_V2_REPORT.md)

## Bằng chứng từng cản preflight trước closeout

Receipt lịch sử của run `8ce902fea95946be96de706105b1ee09` ghi một lần
gửi F1, dự trữ 4.608 token. Groq trả HTTP 200 sau 1.247 ms và báo 908
prompt, 355 completion token. Ứng dụng khi đó áp sàn 2.048 input token,
trả HTTP 502 `INVALID_PROVIDER_RESPONSE`. Ledger guard ghi `failed`
và `provider_attempt_failed`. Receipt giữ số đếm do provider báo nhưng
không có envelope gốc hoặc xác nhận settlement của ứng dụng. PostgreSQL
cô lập của lượt này đã được dọn. Không có căn cứ từ các tệp giữ lại để
khẳng định dispatch lịch sử đã được đối soát.

Run retest `245cf0f2086242b2b887e8cc45f32a1a` có settlement riêng cho
các lượt của nó. Run lịch sử gần nhất
`7ae4325771774a63a9c7211945afedd5` có `RECONCILED/REPORTED`. Các receipt
này không xác nhận settlement cho lượt F1 đầu tiên. Phê duyệt Phase 3B
yêu cầu còn đủ bằng chứng cho những dispatch trước, nên dừng ở preflight.
[Kết quả F1 lịch sử](AI_MVP.md#controlled-video-acceptance-result)

## Kết quả và bảo toàn của preflight ban đầu

Preflight ban đầu có **0 dispatch, 0 token dự trữ và không tạo latch live**.
Tại checkpoint đó chưa có Run ID live mới hoặc đầu ra để chấm đối chiếu
F1/F2/F3, synthesis hoặc nghiệm thu confirm/replay 3,25 giờ. Bằng chứng
offline vẫn thuộc Phase 3A. Không có số phí thực trả hoặc usage live mới
để ghi cho Phase 3B.

Snapshot chỉ đọc trước `video-phase3b-preflight-08115af33ede40aab8989495b4ff8027`
và sau `video-phase3b-post-25413bf54f654efead7bc3772e6c45f0` khớp toàn
bộ fingerprint dữ liệu, schema, migrations, constraints, indexes và
sequences. `.env` và 27 tệp lịch sử khớp SHA-256. Backup
`hustlytasker_development_20261128T053845Z.dump` còn đủ 172.322 byte và
khớp checksum đã lưu. Có 0 container, network hoặc volume thuộc nhãn
v2 và decoder. Không dựng môi trường live và không áp dụng migration.

Biên nhận Phase 3B `preflight.json` và `result.json` nằm trong
`.local_backups/HT-AI-MVP-PHASE3B/video-phase3b-preflight-08115af33ede40aab8989495b4ff8027/`.
Biên nhận F1 lịch sử nằm trong
`.local_backups/HT-AI-MVP-VIDEO-LIVE/live-8ce902fea95946be96de706105b1ee09/`.
Kiểm tra trước/sau và `git diff --check` exit 0. Thay đổi lần này chỉ gồm
documentation và evidence ngoài Git.

## Owner Review Gate

Phiên đã duyệt kết thúc và tiêu thụ latch. Nghiệm thu end-to-end `FAIL`
do synthesis không qua giới hạn đầu vào. Hồ sơ cho phép tái hiện offline
và kiểm thử lựa chọn vừa ngân sách trước khi khóa payload. Giữ nguyên
latch, ledger và toàn bộ biên nhận. Mọi thử nghiệm live sau này cần một
quyết định riêng của Owner.
[Biên bản riêng về F1 lịch sử](AI_PHASE3B_HISTORICAL_F1_EXCEPTION.json)

Phase 3C, website và Feedback Analyzer live cần phê duyệt riêng. Evaluation
50+50 vẫn BLOCKED vì thiếu dataset Owner. Kết quả hiện có chỉ xác nhận
website ở tối đa một khung mỗi lượt tải tại cấu hình hiện hành.
[Kế hoạch live](AI_PHASE3_LIVE_ACCEPTANCE_PLAN.md)
