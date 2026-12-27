# Codex task — LW-CAR-0194 "why people quit by february" (style S3, winter)

First read `carousels/RUN-WINTER-2.md` (how this run works). Exact copy: `carousels/LW-CAR-0194/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 11 slides: 9 need a generated figure, 2 are built completely by the script. The look: a black winter night with falling snow, the white line-drawn shirtless figure in front of it, white text, coral marker strip behind the lower part of the words. The script builds the snow and all text; the image tool draws only the figure.

## Figures
- Shirtless male mannequin in charcoal shorts, white with fine grey linework, faceless.
- Coloured muscles: only where the table says.
- Mid-grey equipment that stays visible on black, no brands or readable text. Transparent or flat #0D0E12 background, no snow in the generated image.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0194` builds slides 6, 11. Do not generate these.
2. For each of the slides 1, 2, 3, 4, 5, 7, 8, 9, 10: send the **full, unshortened** text of `carousels/LW-CAR-0194/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0194 <slide number> <path of the generated image>` adds the logo, headline, marker and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0194` makes `LW-CAR-0194-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-WINTER-2.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `why people quit` / `by february` (marker) / `(don’t be them)` | full body, rear three-quarter view, walking away from a barbell on the ground with the head down, ankle-deep snow; no coloured muscles |
| 2 | step | `#8` `too much, too soon` (marker) / `six days a week lasts two weeks. start with three.` | lying flat on the back on the ground next to a barbell, exhausted, side view |
| 3 | step | `#7` `no plan` (marker) / `walking around isn’t a workout. pick five exercises.` | standing with hands on the hips, looking left and right between two machines, front view |
| 4 | step | `#6` `comparing` (marker) / `they’re on year ten. you’re on day ten.` | a slim figure looking at a very muscular second figure who curls a big dumbbell, front view |
| 5 | step | `#5` `too sore to move` (marker) / `start light. you can always add more.` | walking stiffly with both hands on the thighs, front view; quads filled #F26445 |
| 6 | harda slide | `the top 4 are next` / `which one` / `got you?` / `harda takes care of #1.` | — (script, phone strip) |
| 7 | step | `#4` `one missed day` (marker) / `one is rest. just don’t make it ten.` | lying on a plain sofa, looking at a gym bag on the floor, side view |
| 8 | step | `#3` `waiting for motivation` (marker) / `it shows up after the warm-up, not before.` | sitting on the edge of a bed with the elbows on the knees, front view |
| 9 | step | `#2` `hating every workout` (marker) / `pick exercises you like. nobody’s checking.` | dumbbell curl with a relaxed, happy posture, front view; biceps filled #F26445 |
| 10 | step | `#1` `not seeing progress` (marker) / `it’s there. you just didn’t write it down.` | standing next to a loaded barbell on a rack, typing on a plain phone (screen not visible), front three-quarter view |
| 11 | ending | `see your progress and you won’t quit.` / `harda tracks every set and shows your muscle balance.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-11.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0194-phone.zip`.
