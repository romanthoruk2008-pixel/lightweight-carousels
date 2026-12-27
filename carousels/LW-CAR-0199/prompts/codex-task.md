# Codex task — LW-CAR-0199 "muscles you skip every winter" (style S3, winter)

First read `carousels/RUN-WINTER-HITS.md` (how this run works). Exact copy: `carousels/LW-CAR-0199/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 18 slides: 11 need a generated figure, 7 are built completely by the script. A winter version of one of our hits: new exercises order, texts, poses and look, so never reuse a slide of the old carousel. The look: a black winter night with falling snow, the white line-drawn shirtless figure in front of it, white text, coral marker strip behind the lower part of the words. The script builds the snow and all text; the image tool draws only the figure.

## Figures
- **On every figure: a classic Santa hat: coral-red #F26445 cloth, thick fluffy white brim, white pom-pom falling to one side.** A little fresh snow on top of the equipment.
- Shirtless male mannequin in charcoal shorts, white with fine grey linework, faceless.
- Coloured muscles: the muscles named in the table are filled #F26445.
- Mid-grey equipment that stays visible on black, no brands or readable text. Transparent or flat #0D0E12 background, no snow in the generated image.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0199` builds slides 2, 5, 8, 9, 12, 15, 18. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 13, 14, 16, 17: send the **full, unshortened** text of `carousels/LW-CAR-0199/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0199 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0199` makes `LW-CAR-0199-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-WINTER-HITS.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `muscles you skip` / `every winter` (marker) / `(least to most skipped)` | full body, rear view, walking away through ankle-deep snow with a gym bag in one hand; calves, forearms, rear delts and lower back filled #F26445 |
| 2 | tier | tile `F` + `tier` / `never skipped` | — (script) |
| 3 | item | `#10` `chest` / `it could snow indoors and you’d still bench.` / stars 1 | flat barbell bench press, side view; chest filled #F26445 |
| 4 | item | `#9` `biceps` / `hidden under a hoodie, trained anyway.` / stars 1 | standing, curling two dumbbells, front view; biceps filled #F26445 |
| 5 | tier | tile `C` + `tier` / `sometimes` | — (script) |
| 6 | item | `#8` `back` / `can’t see it, can’t miss it.` / stars 2 | seated cable row, rear three-quarter view; back filled #F26445 |
| 7 | item | `#7` `abs` / `“nobody sees them in winter.” right.` / stars 2.5 | hanging leg raise on a pull-up bar, side view; abs filled #F26445 |
| 8 | **harda slide** | `the top 6 are next` 👀 / `be honest,` / `which one is yours?` (marker) / `harda’s muscle map already knows.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `“next week”` | — (script) |
| 10 | item | `#6` `legs` / `long pants season. how convenient.` / stars 3 | 45-degree leg press, knees bent, side view; quads filled #F26445 |
| 11 | item | `#5` `rear delts` / `the back half of your shoulders says hi.` / stars 3.5 | seated backwards in a reverse pec deck machine, arms opened wide, rear view; rear delts filled #F26445 |
| 12 | tier | tile `A` + `tier` / `almost always` | — (script) |
| 13 | item | `#4` `lower back` / `you’ll think of it while shoveling snow.` / stars 4 | on a 45-degree back extension bench, side view; lower back filled #F26445 |
| 14 | item | `#3` `forearms` / `your grip quits first. now you know why.` / stars 4.5 | seated on a bench, forearms on the thighs, wrist curl with a barbell, front view; forearms filled #F26445 |
| 15 | tier | tile `S` + `tier` / `nobody remembers these` | — (script) |
| 16 | item | `#2` `calves` / `boots hide everything.` / stars 5 | standing calf raise machine, up on the toes, rear three-quarter view; calves filled #F26445 |
| 17 | item | `#1` `shins` / `tell the truth. you forgot they exist.` / stars 5 | leaning back against a plain wall segment, heels down, toes lifted, side view; shins filled #F26445 |
| 18 | ending | `harda shows what you skipped. all winter.` (marker: `what you skipped.`) / `log your workouts and check your muscle balance.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-18.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0199-phone.zip`.
