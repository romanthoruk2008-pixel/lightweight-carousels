# Codex task — LW-CAR-0204 "gym machines winter arc edition" (style S3, winter)

First read `carousels/RUN-WINTER-HITS.md` (how this run works). Exact copy: `carousels/LW-CAR-0204/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 18 slides: 11 need a generated figure, 7 are built completely by the script. A winter version of one of our hits: new exercises order, texts, poses and look, so never reuse a slide of the old carousel. The look: a black winter night with falling snow, the white line-drawn shirtless figure in front of it, white text, coral marker strip behind the lower part of the words. The script builds the snow and all text; the image tool draws only the figure.

## Figures
- **On every figure: a thick knitted winter beanie: coral-red #F26445 wool, wide folded rim, fluffy white pom-pom on top.** A little fresh snow on top of the equipment.
- Shirtless male mannequin in charcoal shorts, white with fine grey linework, faceless.
- Coloured muscles: on every item slide the main muscles this exercise trains: filled #F26445 (this makes the remake look new).
- Mid-grey equipment that stays visible on black, no brands or readable text. Transparent or flat #0D0E12 background, no snow in the generated image.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0204` builds slides 2, 5, 8, 9, 12, 15, 18. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 13, 14, 16, 17: send the **full, unshortened** text of `carousels/LW-CAR-0204/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0204 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0204` makes `LW-CAR-0204-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-WINTER-HITS.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `gym machines` / `winter arc edition` (marker) / `(too cold for free weights)` | full body, front view, seated in a chest press machine, handles pushed out; chest and shoulders filled #F26445 |
| 2 | tier | tile `F` + `tier` / `leave it in the snow` | — (script) |
| 3 | item | `#10` `vibration plate` / `you can shiver outside for free.` / stars 1 | standing on a vibration plate, holding its handles, side view |
| 4 | item | `#9` `ab twist machine` / `spin left, spin right, nothing happened.` / stars 1.5 | seated in a rotary torso machine, front view |
| 5 | tier | tile `C` + `tier` / `lukewarm` | — (script) |
| 6 | item | `#8` `assisted pull-up machine` / `a great friend. leave before it’s serious.` / stars 2 | kneeling on the pad of an assisted pull-up machine, chin over the handles, rear three-quarter view |
| 7 | item | `#7` `smith machine squat` / `move your feet forward and it gets better.` / stars 2.5 | squatting in a smith machine, front three-quarter view |
| 8 | **harda slide** | `the top 6 are next` 👀 / `which one` / `do you live on?` (marker) / `harda logs every machine you use.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `warming up` | — (script) |
| 10 | item | `#6` `pec deck` / `one job. does it well.` / stars 3 | seated in a pec deck machine, handles together, front view |
| 11 | item | `#5` `leg press` / `heavy, warm, lying down. perfect.` / stars 3.5 | 45-degree leg press, knees bent, side view |
| 12 | tier | tile `A` + `tier` / `winter muscle` | — (script) |
| 13 | item | `#4` `seated row machine` / `chest on the pad, back on fire.` / stars 4 | seated in a row machine, elbows back, rear three-quarter view |
| 14 | item | `#3` `lat pulldown` / `every gym has one. use it.` / stars 4.5 | seated at a lat pulldown machine, bar at the upper chest, front three-quarter view |
| 15 | tier | tile `S` + `tier` / `live here till spring` | — (script) |
| 16 | item | `#2` `hack squat` / `deep, stable, and you’ll be sweating in january.` / stars 5 | on a hack squat machine at the bottom, side view |
| 17 | item | `#1` `cable station` / `one machine, your whole body.` / stars 5 | standing between two cable towers, both handles pulled together, front view |
| 18 | ending | `stay warm. stay on the log.` (marker: `stay on the log.`) / `harda tracks every set and shows your muscle balance.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-18.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0204-phone.zip`.
