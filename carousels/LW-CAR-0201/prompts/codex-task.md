# Codex task — LW-CAR-0201 "upper chest winter arc edition" (style S3, winter)

First read `carousels/RUN-WINTER-HITS.md` (how this run works). Exact copy: `carousels/LW-CAR-0201/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 20 slides: 13 need a generated figure, 7 are built completely by the script. A winter version of one of our hits: new exercises order, texts, poses and look, so never reuse a slide of the old carousel. The look: a black winter night with falling snow, the white line-drawn shirtless figure in front of it, white text, coral marker strip behind the lower part of the words. The script builds the snow and all text; the image tool draws only the figure.

## Figures
- **On every figure: a thick knitted winter beanie: coral-red #F26445 wool, wide folded rim, fluffy white pom-pom on top.** A little fresh snow on top of the equipment.
- Shirtless male mannequin in charcoal shorts, white with fine grey linework, faceless.
- Coloured muscles: on every item slide the upper chest: filled #F26445 (this makes the remake look new).
- Mid-grey equipment that stays visible on black, no brands or readable text. Transparent or flat #0D0E12 background, no snow in the generated image.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0201` builds slides 2, 5, 8, 9, 13, 17, 20. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 12, 14, 15, 16, 18, 19: send the **full, unshortened** text of `carousels/LW-CAR-0201/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0201 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0201` makes `LW-CAR-0201-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-WINTER-HITS.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `upper chest` / `winter arc edition` (marker) / `(fill the t-shirt by june)` | low front view from the waist up, chest pushed out, hands on the hips; upper chest filled #F26445 |
| 2 | tier | tile `F` + `tier` / `leave it in the snow` | — (script) |
| 3 | item | `#12` `plate raise` / `that’s a shoulder day.` / stars 1 | standing, one weight plate raised in front with both hands, side view |
| 4 | item | `#11` `reverse-grip bench` / `your wrists didn’t agree to this.` / stars 1.5 | flat bench press with an underhand grip, front three-quarter view |
| 5 | tier | tile `C` + `tier` / `lukewarm` | — (script) |
| 6 | item | `#10` `decline push-ups` / `nice at home. too light in a month.` / stars 2 | push-up with the feet on a bench, side view |
| 7 | item | `#9` `landmine press` / `good angle, not much weight.` / stars 2.5 | standing, pressing the end of a landmine barbell with both hands, front view |
| 8 | **harda slide** | `the top 8 are next` 👀 / `flat now,` / `full by june.` (marker) / `harda logs every press until then.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `warming up` | — (script) |
| 10 | item | `#8` `incline barbell press` / `too steep and it’s a shoulder press.` / stars 3 | incline barbell bench press, bar at the upper chest, side view |
| 11 | item | `#7` `incline machine press` / `sit, push, repeat. simple.` / stars 3.5 | seated in an incline chest press machine, side view |
| 12 | item | `#6` `incline cable fly` / `light, but it never lets go.` / stars 3.5 | lying on an incline bench between two low cables, arms open, front three-quarter view |
| 13 | tier | tile `A` + `tier` / `winter muscle` | — (script) |
| 14 | item | `#5` `incline dumbbell fly` / `open slowly. feel it for two days.` / stars 4 | lying on an incline bench, arms wide open with dumbbells, front view |
| 15 | item | `#4` `low-incline barbell press` / `one notch up from flat, a lot more plates.` / stars 4 | barbell press on a low incline bench, front three-quarter view |
| 16 | item | `#3` `incline smith press` / `fixed path. just add weight.` / stars 4.5 | incline press in a smith machine, side view |
| 17 | tier | tile `S` + `tier` / `build it on these` | — (script) |
| 18 | item | `#2` `low-to-high cable fly` / `scoop up and squeeze.` / stars 5 | standing between two low cables, handles meeting at eye level, front view |
| 19 | item | `#1` `low-incline dumbbell press` / `low bench, deep stretch. still the king.` / stars 5 | lying on a low incline bench, two dumbbells at chest level, front three-quarter view |
| 20 | ending | `your t-shirt is waiting. so is your log.` (marker: `your log.`) / `harda tracks every set and shows if your chest keeps up.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-20.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0201-phone.zip`.
