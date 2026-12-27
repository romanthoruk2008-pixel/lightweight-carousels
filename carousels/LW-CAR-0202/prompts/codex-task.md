# Codex task — LW-CAR-0202 "hamstrings winter arc edition" (style S3, winter)

First read `carousels/RUN-WINTER-HITS.md` (how this run works). Exact copy: `carousels/LW-CAR-0202/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 20 slides: 13 need a generated figure, 7 are built completely by the script. A winter version of one of our hits: new exercises order, texts, poses and look, so never reuse a slide of the old carousel. The look: a black winter night with falling snow, the white line-drawn shirtless figure in front of it, white text, coral marker strip behind the lower part of the words. The script builds the snow and all text; the image tool draws only the figure.

## Figures
- **On every figure: a thick knitted winter beanie: coral-red #F26445 wool, wide folded rim, fluffy white pom-pom on top.** A little fresh snow on top of the equipment.
- Shirtless male mannequin in charcoal shorts, white with fine grey linework, faceless.
- Coloured muscles: on every item slide the hamstrings: filled #F26445 (this makes the remake look new).
- Mid-grey equipment that stays visible on black, no brands or readable text. Transparent or flat #0D0E12 background, no snow in the generated image.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0202` builds slides 2, 5, 8, 9, 13, 17, 20. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 12, 14, 15, 16, 18, 19: send the **full, unshortened** text of `carousels/LW-CAR-0202/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0202 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0202` makes `LW-CAR-0202-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-WINTER-HITS.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `hamstrings` / `winter arc edition` (marker) / `(the back of your legs)` | rear view, full body, standing in ankle-deep snow, one heel lifted; hamstrings filled #F26445 |
| 2 | tier | tile `F` + `tier` / `leave it in the snow` | — (script) |
| 3 | item | `#12` `kettlebell swings` / `a warm body, the same hamstrings.` / stars 1 | kettlebell swing at chest height, front three-quarter view |
| 4 | item | `#11` `light good mornings` / `good evening. add some weight.` / stars 1.5 | light barbell on the upper back, hips pushed back, side view |
| 5 | tier | tile `C` + `tier` / `lukewarm` | — (script) |
| 6 | item | `#10` `nordic curl` / `one rep, then you fall on your face.` / stars 2 | kneeling with the feet held under a bar, body leaning forward in a straight line, side view |
| 7 | item | `#9` `glute ham raise` / `great, if your gym even has one.` / stars 2.5 | on a glute ham raise machine, body in a straight line, side view |
| 8 | **harda slide** | `the top 8 are next` 👀 / `trained quads` / `five times?` (marker) / `harda shows what the back of your legs got.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `warming up` | — (script) |
| 10 | item | `#8` `deadlift` / `your back does the talking.` / stars 3 | barbell deadlift just off the floor, front three-quarter view |
| 11 | item | `#7` `single-leg rdl` / `half stretch, half ice skating.` / stars 3 | hinged forward on one leg, other leg straight back, dumbbell in one hand, side view |
| 12 | item | `#6` `stiff-leg deadlift` / `legs almost straight, big stretch.` / stars 3.5 | nearly straight legs, barbell near the shins, side view |
| 13 | tier | tile `A` + `tier` / `winter muscle` | — (script) |
| 14 | item | `#5` `45° back extension` / `push from the hips, not the back.` / stars 4 | on a 45-degree back extension bench, torso lowered, side view |
| 15 | item | `#4` `lying leg curl` / `hips down. no kicking.` / stars 4 | lying leg curl machine, heels near the glutes, rear three-quarter view |
| 16 | item | `#3` `dumbbell rdl` / `two dumbbells close to your legs, hips back.` / stars 4.5 | dumbbells at mid-shin, hips pushed back, front three-quarter view |
| 17 | tier | tile `S` + `tier` / `build them on these` | — (script) |
| 18 | item | `#2` `barbell rdl` / `heavy, slow, deep. the winter builder.` / stars 5 | barbell at mid-shin, hips pushed back, flat back, side view |
| 19 | item | `#1` `seated leg curl` / `sit down and suffer. best curl there is.` / stars 5 | seated leg curl machine, heels pulled under the seat, side view |
| 20 | ending | `half of your legs is behind you. don’t forget it.` (marker: `don’t forget it.`) / `log your workouts and check your muscle balance.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-20.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0202-phone.zip`.
