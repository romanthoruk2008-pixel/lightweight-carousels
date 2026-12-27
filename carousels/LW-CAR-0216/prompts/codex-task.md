# Codex task — LW-CAR-0216 "7 exercise swaps worth making" (style S2)

First read `carousels/RUN-NEW-FORMATS.md` (how this run works). Exact copy: `carousels/LW-CAR-0216/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 10 slides, 15 generated figures. The script sets every word, badge, line and small body map.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0216` builds slides 6, 10.
2. One figure per slide, slides 1: generate `carousels/LW-CAR-0216/prompts/slide-NN.txt` (full text, both reference images attached), then `python3 tools/s2_slides.py place LW-CAR-0216 NN raw.png`.
3. **Two figures per slide**, slides 2, 3, 4, 5, 7, 8, 9: generate `slide-NN-a.txt` and `slide-NN-b.txt` as two separate images, then
   `python3 tools/s2_slides.py place LW-CAR-0216 NN raw-a.png a` and `python3 tools/s2_slides.py place LW-CAR-0216 NN raw-b.png b`. The slide is saved after the second one.
4. `python3 tools/s2_slides.py pack LW-CAR-0216`, then commit and push (rules in the run file). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `7 exercise swaps` / `worth making` (marker) / `(same effort, better exercise)` | front view from the waist up, holding a light dumbbell away in one hand and a big dumbbell close in the other; no coloured muscles |
| 2 | swap | `swap 1 / 7` / `save your back` (marker) / `your lower back stops being the limit.` / no: `barbell row` / yes: `chest-supported row` | **a:** bent over, barbell pulled to the stomach, side view **b:** lying chest-down on a T-bar row machine pad, handles pulled up, side view |
| 3 | swap | `swap 2 / 7` / `stretch your hams` (marker) / `hips bent, hamstrings long.` / no: `lying leg curl` / yes: `seated leg curl` | **a:** lying leg curl machine, heels near the glutes, side view **b:** seated leg curl machine, heels pulled under the seat, side view |
| 4 | swap | `swap 3 / 7` / `get wider` (marker) / `front delts get enough from presses.` / no: `front raise` / yes: `lateral raise` | **a:** standing, dumbbells raised in front, side view **b:** standing dumbbell lateral raise, front view |
| 5 | swap | `swap 4 / 7` / `load the long head` (marker) / `a real stretch instead of a swing.` / no: `dumbbell kickback` / yes: `overhead cable extension` | **a:** one knee and hand on a bench, one arm extended back with a dumbbell, side view **b:** facing away from a cable, rope behind the head, elbows forward, side view |
| 6 | **harda slide** | `three more swaps` 👀 / `still doing` / `the old ones?` (marker) / `check your log in harda.` | — (script, phone strip) |
| 7 | swap | `swap 5 / 7` / `feel your biceps` (marker) / `heavy at the bottom, where it counts.` / no: `band curl` / yes: `incline dumbbell curl` | **a:** standing on a resistance band, curling it, side view **b:** seated on an incline bench, arms hanging back with dumbbells, side view |
| 8 | swap | `swap 6 / 7` / `train abs like abs` (marker) / `now you can add weight.` / no: `100 crunches` / yes: `cable crunch` | **a:** crunch on a mat, hands behind the head, side view **b:** kneeling at a high cable, rope behind the head, crunching down, side view |
| 9 | swap | `swap 7 / 7` / `let legs quit first` (marker) / `not your arms.` / no: `goblet squat` / yes: `hack squat` | **a:** deep squat holding one dumbbell at the chest, side view **b:** on a hack squat machine at the bottom, side view |
| 10 | ending | `swap one this week. see what happens.` (marker: `swap one this week.`) / `harda shows if your numbers go up.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-10.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json`, `LW-CAR-0216-phone.zip`.
