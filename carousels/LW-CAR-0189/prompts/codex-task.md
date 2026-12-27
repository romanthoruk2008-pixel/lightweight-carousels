# Codex task — LW-CAR-0189 "winter arc vs summer body" (style S3, winter)

First read `carousels/RUN-WINTER-2.md` (how this run works). Exact copy: `carousels/LW-CAR-0189/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 11 slides: 9 need a generated figure, 2 are built completely by the script. The look: a black winter night with falling snow, the white line-drawn shirtless figure in front of it, white text, coral marker strip behind the lower part of the words. The script builds the snow and all text; the image tool draws only the figure.

## Figures
- Shirtless male mannequin in charcoal shorts, white with fine grey linework, faceless.
- Coloured muscles: only where the table says.
- Mid-grey equipment that stays visible on black, no brands or readable text. Transparent or flat #0D0E12 background, no snow in the generated image.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0189` builds slides 6, 11. Do not generate these.
2. For each of the slides 1, 2, 3, 4, 5, 7, 8, 9, 10: send the **full, unshortened** text of `carousels/LW-CAR-0189/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0189 <slide number> <path of the generated image>` adds the logo, headline, marker and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0189` makes `LW-CAR-0189-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-WINTER-2.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `winter arc vs` / `summer body` (marker) / `(what you do now shows in june)` | front view from the thighs up, relaxed standing pose, arms slightly away from the body; shoulders, chest, abs and arms filled #F26445 |
| 2 | step | `now:` `lateral raises` (marker) / `june: every t-shirt fits better.` | standing, both arms out to the sides with dumbbells, front view; side delts filled #F26445 |
| 3 | step | `now:` `heavy rows` (marker) / `june: a back you can see from the front.` | lying chest-down on an incline bench, rowing two dumbbells, rear three-quarter view; back filled #F26445 |
| 4 | step | `now:` `incline press` (marker) / `june: the top shirt button gives up.` | lying on a low incline bench, pressing two dumbbells, front three-quarter view; chest filled #F26445 |
| 5 | step | `now:` `leg day in long pants` (marker) / `june: shorts, on purpose.` | barbell back squat at the bottom, side view; quads filled #F26445 |
| 6 | harda slide | `june is coming` / `which muscle` / `is behind?` / `harda shows you while there’s still time.` | — (script, phone strip) |
| 7 | step | `now:` `protein in every meal` (marker) / `june: the jacket goes, the muscle stays.` | holding a plate with chicken and eggs in natural colours, front view, from the waist up |
| 8 | step | `now:` `curls nobody sees` (marker) / `june: sleeves? what sleeves?` | standing barbell curl, front view; biceps filled #F26445 |
| 9 | step | `now:` `calves. yes, calves.` (marker) / `june: ankle socks, no fear.` | standing calf raise machine, up on the toes, rear three-quarter view; calves filled #F26445 |
| 10 | step | `now:` `writing down every set` (marker) / `june: proof, not luck.` | standing next to a loaded barbell on a rack, typing on a plain phone (screen not visible), front three-quarter view |
| 11 | ending | `june is built in january. start the log.` / `harda tracks every set and shows your muscle balance.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-11.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0189-phone.zip`.
