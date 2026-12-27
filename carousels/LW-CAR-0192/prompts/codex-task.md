# Codex task — LW-CAR-0192 "your first month in the gym" (style S3, winter)

First read `carousels/RUN-WINTER-2.md` (how this run works). Exact copy: `carousels/LW-CAR-0192/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 11 slides: 9 need a generated figure, 2 are built completely by the script. The look: a black winter night with falling snow, the white line-drawn shirtless figure in front of it, white text, coral marker strip behind the lower part of the words. The script builds the snow and all text; the image tool draws only the figure.

## Figures
- Shirtless male mannequin in charcoal shorts, white with fine grey linework, faceless.
- Coloured muscles: only where the table says.
- Mid-grey equipment that stays visible on black, no brands or readable text. Transparent or flat #0D0E12 background, no snow in the generated image.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0192` builds slides 7, 11. Do not generate these.
2. For each of the slides 1, 2, 3, 4, 5, 6, 8, 9, 10: send the **full, unshortened** text of `carousels/LW-CAR-0192/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0192 <slide number> <path of the generated image>` adds the logo, headline, marker and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0192` makes `LW-CAR-0192-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-WINTER-2.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `your first month` / `in the gym` (marker) / `(what really happens)` | rear view, full body, standing with a plain gym bag in one hand in front of a big barbell rack; back filled #F26445 |
| 2 | step | `day 1` `everything is new` (marker) / `you’ll feel lost. everyone did.` | standing between a cable tower and a bench, scratching the back of the head, front view |
| 3 | step | `day 2` `stairs hurt` (marker) / `congratulations, your legs exist.` | walking down a short staircase stiffly, holding the rail, front view; quads filled #F26445 |
| 4 | step | `day 5` `nobody’s watching` (marker) / `they’re counting their own reps.` | dumbbell shoulder press on a bench while a second figure behind trains with the back turned, front view |
| 5 | step | `day 9` `you know 3 machines` (marker) / `that’s already a workout.` | seated at a lat pulldown machine, bar at the upper chest, front three-quarter view |
| 6 | step | `day 14` `you almost skipped` (marker) / `you went anyway. that’s the big day.` | walking through ankle-deep snow with a gym bag, head down, side view |
| 7 | harda slide | `it’s working` / `you just can’t` / `see it yet.` / `harda can: more reps, more weight.` | — (script, phone strip) |
| 8 | step | `day 18` `it feels light` (marker) / `add a little. that’s the whole game.` | sliding a small plate onto a barbell in a rack, side view |
| 9 | step | `day 23` `somebody nods at you` (marker) / `you’re one of them now.` | two figures nodding to each other, one holding a dumbbell, front view |
| 10 | step | `day 30` `it’s just what you do` (marker) / `bag, shoes, go. no speech needed.` | walking confidently toward the viewer with a gym bag on the shoulder, front view |
| 11 | ending | `day 1 is the heaviest. go lift it.` / `harda tracks every workout from day 1.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-11.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0192-phone.zip`.
