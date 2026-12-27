# Codex task — LW-CAR-0193 "one year from now you’ll be glad" (style S3, winter)

First read `carousels/RUN-WINTER-2.md` (how this run works). Exact copy: `carousels/LW-CAR-0193/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 11 slides: 9 need a generated figure, 2 are built completely by the script. The look: a black winter night with falling snow, the white line-drawn shirtless figure in front of it, white text, coral marker strip behind the lower part of the words. The script builds the snow and all text; the image tool draws only the figure.

## Figures
- Shirtless male mannequin in charcoal shorts, white with fine grey linework, faceless.
- Coloured muscles: only where the table says.
- Mid-grey equipment that stays visible on black, no brands or readable text. Transparent or flat #0D0E12 background, no snow in the generated image.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0193` builds slides 7, 11. Do not generate these.
2. For each of the slides 1, 2, 3, 4, 5, 6, 8, 9, 10: send the **full, unshortened** text of `carousels/LW-CAR-0193/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0193 <slide number> <path of the generated image>` adds the logo, headline, marker and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0193` makes `LW-CAR-0193-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-WINTER-2.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `one year from now` / `you’ll be glad` (marker) / `(you started today)` | front double biceps pose from the thighs up, chin up; biceps, shoulders, chest and abs filled #F26445 |
| 2 | step | `january` `you show up` (marker) / `that’s the whole job.` | walking through ankle-deep snow with a gym bag on the shoulder, side view |
| 3 | step | `february` `the crowd is gone` (marker) / `you’re not.` | barbell back squat at the bottom, front three-quarter view; quads filled #F26445 |
| 4 | step | `march` `the bar feels lighter` (marker) / `it isn’t. you’re stronger.` | flat bench press, bar locked out, front three-quarter view; chest filled #F26445 |
| 5 | step | `april` `the first compliment` (marker) / `you say it’s nothing. it’s not nothing.` | one figure points at the arm of a second figure who scratches the back of the head, front view |
| 6 | step | `june` `t-shirts fit better` (marker) / `shoulders: loading.` | standing dumbbell lateral raise, front view; side delts filled #F26445 |
| 7 | harda slide | `halfway there` / `remember` / `january?` / `harda does. every workout is still there.` | — (script, phone strip) |
| 8 | step | `august` `you miss a week` (marker) / `then you come back. that’s the skill.` | seated on a bench, tying a training shoe, front view |
| 9 | step | `october` `a new personal best` (marker) / `you tell everyone. as you should.` | barbell deadlift at the top with big plates, front view; traps and quads filled #F26445 |
| 10 | step | `december` `same you, new photo` (marker) / `a year passed anyway. you used it.` | relaxed standing pose, hands on the hips, very muscular, front view; shoulders, chest and abs filled #F26445 |
| 11 | ending | `the year will pass anyway. make it count.` / `log your workouts in harda and look back in december.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-11.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0193-phone.zip`.
