# HT-AI-MVP — Báo cáo Phase 1 Video AI Core

## 1. Phiên làm việc

Ngày 01/12/2026, lượt kiểm thử cuối kết thúc lúc khoảng 14:01 Asia/Saigon
(UTC+7). Nhánh `main`, HEAD trước và sau là `8fda401`. Working tree ban đầu
sạch. Cuối phiên có 28 file sửa và báo cáo mới chưa track, được liệt kê ở
mục 4. Không có thay đổi staged hoặc file bị xóa. Phạm vi gồm ổn định
Vision, kết quả một phần, kiểm tra nguồn tổng hợp, giao diện hiện có và
kiểm thử offline trên dữ liệu synthetic. Nhóm dùng lại luồng Django, React,
PostgreSQL và FFmpeg đã có.

## 2. Trạng thái ban đầu

Pipeline trước Phase 1 đã có upload có consent, giới hạn ingress, FFmpeg,
ledger per-frame, lưu kết quả theo tenant, TTL 24 giờ, duyệt nguồn, tạo
proposal bền vững và giao dịch xác nhận Task. Lịch sử live xác nhận hai
dạng đầu ra Qwen có vấn đề. F1 đúng ID và mốc thời gian nhưng trả danh
sách rỗng. Một phiên khác trả mục F3 có mô tả rỗng. Ví dụ F1 cũ gọi lề
hình vuông là cách đều dù lề trên 81 px và lề phải 56 px. F2 cũ mô tả
đúng một số chi tiết nhưng xếp cả ba mục vào `VERIFY/UNKNOWN`. GPT-OSS
từng thêm thông số kỹ thuật và chuyển động thiếu căn cứ. Các hiện tượng
này là bằng chứng lịch sử, chất lượng của prompt mới chưa được đo live.
[Checkpoint và biên nhận lịch sử](HANDOVER.md)

## 3. Nguyên nhân và sửa lỗi

| Hiện tượng | Nguyên nhân xác minh và biện pháp |
| --- | --- |
| HTTP 200 với `observations: []` dẫn tới 502 | `_observations` trước đây buộc mảng có mục dù hợp đồng Groq cho phép mảng rỗng. Vision nay phân loại thiếu bằng chứng và vẫn yêu cầu frame ID và timestamp khớp. `_collect_frames` ghi riêng frame rỗng và `serialize_analysis` trả `NO_EVIDENCE` nếu không còn quan sát trực tiếp. |
| Mô tả trống, sai cấu trúc, hoặc phản hồi nhận dạng sai khung | `video_vision` kiểm tra JSON, kiểu và định danh. Một mô tả trống bị loại; các mục hợp lệ cùng frame chỉ được giữ khi lỗi duy nhất là mô tả trống. API trả cảnh báo `INVALID_OBSERVATION_DESCRIPTION`. `groq_adapter` chỉ cân nhắc tiếp tục khi HTTP 200 có model và usage hợp lệ, và chờ `governance` đối soát commit. Các lỗi định danh, cấu hình, usage, quyền và lỗi an toàn dừng lượt gửi mới. |
| Một khung lỗi hoặc thiếu bằng chứng làm giảm độ phủ | `video_services` giữ danh sách frame hợp lệ không liên tiếp. API trả tổng dự kiến, khung thiếu quan sát, khung thất bại và lý do đã lọc. Giao diện yêu cầu `accept_partial: true` và ít nhất một quan sát trực tiếp được chọn. Khi không đủ bằng chứng, chuyển sang tạo từ văn bản. |
| Model suy diễn font, mục đích, khoảng cách, màu hoặc chuyển động | `review_observation` phân loại lại các tuyên bố vượt bằng chứng từ ảnh tĩnh và bỏ mã HEX không có phép đo. Prompt ưu tiên chữ, hình, bố cục, kích thước tương đối và màu mô tả bằng lời. Certainty là nhãn phân loại. Mã màu do quản lý nhập là yêu cầu cho video mới và được ghi rõ nguồn. |
| GPT-OSS thêm yêu cầu kỹ thuật hoặc tiêu chí tự đặt | `video_plan_schema` chỉ cấp mã nguồn đã duyệt. `parse_video_plan` kiểm tra mỗi mã và Django dựng phần tiêu chí từ nguồn đã lọc. `review_draft` xét thông số, font/phần mềm, vị trí định lượng, chuyển động và mốc tham chiếu. Mô tả gợi ý và tiêu chí có nhãn riêng. |

