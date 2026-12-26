# Codex task — LW-CAR-0183 "winter arc habits tier list" (style S3, winter test)

First read `carousels/RUN-WINTER-TEST.md` (how this run works). Exact copy: `carousels/LW-CAR-0183/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 20 slides: 13 need a generated figure, 7 are built completely by the script. The look: a black winter night with falling snow, the white line-drawn shirtless figure in front of it, white text, coral marker strip behind the lower part of the words. The script builds the snow and all text; the image tool draws only the figure.

## Figures
- Shirtless male mannequin in charcoal shorts, white with fine grey linework, faceless.
- Coloured muscles: none on item slides; on the cover as the table says.
- Mid-grey equipment that stays visible on black, no brands or readable text. Transparent or flat #0D0E12 background, no snow in the generated image.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0183` builds slides 2, 5, 8, 9, 13, 17, 20. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 12, 14, 15, 16, 18, 19: send the **full, unshortened** text of `carousels/LW-CAR-0183/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0183 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0183` makes `LW-CAR-0183-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-WINTER-TEST.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `winter arc habits` / `tier list` (marker) / `(it’s not too late)` | front view from the waist up, standing tall with arms crossed, chin slightly down; no coloured muscles |
| 2 | tier | tile `F` + `tier` / `just for the video` | — (script) |
| 3 | item | `#12` `buying a black hoodie` / `step one for everyone. step two for nobody.` / stars 1 | holding up an oversized plain hoodie on a hanger and looking at it, front view |
| 4 | item | `#11` `posting “day 1”` / `day 2 was never posted.` / stars 1.5 | taking a mirror-style selfie with a plain phone, one arm flexed, front view |
| 5 | tier | tile `C` + `tier` / `it’s complicated` | — (script) |
| 6 | item | `#10` `the 5am alarm` / `great, if you slept. you didn’t.` / stars 2 | sitting on the edge of a simple bed frame, holding a plain round alarm clock, front view |
| 7 | item | `#9` `cold showers` / `you feel tough. your squat doesn’t care.` / stars 2.5 | standing under a simple shower head with falling water, arms tight around the body, shorts on, front view |
| 8 | **harda slide** | `the top 8 are next` 👀 / `#1 takes` / `ten seconds.` (marker) / `and it’s the one most people skip.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `good start` | — (script) |
| 10 | item | `#8` `no sugar` / `works until someone brings donuts.` / stars 3 | holding up one flat hand to refuse a plain box of donuts on a small table, front view |
| 11 | item | `#7` `reading 10 pages` / `yes, between sets counts.` / stars 3 | seated on a flat bench, reading a plain book, front three-quarter view |
| 12 | item | `#6` `10,000 steps` / `free, easy, and you can call your mom.` / stars 3.5 | walking briskly through ankle-deep snow, side view |
| 13 | tier | tile `A` + `tier` / `this is it` | — (script) |
| 14 | item | `#5` `drinking enough water` / `boring, free, and you’ll train better.` / stars 4 | drinking from a large plain water bottle, side view, from the waist up |
| 15 | item | `#4` `protein in every meal` / `eggs, chicken, yogurt. repeat until march.` / stars 4 | holding a plate with chicken and eggs in natural colours, front view, from the waist up |
| 16 | item | `#3` `8 hours of sleep` / `you grow in bed, not at 5am.` / stars 4.5 | sleeping on the side in a simple bed under a plain blanket, one muscular arm on top, side view |
| 17 | tier | tile `S` + `tier` / `the whole arc is here` | — (script) |
| 18 | item | `#2` `3 workouts a week` / `not six. three that really happen.` / stars 5 | standing overhead press with a loaded barbell, front view |
| 19 | item | `#1` `writing down every set` / `the only habit that proves it’s working.` / stars 5 | standing next to a loaded barbell on a rack, typing on a plain phone (screen not visible), front three-quarter view |
| 20 | ending | `winter ends. your numbers stay. log them.` (marker: `log them.`) / `harda tracks every set and shows your muscle balance.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-20.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0183-phone.zip`.
