# HT-AI-MVP — Sửa chất lượng Vision và Feedback trong phạm vi feature freeze

Ngày 02/12/2026, giờ Việt Nam. Hai thay đổi chỉ nằm ở prompt backend.
Phiên website `c7ed5402e72242af8398c6aecd05f6d5` và Phase 3B giữ
kết quả FAIL lịch sử. Text Generator giữ kết quả PASS của phiên website.
[Báo cáo website](AI_FINAL_WEBSITE_ACCEPTANCE_REPORT.md)

## Bằng chứng và nguyên nhân xác minh được

**Vision.** Ở một JPEG F1 tại 0 ms, Qwen đã đọc được “MỞ ĐẦU” và nhận
ra hình vuông. Hai mục `OBSERVED` trộn các chi tiết đó với ký tự
“Ù” sai, trường dữ liệu “tiếngViệt” không xuất hiện trong ảnh và
kích thước thiếu căn cứ. Replay ba mục trong `slot-2-readback.json`
qua validator hiện tại giữ nguyên nội dung và thứ tự. Backend không
ghép các nhận định đó thành mô tả. Schema kiểm tra cấu trúc và danh
tính khung, còn quality guard không kiểm chứng được ký tự hoặc nội
dung nhìn thấy trong ảnh. Prompt cũ liệt kê nhiều thuộc tính cần mô
tả trong cùng chỉ dẫn mà chưa yêu cầu tách từng nhận định.

**Feedback.** Từ các fixture đúng review và bình luận đã chọn, đường
gọi qua API đến fake Groq transport xác nhận `sources[].text` chứa
đầy đủ hai nguồn cùng trường `"focus": ""` trong JSON user.
Bộ lọc riêng tư không đổi hai nguồn synthetic. Cả hai câu trích dẫn
trong `slot-4-response.json` khớp toàn văn hai nguồn. Replay validator
xác nhận phần tóm tắt “đầu vào ... trống” và các trích dẫn đi qua
không bị sửa. Kiểm tra trích dẫn xác minh văn bản gốc và source ref,
còn phần tóm tắt, vấn đề và gợi ý thiếu phụ đề/âm thanh ngay trong
kết quả đã ghi. Prompt cũ gọi focus là gợi ý, nhưng chưa nêu
`sources[].text` là nội dung chính và thiếu quy tắc khi focus trống.
“Trích dẫn ... từng nguồn” cũng chưa nêu rằng trích dẫn phải chứng minh
chính vấn đề đang nêu.

Biên nhận website lưu nội dung sau adapter và validator, usage cùng
ledger. Lượt website không lưu byte payload gốc hoặc envelope HTTP từ
Groq. Phần kiểm tra wire là tái tạo từ nguồn synthetic và encoder
thực tế. Hai trích dẫn xác nhận model đã nhận nội dung, nhưng không
cho biết vì sao model chọn tập trung vào focus. Ba envelope Vision
nguyên gốc từ Phase 3B thuộc lượt khác và được dùng cho replay riêng.
[Fixture synthetic](../scripts/frontend_integration.py) ·
[Replay Phase 3B](AI_PHASE3B_SYNTHESIS_BUDGET_FIX_REPORT.md)

## Thay đổi

| Prompt | Trước | Sau |
| --- | --- | --- |
| Vision | “Mô tả chữ, kiểu/nét/kích thước tương đối, màu nền/chữ/hình, bố cục và ký hiệu.” | “Mỗi mục một nhận định độc lập” và tách chữ, kiểu chữ, màu gần đúng, hình, vị trí. `OBSERVED` chỉ dựa vào ảnh; bỏ JSON/metadata ra khỏi mô tả. Không đoán font, HEX, FPS, chuyển động hay số đo. Dùng `VERIFY/UNKNOWN` khi chưa rõ, trả danh sách rỗng nếu thiếu căn cứ. |
| Feedback | “Chỉ phân tích văn bản” và “Focus chỉ gợi ý chủ đề.” | “Phân tích sources[].text” và tổng hợp các nguồn đã chọn khi focus trống. Mỗi vấn đề phải được chứng minh bằng trích dẫn nguyên văn từ nguồn liên quan. Tóm tắt và gợi ý bám nội dung nguồn. |

[Vision prompt](../backend/apps/ai/video_vision.py) ·
[Feedback prompt](../backend/apps/ai/feedback_contracts.py)

Giữ contract strict, cấu trúc payload, kiểm tra trích dẫn, ngưỡng 4.096
input, quota, schema, `completion_refs` và cách chọn bằng chứng. Luồng
bình luận qua nút **Gửi bình luận** giữ cùng frontend và API. Lớp
backend không tự sửa, tách hay điền thêm nội dung model. Giữ nguyên
`focus` trong wire để bảo toàn manifest kiểm soát hiện có.

## Kiểm thử và bảo toàn

- Hai ca kiểm tra chỉ dẫn ở wire thất bại với prompt cũ như dự kiến,
  exit **1**. PostgreSQL cô lập đã xác minh đủ migration chain, Django
  check và model drift, sau đó cleanup.
