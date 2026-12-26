# Codex task — LW-CAR-0182 "you missed the winter arc" (style S3, winter test)

First read `carousels/RUN-WINTER-TEST.md` (how this run works). Exact copy: `carousels/LW-CAR-0182/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 12 slides: 10 need a generated figure, 2 are built completely by the script. The look: a black winter night with falling snow, the white line-drawn shirtless figure in front of it, white text, coral marker strip behind the lower part of the words. The script builds the snow and all text; the image tool draws only the figure.

## Figures
- Shirtless male mannequin in charcoal shorts, white with fine grey linework, faceless.
- Coloured muscles: only where the table says.
- Mid-grey equipment that stays visible on black, no brands or readable text. Transparent or flat #0D0E12 background, no snow in the generated image.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0182` builds slides 6, 12. Do not generate these.
2. For each of the slides 1, 2, 3, 4, 5, 7, 8, 9, 10, 11: send the **full, unshortened** text of `carousels/LW-CAR-0182/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0182 <slide number> <path of the generated image>` adds the logo, headline, marker and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0182` makes `LW-CAR-0182-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-WINTER-TEST.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `you missed the` / `winter arc` (marker) / `(start now. here’s the plan)` | rear three-quarter view, full body, standing alone in ankle-deep snow with a plain gym bag in one hand, looking over the shoulder; back muscles filled #F26445 |
| 2 | step | `relax.` `it’s not too late` (marker) / `winter isn’t over. this is all you need.` | standing calmly in ankle-deep snow, hands on the hips, looking forward, front view |
| 3 | step | `week 1` `just show up` (marker) / `3 workouts. they don’t have to be good.` | walking forward with a plain gym bag on one shoulder, front three-quarter view |
| 4 | step | `week 2` `add water and steps` (marker) / `a big bottle and a daily walk. that’s the homework.` | walking through ankle-deep snow with a large plain water bottle in one hand, side view |
| 5 | step | `week 3` `fix your sleep` (marker) / `same bedtime. the phone sleeps in another room.` | sleeping on the side in a simple bed under a plain blanket, one muscular arm on top, side view |
| 6 | harda slide | `halfway there` / `don’t trust` / `your memory.` / `harda logs every set, so you can see it working.` | — (script, phone strip) |
| 7 | step | `week 4` `eat like you train` (marker) / `protein in every meal. nothing fancy.` | holding a plate with chicken and eggs in natural colours, front view, from the waist up |
| 8 | step | `week 5` `add a little weight` (marker) / `one more rep, or a slightly heavier dumbbell.` | standing, curling one big dumbbell with full focus, front three-quarter view; biceps filled #F26445 |
| 9 | step | `week 6` `you’ll want to quit` (marker) / `everyone does. go anyway, do half.` | seated on a flat bench, elbows on the knees, head down, a barbell on the rack behind, front view |
| 10 | step | `week 8` `beat your week 1` (marker) / `open your log. look how light it was.` | barbell back squat at the bottom with big plates, front three-quarter view; quads filled #F26445 |
| 11 | step | `march` `take the photo` (marker) / `same mirror, same light. who is that?` | front double biceps pose, from the thighs up; biceps, shoulders and chest filled #F26445 |
| 12 | ending | `every good arc starts on a random tuesday.` / `log your first workout in harda tonight.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-12.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0182-phone.zip`.
