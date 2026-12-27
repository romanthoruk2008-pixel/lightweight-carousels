# Codex task — LW-CAR-0186 "how your winter arc really went" (style S3, winter)

First read `carousels/RUN-WINTER-2.md` (how this run works). Exact copy: `carousels/LW-CAR-0186/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 12 slides: 10 need a generated figure, 2 are built completely by the script. The look: a black winter night with falling snow, the white line-drawn shirtless figure in front of it, white text, coral marker strip behind the lower part of the words. The script builds the snow and all text; the image tool draws only the figure.

## Figures
- Shirtless male mannequin in charcoal shorts, white with fine grey linework, faceless.
- Coloured muscles: only where the table says.
- Mid-grey equipment that stays visible on black, no brands or readable text. Transparent or flat #0D0E12 background, no snow in the generated image.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0186` builds slides 7, 12. Do not generate these.
2. For each of the slides 1, 2, 3, 4, 5, 6, 8, 9, 10, 11: send the **full, unshortened** text of `carousels/LW-CAR-0186/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0186 <slide number> <path of the generated image>` adds the logo, headline, marker and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0186` makes `LW-CAR-0186-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-WINTER-2.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `how your winter arc` / `really went` (marker) / `(be honest)` | full body, front view, lying face down in ankle-deep snow with one arm raised giving a thumbs up; no coloured muscles |
| 2 | step | `october 1` `locked in` (marker) / `5am alarm, huge bottle, nobody can reach you.` | standing in ankle-deep snow with clenched fists, intense posture, front view |
| 3 | step | `october 4` `told everyone` (marker) / `at work, in stories, in the family chat.` | talking to a second figure with open arms while the second figure looks away, front view |
| 4 | step | `october 12` `first missed day` (marker) / `it rained. your gym has a roof.` | lying on a plain sofa under a blanket, side view |
| 5 | step | `november 3` `still going` (marker) / `less talking, more lifting. funny how that works.` | barbell row, bent over, side view; back filled #F26445 |
| 6 | step | `november 26` `one big dinner` (marker) / `not a cheat meal. a cheat week.` | seated at a small table behind a big roast turkey in natural colours, fork in hand, front view |
| 7 | harda slide | `be honest` / `how many workouts` / `was it?` / `harda knows the real number.` | — (script, phone strip) |
| 8 | step | `december 10` `the quiet comeback` (marker) / `no post, no speech. you just went.` | walking through ankle-deep snow at night with a gym bag on the shoulder, side view |
| 9 | step | `december 25` `official rest day` (marker) / `two plates, zero guilt.` | sitting back in a plain armchair with both hands on the stomach, front view |
| 10 | step | `december 31` `the photo` (marker) / `not a movie transformation. but look at those shoulders.` | front double biceps pose, from the thighs up; shoulders and biceps filled #F26445 |
| 11 | step | `january 1` `locked in. again.` (marker) / `this time you know how.` | stepping forward into ankle-deep snow with a gym bag, looking straight ahead, front view |
| 12 | ending | `next winter, bring proof. start the log today.` / `harda tracks every set and every workout.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-12.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0186-phone.zip`.
