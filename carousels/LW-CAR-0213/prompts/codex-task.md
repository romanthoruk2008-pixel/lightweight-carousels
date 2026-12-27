# Codex task — LW-CAR-0213 "5 s-tier exercises i started too late" (style S2)

First read `carousels/RUN-NEW-FORMATS.md` (how this run works). Exact copy: `carousels/LW-CAR-0213/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 8 slides, 6 generated figures. The script sets every word, badge, line and small body map.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0213` builds slides 4, 8.
2. One figure per slide, slides 1, 2, 3, 5, 6, 7: generate `carousels/LW-CAR-0213/prompts/slide-NN.txt` (full text, both reference images attached), then `python3 tools/s2_slides.py place LW-CAR-0213 NN raw.png`.
4. `python3 tools/s2_slides.py pack LW-CAR-0213`, then commit and push (rules in the run file). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `5 s-tier exercises` / `i started too late` (marker) / `(don’t wait like i did)` | front three-quarter view from the waist up, one hand on the forehead, regretful pose, muscular; shoulders and chest filled #F26445 |
| 2 | item | `#5` `cable raise from behind` (marker) / `side delts, stretched. dumbbells can’t do this.` | standing sideways to a low cable, cable running behind the body, outer arm raised to the side, front view; side delts filled #F26445 |
| 3 | item | `#4` `pendulum squat` (marker) / `deep, smooth, and your lower back stays out of it.` | on a pendulum squat machine at the bottom, side view; quads filled #F26445 |
| 4 | **harda slide** | `the top 3 are next` 👀 / `how many` / `have you tried?` (marker) / `add one to your next workout in harda.` | — (script, phone strip) |
| 5 | item | `#3` `cross-cable pushdown` (marker) / `two cables, no attachment, elbows feel great.` | standing between two high cables, arms crossed at the top and pushed down to the sides, front view; triceps filled #F26445 |
| 6 | item | `#2` `one-arm lat pulldown` (marker) / `a long stretch, one side at a time. finally felt my lats.` | half-kneeling next to a high cable, one handle pulled down to the ribs, rear three-quarter view; lats filled #F26445 |
| 7 | item | `#1` `45° back extension` (marker) / `round your upper back, hips into the pad. glutes on fire.` | on a 45-degree back extension bench, torso lowered, upper back slightly rounded, side view; glutes filled #F26445 as an overlay on the shorts |
| 8 | ending | `try one this week. log it. thank us later.` (marker: `log it.`) / `harda tracks every set, so you see if it works for you.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-08.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json`, `LW-CAR-0213-phone.zip`.
