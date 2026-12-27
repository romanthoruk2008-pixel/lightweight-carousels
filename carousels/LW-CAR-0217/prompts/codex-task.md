# Codex task — LW-CAR-0217 "best push exercises gym or home" (style S2)

First read `carousels/RUN-NEW-FORMATS.md` (how this run works). Exact copy: `carousels/LW-CAR-0217/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 9 slides, 13 generated figures. The script sets every word, badge, line and small body map.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0217` builds slides 5, 9.
2. One figure per slide, slides 1: generate `carousels/LW-CAR-0217/prompts/slide-NN.txt` (full text, both reference images attached), then `python3 tools/s2_slides.py place LW-CAR-0217 NN raw.png`.
3. **Two figures per slide**, slides 2, 3, 4, 6, 7, 8: generate `slide-NN-a.txt` and `slide-NN-b.txt` as two separate images, then
   `python3 tools/s2_slides.py place LW-CAR-0217 NN raw-a.png a` and `python3 tools/s2_slides.py place LW-CAR-0217 NN raw-b.png b`. The slide is saved after the second one.
4. `python3 tools/s2_slides.py pack LW-CAR-0217`, then commit and push (rules in the run file). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `best push exercises` / `gym or home` (marker) / `(every muscle, two options)` | front three-quarter view, full body, at the top of a push-up; chest, shoulders and triceps filled #F26445 |
| 2 | pick | `1 / 6 · push muscles` / `upper chest` (marker) / `3 sets, stop 1–2 reps before failure` / gym: `low-incline dumbbell press` / home: `feet-up push-up` | **a:** lying on a low incline bench, two dumbbells at chest level, side view **b:** push-up with the feet on a plain chair, side view |
| 3 | pick | `2 / 6 · push muscles` / `chest` (marker) / `3 sets, stop 1–2 reps before failure` / gym: `pec deck` / home: `deficit push-up` | **a:** seated in a pec deck machine, arms halfway together, front three-quarter view **b:** push-up with hands on two low blocks, chest between them, side view |
| 4 | pick | `3 / 6 · push muscles` / `front delts` (marker) / `3 sets, stop 1–2 reps before failure` / gym: `shoulder press machine` / home: `pike push-up` | **a:** seated in a shoulder press machine, handles halfway up, front three-quarter view **b:** hips high, head lowered between the hands, side view |
| 5 | **harda slide** | `three more to go` 👀 / `gym or home,` / `it still counts.` (marker) / `harda logs both.` | — (script, phone strip) |
| 6 | pick | `4 / 6 · push muscles` / `side delts` (marker) / `3 sets, stop 1–2 reps before failure` / gym: `cable lateral raise` / home: `band lateral raise` | **a:** standing sideways to a low cable, outer arm raised to the side, front view **b:** standing on a resistance band, arms out to the sides, front view |
| 7 | pick | `5 / 6 · push muscles` / `triceps, stretched` (marker) / `3 sets, stop 1–2 reps before failure` / gym: `overhead cable extension` / home: `overhead band extension` | **a:** facing away from a cable, rope behind the head, side view **b:** standing on a long band, hands behind the head, elbows up, side view |
| 8 | pick | `6 / 6 · push muscles` / `triceps, squeezed` (marker) / `3 sets, stop 1–2 reps before failure` / gym: `rope pushdown` / home: `diamond push-up` | **a:** standing at a high cable, rope ends next to the thighs, side view **b:** push-up with hands together in a diamond shape, front three-quarter view |
| 9 | ending | `no gym today? you still have a push day.` (marker: `you still have a push day.`) / `log it in harda, wherever you train.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-09.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json`, `LW-CAR-0217-phone.zip`.
