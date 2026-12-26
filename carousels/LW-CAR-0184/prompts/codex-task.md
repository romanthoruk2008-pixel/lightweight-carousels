# Codex task — LW-CAR-0184 "winter arc exercises tier list" (style S3, winter test)

First read `carousels/RUN-WINTER-TEST.md` (how this run works). Exact copy: `carousels/LW-CAR-0184/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 20 slides: 13 need a generated figure, 7 are built completely by the script. The look: a black winter night with falling snow, the white line-drawn shirtless figure in front of it, white text, coral marker strip behind the lower part of the words. The script builds the snow and all text; the image tool draws only the figure.

## Figures
- Shirtless male mannequin in charcoal shorts, white with fine grey linework, faceless.
- Coloured muscles: on every item slide the main muscles this exercise trains: filled #F26445 (this makes the remake look new).
- Mid-grey equipment that stays visible on black, no brands or readable text. Transparent or flat #0D0E12 background, no snow in the generated image.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0184` builds slides 2, 5, 8, 9, 13, 17, 20. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 12, 14, 15, 16, 18, 19: send the **full, unshortened** text of `carousels/LW-CAR-0184/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0184 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0184` makes `LW-CAR-0184-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-WINTER-TEST.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `winter arc exercises` / `tier list` (marker) / `(grow now, show in summer)` | front view from the thighs up, hanging from a pull-up bar with a weight plate on a belt, chin over the bar; lats, shoulders and biceps filled #F26445 |
| 2 | tier | tile `F` + `tier` / `looks cool in the snow` | — (script) |
| 3 | item | `#12` `jogging in the snow` / `a great movie scene. not much muscle.` / stars 1 | running through ankle-deep snow, side view, no coloured muscles |
| 4 | item | `#11` `100 push-ups a day` / `day 40 looks exactly like day 10.` / stars 1.5 | push-up at the bottom, side view |
| 5 | tier | tile `C` + `tier` / `you’ll sweat, not grow` | — (script) |
| 6 | item | `#10` `burpees` / `you’ll be warm. that’s about it.` / stars 2 | mid-burpee, hands on the floor, legs jumping back, side view, no coloured muscles |
| 7 | item | `#9` `kettlebell swings` / `good for the engine, not for the size.` / stars 2.5 | kettlebell swing at chest height, side view, no coloured muscles |
| 8 | **harda slide** | `the top 8 are next` 👀 / `nobody sees it` / `in winter.` (marker) / `harda does. every single set.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `solid` | — (script) |
| 10 | item | `#8` `barbell curl` / `hoodie sleeves won’t fill themselves.` / stars 3 | standing barbell curl, front view |
| 11 | item | `#7` `dips` / `chest and triceps, no bench needed.` / stars 3.5 | on parallel bars, elbows bent, side view |
| 12 | item | `#6` `lateral raise` / `wide shoulders under a coat. a surprise for june.` / stars 3.5 | standing, both arms out to the sides with dumbbells, front view |
| 13 | tier | tile `A` + `tier` / `winter muscle` | — (script) |
| 14 | item | `#5` `overhead press` / `heavy, simple, nobody’s in line for it.` / stars 4 | standing barbell overhead press, bar locked out, front view |
| 15 | item | `#4` `romanian deadlift` / `legs nobody will see until may.` / stars 4 | barbell at mid-shin, hips pushed back, flat back, side view |
| 16 | item | `#3` `chest-supported row` / `a thick back, built in silence.` / stars 4.5 | lying chest-down on an incline bench, rowing two dumbbells, side view |
| 17 | tier | tile `S` + `tier` / `build your summer on these` | — (script) |
| 18 | item | `#2` `incline press` / `the chest that shows through a t-shirt.` / stars 5 | lying on a low incline bench, pressing two dumbbells, front three-quarter view |
| 19 | item | `#1` `weighted pull-ups` / `grow a back while everyone hibernates.` / stars 5 | pull-up with a weight plate hanging from a belt, chin over the bar, rear view |
| 20 | ending | `summer is built in the dark. track every set.` (marker: `track every set.`) / `harda shows which muscles are still behind.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-20.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0184-phone.zip`.
