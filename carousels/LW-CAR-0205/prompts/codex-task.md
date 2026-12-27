# Codex task — LW-CAR-0205 "glutes at home winter arc edition" (style S3, winter)

First read `carousels/RUN-WINTER-HITS.md` (how this run works). Exact copy: `carousels/LW-CAR-0205/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 20 slides: 13 need a generated figure, 7 are built completely by the script. A winter version of one of our hits: new exercises order, texts, poses and look, so never reuse a slide of the old carousel. The look: a black winter night with falling snow, the white line-drawn shirtless figure in front of it, white text, coral marker strip behind the lower part of the words. The script builds the snow and all text; the image tool draws only the figure.

## Figures
- **On every figure: a thick knitted winter beanie: coral-red #F26445 wool, wide folded rim, fluffy white pom-pom on top.** A little fresh snow on top of the equipment.
- **female** mannequin in a #2A2A2A sports bra and shorts, as in LW-CAR-0027, white with fine grey linework, faceless.
- Coloured muscles: on every item slide the glutes (as a flat anatomical overlay on the opaque shorts): filled #F26445 (this makes the remake look new).
- Mid-grey equipment that stays visible on black, no brands or readable text. Transparent or flat #0D0E12 background, no snow in the generated image.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0205` builds slides 2, 5, 8, 9, 13, 17, 20. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 12, 14, 15, 16, 18, 19: send the **full, unshortened** text of `carousels/LW-CAR-0205/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0205 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0205` makes `LW-CAR-0205-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-WINTER-HITS.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `glutes at home` / `winter arc edition` (marker) / `(too cold to go out)` | side view, full body, shoulders on a plain sofa seat, one foot on the floor, other knee lifted, hips up; glutes filled #F26445 as an overlay on the shorts |
| 2 | tier | tile `F` + `tier` / `leave it in the snow` | — (script) |
| 3 | item | `#12` `donkey kicks` / `warms you up. grows nothing.` / stars 1 | on hands and knees on a mat, one bent leg kicked up, front three-quarter view |
| 4 | item | `#11` `fire hydrants` / `the dog is confused too.` / stars 1.5 | on hands and knees on a mat, one bent leg lifted to the side, front view |
| 5 | tier | tile `C` + `tier` / `lukewarm` | — (script) |
| 6 | item | `#10` `clamshells` / `good on the carpet, light on results.` / stars 2 | lying on the side with bent knees, top knee opened, front view |
| 7 | item | `#9` `bodyweight squats` / `easy after a week. then what?` / stars 2.5 | deep bodyweight squat, arms in front, side view |
| 8 | **harda slide** | `the top 8 are next` 👀 / `snowed in?` / `still counts.` (marker) / `harda logs home workouts too.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `warming up` | — (script) |
| 10 | item | `#8` `glute bridge` / `pause at the top. longer. longer.` / stars 3 | lying on a mat, knees bent, hips up, side view |
| 11 | item | `#7` `chair step-ups` / `lean forward, push through the heel.` / stars 3 | one foot on a plain sturdy chair, driving up, side view |
| 12 | item | `#6` `frog pumps` / `looks silly. burns seriously.` / stars 3.5 | lying on the back, soles of the feet together, hips up, front three-quarter view |
| 13 | tier | tile `A` + `tier` / `winter muscle` | — (script) |
| 14 | item | `#5` `single-leg bridge` / `one leg, double the trouble.` / stars 4 | lying on a mat, one leg straight up, hips lifted, side view |
| 15 | item | `#4` `reverse lunges` / `socks on, watch the floor.` / stars 4 | stepping back into a deep lunge, hands on the hips, side view |
| 16 | item | `#3` `single-leg rdl` / `hold the wall. nobody’s judging.` / stars 4.5 | hinged forward on one leg, other leg straight back, one hand on a plain wall segment, side view |
| 17 | tier | tile `S` + `tier` / `no gym needed` | — (script) |
| 18 | item | `#2` `sofa split squat` / `back foot on the sofa. pray.` / stars 5 | back foot on a plain sofa seat, deep single-leg squat, side view |
| 19 | item | `#1` `sofa hip thrust` / `the best thing your sofa ever did.` / stars 5 | shoulders on a plain sofa seat, one foot on the floor, other knee lifted, hips up, side view |
| 20 | ending | `no gym, no excuse. just log it.` (marker: `just log it.`) / `harda tracks every set, at home or in the gym.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-20.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0205-phone.zip`.
