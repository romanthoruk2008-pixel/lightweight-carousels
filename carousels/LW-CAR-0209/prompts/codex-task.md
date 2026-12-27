# Codex task — LW-CAR-0209 "the only back & biceps day you need" (style S2)

First read `carousels/RUN-NEW-FORMATS.md` (how this run works). Exact copy: `carousels/LW-CAR-0209/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 10 slides, 13 generated figures. The script sets every word, badge, line and small body map.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0209` builds slides 2, 6, 10.
2. One figure per slide, slides 1: generate `carousels/LW-CAR-0209/prompts/slide-NN.txt` (full text, both reference images attached), then `python3 tools/s2_slides.py place LW-CAR-0209 NN raw.png`.
3. **Two figures per slide**, slides 3, 4, 5, 7, 8, 9: generate `slide-NN-a.txt` and `slide-NN-b.txt` as two separate images, then
   `python3 tools/s2_slides.py place LW-CAR-0209 NN raw-a.png a` and `python3 tools/s2_slides.py place LW-CAR-0209 NN raw-b.png b`. The slide is saved after the second one.
4. `python3 tools/s2_slides.py pack LW-CAR-0209`, then commit and push (rules in the run file). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `back & biceps` / `workout` (marker) / `(6 jobs, pick 1 for each)` | rear view from the waist up, both arms flexed in a double biceps pose; whole back and biceps filled #F26445 |
| 2 | list | `6 jobs,` `1 workout` (marker) / `four for your back, two for your biceps.` / `lats, pulling down` `width` / `lats, pulling back` `the lower part` / `upper back` `thickness` / `traps` `no more neck` / `biceps, stretched` `arms behind you` / `biceps, squeezed` `arms in front` | — (script) |
| 3 | pick | `1 / 6 · pick 1` / `lats, down` (marker) / `3 sets × 6–10 reps` / A: `weighted pull-up` / B: `neutral-grip pulldown` | **a:** pull-up with a weight plate hanging from a belt, rear view **b:** seated at a lat pulldown machine, neutral-grip bar at the chest, side view |
| 4 | pick | `2 / 6 · pick 1` / `lats, back` (marker) / `3 sets × 8–12 reps` / A: `single-arm cable row` / B: `single-arm dumbbell row` | **a:** seated at a cable row, one handle pulled to the hip, side view **b:** one knee and hand on a flat bench, dumbbell pulled to the hip, side view |
| 5 | pick | `3 / 6 · pick 1` / `upper back` (marker) / `3 sets × 8–12 reps` / A: `chest-supported dumbbell row` / B: `row machine` | **a:** lying chest-down on an incline bench, rowing two dumbbells with elbows out, side view **b:** seated in a row machine with the chest on the pad, elbows back, rear three-quarter view |
| 6 | **harda slide** | `back: done` 👀 / `biceps` / `are next.` (marker) / `log the rows in harda while you rest.` | — (script, phone strip) |
| 7 | pick | `4 / 6 · pick 1` / `traps` (marker) / `2 sets × 10–15 reps` / A: `dumbbell shrug` / B: `trap bar shrug` | **a:** standing, heavy dumbbells at the sides, shoulders shrugged high, front view **b:** standing inside a hexagonal trap bar, shoulders shrugged high, front three-quarter view |
| 8 | pick | `5 / 6 · pick 1` / `biceps, stretched` (marker) / `3 sets × 8–12 reps` / A: `bayesian cable curl` / B: `incline dumbbell curl` | **a:** facing away from a low cable, one arm behind the body, curling a handle, side view **b:** seated on an incline bench, arms hanging back with dumbbells, front three-quarter view |
| 9 | pick | `6 / 6 · pick 1` / `biceps, squeezed` (marker) / `2 sets × 10–15 reps` / A: `preacher curl` / B: `spider curl` | **a:** seated at a preacher bench, curling an EZ bar, side view **b:** lying chest-down on an incline bench, arms hanging, curling two dumbbells, side view |
| 10 | ending | `six jobs, one log. repeat in a week.` (marker: `repeat in a week.`) / `harda tracks every set, so you know what to beat.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-10.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json`, `LW-CAR-0209-phone.zip`.