- Replay bằng Python trong container `--network none` exit **0**
  trước và sau sửa. Đối chiếu SHA-256 hai receipt website, giữ nguyên
  ba quan sát và hai trích dẫn. Encoder đo F1 tại 0 ms từ **3.994 →
  4.025** theo công thức hiện có, gồm 2.048 allowance ảnh và 512
  framing. Feedback từ **3.589 → 3.588** gồm 1.024 framing. Trần input
  vẫn **4.096**. Đây là kiểm tra chi phí đầu vào của encoder, tách
  khỏi usage thực đo của Groq.
- Sau sửa, **75/75** ca PostgreSQL cô lập PASS, exit **0**. Django check,
  migration graph/history và model drift đạt. Suite dùng fake Groq và
  OpenAI, kiểm tra wire, citations, replay Vision, provenance,
  `completion_refs`, ngưỡng synthesis, confirm và idempotency. Không
  chạy lại full regression, frontend hay live website. Ca baseline
  chạy với prompt cũ thuộc run `c18392e4be8e41bea3349b8ec28570df`.
  Run sau sửa là `98578fe073d14201995b9237d23e8b5b`.
- Hậu kiểm chỉ đọc exit **0**. `hustlytasker_db` vẫn có **48 migrations**,
  **35 bảng**, **0 HELD**. Fingerprint dữ liệu, schema, migration
  history, constraints, indexes và sequences trước/sau khớp. Snapshot
  có tiền tố `video-final-quality-20261202-e3af9f14` trong
  `.local_backups/HT-AI-MVP-VIDEO-ROLLOUT/`. Cụm 41 file gồm bằng chứng
  website và Phase 3B đã đối chiếu, latch lịch sử và `.env` giữ cùng
  digest. Cả hai run test không còn container, network hay volume.
  Backend development đang chạy nên giữ nguyên tiến trình đó và kiểm
  chứng development qua inventory/ledger PostgreSQL chỉ đọc. Django
  check mới thực hiện ở PostgreSQL cô lập.
- **0 request Groq/OpenAI thật.** `git diff --check` exit **0**.

Lệnh chạy suite trọng tâm từ PowerShell.

```powershell
$labels = @(
    'apps.ai.test_video_vision',
    'apps.ai.test_video_quality',
    'apps.ai.test_video_quality_replay',
    'apps.ai.test_video_partial_replay',
    'apps.ai.test_live_feedback',
    'apps.ai.test_groq_adapter.GroqChatCompletionsTests.test_feedback_citations_keep_enum_and_reject_unfounded_quote',
    'apps.ai.test_groq_integration.GroqIntegrationTests.test_feedback_grounds_review_quote_without_business_mutation',
    'apps.ai.test_groq_integration.GroqIntegrationTests.test_feedback_with_blank_focus_prioritizes_both_selected_sources_on_wire',
    'apps.ai.test_groq_integration.GroqControlledTests.test_exact_manifest_and_only_one_send_per_feature',
    'apps.ai.test_groq_integration.GroqControlledTests.test_overlong_feedback_is_rejected_before_dispatch'
)
.\scripts\test-backend.ps1 -TestLabel $labels
```

Code thay đổi trong `video_vision.py` và `feedback_contracts.py`. Test
được cập nhật ở [test Vision](../backend/apps/ai/test_video_vision.py)
và [test tích hợp Groq](../backend/apps/ai/test_groq_integration.py).
Tài liệu gồm báo cáo này, `HANDOVER.md`, `PROGRESS.md`,
`AI_MVP.md` và `CHANGELOG.md`. Các diff có từ trước được giữ lại.

## Owner Review Gate

Đề xuất một phiên website riêng trên dữ liệu synthetic và PostgreSQL
cô lập, dùng luồng hiện có sau phê duyệt riêng. Kiểm tra một khung
Vision với ảnh chuẩn, chỉ chọn các nhận định độc lập có căn cứ. Chỉ
gửi synthesis khi có bằng chứng được duyệt. Với Feedback, dùng đúng
hai nguồn phụ đề và âm thanh cùng focus trống, kiểm tra tóm tắt,
vấn đề, gợi ý và trích dẫn bám cả hai. Chỉ lưu bình luận sau bấm Gửi.

| Lượt | Model qua Groq Free | Reserve tối đa |
| --- | --- | ---: |
| Video Vision | `qwen/qwen3.8-27b` | 4.608 |
| Video synthesis | `openai/gpt-oss-120b` | 5.120 |
| Feedback Analyzer | `openai/gpt-oss-120b` | 5.120 |
| **Tổng tối đa 3 lượt** | | **14.848** |

Giữ 6.000 TPM, giãn mọi lượt tối thiểu 61 giây, ngân sách thanh toán
0 USD theo Free tier Owner xác nhận, không retry hay fallback.
Text Generator ngoài manifest. Kết quả fake và replay xác minh hợp
đồng phần mềm. Chất lượng nội dung provider theo prompt mới vẫn cần
nghiệm thu live.
