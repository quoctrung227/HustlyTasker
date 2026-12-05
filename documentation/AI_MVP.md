# HT-AI-MVP

## Phạm vi Task cho SRS/HLD v5 — 04/12/2026

Generator văn bản, video, tạo thủ công và fixture chỉ tạo Task độc lập. Trong hợp đồng ai.task-plan.v1, parent_ref chỉ nhận null. Giữ mã fixture task-tree-v1 để các định danh lịch sử vẫn đọc được. Xác nhận qua create_task trong transaction hiện hành. Feedback Analyzer chỉ chuẩn bị nội dung, quản lý bấm gửi mới ghi TaskComment. Không thay đổi prompt, provider, model hay Evaluation 100/100 Owner-reviewed.

## Final practical completion — 2026-12-04

**Hoàn tất phạm vi MVP theo quyết định Owner.** Quản lý có thể bỏ nhận xét sai của một khung tĩnh, sửa bản nháp AI hợp lệ và xác nhận Task, hoặc chọn **Tạo công việc thủ công** ngay trong màn hình Video. Form thủ công mang theo brief và các quan sát trực tiếp đang chọn kèm frame ID khi phân tích còn hiệu lực. Với kết quả một phần, việc dùng bằng chứng cần chấp thuận partial. Khi thiếu bằng chứng, mô tả ghi rõ điều đó và cho phép nhập brief. Người dùng kiểm tra lại tiêu đề và mô tả rồi bấm **Tạo công việc** để lưu vào đúng Workspace.

Chọn đường thủ công cho kết quả bị backend từ chối vì API không cấp proposal có thể chỉnh sửa trong trường hợp này. Raw output chứa bitrate, codec hoặc FPS ngoài brief vẫn chỉ nằm trong biên nhận lịch sử. Bản nháp AI hợp lệ vẫn dùng luồng sửa giờ, confirm và replay hiện có. MAE N/A. Authentication, RBAC, parser, quota và ledger vẫn do backend thực thi.

Sửa giao diện tại `frontend/src/features/ai/VideoGenerator.tsx`, `frontend/src/pages/task-generator.tsx` và `frontend/src/features/tasks/TaskForms.tsx`. Bổ sung kiểm chứng trong `frontend/src/pages/task-generator.test.tsx` và `frontend/e2e/video-analysis.spec.ts`. Hai suite Vitest mục tiêu đạt 101/101, Biome và build gồm typecheck đạt (exit 0). Playwright Video đạt 3/3 với Django, PostgreSQL cô lập và fake transport (exit 0), gồm lưu thủ công một Task sau NO_EVIDENCE. Run `c8bbf4da61504ff38b945e2c3fa39dce` đã dọn tài nguyên. Backend đã khởi động bằng launcher chính thức, OPTIONS có quyền trả 200, một khung mỗi upload, 48 migrations, plan trống, 0 HELD. Vite phục vụ mã tích hợp mới, session ẩn danh qua proxy trả 403. Scheduler Trash Ready. Phiên này dùng 0 lượt provider, 0 token.

Nghiệm thu live gần nhất vẫn FAIL ở Synthesis. Vision cung cấp một quan sát F1 dùng được. Text Generator và Feedback Analyzer đã đạt luồng chức năng; Evaluation 100/100 Owner-reviewed, 100 contract hợp lệ, 68/68 trích dẫn đúng. Chất lượng nội dung và độ chính xác về thời gian vẫn cần quản lý xem xét.

## Final live acceptance — 2026-12-04

**Final live result: FAIL at synthesis (exit 2).** Run `8732502a57884c64a73d98aaf0fd2459`, isolated PostgreSQL `7715357726267555886`. F1 returned four distinct descriptions of 76/86/111/104 characters. The synthetic manager retained only the grounded large white uppercase title. The subtitle was unnecessary for the brief, the palette description was imprecise and the reported central upright rectangle conflicts with the right-hand square. Vision passed the single-frame evidence gate. GPT-OSS returned one Vietnamese Task with O1 and 0.5 estimated hours. Its instructions introduced 30 FPS, H.264, bitrate, 4–5 px thickness, 40×40 px geometry and audio restrictions beyond the brief. Django rejected the output (502). No live proposal, confirmation, 3.25-hour readback or replay occurred. Existing isolated persistence evidence still applies. MAE remains N/A.

Qwen HTTP 200 / Django 201, 963 ms, 916 input + 220 output, reserve 4,608. GPT-OSS HTTP 200 / Django 502, 2,242 ms, 515 + 594 including 57 reasoning tokens, reserve 5,120. Dispatch interval 62.28 s. Both usage records reported, 0 HELD, total reference USD 0.00204645, billed cost unknown. The sealed guard, raw `provider-response-F1.json`, `provider-response-text.json`, manager review, result and cleanup receipt are in `.local_backups/ht-ai-final-live-hardening-20261204/live-video-8732502a57884c64a73d98aaf0fd2459/`.

The existing PostgreSQL container and volume resumed after disabling the development Trash task and checking for active purge workers. Authorized OPTIONS 200, one frame, 48 migrations, empty plan, 0 HELD. Database dump SHA-256 before and after `62d99d90bf7570bf7780bd82b8a52136e540a9f2101aae04448e5d85df01b1ad`. After isolated cleanup and fingerprint comparison, the scheduler returned from Disabled to its original Ready state, PT15M, identical last-run time. Owner review option: retain the rejection and prepare this Task manually from the brief and reviewed evidence, with zero additional provider calls. Live synthesis reliability remains unverified for acceptable drafts. The pre-dispatch notes below are historical.

**BLOCKED before dispatch.** The development PostgreSQL container `hustlytasker_postgres` was already stopped (exit 0, 14:51:19 Vietnam time, existing volume `docker_postgres_data`). The dry read-only probe was stopped after inspection. The required current ledger and before/after development fingerprint are unavailable while the container is offline. The existing development Trash purge scheduled task is Ready, so restarting PostgreSQL can also resume due production-like data deletions on development. Confirm with the Owner before restoring that service. Decoder image pin verified. Isolated rehearsal passed and cleaned up. Actual provider calls 0, reservations 0, no live latch, usage or billing receipt. Both live quality checks are pending.

Pre-dispatch checkpoint. One-frame rehearsal with the current prompt and existing guarded workflow passed on isolated PostgreSQL, run `95462a7a83f04bbbba5801e21047a681`, exit 0, cleanup confirmed. No provider dispatch yet. Receipts are under `.local_backups/ht-ai-final-live-hardening-20261204/`. Live admission awaits confirmation of the current account quota.

Development checkpoint for Smart Task Generator and Feedback Analyzer.
The existing implementation had fixture-only React and DRF flows, durable Task
proposals, an offline Responses API adapter and offline dispatch governance.
The live mode reuses those boundaries, including Django sessions, CSRF, current
tenant membership and the existing Task creation service.

## Video pipeline reliability hardening (2026-12-04)

The Vision user message carries the frame ID, timestamp and JPEG. Synthesis
receives the manager brief, selected observations, approved suggestions,
frame map, verified media metadata, count and deadline. Both adapters send
`response_format.type=json_schema` and `strict=true`. The Groq wire schema
retains object shape, required fields and enums. The adapter projects out
local length, array and numeric bounds. Historical HTTP 200 responses
demonstrate that application validation is still necessary.

Vision now states the zero-to-seven observation limit, one fact per finding,
one-to-240 characters and uniqueness. The parser rejects repeated descriptions
even across categories, after its existing edge-whitespace and case comparison.
Raw provider evidence stays intact. Wrong frame IDs, malformed JSON and
overlength text still fail validation. Empty evidence prevents synthesis.
Static-frame text, colour, shape and placement require a manager's visual
check, particularly for mistaken panel boundaries and inferred movement.

Synthesis instructions now also convey distinct evidence refs (one to four,
including an observation), title and assembled description bounds, limits on
assumptions and warnings, and the nullable two-decimal hour range. Django
enforces the requested count, deadline mapping, supported technical claims,
source references and idempotent confirmation. The interface requires explicit
partial acceptance and surfaces quota and ambiguous failures. A well-formed
English draft for a Vietnamese brief can still pass structural validation.
Language, factual coverage and fidelity to intent require content review.

**Final live scenario, pending approval.** On isolated PostgreSQL, upload the
pinned synthetic clip and request exactly one Vietnamese intro Task with the
manager's brief. Allow a single Qwen F1 dispatch (4,608 reserved tokens).
Compare each complete observation with the frame, discard inaccurate or
unsupported findings and require at least one manager-approved direct fact.
Stop if none qualifies. After at least 61 seconds and a quota check, allow one
GPT-OSS synthesis (5,120 reserved tokens, 6,000 TPM). Pass only for exactly
one Vietnamese Task with supported requirements, correct references, deadline
and completion criteria. Reject wrong language or invented bitrate, FPS,
motion or other technical requirements. For an accepted proposal edit hours
to 3.25, confirm, reload and verify one PENDING Task, zero assignments and
idempotent replay. Retain failures and receipts, reconcile usage and close
the run. Timeout, rate limit, authentication, invalid usage or ambiguous
dispatch ends the test. This offline checkpoint used zero provider requests.

## Video synthesis blocker resolution (2026-12-04)

**Synthesis prompt regression passed offline. Live acceptance stopped at
Vision.** The historical synthesis receipt contained exactly one Task, but its
English prose introduced a default bitrate. Replay of the original response
confirmed that the out-of-brief bitrate triggered the grounding rejection.
The Vietnamese manager brief had arrived intact. The earlier system instruction
requested Vietnamese generally but did not tie both fields to the brief
language, and its examples of prohibited extrapolation missed bitrate and
codec. The receipt does not establish the model's internal reasoning.

The new Video-only system instruction uses the brief language for title and
description unless the manager requests another language, with Vietnamese as
the default. It makes the brief the source of requirements and approved
evidence a guide, explicitly restricting extra bitrate, codec, FPS, resolution,
duration, effects and audio. It still requires exact count and deadline, steps,
`completion_refs` from the accepted sources, and null hours when uncertain.
The 332-byte instruction has SHA-256
`b5b046f12dc6724689607622ba837913af5fbb569d0e6e71c3585b8cc9b17401`.
The schema, validator, token caps and other AI prompts retain their prior contracts.

| Current check | Result | Exit |
| --- | --- | ---: |
| Focused isolated PostgreSQL modules `apps.ai.test_video_partial_replay`, `apps.ai.test_video_quality`, `apps.ai.test_video_quality_replay`, `apps.ai.test_video_api` via `scripts/test-backend.ps1` | 55/55, including encoder bounds, bitrate rejection, authorized FPS/bitrate, persistence and replay | 0 |
| `playwright test e2e/video-analysis.spec.ts` via `scripts/test-frontend-integration.ps1 -Suite video-analysis` with fake transport on isolated services | 3/3, including selection, partial acceptance and no-evidence fallback | 0 |
| Existing one-frame keyless runner with real FFmpeg, fake Groq and isolated PostgreSQL, run `59dcf0a8cf0545ef81a54900ed19add0` | Synthesis and confirm HTTP 201, one root PENDING Task with 3.25 hours on readback, replay produced no duplicate, zero Assignments, Projects or Subtasks | 0 |
| Live replay of the saved F1 response through the exact local Vision validator | Reproduced `INVALID_PROVIDER_RESPONSE` on `description` | 0 |

The previous approved Vision result was no longer usable because its isolated
database had been removed and its synthesis claim consumed. The new run
`f38cb67765944896a1423b6b4365d24f` used a fresh F1 via the same Django API
used by the website. Qwen returned HTTP 200 with `finish_reason=stop`. Its two
descriptions were identical at 496 characters each, above the 240-character
schema and validator limit. They correctly mentioned the white “MỞ ĐẦU”
title and yellow underline but falsely described two panels and multiple
yellow squares. Django returned 502 `INVALID_PROVIDER_RESPONSE` before any
observations could be approved. The guard sealed, so GPT-OSS was never
dispatched and no live proposal or Task was created. The revised synthesis
prompt's language and grounding quality still lack a live reading.

| Live dispatch | Groq / Django HTTP | Latency | Prompt / completion / total | Reservation | USD reference |
| --- | --- | ---: | ---: | ---: | ---: |
| `qwen/qwen3.8-27b`, F1 (0 ms) | 200 / 502 | 1,197 ms | 892 / 345 / 1,237 | 4,608 | 0.00209360 |

