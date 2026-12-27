# Codex task — LW-CAR-0200 "dumbbell biceps winter arc edition" (style S3, winter)

First read `carousels/RUN-WINTER-HITS.md` (how this run works). Exact copy: `carousels/LW-CAR-0200/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 20 slides: 13 need a generated figure, 7 are built completely by the script. A winter version of one of our hits: new exercises order, texts, poses and look, so never reuse a slide of the old carousel. The look: a black winter night with falling snow, the white line-drawn shirtless figure in front of it, white text, coral marker strip behind the lower part of the words. The script builds the snow and all text; the image tool draws only the figure.

## Figures
- **On every figure: a thick knitted winter beanie: coral-red #F26445 wool, wide folded rim, fluffy white pom-pom on top.** A little fresh snow on top of the equipment.
- Shirtless male mannequin in charcoal shorts, white with fine grey linework, faceless.
- Coloured muscles: on every item slide the biceps: filled #F26445 (this makes the remake look new).
- Mid-grey equipment that stays visible on black, no brands or readable text. Transparent or flat #0D0E12 background, no snow in the generated image.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0200` builds slides 2, 5, 8, 9, 13, 17, 20. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 12, 14, 15, 16, 18, 19: send the **full, unshortened** text of `carousels/LW-CAR-0200/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0200 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0200` makes `LW-CAR-0200-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-WINTER-HITS.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `dumbbell biceps` / `winter arc edition` (marker) / `(ranked worst to best)` | front view from the thighs up, one arm curling a big dumbbell to the shoulder, the other dumbbell hanging; biceps filled #F26445 |
| 2 | tier | tile `F` + `tier` / `leave it in the snow` | — (script) |
| 3 | item | `#12` `dumbbell 21s` / `you count more than you curl.` / stars 1 | standing, two dumbbells halfway up, front view |
| 4 | item | `#11` `drag curl` / `better with a bar. skip it here.` / stars 1.5 | standing, elbows pulled back, two dumbbells close to the stomach, side view |
| 5 | tier | tile `C` + `tier` / `lukewarm` | — (script) |
| 6 | item | `#10` `alternating curl` / `one arm works, one arm chills.` / stars 2 | standing, one dumbbell up and one down, front three-quarter view |
| 7 | item | `#9` `cross-body curl` / `fine. just fine.` / stars 2.5 | curling one dumbbell across the body toward the opposite shoulder, front view |
| 8 | **harda slide** | `the top 8 are next` 👀 / `same dumbbells` / `since october?` (marker) / `harda shows your last set. add one rep.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `warming up` | — (script) |
| 10 | item | `#8` `hammer curl` / `thick arms from the side.` / stars 3 | hammer curl with two dumbbells, front three-quarter view |
| 11 | item | `#7` `seated curl` / `sit down. now your back can’t help.` / stars 3.5 | seated on an upright bench, curling two dumbbells, front view |
| 12 | item | `#6` `zottman curl` / `up for biceps, down for forearms.` / stars 3.5 | standing, dumbbells at the top with palms turning down, front view |
| 13 | tier | tile `A` + `tier` / `winter muscle` | — (script) |
| 14 | item | `#5` `concentration curl` / `you, one dumbbell, zero distractions.` / stars 4 | seated on a flat bench, elbow on the inner thigh, curling one dumbbell, front three-quarter view |
| 15 | item | `#4` `spider curl` / `chest on the bench, arms hanging, no cheating.` / stars 4 | lying chest-down on an incline bench, arms hanging, curling two dumbbells, side view |
| 16 | item | `#3` `waiter curl` / `hold it like a tray and squeeze.` / stars 4.5 | standing, both palms under the top plate of one vertical dumbbell, front view |
| 17 | tier | tile `S` + `tier` / `two dumbbells, big arms` | — (script) |
| 18 | item | `#2` `one-arm preacher curl` / `no preacher bench? use the back of a bench.` / stars 5 | standing behind a raised incline bench, one upper arm resting on it, curling one dumbbell, side view |
| 19 | item | `#1` `incline curl` / `the stretch wins. again.` / stars 5 | seated on an incline bench, arms hanging back, curling two dumbbells, front three-quarter view |
| 20 | ending | `winter arms need one thing: one more rep.` (marker: `one more rep.`) / `harda logs every set and shows if your arms keep up.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-20.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0200-phone.zip`.