## 4. Các file thay đổi

| File | Thay đổi |
| --- | --- |
| `backend/apps/ai/errors.py` | Làm rõ lỗi nội dung riêng của frame. |
| `backend/apps/ai/validation.py` | Cho Vision phân loại lỗi cú pháp JSON, giữ kiểm tra duplicate key, độ lớn và dữ liệu không an toàn. |
| `backend/apps/ai/groq_adapter.py` | Làm rõ ngoại lệ khi có usage đối soát được và nội dung frame không hợp lệ. |
| `backend/apps/ai/video_vision.py` | Prompt tiếng Việt, schema theo frame, phân loại thiếu căn cứ, giữ nhận xét hợp lệ cạnh dòng rỗng. |
| `backend/apps/ai/video_services.py` | Lưu riêng độ phủ và lỗi frame, yêu cầu duyệt bằng chứng, chỉ chuyển nguồn đã chọn vào synthesis. |
| `backend/apps/ai/video_quality.py` | Lọc nhận định thiếu căn cứ và mã màu chưa đo, tạo danh mục nguồn tiêu chí và dựng mô tả từ nguồn. |
| `backend/apps/ai/live_generator.py` | Tái sử dụng kiểm tra draft cho hợp đồng Video v2 và giữ hợp đồng tạo từ văn bản. |
| `backend/apps/ai/test_video_vision.py` | Test đầu ra rỗng, blank và JSON lỗi. |
| `backend/apps/ai/test_video_api.py` | Bổ sung xác minh yêu cầu quan sát trực tiếp và nhánh dữ liệu tổng hợp. |
| `backend/apps/ai/test_video_partial_replay.py` | Replay lỗi từng frame, phần giữ lại, cảnh báo, safety stop và settlement. |
| `backend/apps/ai/test_video_quality.py` | Test nguồn tiêu chí, thông số, font, mã HEX và deadline. |
| `backend/apps/ai/test_video_quality_replay.py` | Replay sai lệch Vision và chặn thông số thiên lệch trong synthesis. |
| `frontend/src/services/api/video-analysis.ts` | Đọc DTO mới, kiểm tra định danh/mốc thời gian và số frame. |
| `frontend/src/services/api/video-analysis.test.ts` | Test hợp đồng no-evidence, warning và tham chiếu lỗi. |
| `frontend/src/features/ai/VideoGenerator.tsx` | Hiển thị lỗi từng frame, thiếu bằng chứng, cảnh báo, đồng ý partial và lối sang văn bản. |
| `frontend/src/pages/task-generator.test.tsx` | Test lựa chọn quan sát, cảnh báo, đồng ý và các nhánh tạo draft. |
| `frontend/e2e/video-analysis.spec.ts` | Xác minh quy trình full, partial có hai dạng suy giảm, và lối sang văn bản. |
| `scripts/ai_mvp_test_transport.py` | Fake transport cho contract v2 và các trạng thái UI mới. |
| `scripts/ai_video_multiframe_rehearsal.py` | Ba kịch bản synthetic có FFmpeg thật, đối chiếu ledger và Task trên PostgreSQL cô lập. |
| `scripts/run-ai-video-multiframe.ps1` | Chọn kịch bản fake, kiểm tra số lượt và reservation, thu biên nhận và cleanup. |
| `documentation/AI_PHASE1_VIDEO_CORE_REPORT.md` | Báo cáo Phase 1. |
| `documentation/AI_MVP.md` | Quyết định gửi từng JPEG, các giới hạn và wire contract v2. |
| `documentation/API_DOCUMENTATION.md` | Contract kết quả/consent, nhận xét bị loại và quy tắc tổng hợp. |
| `documentation/design-system/hustlytasker/MASTER.md` | Trạng thái thấp bằng chứng, cảnh báo và mẫu recovery có thể dùng lại. |
| `documentation/HANDOVER.md` | Checkpoint hiện tại và gate tiếp theo. |
| `documentation/PROGRESS.md` | Trạng thái kiểm thử và hạng mục chưa chạy. |
| `documentation/PROJECT_ROADMAP.md` | Gate Phase 2 và yêu cầu cho nghiệm thu nội dung. |
| `documentation/REQUIREMENT_STATUS.md` | Truy vết yêu cầu, bằng chứng và giới hạn. |
| `documentation/CHANGELOG.md` | Mục thay đổi hành vi Phase 1. |

