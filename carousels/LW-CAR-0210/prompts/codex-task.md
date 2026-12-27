# Codex task — LW-CAR-0210 "full body workout 3 days a week" (style S2)

First read `carousels/RUN-NEW-FORMATS.md` (how this run works). Exact copy: `carousels/LW-CAR-0210/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 10 slides, 13 generated figures. The script sets every word, badge, line and small body map.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0210` builds slides 2, 6, 10.
2. One figure per slide, slides 1: generate `carousels/LW-CAR-0210/prompts/slide-NN.txt` (full text, both reference images attached), then `python3 tools/s2_slides.py place LW-CAR-0210 NN raw.png`.
3. **Two figures per slide**, slides 3, 4, 5, 7, 8, 9: generate `slide-NN-a.txt` and `slide-NN-b.txt` as two separate images, then
   `python3 tools/s2_slides.py place LW-CAR-0210 NN raw-a.png a` and `python3 tools/s2_slides.py place LW-CAR-0210 NN raw-b.png b`. The slide is saved after the second one.
4. `python3 tools/s2_slides.py pack LW-CAR-0210`, then commit and push (rules in the run file). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `full body` / `workout` (marker) / `(3 days a week, pick 1 on every slide)` | full body, front view, standing with hands on the hips; chest, shoulders, arms, abs, quads and calves filled #F26445 |
| 2 | list | `6 exercises,` `whole body` (marker) / `do it three times a week. swap A and B every time.` / `quads` `heavy first` / `chest` `push` / `back` `pull` / `hamstrings` `don’t skip` / `shoulders` `the wide part` / `arms` `you earned it` | — (script) |
| 3 | pick | `1 / 6 · pick 1` / `quads` (marker) / `2–3 sets × 6–10 reps` / A: `leg press` / B: `back squat` | **a:** 45-degree leg press, knees deeply bent, side view **b:** barbell back squat at the bottom, side view |
| 4 | pick | `2 / 6 · pick 1` / `chest` (marker) / `2–3 sets × 6–10 reps` / A: `machine chest press` / B: `dumbbell bench press` | **a:** seated in a chest press machine, handles pushed out, side view **b:** lying on a flat bench, two dumbbells at chest level, side view |
| 5 | pick | `3 / 6 · pick 1` / `back` (marker) / `2–3 sets × 8–12 reps` / A: `lat pulldown` / B: `seated cable row` | **a:** seated at a lat pulldown machine, bar at the upper chest, rear three-quarter view **b:** seated at a cable row, V-handle at the stomach, side view |
| 6 | **harda slide** | `halfway there` 👀 / `three days` / `a week. that’s it.` (marker) / `harda shows how many you’ve done.` | — (script, phone strip) |
| 7 | pick | `4 / 6 · pick 1` / `hamstrings` (marker) / `2 sets × 8–12 reps` / A: `dumbbell rdl` / B: `lying leg curl` | **a:** dumbbells at mid-shin, hips pushed back, flat back, side view **b:** lying leg curl machine, heels near the glutes, side view |
| 8 | pick | `5 / 6 · pick 1` / `shoulders` (marker) / `2 sets × 10–15 reps` / A: `dumbbell lateral raise` / B: `shoulder press machine` | **a:** standing dumbbell lateral raise at shoulder height, front view **b:** seated in a shoulder press machine, handles overhead, front three-quarter view |
| 9 | pick | `6 / 6 · pick 1` / `arms` (marker) / `2 sets × 10–15 reps` / A: `cable curl` / B: `rope pushdown` | **a:** standing at a low cable, straight bar at chest height, side view **b:** standing at a high cable, rope ends next to the thighs, side view |
| 10 | ending | `three workouts a week. zero guessing.` (marker: `zero guessing.`) / `log each one in harda and swap A and B next time.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-10.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json`, `LW-CAR-0210-phone.zip`.
