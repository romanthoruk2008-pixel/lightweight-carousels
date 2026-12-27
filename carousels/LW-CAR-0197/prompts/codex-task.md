# Codex task — LW-CAR-0197 "biceps tier list winter arc edition" (style S3, winter)

First read `carousels/RUN-WINTER-HITS.md` (how this run works). Exact copy: `carousels/LW-CAR-0197/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 20 slides: 13 need a generated figure, 7 are built completely by the script. A winter version of one of our hits: new exercises order, texts, poses and look, so never reuse a slide of the old carousel. The look: a black winter night with falling snow, the white line-drawn shirtless figure in front of it, white text, coral marker strip behind the lower part of the words. The script builds the snow and all text; the image tool draws only the figure.

## Figures
- **On every figure: a classic Santa hat: coral-red #F26445 cloth, thick fluffy white brim, white pom-pom falling to one side.** A little fresh snow on top of the equipment.
- Shirtless male mannequin in charcoal shorts, white with fine grey linework, faceless.
- Coloured muscles: on every item slide the biceps: filled #F26445 (this makes the remake look new).
- Mid-grey equipment that stays visible on black, no brands or readable text. Transparent or flat #0D0E12 background, no snow in the generated image.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0197` builds slides 2, 5, 8, 9, 13, 17, 20. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 12, 14, 15, 16, 18, 19: send the **full, unshortened** text of `carousels/LW-CAR-0197/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0197 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0197` makes `LW-CAR-0197-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-WINTER-HITS.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `biceps tier list` / `winter arc edition` (marker) / `(build them under the hoodie)` | front three-quarter view from the thighs up, curling two big dumbbells at the top, chin slightly down; both biceps filled #F26445 |
| 2 | tier | tile `F` + `tier` / `leave it in the snow` | — (script) |
| 3 | item | `#12` `band curl` / `a rubber band won’t get you through winter.` / stars 1 | standing on a resistance band, curling it, side view |
| 4 | item | `#11` `21s` / `warm arms, cold results.` / stars 1.5 | standing, EZ bar held halfway up, side view |
| 5 | tier | tile `C` + `tier` / `lukewarm` | — (script) |
| 6 | item | `#10` `reverse curl` / `nice forearms. wrong list.` / stars 2 | standing, overhand grip on an EZ bar, elbows bent, front three-quarter view |
| 7 | item | `#9` `concentration curl` / `very dramatic. very slow.` / stars 2.5 | seated on a flat bench, elbow on the inner thigh, curling one dumbbell, side view |
| 8 | **harda slide** | `the top 8 are next` 👀 / `hoodie season is` / `biceps season.` (marker) / `harda logs every curl nobody sees.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `warming up` | — (script) |
| 10 | item | `#8` `barbell curl` / `a classic, until your back joins in.` / stars 3 | standing barbell curl, front three-quarter view |
| 11 | item | `#7` `hammer curl` / `fills the hoodie sleeve from the side.` / stars 3.5 | standing hammer curl with two dumbbells, side view |
| 12 | item | `#6` `chin-ups` / `back and biceps. yes, the bar is cold.` / stars 3.5 | chin-up with an underhand grip, chin over the bar, front view |
| 13 | tier | tile `A` + `tier` / `winter muscle` | — (script) |
| 14 | item | `#5` `ez-bar curl` / `go heavy, keep your wrists happy.` / stars 4 | standing EZ-bar curl, front view |
| 15 | item | `#4` `preacher curl` / `arms locked in. no swinging to stay warm.` / stars 4 | seated at a preacher bench, curling an EZ bar, front three-quarter view |
| 16 | item | `#3` `incline dumbbell curl` / `arms behind you, long stretch, small weights.` / stars 4.5 | seated on an incline bench, arms hanging back with dumbbells, side view |
| 17 | tier | tile `S` + `tier` / `grow these by spring` | — (script) |
| 18 | item | `#2` `bayesian cable curl` / `one arm back, tension the whole way.` / stars 5 | facing away from a low cable, one arm behind the body, curling a handle, front three-quarter view |
| 19 | item | `#1` `cable curl` / `smooth, heavy, never out of season.` / stars 5 | standing at a low cable, straight bar at chest height, front three-quarter view |
| 20 | ending | `hoodie off in spring. harda has the proof.` (marker: `harda has the proof.`) / `log every set and see if your arms keep up.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-20.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0197-phone.zip`.