## 5. Hợp đồng và kiến trúc

- Groq Vision dùng schema đóng với `strict: true`, danh sách `observations`
  có thể rỗng. Giới hạn số mục, độ dài, mô tả bắt buộc và định danh vẫn
  được kiểm tra ở backend. Một frame rỗng có thể được hạch toán thành công
  nhưng không có bằng chứng để tổng hợp.
- Mỗi mục quan sát dùng vị trí trong danh sách kết quả đã lưu để chọn,
  `frame_ids` để nối timestamp do decoder xác minh, category và certainty.
  JSON lưu trong `AiVideoAnalysis.result`. Phân loại API `NO_EVIDENCE` và
  `PARTIAL` được chiếu từ nội dung, độ phủ và cảnh báo của kết quả. Khung
  có mục trống bị loại vẫn được tính nếu các mục hợp lệ còn lại được giữ.
- `hustlytasker_video_task_plan_v2` có `completion_refs` theo đúng tập nguồn
  đã được chọn. Django dựng các tiêu chí trong `description`, giữ API
  proposal `ai.v1`, priority và deadline của quản lý hoặc null. Xác nhận
  giữ logic Decimal, idempotency, tenant/RBAC và transaction hiện có.
- Giữ các giới hạn và cơ chế reserve, settle, `OUTCOME_UNKNOWN`, không
  retry/fallback. Completion token đã bao gồm reasoning trên đường Groq
  hiện tại. Thiếu reasoning hoặc cached detail không bị điền 0. `billed_cost`
  không có giá trị khi thiếu dữ liệu hóa đơn. `estimated_cost` của từng
  ledger dùng bảng giá có phiên bản đang đóng trong source.

## 6. Kiểm thử

Các lệnh backend dùng `scripts/test-backend.ps1`, tự tạo PostgreSQL riêng
và áp dụng chuỗi 48 migration trên test. Django system check và
`makemigrations --check --dry-run` chạy trong launcher. Các lệnh npm cho
kiểm thử đơn vị, lint và build chạy trong `frontend`.

| Suite | Lệnh | Kết quả | Exit code | Ghi chú |
| --- | --- | --- | --- | --- |
| Toàn bộ app AI | `& '.\scripts\test-backend.ps1' -TestLabel @('apps.ai')` | PASS 471/471 | 0 | Run `6f3450ddee16471a8f734f7a0dce364b`, 193,532 giây test. Các ca test này chứa phần lớn hai lượt tập trung bên dưới. |
| Video, Groq và xác nhận đồng thời | Lệnh `-TestLabel` video bên dưới | PASS 102/102 | 0 | Run `b8b14a68b7cf4992b43289f24283b79c`. Bao phủ replay từng vị trí, JSON, trích dẫn nguồn, TTL, tenant, lỗi usage/auth/timeout/429, migration và concurrent confirm PostgreSQL. |
| Tạo từ văn bản, boundaries, OpenAI và decoder | Lệnh `-TestLabel` hồi quy bên dưới | PASS 110/110 | 0 | Run `93b8620a79b94cfd921597e05b88dfc5`. Provider transport giả. |
| Video DTO và UI | `npm.cmd run test -- src/services/api/video-analysis.test.ts src/pages/task-generator.test.tsx` | PASS 49/49 | 0 | Ràng buộc số khung, lựa chọn, cảnh báo và đồng ý dùng kết quả thiếu. |
| Toàn frontend, mức worker mặc định | `npm.cmd test` | FAIL, 1.330/1.333 | 1 | Hai ca session stability và một ca signup qua invitation hết thời gian chờ bước UI. Rerun giữ nguyên assertion và giới hạn hai worker. |
| Toàn frontend, hai worker | `npm.cmd test -- --maxWorkers=2` | PASS 1.333/1.333, 40 file | 0 | Không chỉnh timeout hoặc assertion giữa hai lượt. |
| TypeScript và build | `npm.cmd run build` | PASS | 0 | `npm run typecheck` chạy `tsc --noEmit` trước Vite. Còn cảnh báo kích thước chunk. |
| Biome | `npm.cmd run lint` | PASS, 137 file | 0 | Lint thư mục frontend. |
| Chromium và axe | `.\scripts\test-frontend-integration.ps1 -Suite video-analysis -BackendPort 8002` | PASS 3/3 | 0 | Run `76484ce38cc84229a003455ea91f006d`, Playwright và Django cùng exit 0. UI thật, Django/PostgreSQL cô lập, fake decoder và transport. Kiểm tra layout responsive, keyboard/focus và axe. |
| FFmpeg + ffprobe thật | `.\scripts\run-ai-video-multiframe.ps1 -Scenario full`, `empty-first`, `empty-all` | PASS 3/3 kịch bản | 0 / 0 / 0 | FFmpeg mạng `none`, fake Groq, synthetic, PostgreSQL cô lập và giữ nhịp ít nhất 61 giây giữa các lượt giả. |
| Git | `git -c core.safecrlf=false diff --check` | PASS | 0 | Báo cáo mới cũng được kiểm tra whitespace riêng. |
| Backend ngoài app AI, trình duyệt ngoài Video, Trash riêng | — | NOT RUN | — | Scope không thay đổi Trash hoặc luồng trình duyệt ngoài Video. |
| Groq/OpenAI thật, website development và evaluation | — | NOT RUN | — | Phase offline, không phát sinh request thật. |