The application ledger reported `RECONCILED/REPORTED` with 0 HELD and
`billed_cost=NULL`. The guard recorded a terminal invalid-provider response
and did not authorize another call. Wrapper exit 2 recorded the stopped run
with cleanup and unchanged development fingerprint. The receipt SHA-256 is
`d75fee279c2d2c2b9271839052a266b22f6fc7d2ecefec9af0276b95c59d99fa`.
Receipts, rehearsal and startup proof are under
`.local_backups/ht-ai-video-synthesis-blocker-20261204/`. The separate
Evaluation remains at 100/100 Owner-reviewed, 102/102 settled, 0 HELD.

Development's official launcher restarted Django with the updated source.
Read-only checks returned Django check exit 0, authorized Video OPTIONS 200
with one effective frame, React login 200 and anonymous session 403 through
Django and Vite. Development `hustlytasker_db` retains 48 migrations, an
empty plan and 0 HELD. The `.env` hash stayed unchanged, and the file is
ignored and untracked. **Dùng video mẫu** can be opened with the existing
configuration below. Live end-to-end acceptance stays open at Owner review.

## Final acceptance and handover (2026-12-04)

Historical checkpoint before the synthesis prompt revision above.

Evaluation has 100/100 Owner-approved scores. Generator relevance and
accuracy are 1.86 and 1.90 out of 2, with 4/50 unsupported-claim cases.
Feedback scores are 1.54 and 1.66, with 7/50 unsupported-claim cases.
All 100 responses passed the application contract and all 68 citations
matched exact source text. F017's summary recognized the sound problem
but the issue list missed it. F050 correctly omitted issues for positive
feedback. MAE is unavailable without valid actual-hours pairs.
[Final Evaluation evidence](AI_EVALUATION_50X50_REPORT.md#chốt-điểm-owner-100100--04122026)

| Function | Acceptance status |
| --- | --- |
| Text Generator | PASS for the verified generate/edit/confirm path and 50/50 contracts. Owner marked 4/50 cases with unsupported claims. |
| Feedback Analyzer | PASS for the tested workflow and 50/50 contracts. Output quality is partial, with 7/50 unsupported-claim cases and the F017 omission. |
| Video Vision | PASS for sampled F1. The model found the title, teal/yellow palette, square and left/right layout. Overall Vision remains limited to one static frame per upload. |
| Video Synthesis | FAIL live. The current prompt produced exactly one structurally valid Task, then failed the application grounding check. |

The older analysis `6e543b7a-85d5-43a4-9224-199e4821e3b2` still had time left
on its TTL. Its PostgreSQL had been removed and its synthesis claim was
already spent. A fresh one-frame run
`f2b0f65cf1a14166a0708f4c5044bb4e` used the approved synthetic clip with
the existing v2 guard and separate PostgreSQL. The synthetic manager
retained two checked F1 observations and passed the new brief with
`count=1`. Current quota was Owner-confirmed. The app checked the rolling
capacity and required current Groq rate headers for the second slot.
The real dispatches were 62.51 seconds apart.
[Groq rate limit header definitions](https://console.groq.com/docs/rate-limits#rate-limit-headers)

| Dispatch | Groq / Django HTTP | Latency | Input / output | Reservation | USD reference |
| --- | --- | ---: | ---: | ---: | ---: |
| `qwen/qwen3.8-27b` F1 | 200 / 201 | 1.198 ms | 892 / 221 | 4.608 | 0,00159760 |
| `openai/gpt-oss-120b` synthesis | 200 / 502 | 1.179 ms | 555 / 359 | 5.120 | 0,00029865 |

Synthesis used English prose, included an unauthorized default bitrate
in the Task and guessed 30 FPS in assumptions. Offline replay of the
unaltered completion passed cardinality and structural validation, then
reproduced the grounding rejection on `tasks`. The unsupported bitrate
was the condition that triggered the rejection. The model's 2.5-hour
estimate was never persisted. The successful keyless FFmpeg rehearsal
exercised editing to 3.25 and readback of exactly one root PENDING Task,
with no Assignment and no duplicate on replay. That result demonstrates
persistence. Accuracy of hour estimates requires usable actual-hours pairs
and manager review.

The two live calls settled with 0 HELD, references totaling 0,00189625
USD and `billed_cost=NULL`. Synthesis reasoning tokens (35) are included
in its output count. Wrapper exit 2 indicated the failed acceptance and
confirmed isolated cleanup. The receipts and closed SQLite guard are in
`.local_backups/ht-ai-final-acceptance-20261204/live-video-f2b0f65cf1a14166a0708f4c5044bb4e/`.
`provider-response-text.json` SHA-256 is
`d734ae46ecc646e8e7b96b086f8526540d4698548ebeb2b65773782d95b73173`.

Development read-only readiness returned authorized `OPTIONS` 200,
one effective frame, 48 migrations, empty plan and 0 HELD. The Django
listener was started after the last runtime source edit. Vite login
returned 200 and the proxied anonymous session check returned 403.
The development fingerprint matched before and after. Use the existing
configuration and workflow below to open **Dùng video mẫu**.
The UI route and guards keep the existing isolated Playwright evidence.
This session ran the offline evaluator, a keyless FFmpeg/PostgreSQL
rehearsal and the exact-response offline replay, all exit 0. The existing
54/54 focused regression is still the source checkpoint. All approved
live slots are spent.

## Consolidated acceptance (2026-12-04)

**Evaluation collection complete at 100/100. Video live acceptance failed.**
The existing Evaluation run reached 102/102 settled dispatches including the
two historical Vision calls. All 100 text results passed the application
contract. All 90 Owner scores are preserved. The final ten remain unscored.
[Evaluation exports, usage and evidence](AI_EVALUATION_50X50_REPORT.md)

### Development Video activation

After Evaluation cleanup, the approved local activation set only these values
in the ignored development `.env`. The launcher runs on loopback port 8000.

```dotenv
DJANGO_AI_VIDEO_ENABLED=true
DJANGO_AI_VIDEO_DECODER_IMAGE=sha256:f529c35eed942e689345ce3aa4cd82291b726f0cf142c183f79fe4aa70ab2f21
```

Existing settings select Groq Free, GPT-OSS 120B and Qwen 3.8 27B. Read-only
Django checks returned active Video for an authorized manager `OPTIONS` (200),
48 migrations, empty plan, 0 HELD and one effective frame per upload at 6,000
TPM. The 50 MiB and 120-second limits remain. Backend's anonymous session
endpoint returned 403, and Vite at `127.0.0.1:5173` served the login page and
proxied that API response. Under **Công việc**, open the creation assistant and
choose **Dùng video mẫu**. Review the static-frame evidence with the brief
before asking for a draft. Isolated React Playwright exercised this button
and both complete and partial analysis paths.

The protected `.env` backup and activation receipt are in
`.local_backups/ht-ai-consolidated-20261204/development-video-config-27ba1839485742db94f1dffff330c768/`.
The backup SHA-256 is
`b9c70c522586f586197c4c7b9c23b489fadede9c9c09030cdf0ce414224638be`.
Development's data fingerprint matched before and after activation and again
after the isolated live Video window.

### Separate two-slot Video acceptance

Run `bd1974293e1146b7aaeda0d95396a5e0` used the pinned synthetic clip, real
decoder, Django Session/CSRF endpoints and isolated PostgreSQL. A one-frame
manifest reused the v2 guard. The synthetic manager kept only the verified
yellow square on the right, discarded the remaining observations and added a
brief. The next dispatch was 62.55 seconds after Vision. The browser flows had
separate fake-transport verification.

| Dispatch | Provider / Django HTTP | Latency | Input / output | Reserve | USD reference |
| --- | --- | ---: | ---: | ---: | ---: |
| Qwen F1 | 200 / 201 | 1.227 ms | 892 / 372 | 4.608 | 0,00220160 |
| GPT-OSS synthesis v2 | 200 / 502 | 1.856 ms | 475 / 560 | 5.120 | 0,00040725 |

Vision remains **PARTIAL**. The portrait and white-lower-region claims are
false. The teal color observation also introduced red, and the title
observation misidentified a glyph. Valid details include the main text and
right-hand yellow square. The test used the single intact observation needed
for the synthetic brief. No motion, audio, font identity or exact measurements
were taken from model output. F2/F3 remain historical.

Synthesis received `count=1` and returned four Task objects. The accepted wire
schema uses arrays with locally enforced item bounds. Replaying the saved
completion without a provider reproduces rejection on `tasks`. No draft or
Task was created in the live video run. Django settled both sends (Vision
`SUCCEEDED/REPORTED`, synthesis `RECONCILED/REPORTED`), 0 HELD. The separate
guard sealed both slots and the wrapper recorded exit 2 and cleanup PASS.
The 11 reasoning tokens are included in the 560 output tokens. Price reference
totals 0,00260885 USD. `billed_cost` remains NULL. Receipts and guard database are
in `.local_backups/ht-ai-consolidated-20261204/live-video-bd1974293e1146b7aaeda0d95396a5e0/`.

### Remaining issues

| Category | Finding and disposition |
| --- | --- |
| Functional | Video synthesis now explicitly says to match the requested Task count and keep steps in the description. Only the Video synthesis prompt changed after Evaluation. Local validation, input cap and adapters stay in place. The new prompt requires live quality evidence in any future approved window. Historical isolated confirmation retained 3.25 hours and replay created one Task. |
| Security and access | No new access issue observed in the targeted scope. The Feedback fixture now checks an Editor without current Task access (404), an assigned Editor with Task read access (403 for analysis) and a Viewer (403). The separately recorded SMTP credential risk remains unresolved. |
| Interface | Playwright passed upload, partial review, no-evidence handling and confirmation with fake transport. The current live acceptance stopped before the editable draft because Django returned 502. |
| Output quality | Vision can mix accurate and false details within one observation. Feedback cases F017 and F050 have no evidence issues emitted under the current contract. Owner review covers judgments on relevance, accuracy and unsupported claims. |
| Model and quota | Video uses static evidence from at most one frame under current limits. Both authorized slots are spent. A future live verification needs a separately approved window. |

### Focused verification and code scope

- Baseline `2c3c278`. The Editor/Viewer fixture change is in
  `backend/apps/ai/test_feedback_api.py`. PostgreSQL test run
  `6f228d0b69934d448454863e09f229c3` passed 148/148 (exit 0) across Video API,
  Groq integration, quality/partial replays, Feedback API, durable proposal
  services and Dashboard. Django check and migration drift passed.
- Vitest passed 101/101 (exit 0) in `task-generator.test.tsx`,
  `FeedbackAnalyzer.test.tsx`, `video-analysis.test.ts` and `overview.test.tsx`.
  Isolated Playwright `-Suite video-analysis` passed 3/3 (exit 0), run
  `8ba6e43dabfe4f709829410e28ac7b93`. Keyless FFmpeg and one-frame guard
  rehearsal `c751087bd311413789d5b8168009c9ca` passed (exit 0).
- After the live rejection, changes were confined to
  `backend/apps/ai/video_services.py` and
  `backend/apps/ai/test_video_partial_replay.py`. The v2 schema and validators
  remain in place. Recorded Synthesis was replayed and rejected offline on
  `tasks` (exit 0 for the verification). The final focused run used
  `test_video_partial_replay`, `test_video_quality`,
  `test_video_quality_replay` and `test_video_api`. PostgreSQL passed
  54/54 (exit 0), run `a3ecb7dbde984ea69a6a0b727cdb0cc4`.
  The eight-observation wire budget still passes. The four-Task regression
  settles usage, rejects replay and leaves no proposal or Task.
  Video synthesis prompt SHA-256 after the change is
  `6ba5c2772c1c4c65d9ad171bca775764f653cf38090ad7dce479ca842b1fb432`.
- The development launcher was restarted with the verified final source.
  The listener and Vite proxy returned the expected anonymous response.
  Config and database fingerprint matched after restart. Test runners
  confirmed cleanup. The 12 new requests were the ten Evaluation cases and
  the two Video calls. No OpenAI request or extra Groq call followed.

## Vision validation and Evaluation 50+50 (2026-12-03)

The daily API throttle defaults to 20 for development and
production. An explicitly configured text Evaluation process
with an isolated loopback PostgreSQL target may set
`DJANGO_AI_EVALUATION_API_REQUESTS_PER_DAY=102`. This uses
the existing rolling cache and leaves provider and lifetime
quota checks in place. Five focused tests passed. The same
ledger reached 92/102 dispatches and 90/100 text cases. The
rolling 100,000-token window stopped dispatch before G046.
The evaluator exported all 90 collected cases with
ChatGPT-assisted, Owner-approved scores. The separate
`owner-reviewed-090/` export preserves the first 18 scores
and adds 72, with all raw hashes verified. Ten cases remain,
and Vision stays PARTIAL. The local pinned decoder is present
and the Owner activation settings remain documented below.
The final-ten readiness restore confirmed 92/102 dispatches
and 0 HELD. The next case awaits a rolling window with at
least 5,120 tokens available. The 13:30 ICT checkpoint on
03/12/2026 still had 4,416 tokens and zero new calls.
[Evaluation setup and evidence](AI_EVALUATION_50X50_REPORT.md)

### Historical checkpoint before the Evaluation API override

Owner confirmed Groq Free and approved 102 lifetime requests in the
Evaluation process only. API attempts still share 20/day per user.
F2 and F3 passed validation with 3/8 usable whole observations.
The first live batch used 20/102 slots. The evaluator accepted
9 Generator and 9 Feedback cases, with 13/13 exact quotes.
All 18 collected cases have Owner-approved, ChatGPT-assisted
scores in a separate evaluator artifact. The fixed HTTP limit of
20/day is still in effect, so the resume added 0 live cases and
82 remain. The retained ledger passed an isolated restore and
preserves the lifetime counters for the next API window.
The development readiness
probe needs the Video toggle and
pinned decoder ID in the launch configuration. Both are already
supported, and the process-only read-only check returned enabled.
[Current evaluation evidence](AI_EVALUATION_50X50_REPORT.md)

### Historical preflight before Owner confirmation

Owner approved the synthetic input dataset. Checksum and encoder
preflight passed for all 100 cases. Offline FFmpeg matched F2/F3
and an isolated Django mock rehearsal settled one Vision frame and
one case per text feature. Current account quota and access remain
unverified. Live count is 0 and no output is available for quality
scoring this round. The application enforces lifetime request
limits of 60 GLOBAL, 30 PROFILE and 20 USER, shared across Groq
features. Keep the prior implementation and acceptance evidence.
[Evaluation report](AI_EVALUATION_50X50_REPORT.md)

## Vision blocker resolution (2026-12-02)

The older 502 cannot be attributed to a specific validation
branch without its raw completion. A Vision-only diagnostic
captured that Qwen paired VERIFY with OBSERVED on all six items.
The prompt now explicitly pairs observed text, color, shapes
and layout with their existing categories. The validator and
provider limits are unchanged.

The second F1 result used all four categories. It retained a
footer transcription error and an unsupported white region.
Vision quality is partial. Both authorized requests settled
and are closed. Feedback, Text, synthesis and persistence keep
their tested-path results. Evaluation stays at input preflight.
[Vision blocker report](AI_VISION_BLOCKER_RESOLUTION_REPORT.md)

## Targeted quality completion (2026-12-02)

Owner retains both AI features and the existing Groq Free models.
The revised Vision prompt orders visible text, color, shape and
layout. Its single-frame live request returned HTTP 502 after valid
usage was reconciled. The rejected raw response is unavailable to
score. Feedback passed on the detailed subtitle and music sources
with blank focus, and React persisted one explicitly sent comment.
The separate Text, synthesis and Task persistence results stay in
their historical reports. Feature scope remains frozen at Owner
Review with both approved dispatches consumed.

The draft synthetic 50+50 dataset passed checksums, input validation
and Groq encoder bounds. Batch evaluation still needs Owner review
and authorization. [Completion report](AI_TARGETED_QUALITY_COMPLETION_REPORT.md)

## Final targeted website retest (2026-12-02)

Text retains its historical PASS. Vision still grouped attributes
and missed key details. The synthetic manager selected one grounded
style observation. Live GPT-OSS synthesis and the React confirmation
passed for that scope, with a single PENDING Task returning 3.25 hours
on reload and replay. Feedback cited the two sources accurately but
treated their synthetic labels as the entire input. The content
review stopped before any comment transfer or write.

Overall website acceptance remains **FAIL** at Owner Review. The
approved three-slot session is closed. Suggested MVP scope is the
verified Text workflow, optional human-reviewed static-frame Video
drafting, and manual Review/comments for Feedback. The 50+50
evaluation still needs the Owner dataset.
[Final targeted retest report](AI_FINAL_TARGETED_RETEST_REPORT.md)

## Targeted Vision and Feedback quality fix (2026-12-02)

The Vision prompt asks for independent observations grounded in the
image. The Feedback prompt directs the model to analyze selected
source text even when focus is blank and tie quotes to the issue.
Input caps, evidence selection, synthesis and the explicit comment
submit path retain their contracts. Historical replay preserved the
saved outputs. The focused fake-transport suite passed 75/75 on
isolated PostgreSQL. The new prompts have no live quality evidence
yet. Review the proposed three-slot website check separately.
[Quality fix report](AI_FINAL_QUALITY_FIX_REPORT.md)

## Final website acceptance (2026-12-02)

The approved four-slot website session closed after three Groq Free
calls. Text Generator passed through confirmation, 3.25-hour Task
readback and idempotent replay. One-frame Video failed the ground-truth
review on Qwen output. No usable observation remained selected, so the
site blocked synthesis. Feedback passed exact quotation checks but its
analysis failed to address the sources. A separate UI check used the
captured response and verified an edited comment saved once with
explicit submit. Overall website acceptance is **FAIL**. The feature
scope stays frozen. Phase 3B remains a separate historical FAIL and the
50+50 evaluation awaits the Owner dataset.
[Final website report](AI_FINAL_WEBSITE_ACCEPTANCE_REPORT.md)

## Earlier development checkpoints

The current Video AI core contract and scoped offline evidence are in the
[Phase 1 report](AI_PHASE1_VIDEO_CORE_REPORT.md). Phase 2 adds the website
behaviors below and records its keyless verification in the
[Phase 2 report](AI_PHASE2_WEBSITE_INTEGRATION_REPORT.md). The remaining
rollout dates and live results are historical. The latest
[Phase 3A QA report](AI_PHASE3_FINAL_QA_REPORT.md) and
[controlled live plan](AI_PHASE3_LIVE_ACCEPTANCE_PLAN.md) cover the
original v1/v2 incompatibility and the current Owner gate. The compatible
guard, runner and launcher now have 13 keyless end-to-end rehearsals.
Keep all prior latches and receipts. The Owner accepted the narrow
historical F1 exception for preflight, with settlement still
`UNVERIFIED`. Final keyless preflight passed. The approved Phase 3B
attempt stopped before dispatch on a PowerShell variable type collision.
The launcher fix passed with fake transport and isolated PostgreSQL.
The Owner then approved one rebaselined live window. All three Vision
requests settled. Synthesis hit the existing input limit before a
fourth dispatch, so end-to-end live acceptance failed. The ledger is
sealed and the development fingerprint matches.
[Guard v2 report](AI_PHASE3_CONTROLLED_LIVE_V2_REPORT.md) ·
[Phase 3B execution report](AI_PHASE3B_CONTROLLED_LIVE_ACCEPTANCE_REPORT.md)

The offline input budget fix compacts only the synthesis prompt.
Django validates the exact encoder budget before claiming synthesis and
the Generator retains the review when the input is too large. The
historical live run remains failed at synthesis. The later website
acceptance above superseded the synthesis-only proposal.
[Offline replay report](AI_PHASE3B_SYNTHESIS_BUDGET_FIX_REPORT.md)

## Phase 2 website integration (2026-12-01)

For a normal upload, the page announces the server's `max_frames_per_upload`
before submission. It is the configured per-upload ceiling and can shrink
with active usage and budgets. One Vision request reserves 4,608 tokens.
With 6,000 TPM, a fresh window allows one frame even when `max_frames` is 3.
The synchronous website route does not pause for a new window. The isolated
v2 rehearsal intentionally samples three synthetic frames and paces sends
across separate windows with fake transport. These are distinct test modes.

On Task Detail, edit the Analyzer's suggested actions and choose **Đưa gợi ý
vào bình luận**. Only those edited actions are transferred to the existing
comment composer. Typed text is kept and the composer receives focus. The
manager can edit the draft again or leave it unsent. **Gửi bình luận** is
the normal scoped, CSRF-protected comment POST and persists the current
composer content in `tasks_taskcomment.content` with authenticated authorship.
The Analyzer response and transfer do not change Task or Review. Advisory
fixture results remain read-only examples.

## Video reference implementation and Owner acceptance (2026-11-28)

Owner approved `ai.0005_video_analysis` and the standalone 24-hour analysis
access window. The migration adds a scoped result table and a separate
`video_analysis` governance feature. A CHECK restricts vision dispatch to the
approved Groq/Qwen origin with no direct Task proposal link. The one-to-one
link from analysis to the synthesized text proposal uses the existing draft
and confirmation workflow. Existing media-free Generator and Analyzer routes
continue to work before the video migration.

Development now has `ai.0005_video_analysis` applied. History is 48 and
the plan is empty. Backup, isolated restore, catalog comparison and
preservation of the legacy rows passed. See the
[rollout checkpoint](HANDOVER.md#ht-ai-mvp-video-analysis-development-rollout--2026-11-28).

An authorized manager can upload an MP4, MOV or WebM sample, preview it
locally and explicitly confirm the right to share its representative frames.
Server limits are 50 MiB, 120 s and a 1,920-pixel axis limit with a total of
2,073,600 pixels. The decoder verifies container and codec, selects up to
three beginning/middle/late frames depending on available quota, records
emitted timestamps and erases temporary files. No external URL source is
accepted. The decoder containers use no networking, a read-only root and
single read-only input mount, dropped capabilities, an unprivileged user,
bounded CPU/memory/PIDs and wall-clock timeouts. The original video and JPEG
bytes never enter PostgreSQL. The result UI shows frame IDs and timestamps.
It can preview the original only while the local browser URL is available.

Groq uses one JPEG per `qwen/qwen3.8-27b` request, and `openai/gpt-oss-120b`
for the single synthesis. The Qwen model is Preview. Both adapters use strict
JSON and validate responses locally. Each image reserves 2,048 input tokens
plus prompt/framing and output allowance. Model-specific and Groq-wide rolling
limits are checked inside the shared quota lock, along with global, Profile
and actor budgets. Initial capacity is at most three. The usual 6,000 TPM
default permits one frame at a time. Synthesis may need an explicit action
after the rolling window clears. A failed provider send consumes its attempt.
There is no automatic retry or fallback. A local pre-dispatch synthesis failure
with no ledger record can be corrected and submitted again. Account model
access and free quota must be checked before any authorized live test.
[Groq Vision](https://console.groq.com/docs/vision) ·
[Qwen model](https://console.groq.com/docs/model/qwen/qwen3.8-27b) ·
[Structured Outputs](https://console.groq.com/docs/structured-outputs) ·
[Rate limits](https://console.groq.com/docs/rate-limits)

A completed analysis stores bounded structured observations and server-owned
frame provenance. The three-stage UI allows the manager to select Vietnamese
observations and enter optional requirements, target count and deadline
before a proposal.
Generation creates no Task or Assignment. The preview links each finding to
a valid sampled frame, distinguishing observed, inferred and unknown content.
Fonts, palette and motion can be approximate. Audio and continuous playback
are outside the analysis. In-image text is data and cannot issue instructions.
The owner can review, edit estimated hours and priority, confirm or reject
through the existing proposal flow.

The 24-hour TTL denies result content and synthesis, even before scrubbing.
The scoped same-key retry recovers a completed result or exposes processing /
failed status without a new provider send. A synthesis claim is single-use
per analysis. Its proposal link and governance settlement commit atomically.
After durable claim with an unknown external outcome, recovery stays closed
to a second synthesis. Existing proposals have their own expiry and confirmed
Tasks remain valid. The approved maintenance command
`python manage.py clear_expired_video_analyses` counts eligible payloads by
default. `--apply` scrubs a bounded batch and keeps the operation receipt and
governance ledger. No schedule is automatically registered and backup media
retention is separate from application access expiry.

### Decoder setup and development configuration

This implementation uses FFmpeg and ffprobe from a local Linux Docker image.
The development host need not install Windows binaries or modify PATH. Build
the source-controlled decoder from the repository root with an empty build
context, then inspect its content-addressed local ID. The Docker build uses the
official pinned base and signed Debian packages. Check the image ID before
enabling video and record the FFmpeg versions. [FFmpeg](https://ffmpeg.org/download.html)

```powershell
Get-Content -Raw -LiteralPath docker/video-decoder.Dockerfile |
  docker build --pull=false --tag hustlytasker-video-decoder:local -
docker image inspect --format '{{.Id}}' hustlytasker-video-decoder:local
docker run --rm --network none --entrypoint /usr/bin/ffmpeg hustlytasker-video-decoder:local -version
docker run --rm --network none --entrypoint /usr/bin/ffprobe hustlytasker-video-decoder:local -version
```

Set `DJANGO_AI_VIDEO_DECODER_IMAGE` to the verified local `sha256:` ID.
`DJANGO_AI_VIDEO_DOCKER_PATH` optionally pins the local CLI executable. The
backend process needs access to the trusted local Linux engine. Do not expose
the Docker daemon publicly. Use an ingress body limit of configured video
size plus 64 KiB for deployment modes that buffer requests before Django.
The app checks the content length before session CSRF can parse the upload.
See `.env.example` for video, vision and model quota settings. Live video is
disabled by default and requires `DJANGO_AI_VIDEO_ENABLED=true`, a healthy
decoder, Groq Free configuration, `ai.0005`, and normal Groq live mode. The
previous two-input controlled mode cannot make video requests.

Development verified the local image below against FFmpeg/ffprobe
`7.1.5-0+deb13u1` and the signed Debian package manifests. After separate
approval, use this configuration in an isolated video acceptance process.
For a subsequent Owner-approved website test, the same settings are loaded
from the Git-ignored `D:\da\HustlyTasker\.env` by
`.\scripts\start-backend-dev.ps1` from the repository root.

```dotenv
DJANGO_AI_PROVIDER=groq
DJANGO_AI_MODEL=openai/gpt-oss-120b
DJANGO_AI_GROQ_FREE_TIER_CONFIRMED=true
DJANGO_AI_CONTROLLED_LIVE=false
DJANGO_AI_LIVE_ENABLED=true
DJANGO_AI_VIDEO_ENABLED=true
DJANGO_AI_VIDEO_DECODER_IMAGE=sha256:f529c35eed942e689345ce3aa4cd82291b726f0cf142c183f79fe4aa70ab2f21
DJANGO_AI_VISION_MODEL=qwen/qwen3.8-27b
```

Keep `GROQ_API_KEY` only in the backend's private configuration. The local
key is present and was excluded from rollout subprocesses. Text live is
already configured in local `.env`, video is off, and no standard Django
server was started by the rollout. To start a local backend with all live AI
disabled, the Owner can set `DJANGO_AI_LIVE_ENABLED=false` in local `.env`
before running the launcher. The rollout left `.env` intact.

### Controlled video acceptance pending Owner approval

This checklist was used for the Owner-approved run below. Any further live
video test requires new approval through the
[separate two-dispatch retest](#controlled-retest-after-the-usage-fix).

1. Confirm current Free account model access and quota in Groq Console.
   Use the isolated database and a one-shot guard that pins the synthetic
   clip hash, caps dispatch at three vision requests and one text request,
   counts failures/timeouts, and stops after the first provider failure.
   Keep automatic retry and fallback disabled. The earlier two-input
   controlled mode blocks video.
2. Use `.local_backups/HT-AI-MVP-VIDEO-ROLLOUT/decoder/synthetic-video.mp4`
   with SHA-256
   `337794282162c037c97b1dbc3717ba0788fca91109d9c2cb8dfa39e7cc6be633`
   and the neighboring `GROUND_TRUTH.md`. The 6 s clip has three graphic
   scenes with known titles, colors and cuts, and sampled timestamps at
   0, 3,000 and 4,800 ms. The rollout checked the actual JPEGs and strict
   request envelope through a fake transport. The live JPEG + strict
   combination still requires evidence.
3. Vision reserves 4,608 tokens per request (4,096 input, including 2,048 per
   image, plus 512 output). Text synthesis reserves 5,120 (4,096 + 1,024).
   App defaults are 20 RPM, 500 RPD, 6,000 TPM and 100,000 TPD across Groq,
   and 10 RPM, 100 RPD, 6,000 TPM and 50,000 TPD for vision. These are local
   ceilings. Confirm the account limits separately. A fresh 6,000 TPM
   window usually allows one image and requires waiting for capacity before
   synthesis. Treat three vision requests as a maximum and do not dispatch
   more just to fill the planned sample count.
4. Check strict schema, Vietnamese observations, frame IDs and timestamps,
   visual accuracy against the sampled scene, model and reported token
   usage. Distinguish observation from inference about fonts and motion.
   Request synthesis explicitly once, verify the editable draft and
   optional estimated hours, and verify zero Tasks before confirmation.
   Then terminate the isolated live process. Retain its dispatch receipts.

### Controlled video acceptance result

On 2026-11-28 the guard passed 10 offline tests for dispatch count,
concurrency, restart, failure accounting and JPEG identity. Four complete
isolated rehearsals passed using a real FFmpeg decoder and fake Groq
transport. The success path returned HTTP 201 for analysis, synthesis and
confirmation. Replay reused the result and read back one Task with
`estimated_hours=3.25` and no assignment or subtask. The failure paths
returned 504 for timeout, 429 for rate limit and 502 for malformed output,
with one fake attempt each and no second send.

In the real Free-tier window on disposable PostgreSQL, the pinned 6 s,
640 × 360 synthetic clip supplied F1 at 0 ms. Groq Qwen accepted the JPEG
plus strict request at HTTP level (200 in 1,247 ms). Its response reported
908 prompt tokens and 355 completion tokens. Reasoning tokens were not
reported. The token count conflicts with the app's minimum acceptable
reported count of 2,048 for one image. Django returned 502
`INVALID_PROVIDER_RESPONSE`. The result was rejected before the generated
observations could be validated or exposed for comparison with ground truth.
This leaves strict output content, Vietnamese quality, live synthesis
and live confirmation unverified. F2 and F3 were unsampled under the
approved 6,000 TPM test plan.

The ledger shows **one actual provider attempt**, with 4,608 tokens reserved.
The guard stopped the window, sent no GPT-OSS request and retained the latch.
For the rejected usage counts, a mechanical price-reference calculation is
0.0021464 USD (908 × 0.80 plus 355 × 4.00 per million tokens). These counts
were not accepted by app accounting. The Owner confirmed Free tier but
actual billing was not verified. The isolated process exited and its
container, network and temporary media were cleaned. Development remained
at 48 migrations with identical fingerprints. Details and the exact
local evidence location are in [HANDOVER](HANDOVER.md#ht-ai-mvp-controlled-video-acceptance--2026-11-28).
[Qwen pricing and image token guidance](https://console.groq.com/docs/model/qwen/qwen3.8-27b)

### Vision usage contract after the accounting fix

The previous one-shot guard checked the F1 timestamp, strict schema, one
`image_url` with a `data:image/jpeg;base64,` URI, and the decoded JPEG's
SHA-256 before the single Groq POST. The receipt holds prompt and completion
counts and a null reasoning count. It retains no provider response content,
original `total_tokens` or cache details. The available evidence does not
explain the difference between the reported 908 prompt tokens and the
documented 2,048-token image allowance.
[Qwen](https://console.groq.com/docs/model/qwen/qwen3.8-27b) ·
[Vision](https://console.groq.com/docs/vision) ·
[API reference](https://console.groq.com/docs/api-reference) ·
[Rate limits](https://console.groq.com/docs/rate-limits)

| Measure | Treatment for the 908/355 regression |
| --- | --- |
| Pre-dispatch reservation | 4,096 input + 512 output = 4,608. Text synthesis reserves 5,120. |
| Provider-reported usage | Store 908 input and 355 output as reported once shared usage and response validation pass. The regression envelope supplies a total of 1,263. |
| Internal rolling quota | A vision report below the image allowance keeps all 4,608 reserved tokens in the shared and model minute/day windows. Normal in-range vision reports at or above the allowance use reported input plus output. Unknown usage keeps the reservation. The 6,000 TPM and all scope limits stay in force. |
| Reference price | 0.00214640 USD from the reported counts. Groq `billed_cost` remains null. |

`GroqVisionAdapter` logs the numeric discrepancy without prompts, images,
response bodies or identities. Both it and governance now accept positive
in-range usage below the image allowance. Field types, exact totals, cached
and reasoning subset bounds, response identity, refusal, truncation, strict
JSON and frame provenance checks still apply. The local quota uses full prompt
and completion counts without subtracting optional cached tokens or adding
reasoning a second time. Absent reasoning is unknown. If content is rejected
after valid usage, the existing reported-error reconciliation records the raw
counts and the quota keeps the same full vision hold. Malformed and over-limit
usage still enter the unknown-outcome path and retain the reservation.

### Controlled retest after the usage fix

The local wrapper is
`.local_backups/HT-AI-MVP-VIDEO-RETEST/run.ps1`. It uses
`scripts/ai_video_acceptance_runner.py` and
`scripts/ai_video_acceptance_guard.py`. Each stage uses a fresh PostgreSQL
cluster with a loopback-only port and temporary storage. The old window in
`.local_backups/HT-AI-MVP-VIDEO-LIVE/` remains sealed.

All four fake wrapper scenarios passed with the pinned FFmpeg decoder and
isolated PostgreSQL. The success case reproduced 908/355 and retained a
4,608-token quota hold. Analysis, synthesis and confirm each returned 201.
The fake synthesis sent at 61.575 seconds. Confirm and replay yielded one
Task, 3.25 estimated hours after reload, zero assignments and zero
subtasks. Fake HTTP 429, malformed content and timeout each consumed one
attempt and prevented a second send. The guard tests passed 12/12.

For a separate live retest, obtain fresh Owner approval for a Groq Free
project that allows both models. Confirm at least one request and 4,608
tokens for vision, one request and 5,120 for synthesis, a shared daily
allowance of two requests and 9,728 tokens, and no concurrent usage.
Only then create the new-stage `owner-retest-approval.json` with status
`OWNER_APPROVED_GROQ_VISION_TOKEN_ACCOUNTING_RETEST` and window kind
`groq-vision-token-accounting-retest-v1`. The wrapper requires four matching
offline receipts before claiming an exclusive `video-retest-once.json`.
The guard permits at most one F1 Qwen request and one GPT-OSS synthesis,
with at least 61 seconds between sends. A failure or uncertain outcome
consumes the attempt and closes the window. The API budget is 0 USD.
Website video stays disabled during this gate.

### Live single-frame retest result

Run `245cf0f2086242b2b887e8cc45f32a1a` on 2026-11-28 passed the
technical path on disposable PostgreSQL. Both replies passed the strict
schema and Django returned 201 for analysis, proposal and confirmation.
The owner-approved Free window consumed exactly two attempts, 62.661 s
apart. Owner confirmed Free tier and the current shared and model quota.
The takeaways apply to this one source frame at 0 ms.

| Groq model | HTTP | Latency (ms) | Prompt | Completion | Total | Reasoning included in completion | Reserved | Reference USD |
| --- | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| `qwen/qwen3.8-27b` | 200 | 1,093 | 908 | 303 | 1,211 | Unreported | 4,608 | 0.00193840 |
| `openai/gpt-oss-120b` | 200 | 1,688 | 726 | 512 | 1,238 | 23 | 5,120 | 0.00041610 |

Qwen's raw reported counts were preserved and the full 4,608 tokens were
counted by the shared and model rolling quotas. The app checked quota again
before reserving 5,120 for synthesis. The text usage settled at 1,238
tokens. No cached count was supplied for either model. Reference estimates
sum to 0.00235450 USD. Both `billed_cost` values are null and the actual
Groq Billing amount was not independently verified.
[Qwen pricing](https://console.groq.com/docs/model/qwen/qwen3.8-27b) ·
[GPT-OSS pricing](https://console.groq.com/docs/model/openai/gpt-oss-120b)

Qwen correctly read `MỞ ĐẦU` and `HUSTLYTASKER DEMO 01`, identified the
white bold title and gold underline, and found the yellow square on the
right. Its `#F6C744` is an approximate yellow versus the fixture's
`#FFD34A`. The background is teal `#14665C`, and the small subtitle uses
Arial Bold. The monospace claim is false. Its purported observation of a
moving background and inference about sliding between states have no
evidence in one still. Other scenes were correctly flagged unknown.

GPT-OSS produced one draft titled `Dựng intro 6 giây theo mô tả khung F1`
with HIGH priority, null estimated hours, and a deadline of 10:30 ICT on
2026-12-10 supplied by the application. It kept key visual requirements,
straight cuts and MP4 at 640 × 360. It also turned unsupported motion into
an unconditional editing step, approximated the teal with `#008080`,
and added 30 fps without a manager requirement. The draft needs grounding
review even though its schema, locale and workflow passed. Explicit
confirmation applied the 3.25-hour edit, and a fresh read returned that
value with no assignments or children. The isolated resource cleanup and
development preservation checks passed.

The two provider receipts record bounded, sanitized synthetic content and
reported usage before schema validation under Owner/SYSTEM ACLs. All four
fake rehearsals and 15 guard tests passed for this capture harness. No
API key or authorization data was recorded. This is a one-frame finding.
No evidence was collected for continuous motion or other scenes.

Website video stays off pending Owner review of the grounding limitations.
For further local website acceptance after that review, use the original
backend-only key in the Git-ignored `.env` and set the single-frame options
below. The app's one-shot retest latch applies to the isolated runner.
Ordinary website requests use the normal rolling quotas.

```dotenv
DJANGO_AI_PROVIDER=groq
DJANGO_AI_MODEL=openai/gpt-oss-120b
DJANGO_AI_GROQ_FREE_TIER_CONFIRMED=true
DJANGO_AI_CONTROLLED_LIVE=false
DJANGO_AI_LIVE_ENABLED=true
DJANGO_AI_VIDEO_ENABLED=true
DJANGO_AI_VIDEO_MAX_FRAMES=1
DJANGO_AI_VISION_MODEL=qwen/qwen3.8-27b
DJANGO_AI_VIDEO_DECODER_IMAGE=sha256:f529c35eed942e689345ce3aa4cd82291b726f0cf142c183f79fe4aa70ab2f21
DJANGO_AI_GROQ_TOKENS_PER_MINUTE=6000
DJANGO_AI_VISION_TOKENS_PER_MINUTE=6000
```

Use `.\scripts\start-backend-dev.ps1` at the repository root and
`npm run dev` in `frontend` for the local React UI. Switch video off and
restart the backend to end website video access. This retest did not
change the local configuration or start the development backend.

Recovery involving reversal after video writes needs separate approval and
data analysis because the previous CHECK would reject video ledger rows.
Groq documents default non-retention with limited reliability/abuse exceptions.
Check account data controls before sharing any non-synthetic frame.
[Groq data handling](https://console.groq.com/docs/your-data)

### Video grounding guard and management review

The previous retest used one still and accepted any correctly shaped
`OBSERVED` claim. Synthesis accepted that model-generated classification
as required context and repeated the motion as a required editing step.
The video-only system prompts now ask for Vietnamese visible evidence,
similar fonts and approximate colors. Comparisons can describe differences
between cited stills. A captured frame provides no evidence of continuous
motion, timing between frames or sound.

Backend review downgrades recognizable unsupported movement, exact font
claims and technical measurements in both new and stored findings. Existing
DTO categories and frame references carry the distinction. A verified
observation can go into the required context. An eligible `PRODUCTION`
item stays optional until the manager approves its server index. Other
uncertain material stays in review. The API rejects forged observation text,
classification or frame references. To correct an observation, remove it
from the selection and add the correction to manager requirements.

The synthesis input separates the selected observations, approved
suggestions, manager requirements and trusted media metadata. The output
prompt uses Task title and description for required work, assumptions for
optional techniques and warnings for unresolved questions. The validator
checks recognizable, unsupported techniques, named fonts, technical
specifications and frame references in required fields. Duration, dimensions
and container can come from decoder metadata. The present metadata contract
has no fps field, so a mandatory frame rate must be supplied by the manager
or explicitly approved with a technique. The guard is bounded to recognized
patterns and cannot establish the truth of every natural-language claim.
A null estimate remains null. A numeric estimate is labeled for manager
review and the existing confirmation saves the final edit.

The previous 908/303 synthetic completion and GPT-OSS draft are stored in
the offline test fixture `backend/apps/ai/testdata/groq_video_single_frame_retest.json`.
It contains completion content only. The replay preserves real observations,
puts motion and the monospace claim in verification, and rejects the captured
GPT-OSS draft. A grounded replacement goes through the same proposal
confirmation and idempotency path.

Use the existing video review screen to check the actual timestamp and
frame references, unselect an incorrect observation, and choose only the
specific technique the manager wants. Keep unresolved claims under
**Nội dung cần xác minh**. Enter corrections under **Yêu cầu bổ sung của
quản lý**. Inspect the proposed instructions and deadline, edit estimated
hours to 3.25 for the synthetic trial, and confirm once. Local website
settings are in the [single-frame configuration](#live-single-frame-retest-result).
Website video stays disabled during this task.

The separate three-frame rehearsal uses the pinned synthetic clip,
real FFmpeg and isolated PostgreSQL. It selects exactly three JPEGs in the
test process, then paces calls through the real application governance.
The website's upload behavior and 6,000 TPM policy are unchanged.
Run `.\scripts\run-ai-video-multiframe.ps1` from the repository root.
Final run `6c236f5d2e70481c80f13f746232c203` passed with F1 at 0 ms,
F2 at 3,000 ms and F3 at 4,800 ms. It used three 4,608-token vision holds
and a 5,120-token synthesis hold, with gaps of 61.125, 61.141 and
61.172 seconds. Replay confirmed a single Task with 3.25 hours.
No real provider request was sent. Final checks also passed 431/431
app AI, 1,322/1,322 frontend, typecheck, lint, build and 1/1 isolated
browser with zero axe violations across four viewport sizes.
The [rehearsal criteria](../scripts/ai-video-multiframe-criteria.md) cover all
three scene timestamps, visible differences, and the combined draft.
A future live window needs separate approval and account quota sufficient
for 3 vision requests plus 1 synthesis, 18,944 total reserved tokens,
and at least 61 seconds between calls under the current limits. The
rehearsal above uses fake transport.

### Final multi-frame live acceptance

This separate window uses the pinned clip and JPEG hashes for F1 at 0 ms,
F2 at 3,000 ms and F3 at 4,800 ms. It uses the real Django upload and
synthesis routes in disposable PostgreSQL on an ephemeral loopback port.
The acceptance launcher checks the `.env` and previous receipts by hash and
uses a new exclusive latch. The wire guard checks the Groq endpoint and
strict schemas before claiming each attempt, including attempts that fail.
It allows F1, F2 and F3 on `qwen/qwen3.8-27b`, then one reviewed synthesis
on `openai/gpt-oss-120b`. It requires at least 61 seconds between dispatches
and the application's 6,000 TPM quota check. The reservations are
4,608 × 3 plus 5,120, for a total of 18,944 tokens. The window budget is
0 USD, subject to current Owner confirmation of Free tier, model access,
actual quota and no concurrent Groq traffic.

The review compares outputs to the fixture and selects grounded observations
from all three frames. A simulated manager omits an observation, approves one
eligible production suggestion and supplies a separate brief. The resulting
Task draft must keep source observations, suggestions and requirements
distinguishable. The acceptance runner edits the estimate to 3.25, confirms
through Django and checks that replay keeps one flat Task and no assignments.
Output quality needs a human review even when HTTP and schema validation pass.
Three stills can show differences in sampled scenes. Continuous motion,
audio and exact transition timing are outside their evidence.

Live run `2ee48f2b4e054709ba973c0d94e80629` stopped before manager review.
Owner confirmed Free tier, quota and use of both models for the window.
All three actual responses from `qwen/qwen3.8-27b` used HTTP 200.

| Frame | Latency | Reported in/out/total | Result against ground truth |
| --- | ---: | ---: | --- |
| F1 · 0 ms | 1,456 ms | 880 / 279 / 1,159 | Correct white bold sans-serif title and caption, dark teal/green, yellow underline and filled right square. The square's top/right margins are 81/56 px, so the equal-margin claim was incorrect. |
| F2 · 3,000 ms | 778 ms | 883 / 169 / 1,052 | Correct navy background, white `BA BƯỚC` and `HUSTLYTASKER DEMO 02`, and three ascending coral bars. Calling the bars a chart is an interpretation. The model omitted the bold monospace appearance and classified every row as `VERIFY/UNKNOWN`. |
| F3 · 4,800 ms | 517 ms | 883 / 43 / 926 | Returned one `VERIFY/UNKNOWN` row with an empty description. It missed `KẾT THÚC`, the brick-red background and the turquoise outline and inner block. The frame ID, timestamp and JSON shape were valid. Django requires nonempty observation text. |

The aggregate upload returned HTTP 502 with `INVALID_PROVIDER_RESPONSE`.
The dispatch ledger sealed at three attempts, including F3. The two
dispatch gaps were 62.752 and 62.020 seconds. Full holds totaled 13,824
tokens under the 6,000 TPM policy. Reported usage totaled 2,646 input and
491 completion (3,137), with no separate reasoning count reported. The low
raw vision counts remain in the receipts and the rolling quota uses the full
holds. The published-price reference for the reported counts was 0.00408080
USD. The app accounted for 0 USD under the confirmed Free-tier policy and
kept `billed_cost=NULL`. The actual invoice was not independently verified.
[Groq Qwen pricing](https://console.groq.com/docs/model/qwen/qwen3.8-27b)

The live run made no GPT-OSS request, proposal or confirmation. Paced fake
run `369a48a1bb524e7db7117bb6b5df354e` proved 3.25-hour persistence and replay
with one pending flat Task and zero assignments. The dispatch tests passed
9/9. The live wrapper and worker exited 1 and 2 respectively. Cleanup and
independent development verification passed. The development fingerprint,
`.env` and older live receipts were unchanged. The private logs and one-shot
latch are under `.local_backups/HT-AI-MVP-VIDEO-MULTIFRAME-LIVE/`.
Website video remains disabled. The [local single-frame settings](#live-single-frame-retest-result)
describe the Owner's manual setup after review.

[Ground truth and acceptance criteria](../scripts/ai-video-multiframe-criteria.md)

### Vision dispatch design for phase 1

Groq's public documentation checked on 2026-12-01 lists up to three images
per `qwen/qwen3.8-27b` request and 2,048 input tokens per image. Its model
card lists a context window near 131K. The strict JSON Schema documentation
lists Qwen and GPT-OSS support and specifies required properties and closed
objects. Provider tables cover RPM, RPD, TPM and TPD. Actual project quotas
should be checked in the account's Limits page for any future live test.
The application continues to use its 6,000 TPM ceiling and actual reported
usage, with conservative local reservation for unusual reports.
[Groq Vision](https://console.groq.com/docs/vision) ·
[Qwen model card](https://console.groq.com/docs/model/qwen/qwen3.8-27b) ·
[Structured Outputs](https://console.groq.com/docs/structured-outputs) ·
[Rate limits](https://console.groq.com/docs/rate-limits)

| Dispatch option | Reservation implications | Recovery |
| --- | --- | --- |
| One JPEG per request | One vision hold is 4,096 input and 512 output, 4,608 total. Three vision holds and one 5,120-token synthesis hold reserve up to 18,944 across eligible windows. Ordinary upload plans only the capacity currently available. | Timestamp, usage and idempotency belong to each frame. An accounted content failure can leave other frame results usable. |
| Two JPEGs in one request | Images alone need 4,096 input tokens, consuming the current full input budget before prompt, schema or framing. Even the 512-token framing and 512-token output allowances already require 5,120 before prompt/schema; the existing wire and reservation would need changes. | Saves one request but both frames share transport, JSON decoding, usage and timeout. Application parsing could still handle individual malformed rows if the envelope survives. |
| Three JPEGs in one request | Images alone need 6,144 input tokens, exceeding the 6,000 TPM ceiling before framing or output. | One timeout or invalid envelope affects all three frames. |

Phase 1 retains one JPEG per request. The decoder supplies sampled stills
with observed timestamps. The workflow can compare visible differences
among selected samples and review optional editing suggestions. Sparse
samples do not establish motion paths, easing, audio, exact cut times, or
font identity. A future evaluation would need temporal evidence to validate
those claims. The application does not add time-based guesses to the brief.

### Partial video results

The API retains scoped frames for the same 24-hour window. Valid responses
with an empty observation array are accounted as successful provider calls
and recorded in `no_evidence_frames`. Empty findings add no inferred details.
If no direct observation remains, HTTP 201 returns `NO_EVIDENCE`, including
any verify-only findings for review. The UI offers the text generator.

For malformed JSON content or a blank-only frame, continued analysis
requires valid outer response provenance, reported usage and successful
ledger reconciliation. When the only defect is a blank description in a
frame with valid siblings, Django discards that observation and retains the
rest, with a safe warning in `partial.frame_warnings`. The retained frame
still counts toward coverage. Transport, authentication, quota, invalid
usage, wrong frame identity and safety errors stop further dispatches.
`PARTIAL` reports the planned count and any failed frame. When there are
multiple failures it includes all of them. Validated frame IDs can be
noncontiguous.
Upload replay sends no provider requests. If every frame fails validation,
the operation returns its failure rather than a synthetic analysis.

The reviewer can deselect an incorrect finding, add a separate requirement
and explicitly accept the partial result. The server needs a selected direct
observation for every new video proposal and binds partial consent to the
synthesis operation. Only cited frames go into synthesis. The text generator is
available if the remaining observations are insufficient. User authorization,
TTL and the one-proposal boundary are checked as before.

The Qwen prompt asks for specific visible detail, including relative type
size and approximate colors. It uses `VERIFY/UNKNOWN` to express uncertainty
and separates direct evidence from inferred intent or motion. Unmeasured
HEX codes from model observations are removed. A manager can explicitly
require a color code for the new Task. That code is attributed to the
manager in synthesized prose. Vision remains on `strict: true`. Its local
schema and semantic validator bound array and description length.
Unsupported keyword behavior is not assumed on the wire.

The video synthesis wire schema `hustlytasker_video_task_plan_v2` requires
each draft to select one to four unique completion references, including a
direct observation. The reference enum is built from reviewed observations,
explicitly approved production suggestions, the manager's requirements and
verified metadata. Django renders the criteria in the existing editable Task
description. The model prose is labeled as a suggested plan and rejected
when it introduces recognized unsupported technical claims. The guard cannot
certify arbitrary prose against pixels. The selected deadline is copied by
the server, and the manager can edit the estimated hours before confirmation.
Strict structured output stays on the model's documented schema subset.
Support for `minLength` on this exact route/model is unverified, so the
application retains its required nonempty validation. [Groq Structured Outputs](https://console.groq.com/docs/structured-outputs)

## Video reference, feedback selection and Vietnamese UX (2026-11-28)

The text Generator remains available under the existing authorization and
using the configured provider or explicit fixture mode. Its deadline inputs
now display `dd/mm/yyyy` and 24-hour time independently of browser locale.
Both provider prompts ask for Vietnamese prose, even when the source is in
another language. Technical identifiers and exact quotes stay unchanged.
Existing saved proposal text is kept as written. Output language remains
model behavior, so verify it again at the next separately approved live test.

To review the UI without sending live requests, use an isolated fake provider
or the explicitly enabled fixture environment. Open an authorized Task and
expand **Phân tích phản hồi**. Click **Chọn tất cả bình luận**, navigate its
pages, check the count, deselect individual entries or choose **Bỏ chọn tất
cả bình luận**. The existing request holds explicit source IDs and the server
rechecks membership and sources. Selections over the source or provider
input limit require reducing the selection. No text is silently dropped.
Review the resulting source labels and verify they still link to the input
scope. On the Generator page, enter a synthetic brief and a deadline, inspect
the preview, and exercise the editable estimate and reject or confirmation
dialog. Confirming on persistent development creates a real Task.

### Video reference design pending schema approval

Historical design checkpoint. Owner approved the persistent variant and it is
described in the implementation section above.

The current `ai_disp_feature_valid` check accepts `task_plan` and
`feedback_analysis`. `AiDispatch.model` records actual provenance, but the
live adapter and `GovernancePolicy` admit only GPT-OSS for Groq. Rolling Groq
quota currently uses execution mode, and one dispatch may link directly to
each proposal. The ledger stores metadata and digests. It cannot return a
completed video's observations after a lost response. Record video analysis
as a distinct stage and preserve durable recovery and idempotency before
enabling this upload. There is no video route, upload storage or migration in
this change.

**Proposed `ai.0005`, requiring Owner approval.** Extend only the dispatch
feature check to allow `video_analysis`, with a scoped check for Groq vision
rows (Groq execution mode, Qwen model, proposal FK null). Leave existing text
rows and proposal linkage intact. For durable analysis recovery and one
logical synthesis after network loss, add a short-lived `AiVideoAnalysis`
record keyed to the requesting user, Profile and Workspace. Store bounded
structured observations, server-produced timestamps and dispatch references,
an expiry/status and a nullable final dispatch or proposal link. Use a unique
scoped analysis idempotency key and serialize synthesis on that record. Clear
payload after the approved retention period and reconcile the record with
Trash/tenant deletion. No video bytes, base64, frame images, credentials or
provider responses belong in PostgreSQL. Approval must settle retention and
the behavior after expiry or failed synthesis. A signed scoped envelope is a
smaller alternative if the Owner accepts losing the analysis on response loss
and gives up durable per-analysis state. It would still require server-side
validation of expiry, authorization, source dispatches and provenance.

**Flow planned after the gate.** In the existing generator, show video first
and keep text as an alternate input. Use three steps with native keyboard
file selection as well as drop, local preview, and explicit confirmation that
the operator can share selected frames with Groq. Show upload, extraction,
analysis and quota waiting as real states. Allow review and edits to the
observations, then optional manager requirements, Task count and deadline.
The text synthesis uses `openai/gpt-oss-120b` and the existing flat editable
proposal/confirm/reject flow. Keep graphics, typography, colors, effects,
work steps and acceptance criteria in the structured description. Only
explicit confirmation creates Tasks. The intermediate result and final
request have separate idempotency. Recheck current tenant, permission, Trash,
result expiry and source dispatches before every send and business action.

**Local media.** `ffmpeg` and `ffprobe` were absent from the checked Windows
PATH and common install locations. For the implementation, verify both
with `ffmpeg -version` and `ffprobe -version` after selecting a Windows build
listed by FFmpeg or adding them to the provisioned decoder worker. Begin with
50 MB, 120 seconds, six frames maximum and an explicit resolution limit.
Probe actual stream and container, allow MP4/MOV/WebM only when supported,
and reject URL inputs. Use a no-network unprivileged process with CPU,
memory, PID and wall-clock limits, bounded output and a private temporary
directory. Pass fixed executable arguments without a shell, use generated
filenames, restrict protocols and demuxers, disable external references and
strip credentials from the child environment. Sample beginning, middle and
end with optional scene cues. Record actual emitted timestamps rather than
assuming the seek target matched the chosen frame. Always clean up on success,
failure or timeout. [FFmpeg downloads](https://ffmpeg.org/download.html) ·
[Protocol controls](https://ffmpeg.org/ffmpeg-protocols.html#Protocol-Options) ·
[Frame metadata](https://ffmpeg.org/ffmpeg-filters.html#showinfo)

**Vision and quota.** On 2026-11-28 Groq lists `qwen/qwen3.8-27b` as a Preview
vision model and lists support for Structured Outputs strict mode on that
model. The documented Chat Completions image format uses `image_url` parts,
including JPEG data URLs. Strict with image input still needs verification in
a separately approved live test. Each image costs about 2,048 input tokens.
At the current 4,096 input cap two images leave no room for prompt/framing.
Start at one image per call and at most three analyzed frames per video under
the proposed three-vision-call cap. Up to six is the goal only if a
model-specific envelope can fit two images with text and framing inside all
unchanged common quotas. With synthesis, the planned cap is four calls.
Recheck one rolling quota for the model and one for Groq overall under the
existing GLOBAL lock at reservation and claim. Preserve existing Profile,
user, concurrency, request and Free-tier restrictions. Count images, text and
the complete output reservation. Reasoning is already included in completion
usage. A local quota wait can offer explicit continuation of an unsent batch.
A provider timeout, 429, refusal or invalid response must not retry or
fallback. The historical two-input controlled mode must deny video. Confirm
Free account entitlement and actual quotas from Console before a live test.
[Groq vision](https://console.groq.com/docs/vision) ·
[Qwen model](https://console.groq.com/docs/model/qwen/qwen3.8-27b) ·
[Structured Outputs](https://console.groq.com/docs/structured-outputs) ·
[Rate limits](https://console.groq.com/docs/rate-limits)

**Evidence and privacy.** Show resolution, aspect ratio and duration from
metadata. Validate all observation frame IDs against server-emitted frames.
Separate direct evidence, inference and unknowns for composition, visible
graphics, subtitles, approximate fonts and colors, and possible effects.
No audio analysis, continuous playback claim, exact brand color or inferred
keyframe/plugin/easing claims. Treat image text and user edits as data. Send
only authorized representative frames and avoid logging prompts, image data
or user content. Groq documents default non-retention for inference and
exceptions of up to 30 days for reliability/abuse, with Zero Data Retention
settings available. Check account controls before using any confidential
source. [Groq data handling](https://console.groq.com/docs/your-data)

Proposed backend settings are `DJANGO_AI_VISION_MODEL`,
`DJANGO_AI_VIDEO_MAX_SIZE_MB`, `DJANGO_AI_VIDEO_MAX_DURATION_SECONDS` and
`DJANGO_AI_VIDEO_MAX_FRAMES`. These settings are not consumed today. Use the
existing Groq key. A future isolated synthetic suite must establish media
limits and cleanup, batch/idempotency, quota race handling, frame-grounded
schema, source tampering rejection, estimates and confirmation, as well as
text-only and OpenAI regression.

## Groq Free provider integration

**Owner decision, 2026-11-27:** use Groq Free with `openai/gpt-oss-120b` for
the thesis, with a USD 0 API budget. Retain the OpenAI Responses adapter and
manual selection of `gpt-5.4-mini`. Automatic fallback is prohibited.
Owner approved the Groq schema and provider integration on 2026-11-27.
The Owner-approved development rollout applied `ai.0004_groq_governance`
after a protected backup and isolated restore rehearsal. Live remains off.

### Adapter and server configuration

`backend/apps/ai/groq_adapter.py` implements the isolated Chat Completions
adapter and the fixed HTTPS transport. Its default is disabled. It reuses both
existing server-owned `LiveInput` validators. Django uses the existing
governance path for both Groq and OpenAI.

Groq's `POST https://api.groq.com/openai/v1/chat/completions` takes Chat
Completions `messages`, strict `response_format.json_schema`,
`max_completion_tokens`, `reasoning_effort: "low"`, and
`include_reasoning: false`. Use a single non-streaming request with system
instructions and a separate JSON user message. The strict schema retains the
providers' shared structural rules. Local business validation remains
responsible for task counts, string lengths, estimate precision, duplicate
checks, and exact quotes from the sanitized feedback source. Groq completion
usage already includes reasoning tokens. Cached input is likewise part of total
input. The adapter keeps bounded `Retry-After` seconds on its typed 429 error.
Provider bodies and credentials stay out of errors. A 429, timeout,
refusal or invalid response ends that attempt. The API forwards valid bounded
`Retry-After` as an HTTP header.
[Chat compatibility](https://console.groq.com/docs/openai) ·
[Structured Outputs](https://console.groq.com/docs/structured-outputs) ·
[GPT-OSS 120B](https://console.groq.com/docs/model/openai/gpt-oss-120b) ·
[API reference](https://console.groq.com/docs/api-reference) ·
[Reasoning](https://console.groq.com/docs/reasoning) ·
[Errors](https://console.groq.com/docs/errors)

The backend chooses one provider before dispatch. Groq is the default.

| Configuration | Key checked by that provider | Accounting |
|---|---|---|
| `DJANGO_AI_PROVIDER=groq`, `DJANGO_AI_MODEL=openai/gpt-oss-120b` | `GROQ_API_KEY` | Separate Groq provenance, token accounting and Free quotas |
| `DJANGO_AI_PROVIDER=openai`, `DJANGO_AI_MODEL=gpt-5.4-mini` | `OPENAI_API_KEY` | Existing OpenAI Responses adapter and USD budget policy |

Keep `DJANGO_AI_LIVE_ENABLED=false` by default. Fail closed for missing keys,
invalid provider/model tuples and unavailable governance. Groq also requires
`DJANGO_AI_GROQ_FREE_TIER_CONFIRMED=true` as an operator assertion. A deployment
using OpenAI must select `DJANGO_AI_PROVIDER=openai`. If `DJANGO_AI_MODEL` is
empty, explicit OpenAI selection still uses `DJANGO_AI_OPENAI_MODEL`.
The selector is server-side and sits behind current RBAC, Trash, CSRF,
idempotency and dispatch ledger checks. The generator still stores a proposal
first and creates a Task only on confirmation. Feedback remains advisory.
The API preserves Task and feedback payloads and adds the `groq_live` mode.
React labels the provider and the reference estimate separately from billing.
Before changing provider settings, close the live lane and drain in-flight
dispatches. Recover existing proposals with the provider recorded on their
dispatch. A request key already used with the other live provider is a
conflict. The claim check is under the existing tenant locks.

### Approved schema — development rollout complete

Development PostgreSQL 16.14 has 47 applied migrations and an empty plan.
Only `ai.0004_groq_governance` was applied in this rollout. The legacy
fingerprint and complete catalog matched the approved rehearsal.
[Rollout evidence](HANDOVER.md#ht-ai-mvp-groq-governance-development-rollout--2026-11-27)

| CHECK | Before 0004 | After 0004 |
|---|---|---|
| `ai_disp_origin_valid` | Fixture or OpenAI execution-mode/provider pairs | Add `GROQ_LIVE` / `groq` |
| `ai_disp_usage_mode_valid` | Provider-reported usage only for `OPENAI_LIVE` | Also allow reporting on `GROQ_LIVE` |
| `ai_budget_mode_valid` | Fixture and the two OpenAI modes | Add `GROQ_LIVE` |

The migration depends on `ai.0003_proposal_rejection`. It extends model
choices and replaces these three CHECK definitions. Catalog and legacy data
tests verified unchanged columns, indexes, and existing records. The existing
`ai_disp_no_simulated_bill` rule requires Groq `billed_cost=NULL`. The
application cannot verify an invoice. The isolated reverse succeeds before
Groq records exist and refuses atomically when old CHECKs would reject them.

### Free quota and data policy

Official references checked on 2026-11-27 list 30 RPM, 1,000 RPD, 8,000 TPM and
200,000 TPD for this model in the Free tier, shared across the organization.
Verify the actual account limits in the Console before dispatch. The model's
published reference prices are USD 0.15/million input, 0.075/million cached
input, and 0.60/million output tokens. These prices are separate from the
chosen Free-tier USD 0 budget. A key alone does not establish the account tier.
At the two-request planning caps, the uncached price reference would be
USD 0.0024576 for both calls. The Free acceptance plan requires Owner to verify
that the organization remains Free. The wire preflight bounds UTF-8 bytes
plus framing and rejects a request that exceeds the cap.
The application defaults to 20 requests and 6,000 tokens per rolling minute,
plus 500 requests and 100,000 tokens per rolling 24 hours. Each send is checked
under the Groq global budget lock. The next send and unknown/in-flight sends
count at their full input plus completion allowance. Verified settled sends
count at provider-reported totals. The provider-specific lifetime request and
concurrency caps also apply (60/30/20 requests and 3/2/1 active sends by
global/Profile/user). Groq has zero USD allocation in its budget buckets.
Dispatch `estimated_cost` and API `cost_usd` remain reference estimates;
`billed_cost` stays unknown. OpenAI keeps its existing USD controls.
[Rate limits](https://console.groq.com/docs/rate-limits) ·
[Model and reference pricing](https://console.groq.com/docs/model/openai/gpt-oss-120b) ·
[Billing FAQ](https://console.groq.com/docs/billing-faqs)

Use only synthetic data for acceptance. Groq documents default non-retention
with limited exceptions for reliability and abuse investigation, potentially
up to 30 days. Check the account's data controls and applicable terms before
using real data. Authorize only source text required for the current request,
retain sanitization, and keep brief/feedback, raw responses and credentials out
of operational logs. OpenAI's `store: false` is a Responses API option.
[Groq data handling](https://console.groq.com/docs/your-data)

### Acceptance and batch evaluation plan

On 2026-11-27, Owner confirmed Free tier and quota for the two synthetic
requests. The approved controlled window stopped before dispatch because
the temporary worker checked `EMAIL_BACKEND` against Django 6's
`MAILERS` setup. The guard was corrected and checked offline. Zero
provider requests ran in that earlier window. Its receipts and latches are
preserved. See [HANDOVER](HANDOVER.md).

Set `DJANGO_AI_CONTROLLED_LIVE=true` only on the fresh disposable environment
approved for acceptance. This mode caps each envelope at 4,096 input and
1,024 completion tokens and admits only the two exact synthetic inputs from
the [manifest](#controlled-live-smoke-proposal--exactly-two-provider-requests).
The existing Django dispatch transaction claims at most one durable slot per
feature across workspaces, actors, workers and restarts. Failed attempts,
timeouts and unknown outcomes consume their slot. Controlled budget buckets
use a separate policy version, so switching settings against the same rows
fails closed. Controlled mode refuses OpenAI.

The fake integration checks the two-call limit through the actual Django routes,
including a concurrent race between profiles and a timeout followed by a new
key. In the resumed 2026-11-27 rehearsal, three separate loopback PostgreSQL
clones passed success, timeout and provider 429 cases, each with exit 0. The
runner verified Django 6's locmem `MAILERS` configuration, exactly two fake
sends with a 61-second interval, third-call denial, and no new send after an
error. All three workers, containers and bridges were removed or exited and
their loopback ports closed. The rehearsal sent zero real requests. The
approved isolated checklist first checks that generation only creates a draft,
then permits an explicit edit and confirm with no provider send. Feedback
analysis uses exact source quotes and leaves business data unchanged.

The resumed isolated live window passed on 2026-11-27. Groq returned HTTP
200 twice, 61 seconds apart, using `openai/gpt-oss-120b`. Both strict contracts
passed. Generator returned one draft, and a separate confirmation persisted
the edited estimate of 3.25 hours. Analyzer quoted all three synthetic source
issues verbatim and left business rows unchanged. Both dispatches have reported
usage and `billed_cost=NULL`. Total reference cost was USD 0.00072225. Owner
confirmed Free tier. No invoice was checked. The worker exited and its
PostgreSQL clone was removed. Development remained live-off with a matching
fingerprint. See [HANDOVER](HANDOVER.md#ht-ai-mvp-resumed-groq-controlled-live-acceptance--2026-11-27).

The local fake-only proof passed 8/8 (exit 0). It pinned both wire payloads
by SHA-256, then checked duplicate attempts, concurrent/restarted callers, timeout,
429, refusal and truncation. Including the 1,024-byte framing allowance, the
synthetic payload bounds were 2,960 and 3,561 against the 4,096 input cap. The
proof uses exclusive disposable markers to count sends and predates the Django
test above.

### Owner setup

The development launcher reads the repository-root file
`D:\da\HustlyTasker\.env`. From that directory, verify the file is ignored
with `git check-ignore -- .env`. Enter the key already created by Owner in
the private local file as `GROQ_API_KEY`. Keep the key server-side. The
normal development settings while waiting for approval are:

```dotenv
DJANGO_AI_PROVIDER=groq
DJANGO_AI_MODEL=openai/gpt-oss-120b
DJANGO_AI_LIVE_ENABLED=false
DJANGO_AI_GROQ_FREE_TIER_CONFIRMED=false
DJANGO_AI_CONTROLLED_LIVE=false
DJANGO_AI_GROQ_REQUESTS_PER_MINUTE=20
DJANGO_AI_GROQ_REQUESTS_PER_DAY=500
DJANGO_AI_GROQ_TOKENS_PER_MINUTE=6000
DJANGO_AI_GROQ_TOKENS_PER_DAY=100000
```

For a future Owner web acceptance session, confirm the organization is Free,
the key has model access, and each configured quota is at or below the actual
Console allowance. Set `DJANGO_AI_GROQ_FREE_TIER_CONFIRMED=true` and
`DJANGO_AI_LIVE_ENABLED=true` in the private local file. Keep
`DJANGO_AI_CONTROLLED_LIVE=false` for the ordinary website. The controlled
flag is for the exact two-input isolated runner and that window is closed.
From the repository root, run `.\scripts\start-backend-dev.ps1 -Check`, then
`.\scripts\start-backend-dev.ps1`. In a second terminal, run
`Set-Location .\frontend` and `npm.cmd run dev -- --host 127.0.0.1 --port 5173 --strictPort`.
Open `http://127.0.0.1:5173`. Use authorized synthetic data in Workspace →
Công việc → Tạo công việc bằng AI, or Task Detail → Phân tích phản hồi →
Phân tích bằng AI. Web confirmation writes a real development Task. Restore
`DJANGO_AI_LIVE_ENABLED=false` and restart Django after acceptance. The 100-case
evaluation remains pending.
[Groq Console](https://console.groq.com/settings/organization/limits)

For later evaluation, import Owner-approved synthetic cases with stable IDs,
track each attempt and results in a private checkpoint, and resume only
unattempted cases. Reserve quotas using the lower of actual Console allowance
and application limits. At the planning caps of 4,096 input plus 1,024
completion tokens, 8,000 TPM allows one worst-case reservation per minute;
200,000 TPD allows at most 39 per day before headroom and other account usage.
Use smaller batches with explicit approval and save progress after each case.
Do not retry ambiguous outcomes. Score schema validity, estimated-hours error
only when a valid `actual_hours` exists, and grounding against the supplied
quotes. Report case counts, skips, quota, and unknown outcomes separately.

## Request and result contracts

All paths start at `/api/v1/profiles/{profile_id}/workspaces/{workspace_id}/`.
The existing permission-checked `OPTIONS ai/task-proposals/` advertises
`groq_live` or `openai_live` availability, limits and the safe readiness reason. The browser
does not supply provider settings, quotas, actor or tenant identities in JSON.

| Action | Request and outcome |
|---|---|
| Generate | `POST ai/task-proposals/`, with UUID `Idempotency-Key`, `brief` (1–6,000 characters), optional integer `task_count` (1–20) and optional offset-aware `target_deadline`. Returns a durable proposal and provider usage. |
| Recover | `GET ai/task-proposals/{proposal_id}/` under current actor and scope. |
| Confirm | `POST ai/task-proposals/{proposal_id}/confirm/`, with UUID `Idempotency-Key`, `proposal_revision`, edited `payload` and literal `confirmed: true`. Only selected original refs are accepted. Each selected live Task can include a decimal-string `estimated_hours` such as `"3.25"`, an exact JSON number or `null`. Creates root Tasks and saves the approved hours in the same transaction. |
| Reject | `POST ai/task-proposals/{proposal_id}/reject/` with `proposal_revision`. Clears the payload and records terminal REJECTED. Repeating the same rejection is safe. |
| Analyze | `POST tasks/{task_id}/ai/feedback-analysis/`, with UUID `Idempotency-Key`, selected Review/Comment refs in `sources`, optional `feedback_text` (up to 4,000 characters) and optional `focus` (up to 1,000 characters). Manually entered text can be the sole source. Result is advisory and editable locally. |

Generator wire schema requires a flat `tasks` array of objects with `title`,
`description`, `priority` (LOW, MEDIUM, HIGH, URGENT), and nullable numeric
`estimated_hours`. It also requires bounded `assumptions` and `warnings`.
The server adds stable refs and copies only the explicit target deadline.
The preview allows editing or clearing estimates. The confirmation dialog
shows the selected values, and the receipt reads them back from the scoped
Task detail API. The confirmation payload cannot create Subtasks, Project,
assignments or reviews.
Each proposal is confirmable for 30 minutes. Expiry hides the payload. Rejection
and confirmation clear the payload. Confirmation recovery lasts up to 30 days.
Expiry is a read/mutation rule. Physical retention cleanup needs its own policy.

Feedback uses `ai.feedback.v2` with `summary`, `issues`, `suggested_actions`,
`uncertainty` and `warnings`. Issues contain category, severity, local source
refs and exact quotes. Backend validation compares each quote against the
sanitized source that was actually sent. Suggested actions must refer to
grounded issues. Analyzer replay returns a conflict. Dispatch metadata is
durable while the analysis response stays in the request and browser state.
Application markup renders suggestions as text. Review decisions use the
existing explicit actions and permissions.

## Provider and cost control

In the current pre-Groq runtime, `gpt-5.4-mini` is the configured OpenAI
default. The server also allows the documented
`gpt-5.4-mini-2026-03-17` snapshot at the same standard rates.
The adapter calls the official [Responses API](https://developers.openai.com/api/reference/resources/responses/methods/create)
over verified HTTPS with strict [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs).
Static feature instructions describe constraints. Text and selected source refs
go in a separate user message. The route supplies no tools, media, traversal or
continuation identifiers, and sends `store: false`. Text redaction masks
recognized contact, URL and credential patterns. Unstructured text can still
contain identifying details that pattern matching cannot recognize. Review what
is shared before using real customer data and obtain the Owner's authorization.
The adapter requests the standard service tier explicitly. `store: false`
disables response storage for later API retrieval. OpenAI's default abuse
monitoring logs may still be retained for up to 30 days, subject to the project's
approved data controls. [OpenAI data controls](https://developers.openai.com/api/docs/guides/your-data).

On 2026-11-21 the [OpenAI model page](https://developers.openai.com/api/docs/models/gpt-5.4-mini)
listed $0.75 per million input tokens and $4.50 per million output tokens in
standard mode. The estimate uses uncached rates on all reported input/output
counts. Rounding is upward to 8 USD decimal places. It represents estimated
spend rather than a billed amount. For example, 2,000 input and 800 output
tokens estimate $0.0051 per request, or $0.51 for 100 similar requests.

By default the live feature is disabled. A trusted server configuration sets
the model, timeout (default 30 seconds), input allowance (32,768) and output
ceiling (2,048). A conservative UTF-8 byte bound plus a 1,024 framing allowance
is checked locally, and reported tokens are checked against the reservation
after the response. The [pricing table](https://developers.openai.com/api/docs/pricing)
must be checked again before live acceptance. The local estimate cannot enforce
the provider's invoice amount.

Live budget buckets are cumulative and shared across features. Defaults are
$1 / 60 requests / 3 concurrent globally, $0.50 / 30 / 2 per Profile and
$0.25 / 20 / 1 per User. A reservation counts the full allowed input and output
at standard rates before dispatch. Process-local request throttles still apply
(3/minute and 20/day per user across these endpoints). Database locking prevents
parallel requests from exceeding the same bucket. Changing configured budget
limits after a bucket exists fails closed until a separately reviewed adjustment.
There is no automatic retry or fallback. A timeout or ambiguous provider
failure retains its hold. An authenticated, verified provider response with
parse/refusal failure can still account for reported usage. Live billing
reconciliation of unknown outcomes remains an operational review item.

AI intent and usage live with the existing AiDispatch, AiBudgetBucket and
AiDispatchReservation tables. The API safely reports configuration/migration
unavailability, refusal, malformed output, timeout, rate/budget limits and
stale context. Raw briefs, selected feedback, keys and provider bodies are
excluded from operational rows and errors. AI output is untrusted and validated
again using the existing business rules at confirmation.

## Migration and live verification gates

Development applied `ai.0002_dispatch_governance` followed by
`ai.0003_proposal_rejection` on 2026-11-21 after protected backup, actual
isolated restore and exact-plan rehearsal. The second migration extends two proposal
constraints and status choices without adding a column or backfilling. Reversing
0003 would require a separate data policy if any REJECTED proposals exist.
See [HANDOVER](HANDOVER.md) for the verified developer database and receipts.

Development applied `tasks.0007_task_estimated_hours` on 2026-11-21 after a
fresh protected backup, isolated restore rehearsal and exact-target checks.
The development plan is empty and all five legacy Tasks have NULL hours.
Live provider use still requires separate approval. See [HANDOVER](HANDOVER.md).

### Known Security Risks

On 2026-11-28 the pre-existing working-tree edit to tracked `.env.example`
contained a Groq-key-shaped value. The approved video implementation blanked
that field without printing the value or editing `.env` or Git history.
Its validity and rotation are unverified. Owner should rotate or revoke it if
real. Keep genuine keys in private local settings only.

An SMTP app-password-shaped value was tracked in `.env.example:36` starting
at `2c421f1`. The working copy now leaves `DJANGO_SMTP_PASSWORD` blank. The
historical value has no verified revocation or verified safe provenance. The
Owner deferred remediation for this development rollout on 2026-11-21 and
accepted it as an outstanding security risk. SMTP sending, testing and
configuration changes are outside this rollout.

### Estimated hours persistence

The approved nullable `Task.estimated_hours` uses `numeric(6,2)`, no default
or backfill, and a NULL-or-range CHECK for 0.01–1000 hours. The Task service
validates exact Decimal values before database coercion. Confirmation saves
the approved value. Missing or explicitly cleared values remain `null`.
The Task read API returns a fixed two-place string or `null` for list and
detail. The manual create and update contracts are unchanged.

New live receipts hash normalized hours with a version marker. `2` and
`"2.00"` give the same digest. Changing hours under the same new-format key
returns conflict. A matching legacy digest can still recover the original Task
IDs after normal request validation. Legacy receipts with inputs outside the
new precision rule can recover through the scoped proposal GET.

Live is disabled by default. The controlled run below uses a separate, private
backend configuration and a disposable database. The normal development
launcher fixes the connection to `hustlytasker_db` on loopback. It cannot
launch the isolated run with `-EnvFile`. The existing `ai-mvp` browser suite
uses fake HTTPS and serves as an offline regression.

Server-only optional settings are `DJANGO_AI_OPENAI_MODEL`,
`DJANGO_AI_OPENAI_TIMEOUT_SECONDS`, `DJANGO_AI_MAX_INPUT_TOKENS`,
`DJANGO_AI_MAX_OUTPUT_TOKENS`, and the
`DJANGO_AI_{GLOBAL,PROFILE,USER}_{BUDGET_USD,REQUEST_LIMIT}` combinations.
If live mode is selected without a key or the approved schema, the API displays
the corresponding readiness error. It does not fall back to synthetic output.

Manual acceptance should verify a bounded bilingual brief, a selected subset
of drafts, one confirmation replay and a Feedback Analyzer result with exact
evidence. Review status and Task statuses must stay under human control.
Run real-model evaluation separately on the Owner's authorized inputs.

### Controlled live smoke proposal — exactly two provider requests

#### Owner setup and approval

1. In OpenAI Platform, select or create a dedicated API project. Review API
   Billing for the organization and confirm it can fund API usage. If using
   prepaid billing, check the purchase amount separately from the test spend.
   On 2026-11-27, the published minimum prepaid purchase was USD 5. Check the
   project's model access and spend limit. Provider spend enforcement may lag.
   [API billing](https://help.openai.com/en/articles/8264644-setting-up-and-managing-prepaid-api-billing)
   · [Project permissions and limits](https://help.openai.com/en/articles/9186755-managing-projects-in-the-api-platform)
2. In Project Settings → API Keys, create a dedicated key. Use Restricted
   permissions for the Responses endpoint where available. Save
   `OPENAI_API_KEY=<private value>` with a private editor in a Git-ignored
   backend file for the isolated runner, for example
   `.local_backups/HT-AI-MVP-LIVE-PREFLIGHT/.env.controlled-smoke`. Check it is
   ignored with `git check-ignore --quiet -- <path>`. Keep the key out of React,
   Git, chat, command arguments, logs and screenshots. Leave live false while
   preparing the file. Report only that key and billing are ready.
3. Authorize explicitly the two synthetic inputs below and the run budget.
   Confirm the account permits `gpt-5.4-mini`. Public model documentation
   confirms Responses and Structured Outputs support. Account access and key
   validity have not been tested. [Model](https://developers.openai.com/api/docs/models/gpt-5.4-mini)
   · [Structured Outputs](https://developers.openai.com/api/docs/guides/structured-outputs)

#### Fixed request manifest

| One request | Synthetic input and expected check |
|---|---|
| Smart Task Generator | `Tạo một công việc dựng video giới thiệu sản phẩm dài 60 giây, yêu cầu cắt ghép cảnh quay, thêm phụ đề tiếng Việt và nhạc nền không vi phạm bản quyền.` Send `task_count=1` with no deadline to the scoped proposal POST. Verify exactly one root draft with title, description, priority and decimal or null `estimated_hours`. Verify proposal count increases by one and Task count is unchanged. Confirmation is outside this run. |
| Feedback Analyzer | `Video có phụ đề xuất hiện chậm ở giây 12–18, nhạc nền quá lớn từ giây 25 và logo cuối video bị mờ. Hãy phân tích các vấn đề và đề xuất chỉnh sửa.` Send exactly that `feedback_text` and `sources: []` to the scoped analysis POST on a synthetic Task. Verify summary, issues, severity, actions and exact grounded quotes from the manual source. Task, Deliverable and Review rows stay unchanged. |

#### Isolation, budget and release gate

Use a fresh disposable PostgreSQL cluster with the current schema and only
`django_migrations` metadata restored. Seed one synthetic authorized actor,
Profile, Workspace and Task on the isolated target before permitting egress.
Verify the cluster ID differs from development, the plan is empty, and the
live budget/dispatch tables are initially empty. The one-shot runner should
have no listening web server and should call only the two existing scoped
Django POST handlers with a different pinned UUID `Idempotency-Key` for each.

Apply `DJANGO_AI_MAX_INPUT_TOKENS=4096`, `DJANGO_AI_MAX_OUTPUT_TOKENS=1024`,
`DJANGO_AI_OPENAI_TIMEOUT_SECONDS=30` and `DJANGO_AI_{GLOBAL,PROFILE,USER}_REQUEST_LIMIT=2`
with `DJANGO_AI_{GLOBAL,PROFILE,USER}_BUDGET_USD=0.02` only in that isolated runner.
The shared ledger reserves USD 0.00768 per dispatch, or USD 0.01536 for two at
USD 0.75/M input and USD 4.50/M output, verified 2026-11-27. The USD 0.02 cap
is local. The output ceiling is sent to the API. The input check uses encoded
UTF-8 bytes plus 1,024 framing and compares actual reported usage after
receipt. The estimate is subject to metering, account settings and pricing.
[OpenAI model and standard rates](https://developers.openai.com/api/docs/models/gpt-5.4-mini)

The app's shared buckets enforce the total. They allow two fresh keys for one
feature. A separate deny-by-default transport gate is required for the
per-feature limit. Bind it to this exact ordered manifest, fixed Responses
URL, model and payloads. Atomically consume one durable slot per feature before
attempting transport. Keep the same run identity and spent state across
restart, including failed or timed-out attempts. Exclude any other key holder
or live app process during the run. The preflight proof exercises the guard
with a fake transport. The live binding still needs review and a fake-only
dry run before granting egress. Do not set `DJANGO_AI_LIVE_ENABLED=true` on
development for this smoke. Set it only in the approved one-shot child and
verify live is off after that process exits.

Preflight evidence on 2026-11-27: the schema-only isolate matched all 46
migration records and no business rows were copied. The fake-only guard test
passed 8/8. The encoded Generator body is 2,130 bytes and Analyzer 2,857
bytes. With 1,024 reserved for framing, the local checks are 3,154 and
3,881 respectively. Account-specific model and billing access remain
unverified. See [HANDOVER](HANDOVER.md).

For each attempt, record HTTP and provider status, model, latency, schema and
evidence validation, provider-reported tokens and estimated cost, with unknown
values marked as such. Compare before/after business snapshots. Keep raw
credentials and private data out of logs. Stop on errors, timeouts, refusal or
truncated output without retrying or resetting a slot. A test result here
does not replace evaluation of the Owner datasets.

Trash soft-delete and restore were accepted by the Owner. Permanent deletion
is a known unavailable action while the purge flag is off. The existing
capability and disabled controls already communicate this state. No purge or
schedule changes belong to AI integration.

## Offline evaluation with the Owner's cases

**Real-model evaluation has not been performed.** The two Owner-prepared sets
of 50 cases were not found at the repository paths or attachment locations
available in this session. The harness tests use small synthetic inputs and
do not establish model quality, runtime latency or cost on the Owner's data.

Keep the datasets and saved output files private. Run the same validator used
by the application against both sets from the repository root.

```powershell
& .\backend\venv\Scripts\python.exe scripts/evaluate_ai_mvp.py `
  --mode live --generator-cases generator-cases.json `
  --generator-results generator-results.json --feedback-cases feedback-cases.json `
  --feedback-results feedback-results.json --output ai-evaluation-report.json
```

Use `--mode mock` with synthetic results in the same live schema for an
offline dry run. Each saved results file must declare the same mode. The
harness never calls a provider. Save real results separately after the Owner
approves test data and cost. The label records declared provenance and does
not authenticate the origin of a saved file. The output path must be new.

Both case manifests have a `cases` array of `{id, input}` objects. Use opaque
case IDs, unique within their set. The Generator `input` contains `brief` and
optional `task_count` and `target_deadline`; the case can also supply
`actual_hours_by_ref` keyed by matched draft refs such as `item_1`. The
Feedback Analyzer `input` contains `sources`, an array of `{ref, text}` in
`S1`, `S2`, … order, and optional `focus`. Use the exact selected input
snapshot, including manually entered feedback when used. The harness applies
the same source redaction before checking evidence.

Both saved files have the shape `{mode, model, results}`. Each result has a
case `id` and `raw_output`, which is the unmodified structured model output
encoded as JSON text. Use `null` when there was no output. The provider
envelope and the React display object are not suitable substitutes. The
result may also include measured `latency_ms`, `usage` with `input_tokens`,
`output_tokens` and `estimated_cost_usd`, and `owner_review`. Record unknown
metrics as `null`; the report tracks observation counts for each metric.

The `owner_review` has `relevance` and `accuracy` scores, each on a 0–2 scale,
and a boolean `unsupported_claims` flag. The Owner is the only reviewer.

| Rating | Relevance | Accuracy |
|---|---|---|
| 0 | Misses the work or feedback requested | Material claims contradict the supplied input or are unsupported |
| 1 | Covers only part of the work or feedback | Some claims need correction or clearer uncertainty |
| 2 | Covers the important details with actionable output | Claims are supported and limitations are stated clearly |

The report distinguishes missing outcomes, invalid JSON and invalid schema
or evidence. Exact quote checks detect invented or wrong-source feedback
citations. The Owner flags unsupported claims outside those automatic checks.
Estimated-hours MAE uses only a valid estimate paired with a supplied actual
value for the same task ref. Leave actual hours absent until measured. The JSON
report includes input-file SHA-256 hashes, case IDs and aggregate metrics, with
case prompts and outputs excluded. Identical files yield the same report.
