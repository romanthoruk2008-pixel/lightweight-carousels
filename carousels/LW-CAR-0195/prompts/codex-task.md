# Codex task — LW-CAR-0195 "leave this in 2026" (style S3, winter)

First read `carousels/RUN-WINTER-2.md` (how this run works). Exact copy: `carousels/LW-CAR-0195/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 11 slides: 9 need a generated figure, 2 are built completely by the script. The look: a black winter night with falling snow, the white line-drawn shirtless figure in front of it, white text, coral marker strip behind the lower part of the words. The script builds the snow and all text; the image tool draws only the figure.

## Figures
- Shirtless male mannequin in charcoal shorts, white with fine grey linework, faceless.
- Coloured muscles: only where the table says.
- Mid-grey equipment that stays visible on black, no brands or readable text. Transparent or flat #0D0E12 background, no snow in the generated image.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0195` builds slides 7, 11. Do not generate these.
2. For each of the slides 1, 2, 3, 4, 5, 6, 8, 9, 10: send the **full, unshortened** text of `carousels/LW-CAR-0195/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0195 <slide number> <path of the generated image>` adds the logo, headline, marker and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0195` makes `LW-CAR-0195-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-WINTER-2.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `leave this` / `in 2026` (marker) / `(start the year lighter)` | full body, rear three-quarter view, dropping a heavy plain backpack on the ground and walking forward, ankle-deep snow; back filled #F26445 |
| 2 | step | `leave:` `“i’ll start monday”` (marker) / `start on a thursday. nothing bad happens.` | tearing a blank page off a plain wall calendar without text, front view |
| 3 | step | `leave:` `ego lifting` (marker) / `the floor heard it. your muscles didn’t.` | struggling with a far too heavy barbell curl, leaning back, side view |
| 4 | step | `leave:` `random workouts` (marker) / `a new one every day is not a plan.` | scratching the head, surrounded by a kettlebell, a band, a ball and a dumbbell on the ground, front view |
| 5 | step | `leave:` `skipping legs` (marker) / `long pants won’t hide it forever.` | barbell back squat at the bottom, side view; quads and glutes filled #F26445 (glutes as an overlay on the shorts) |
| 6 | step | `leave:` `all or nothing` (marker) / `twenty minutes counts.` | push-up at the bottom, side view; chest and triceps filled #F26445 |
| 7 | harda slide | `and this one` / `leave: guessing` / `your weights.` / `harda remembers them for you.` | — (script, phone strip) |
| 8 | step | `leave:` `workouts as punishment` (marker) / `you don’t have to earn dinner.` | seated at a small table with a plate of pasta in natural colours, relaxed, front view |
| 9 | step | `leave:` `comparing bodies` (marker) / `yours is the only one you train.` | standing in front of a plain standing mirror with hands on the hips, rear three-quarter view |
| 10 | step | `leave:` `“it’s too late for me”` (marker) / `last year was a good time. today is good too.` | stepping forward onto a plain wooden box with one foot, looking up, side view |
| 11 | ending | `new year, lighter bag. start logging.` / `harda tracks every set you lift.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-11.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0195-phone.zip`.