```powershell
& '.\scripts\test-backend.ps1' -TestLabel @('apps.ai.test_video_partial_replay','apps.ai.test_video_vision','apps.ai.test_video_api','apps.ai.test_video_quality_replay','apps.ai.test_video_quality','apps.ai.test_groq_adapter','apps.ai.test_groq_integration','apps.ai.test_video_migrations','apps.ai.test_live_generator.LiveGeneratorConcurrencyTests.test_two_same_key_confirmations_commit_one_task_batch')
& '.\scripts\test-backend.ps1' -TestLabel @('apps.ai.test_live_generator.LiveGeneratorAPITests','apps.ai.test_boundaries','apps.ai.test_openai_adapter','apps.ai.test_video_media')
```

Biên nhận FFmpeg nằm tại `.local_backups/HT-AI-MVP-VIDEO-MULTIFRAME/fake-<run-id>/`,
gồm `summary.json` và `result.json`.

| Kịch bản | Run ID | Lượt giả / token dự trữ | Kết quả nghiệp vụ |
| --- | --- | --- | --- |
| `full` | `78d35ee4540e4f128adf6cb88b19a8f3` | 3 Vision + 1 text / 18.944 | Ba frame, preview và đúng một Task sau khi quản lý sửa thành 3,25 giờ. Replay giữ nguyên Task. |
| `empty-first` | `3c27fa8a95334025a0d17827deaa7c52` | 3 Vision + 1 text / 18.944 | F1 không có bằng chứng. F2 giữ các nhận xét hợp lệ sau khi bỏ một mô tả rỗng. F3 có quan sát trực tiếp. Đồng ý dùng partial rồi xác nhận đúng một Task 3,25 giờ. |
| `empty-all` | `80853c257fcb430ba3dee7d33f789bce` | 3 Vision / 13.824 | HTTP 201 `NO_EVIDENCE`. Không synthesis, proposal hoặc Task. |

Các lượt này chỉ diễn tập, sử dụng dữ liệu synthetic và gửi **0** request
provider thật. Màn hình Chrome có ảnh kiểm chứng trong thư mục local
`HT-AI-MVP-VIDEO-IMPLEMENTATION/screenshots/76484ce38cc84229a003455ea91f006d`.

## 7. Tài liệu Groq, kiểm tra ngày 01/12/2026

