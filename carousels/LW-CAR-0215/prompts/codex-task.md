# Codex task — LW-CAR-0215 "you’re building your push day wrong" (style S2)

First read `carousels/RUN-NEW-FORMATS.md` (how this run works). Exact copy: `carousels/LW-CAR-0215/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 10 slides, 7 generated figures. The script sets every word, badge, line and small body map.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0215` builds slides 5, 9, 10.
2. One figure per slide, slides 1, 2, 3, 4, 6, 7, 8: generate `carousels/LW-CAR-0215/prompts/slide-NN.txt` (full text, both reference images attached), then `python3 tools/s2_slides.py place LW-CAR-0215 NN raw.png`.
4. `python3 tools/s2_slides.py pack LW-CAR-0215`, then commit and push (rules in the run file). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `your push day` / `is built wrong` (marker) / `(6 mistakes, 1 fixed workout)` | front view, full body, seated on a flat bench under a loaded barbell, both palms up, confused; chest filled #F26445 |
| 2 | item | `mistake 1` `four chest presses` (marker) / `one incline, one flat. the rest is the same thing again.` | incline dumbbell press on a low bench, front three-quarter view; upper chest filled #F26445 |
| 3 | item | `mistake 2` `front raises` (marker) / `your front delts already worked on every press.` | standing, dumbbells raised in front, side view; front delts filled #F26445 |
| 4 | item | `mistake 3` `no lateral raises` (marker) / `the one move that makes you look wider. skipped.` | standing at a low cable, one arm raised to the side, front view; side delts filled #F26445 |
| 5 | **harda slide** | `three more` 👀 / `what did you do` / `last push day?` (marker) / `if you have to think, log it in harda.` | — (script, phone strip) |
| 6 | item | `mistake 4` `only pushdowns` (marker) / `add one overhead move. your long head is waiting.` | facing away from a cable, rope behind the head, side view; triceps filled #F26445 |
| 7 | item | `mistake 5` `40 seconds of rest` (marker) / `two or three minutes on the big presses. scroll less.` | seated on a bench between sets, a towel over the shoulder, breathing, front view |
| 8 | item | `mistake 6` `same weight since may` (marker) / `add a rep. then add weight. in that order.` | sliding a small plate onto a barbell in a rack, side view |
| 9 | list | `the fixed` `push day` (marker) / `five exercises. save this slide.` / `incline press` `3 × 6–10` / `pec deck` `3 × 8–12` / `lateral raise` `3 × 10–15` / `overhead extension` `3 × 8–12` / `rope pushdown` `2 × 10–15` | — (script) |
| 10 | ending | `now you know. next push day, prove it.` (marker: `prove it.`) / `log the fixed version in harda and beat it next week.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-10.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json`, `LW-CAR-0215-phone.zip`.
