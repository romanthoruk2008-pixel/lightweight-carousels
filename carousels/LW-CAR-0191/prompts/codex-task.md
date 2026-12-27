# Codex task — LW-CAR-0191 "start these in the new year" (style S3, winter)

First read `carousels/RUN-WINTER-2.md` (how this run works). Exact copy: `carousels/LW-CAR-0191/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 11 slides: 9 need a generated figure, 2 are built completely by the script. The look: a black winter night with falling snow, the white line-drawn shirtless figure in front of it, white text, coral marker strip behind the lower part of the words. The script builds the snow and all text; the image tool draws only the figure.

## Figures
- Shirtless male mannequin in charcoal shorts, white with fine grey linework, faceless.
- Coloured muscles: only where the table says.
- Mid-grey equipment that stays visible on black, no brands or readable text. Transparent or flat #0D0E12 background, no snow in the generated image.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0191` builds slides 7, 11. Do not generate these.
2. For each of the slides 1, 2, 3, 4, 5, 6, 8, 9, 10: send the **full, unshortened** text of `carousels/LW-CAR-0191/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0191 <slide number> <path of the generated image>` adds the logo, headline, marker and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0191` makes `LW-CAR-0191-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-WINTER-2.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `start these` / `in the new year` (marker) / `(small things, big year)` | full body, side view, one foot forward in a strong starting-line stance, fists closed, ankle-deep snow; quads and calves filled #F26445 |
| 2 | step | `start:` `3 days a week` (marker) / `pick the days now. put them in your phone.` | standing, typing on a plain phone (screen not visible), front view |
| 3 | step | `start:` `one simple plan` (marker) / `one page. stop looking for the perfect one.` | holding a plain clipboard and pen, standing next to a barbell rack, front view |
| 4 | step | `start:` `lighter than you want` (marker) / `good form now, heavy later.` | standing dumbbell curl with small dumbbells, upright and controlled, front view; biceps filled #F26445 |
| 5 | step | `start:` `real meals` (marker) / `your evening workout will notice.` | holding a plate with chicken, rice and vegetables in natural colours, front view, from the waist up |
| 6 | step | `start:` `a walk a day` (marker) / `bad day? walk. good day? walk.` | walking through ankle-deep snow, side view |
| 7 | harda slide | `the big one` / `start keeping` / `score.` / `harda logs every set and every workout.` | — (script, phone strip) |
| 8 | step | `start:` `going to bed` (marker) / `the next episode isn’t going anywhere.` | sleeping on the side in a simple bed under a plain blanket, side view |
| 9 | step | `start:` `with a friend` (marker) / `harder to skip when someone’s waiting.` | two figures fist bumping, front view |
| 10 | step | `start:` `before you’re ready` (marker) / `nobody feels ready. go anyway.` | stepping forward with a plain gym bag in one hand, looking straight ahead, front view |
| 11 | ending | `start small. start now. write it down.` / `log your first workout in harda today.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-11.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0191-phone.zip`.
