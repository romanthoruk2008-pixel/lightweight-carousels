# Codex task — LW-CAR-0214 "weak back? let’s fix it" (style S2)

First read `carousels/RUN-NEW-FORMATS.md` (how this run works). Exact copy: `carousels/LW-CAR-0214/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 10 slides, 7 generated figures. The script sets every word, badge, line and small body map.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0214` builds slides 2, 6, 10.
2. One figure per slide, slides 1, 3, 4, 5, 7, 8, 9: generate `carousels/LW-CAR-0214/prompts/slide-NN.txt` (full text, both reference images attached), then `python3 tools/s2_slides.py place LW-CAR-0214 NN raw.png`.
4. `python3 tools/s2_slides.py pack LW-CAR-0214`, then commit and push (rules in the run file). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `weak back?` / `let’s fix it` (marker) / `(find your problem)` | rear view, full body, standing with one hand reaching to the middle of the back; whole back filled #F26445 |
| 2 | list | `your back is` `4 muscles` (marker) / `most people train one of them.` / `lats` `width` / `upper back` `thickness` / `rear delts` `the back of your shoulders` / `lower back` `holds it all together` | — (script) |
| 3 | item | `no width?` `lat pulldown` (marker) / `pull your elbows to your hips, not the bar to your chest.` | seated at a lat pulldown machine, bar at the upper chest, rear view; lats filled #F26445 |
| 4 | item | `no thickness?` `chest-supported row` (marker) / `chest on the pad, squeeze for a second.` | lying chest-down on a T-bar row machine pad, handles pulled up, side view; mid back filled #F26445 |
| 5 | item | `flat from the side?` `reverse pec deck` (marker) / `rear delts. two sets at the end of every back day.` | seated backwards in a pec deck machine, arms opened wide, rear view; rear delts filled #F26445 |
| 6 | **harda slide** | `three more fixes` 👀 / `what did your back` / `get this month?` (marker) / `harda’s muscle map shows it.` | — (script, phone strip) |
| 7 | item | `lower back quits first?` `back extension` (marker) / `start with bodyweight. add a little every week.` | on a 45-degree back extension bench, body in a straight line, side view; lower back filled #F26445 |
| 8 | item | `grip quits first?` `use straps` (marker) / `your back shouldn’t wait for your fingers.` | romanian deadlift position holding a barbell with lifting straps around the wrists, front three-quarter view; upper back filled #F26445 |
| 9 | item | `zero pull-ups?` `slow negatives` (marker) / `jump up, take five seconds down. repeat.` | lowering from the top of a pull-up bar, a plain box under the feet, rear three-quarter view; lats filled #F26445 |
| 10 | ending | `a strong back needs proof. log the rows.` (marker: `log the rows.`) / `harda tracks every set and shows if your back keeps up.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-10.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json`, `LW-CAR-0214-phone.zip`.
