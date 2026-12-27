# Codex task — LW-CAR-0203 "pull-up variations winter arc edition" (style S3, winter)

First read `carousels/RUN-WINTER-HITS.md` (how this run works). Exact copy: `carousels/LW-CAR-0203/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 18 slides: 11 need a generated figure, 7 are built completely by the script. A winter version of one of our hits: new exercises order, texts, poses and look, so never reuse a slide of the old carousel. The look: a black winter night with falling snow, the white line-drawn shirtless figure in front of it, white text, coral marker strip behind the lower part of the words. The script builds the snow and all text; the image tool draws only the figure.

## Figures
- **On every figure: a thick knitted winter beanie: coral-red #F26445 wool, wide folded rim, fluffy white pom-pom on top.** A little fresh snow on top of the equipment.
- Shirtless male mannequin in charcoal shorts, white with fine grey linework, faceless.
- Coloured muscles: on every item slide the lats and mid back: filled #F26445 (this makes the remake look new).
- Mid-grey equipment that stays visible on black, no brands or readable text. Transparent or flat #0D0E12 background, no snow in the generated image.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0203` builds slides 2, 5, 8, 9, 12, 15, 18. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 13, 14, 16, 17: send the **full, unshortened** text of `carousels/LW-CAR-0203/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0203 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0203` makes `LW-CAR-0203-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-WINTER-HITS.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `pull-up variations` / `winter arc edition` (marker) / `(ranked worst to best)` | front view from the waist up, chin over a pull-up bar, wide shoulders; lats and biceps filled #F26445 |
| 2 | tier | tile `F` + `tier` / `leave it in the snow` | — (script) |
| 3 | item | `#10` `kipping pull-up` / `a fish on ice.` / stars 1 | swinging under a pull-up bar with the legs kicking back, side view |
| 4 | item | `#9` `behind-the-neck pull-up` / `your neck has nothing to do with this.` / stars 1.5 | pull-up with the bar behind the neck, rear view |
| 5 | tier | tile `C` + `tier` / `lukewarm` | — (script) |
| 6 | item | `#8` `band pull-up` / `great start. don’t marry the band.` / stars 2 | pull-up with one foot in a long resistance band, front view |
| 7 | item | `#7` `negative pull-up` / `jump up, come down slowly. it works.` / stars 2.5 | lowering from the top of a pull-up bar, a plain box under the feet, side view |
| 8 | **harda slide** | `the top 6 are next` 👀 / `how many` / `can you do?` (marker) / `write it down today. check again in march.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `warming up` | — (script) |
| 10 | item | `#6` `extra-wide pull-up` / `wide hands, short trip.` / stars 3 | pull-up with a very wide grip, rear view |
| 11 | item | `#5` `commando pull-up` / `left shoulder, right shoulder, repeat.` / stars 3.5 | hanging lengthwise under a bar, hands one in front of the other, side view |
| 12 | tier | tile `A` + `tier` / `winter muscle` | — (script) |
| 13 | item | `#4` `neutral-grip pull-up` / `palms in, elbows happy.` / stars 4 | pull-up on parallel handles, palms facing each other, front view |
| 14 | item | `#3` `chin-up` / `biceps come along for the ride.` / stars 4.5 | chin-up with an underhand grip, side view |
| 15 | tier | tile `S` + `tier` / `own the bar` | — (script) |
| 16 | item | `#2` `weighted pull-up` / `add a plate. add a back.` / stars 5 | pull-up with a weight plate hanging from a belt, rear three-quarter view |
| 17 | item | `#1` `dead-hang pull-up` / `full stretch, full pull. every single rep.` / stars 5 | hanging with straight arms from a pull-up bar, rear view |
| 18 | ending | `one more pull-up every month. harda counts.` (marker: `harda counts.`) / `log your reps and watch the number grow.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-18.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0203-phone.zip`.
