# Codex task — LW-CAR-0198 "glutes tier list winter arc edition" (style S3, winter)

First read `carousels/RUN-WINTER-HITS.md` (how this run works). Exact copy: `carousels/LW-CAR-0198/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 20 slides: 13 need a generated figure, 7 are built completely by the script. A winter version of one of our hits: new exercises order, texts, poses and look, so never reuse a slide of the old carousel. The look: a black winter night with falling snow, the white line-drawn shirtless figure in front of it, white text, coral marker strip behind the lower part of the words. The script builds the snow and all text; the image tool draws only the figure.

## Figures
- **On every figure: a classic Santa hat: coral-red #F26445 cloth, thick fluffy white brim, white pom-pom falling to one side.** A little fresh snow on top of the equipment.
- **female** mannequin in a #2A2A2A sports bra and shorts, as in LW-CAR-0027, white with fine grey linework, faceless.
- Coloured muscles: on every item slide the glutes (as a flat anatomical overlay on the opaque shorts): filled #F26445 (this makes the remake look new).
- Mid-grey equipment that stays visible on black, no brands or readable text. Transparent or flat #0D0E12 background, no snow in the generated image.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0198` builds slides 2, 5, 8, 9, 13, 17, 20. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 12, 14, 15, 16, 18, 19: send the **full, unshortened** text of `carousels/LW-CAR-0198/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0198 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0198` makes `LW-CAR-0198-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-WINTER-HITS.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `glutes tier list` / `winter arc edition` (marker) / `(built in winter, worn in summer)` | rear three-quarter view, full body, standing in ankle-deep snow holding two dumbbells at the sides, looking over the shoulder; glutes filled #F26445 as an overlay on the shorts |
| 2 | tier | tile `F` + `tier` / `leave it in the snow` | — (script) |
| 3 | item | `#12` `donkey kicks` / `a cute warm-up. that’s all.` / stars 1 | on hands and knees on a mat, one bent leg kicked up, side view |
| 4 | item | `#11` `fire hydrants` / `fine before the workout, not instead of it.` / stars 1.5 | on hands and knees on a mat, one bent leg lifted to the side, front three-quarter view |
| 5 | tier | tile `C` + `tier` / `lukewarm` | — (script) |
| 6 | item | `#10` `sumo squat` / `big stance, big effort, mostly thighs.` / stars 2 | wide stance squat holding one dumbbell between the legs, front view |
| 7 | item | `#9` `cable kickback` / `works, once you stop swinging the leg.` / stars 2.5 | standing at a low cable with an ankle strap, one leg extended back, side view |
| 8 | **harda slide** | `the top 8 are next` 👀 / `coat season is` / `glute season.` (marker) / `harda logs every set until spring.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `warming up` | — (script) |
| 10 | item | `#8` `back squat` / `a great lift. your quads take most of it.` / stars 3 | barbell back squat at the bottom, side view |
| 11 | item | `#7` `step-ups` / `stairs, but on purpose.` / stars 3 | one foot on a high box, dumbbells at the sides, side view |
| 12 | item | `#6` `cable pull-through` / `learn the hinge, feel the squeeze.` / stars 3.5 | facing away from a low cable, hinged forward, rope between the legs, side view |
| 13 | tier | tile `A` + `tier` / `winter muscle` | — (script) |
| 14 | item | `#5` `hip abduction machine` / `sit, push out, burn.` / stars 4 | seated in an abduction machine, knees pushed out, front view |
| 15 | item | `#4` `bulgarian split squat` / `cold gym? not after this.` / stars 4 | back foot on a bench, deep single-leg squat with dumbbells, side view |
| 16 | item | `#3` `romanian deadlift` / `hips back, slow down, big stretch.` / stars 4.5 | barbell at mid-shin, hips pushed back, flat back, side view |
| 17 | tier | tile `S` + `tier` / `build them before spring` | — (script) |
| 18 | item | `#2` `45° back extension` / `hips into the pad, squeeze at the top.` / stars 5 | on a 45-degree back extension bench, body in a straight line, side view |
| 19 | item | `#1` `hip thrust` / `jeans by june. this is how.` / stars 5 | shoulders on a bench, padded barbell on the hips, hips locked out, side view |
| 20 | ending | `coats come off in april. be ready. track it.` (marker: `track it.`) / `harda logs every set and shows if your legs keep up.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-20.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0198-phone.zip`.
