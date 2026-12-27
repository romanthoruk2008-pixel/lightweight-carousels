# Codex task — LW-CAR-0208 "build your perfect pull day" (style S2)

First read `carousels/RUN-NEW-FORMATS.md` (how this run works). Exact copy: `carousels/LW-CAR-0208/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 9 slides, 11 generated figures. The script sets every word, badge, line and small body map.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0208` builds slides 2, 6, 9.
2. One figure per slide, slides 1: generate `carousels/LW-CAR-0208/prompts/slide-NN.txt` (full text, both reference images attached), then `python3 tools/s2_slides.py place LW-CAR-0208 NN raw.png`.
3. **Two figures per slide**, slides 3, 4, 5, 7, 8: generate `slide-NN-a.txt` and `slide-NN-b.txt` as two separate images, then
   `python3 tools/s2_slides.py place LW-CAR-0208 NN raw-a.png a` and `python3 tools/s2_slides.py place LW-CAR-0208 NN raw-b.png b`. The slide is saved after the second one.
4. `python3 tools/s2_slides.py pack LW-CAR-0208`, then commit and push (rules in the run file). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `build your perfect` / `pull day` (marker) / `(pick 1 on every slide)` | rear view, full body, pull-up with the chin over the bar; back, rear delts and biceps filled #F26445 |
| 2 | list | `5 jobs,` `1 workout` (marker) / `pick one exercise for each. walk out with a wide back.` / `lats` `makes you wide` / `upper back` `makes you thick` / `rear delts` `the forgotten part` / `biceps` `you were waiting for this` / `arm thickness` `brachialis and forearms` | — (script) |
| 3 | pick | `1 / 5 · pick 1` / `lats` (marker) / `3 sets × 8–12 reps` / A: `lat pulldown` / B: `single-arm cable pulldown` | **a:** seated at a lat pulldown machine, bar at the upper chest, rear three-quarter view **b:** half-kneeling next to a high cable, one handle pulled down to the ribs, side view |
| 4 | pick | `2 / 5 · pick 1` / `upper back` (marker) / `3 sets × 8–12 reps` / A: `chest-supported row` / B: `wide-grip cable row` | **a:** lying chest-down on a T-bar row machine pad, handles pulled up, side view **b:** seated at a cable row, wide bar at the chest, elbows out, rear three-quarter view |
| 5 | pick | `3 / 5 · pick 1` / `rear delts` (marker) / `3 sets × 12–15 reps` / A: `reverse pec deck` / B: `face pull` | **a:** seated backwards in a pec deck machine, arms opened wide, rear three-quarter view **b:** standing at a high cable, rope pulled to the face with elbows high, side view |
| 6 | **harda slide** | `now the fun part` 👀 / `same weight` / `as last week?` (marker) / `harda has the answer.` | — (script, phone strip) |
| 7 | pick | `4 / 5 · pick 1` / `biceps` (marker) / `3 sets × 8–12 reps` / A: `incline dumbbell curl` / B: `cable curl` | **a:** seated on an incline bench, arms hanging back with dumbbells, side view **b:** standing at a low cable, straight bar at chest height, side view |
| 8 | pick | `5 / 5 · pick 1` / `arm thickness` (marker) / `2 sets × 10–15 reps` / A: `hammer curl` / B: `reverse curl` | **a:** standing hammer curl with two dumbbells, front three-quarter view **b:** standing, overhand grip on an EZ bar, elbows bent, front three-quarter view |
| 9 | ending | `back and biceps, one log. pull more next week.` (marker: `pull more next week.`) / `harda tracks every set and shows if your back keeps up.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-09.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json`, `LW-CAR-0208-phone.zip`.
