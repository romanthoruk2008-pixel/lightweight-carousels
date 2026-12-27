# Codex task — LW-CAR-0207 "build your perfect push day" (style S2)

First read `carousels/RUN-NEW-FORMATS.md` (how this run works). Exact copy: `carousels/LW-CAR-0207/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 9 slides, 11 generated figures. The script sets every word, badge, line and small body map.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0207` builds slides 2, 6, 9.
2. One figure per slide, slides 1: generate `carousels/LW-CAR-0207/prompts/slide-NN.txt` (full text, both reference images attached), then `python3 tools/s2_slides.py place LW-CAR-0207 NN raw.png`.
3. **Two figures per slide**, slides 3, 4, 5, 7, 8: generate `slide-NN-a.txt` and `slide-NN-b.txt` as two separate images, then
   `python3 tools/s2_slides.py place LW-CAR-0207 NN raw-a.png a` and `python3 tools/s2_slides.py place LW-CAR-0207 NN raw-b.png b`. The slide is saved after the second one.
4. `python3 tools/s2_slides.py pack LW-CAR-0207`, then commit and push (rules in the run file). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `build your perfect` / `push day` (marker) / `(pick 1 on every slide)` | front view from the waist up, arms pressing two dumbbells overhead; chest, shoulders and triceps filled #F26445 |
| 2 | list | `5 jobs,` `1 workout` (marker) / `you don’t need four chest presses. you need these.` / `upper chest` `fills the t-shirt` / `chest` `the big part` / `side delts` `makes you look wide` / `triceps, stretched` `the long head` / `triceps, squeezed` `the finish` | — (script) |
| 3 | pick | `1 / 5 · pick 1` / `upper chest` (marker) / `3 sets × 6–10 reps` / A: `low-incline dumbbell press` / B: `incline smith press` | **a:** lying on a low incline bench, two dumbbells at chest level, side view **b:** incline press in a smith machine, bar at the upper chest, side view |
| 4 | pick | `2 / 5 · pick 1` / `chest` (marker) / `3 sets × 8–12 reps` / A: `chest press machine` / B: `pec deck` | **a:** seated in a chest press machine, handles at chest height, side view **b:** seated in a pec deck machine, arms halfway together, front three-quarter view |
| 5 | pick | `3 / 5 · pick 1` / `side delts` (marker) / `3 sets × 10–15 reps` / A: `cable lateral raise` / B: `machine lateral raise` | **a:** standing sideways to a low cable, outer arm raised to the side, front view **b:** seated in a lateral raise machine, elbows on the pads, arms raised, front view |
| 6 | **harda slide** | `almost done` 👀 / `write it down` / `while you rest.` (marker) / `harda logs a set in seconds.` | — (script, phone strip) |
| 7 | pick | `4 / 5 · pick 1` / `triceps, stretched` (marker) / `3 sets × 8–12 reps` / A: `overhead cable extension` / B: `skull crusher` | **a:** facing away from a cable, rope behind the head, elbows forward, side view **b:** lying on a flat bench, EZ bar lowered behind the head, side view |
| 8 | pick | `5 / 5 · pick 1` / `triceps, squeezed` (marker) / `3 sets × 10–15 reps` / A: `rope pushdown` / B: `machine dips` | **a:** standing at a high cable, rope ends spread next to the thighs, side view **b:** seated in a dip machine, handles pushed down, side view |
| 9 | ending | `push day sorted. one more rep next time.` (marker: `one more rep`) / `harda shows what you did last week.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-09.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json`, `LW-CAR-0207-phone.zip`.