| Nguồn chính thức | Nội dung đối chiếu |
| --- | --- |
| [Vision](https://console.groq.com/docs/vision) | Qwen 3.8 27B nhận tối đa ba ảnh, 2.048 input tokens mỗi ảnh, giới hạn ảnh trong yêu cầu 20 MB theo tài liệu. |
| [Structured Outputs](https://console.groq.com/docs/structured-outputs) | Cả hai model có strict JSON Schema được tài liệu hóa. Schema bắt buộc properties và đối tượng đóng. Không giả định provider sẽ áp dụng `minLength`, `maxLength` hay `maxItems` trên đường này. Backend thực thi giới hạn. |
| [Qwen model](https://console.groq.com/docs/model/qwen/qwen3.8-27b) và [GPT-OSS model](https://console.groq.com/docs/model/openai/gpt-oss-120b) | Context xấp xỉ 131K mỗi model. Qwen trả text từ ảnh, GPT-OSS nhận text. Trần ứng dụng nhỏ hơn trần model. Giá tham chiếu USD trên một triệu token xem dưới đây. |
| [Rate Limits](https://console.groq.com/docs/rate-limits) và [Projects](https://console.groq.com/docs/projects) | Quota thực tế xem trong Console theo cấu hình dự án hoặc tổ chức. Không đo quota tài khoản trong phase offline. |
| [Reasoning](https://console.groq.com/docs/reasoning), [Prompt Caching](https://console.groq.com/docs/prompt-caching) và [API reference](https://console.groq.com/docs/api-reference) | Qwen dùng `reasoning_effort=none`. GPT-OSS giữ mức low và không yêu cầu trả chuỗi lập luận. Cached token là một phần prompt token. Local ledger xác minh tổng và không giả lập trường usage thiếu. |

| Cách gửi | Token, request và quota | Độ phủ khi lỗi |
| --- | --- | --- |
| Một JPEG mỗi lượt | 4.096 input + 512 output mỗi lượt Vision. Ba Vision + một text 5.120 dùng tối đa 18.944 token qua nhiều cửa sổ và bốn lượt. | Usage, timestamp, schema định danh và lỗi riêng từng frame. Khung sau vẫn có thể chạy sau lỗi nội dung đã đối soát. |
| Hai JPEG một lượt, ảnh thứ ba riêng | Tiết kiệm một lượt RPM. Hai ảnh chiếm toàn bộ 4.096 input hiện có trước prompt và schema. Cần thiết kế lại ngân sách output, cách chia token và schema. | Có thể tách lỗi từng mục nếu JSON chung hợp lệ. Cùng chia sẻ lỗi transport, usage và lỗi JSON ngoài. |
| Ba JPEG một lượt | Một lượt Vision, riêng ảnh đã cần 6.144 input, vượt 6.000 TPM trước overhead hoặc output. | Một lỗi transport, usage hoặc JSON chung có thể làm mất cả ba kết quả. |

Giữ từng JPEG và trần hiện tại. Tổ hợp nhiều JPEG cùng strict schema của
HustlyTasker chưa được chạy. [So sánh dung lượng](AI_MVP.md#vision-dispatch-design-for-phase-1)

Model card tại ngày kiểm tra hiển thị Qwen 0,80/4,00 và GPT-OSS 0,33/0,71
USD trên một triệu input/output token chưa tính cache. Trần theo lượng
dự trữ cho ba Qwen và một GPT-OSS tương ứng khoảng **0,01805312 USD** theo
mức tham chiếu đó. Đây là phép tính bảo thủ trên token limit. Số tiền trả
thực tế và quota riêng của Free tier chưa được kiểm tra. Ledger hiện hữu
giữ bảng giá theo phiên bản của ứng dụng. Phase này phát sinh **0 request
thật** và không cập nhật phí hoặc tính năng trả tiền.

## 8. Database và migration

`hustlytasker_db`, PostgreSQL 16.14, có 48 migration records và 35 bảng
trước và sau. Inventory chỉ đọc xác minh cùng database/system ID, bảng,
fingerprint dữ liệu, migration history, cột, constraints, indexes và
sequences. Snapshot nằm trong thư mục local `HT-AI-MVP-VIDEO-ROLLOUT`, từ
`video-core-phase1-before-17653af5bf564668b46889ff27f8aafc.json` tới
`video-core-phase1-after-8dc5d6e15ddf4ebc816ea9b2504dba57.json`.
Kiểm tra Django dùng `PGOPTIONS` read-only và ghi exit 0, migration plan
`[]`, không model drift. `ai.0005_video_analysis` vẫn là migration video đã
applied. Không có file migration mới hoặc pending. Các thay đổi kết quả
lưu trong cột JSON hiện có. Chuỗi 48 migrations cô lập và các migration
tests của video đều pass.

## 9. Bảo mật và cleanup

Kiểm tra source decoder thấy giới hạn 50 MiB, tối đa 120 giây, kiểm tra
format qua demuxer/ffprobe, trần độ phân giải/pixel, chỉ một mount video
đọc, mạng `none`, root filesystem read-only, UID/GID 65534, cấm capabilities,
giới hạn một CPU, RAM 512 MiB và 16 PID. Có deadline và giới hạn đầu ra JPEG.
Runner dùng clip synthetic đã pin, FFmpeg thật và fake transport có chặn
egress OpenAI. Kiểm thử trình duyệt dùng decoder giả để dẫn các nhánh cố
định. Ba runner FFmpeg đều báo 0 thư mục decoder tạm, 0 container và 0
network còn lại theo nhãn riêng. Playwright và backend cô lập exit 0 và
launcher xác nhận gỡ database/container/network của run. Hậu kiểm theo
nhãn của suite AI cho 0 container, network và volume. Các cổng test 8002,
5173, 62577, 57809 và 57810 không còn listener. `.env` giữ cùng hash,
được Git ignore và không tracked. `.env.example`, models, migrations,
quota settings, OpenAI adapter và backup cũ giữ nguyên.

Kiểm tra chỉ đọc ghi nhận cờ live trong `.env` đã có giá trị bật. Phase 1
giữ nguyên file, backend development cổng 8000 không chạy khi kiểm tra.
Tiến trình Django read-only buộc tắt live. Các bài test dùng fake egress,
database riêng và không dùng key thật. Không khởi động launcher development bằng
cấu hình live đã lưu trong phase offline.

## 10. Vấn đề và giới hạn

- **Gate live** · Cần Owner phê duyệt riêng, xác nhận Free tier/model/quota
  và diễn tập chốt v2 bằng fake trước khi chạy có giới hạn.
- **High** · Chất lượng Vision và synthesis trên Groq thật sau thay đổi
  chưa được đo. Guard giảm tuyên bố kỹ thuật nhận diện được. Phần prose
  gợi ý vẫn cần quản lý kiểm tra bằng mắt, không thể chứng minh toàn bộ từ
  việc kiểm tra JSON hoặc từ khóa.
- **High** · Rủi ro SMTP và Groq key trước đây vẫn tồn đọng. Phase này
  không xử lý credential và không gửi SMTP.
- **Medium** · Ảnh mẫu thưa chỉ hỗ trợ nhận xét thay đổi giữa ảnh. Nhận
  diện chính xác font, chuyển động liên tục, thời điểm cắt, audio hoặc đo
  màu pixel chưa thuộc bằng chứng hiện có.
- **Medium** · Ở 6.000 TPM, website thường chỉ có chỗ cho một vision hold
  trong cửa sổ hiện tại. Batch ba khung có giãn lượt thuộc runner cô lập.
- **Low** · Vite còn cảnh báo bundle/chunk lớn. Cảnh báo đã có từ trước.

## 11. Trạng thái nghiệm thu

**Phase 1 OFFLINE PASS**. Fake Groq/OpenAI, FFmpeg thật, PostgreSQL cô lập,
frontend và Playwright trong phạm vi đều đạt. Live Groq **NOT RUN**. Live
OpenAI **NOT RUN**. Nghiệm thu website development của Owner **NOT RUN**.
Chất lượng model trên video thật và nghiệm thu toàn bộ Video AI vẫn chờ
Phase 2.

## 12. Tiếp tục Phase 2

Đọc `AGENTS.md`, checkpoint đầu `HANDOVER.md`, tài liệu này, mục Video trong
`AI_MVP.md` và hợp đồng `API_DOCUMENTATION.md`. So các biên nhận synthetic
ở mục 6 với diff hiện tại. Nếu source thay đổi, chạy lại đúng ca chịu ảnh
hưởng, bắt đầu với lệnh `-TestLabel` video ở mục 6 và
`& '.\scripts\run-ai-video-multiframe.ps1' -Scenario empty-first`.

Giữ model, TTL, quyền, ngân sách, kiến trúc một JPEG và schema 48 migrations.
Chốt live cũ gắn wire schema v1 và source hash lịch sử. Trước Phase 2, cập
nhật chốt cho v2, diễn tập qua Django với fake egress và khóa giới hạn số
lượt/token. Owner duyệt riêng và xác nhận Free tier, quyền model, quota,
video synthetic và không có phiên đồng thời. Nếu được duyệt live, chấm
từng nhận xét theo ground truth, report độ phủ, sai/thiếu căn cứ và kiểm
tra nguồn ở bản nháp trước khi đề nghị nghiệm thu website hoặc evaluation.
