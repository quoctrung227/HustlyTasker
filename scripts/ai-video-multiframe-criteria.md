# Three-frame video acceptance

The rehearsal runs via `scripts/run-ai-video-multiframe.ps1` from the checkout
with the retained synthetic clip and pinned FFmpeg image. It uses an empty
disposable PostgreSQL instance and a loopback-only port. The runner contains
only a fake transport and rejects provider keys.

| Frame | Timestamp | Compare with fixture |
| --- | ---: | --- |
| F1 | 0 ms | MỞ ĐẦU in bold light text, teal background, gold underline and filled yellow square on the right |
| F2 | 3,000 ms | BA BƯỚC in bold light text, navy background, three ascending coral bars on the right |
| F3 | 4,800 ms | KẾT THÚC in bold light text, brick-red background, turquoise square outline and central block on the right |

Each frame has its own JPEG hash and one strict request. Compare the change in
title, background and shape among those three samples. The stills support no
claim about continuous animation, movement direction, easing, exact font or
cuts between samples. A color in the generated content is approximate.

The single synthesis must retain the validated frame references, keep the
manager's request for a 6-second 640 × 360 MP4 and straight cuts separate from
observations, and avoid unsupported mandatory movement, font or frame rate.
The draft has a null estimate and explicit confirmation applies the edited
3.25 hours. A later read must show one flat Task, no assignments, and safe
upload, proposal and confirmation replay.

The initial website-oriented frame-capacity check reports one available slot
at 6,000 TPM. Only the isolated rehearsal expands the pinned media selection
to three. The provider dispatch path rechecks the unchanged quota before
each call and is paced by at least 61 seconds. A failed or unavailable
dispatch ends the rehearsal. Fewer than F1, F2, F3 and a synthesis do not
pass the criterion. Expected reservations are three × 4,608 plus 5,120,
totaling 18,944. This fixture spends zero API dollars. A future live
rehearsal requires separate Owner authority and a reviewed live egress gate.
