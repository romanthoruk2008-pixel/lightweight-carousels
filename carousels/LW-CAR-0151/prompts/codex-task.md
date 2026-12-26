# Codex task — LW-CAR-0151 "ranking every row variation" (style S2)

First read `carousels/RUN-RU.md` (how this run works). Exact copy: `carousels/LW-CAR-0151/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 18 slides: 11 need a generated figure, 7 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- Male mannequin in #2A2A2A shorts, white with fine grey linework, faceless.
- Coloured muscles: none on item slides; on the cover as the table says.
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0151` builds slides 2, 5, 8, 9, 12, 15, 18. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 13, 14, 16, 17: send the **full, unshortened** text of `carousels/LW-CAR-0151/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0151 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0151` makes `LW-CAR-0151-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-RU.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `ranking every` / `row variation` (marker) / `(worst to best)` | rear three-quarter view, full body, bent over rowing a barbell to the stomach; mid back and lats filled #F26445 |
| 2 | tier | tile `F` + `tier` / `skip these` | — (script) |
| 3 | item | `#10` `renegade row` / `a plank and a row, both done badly.` / stars 1 | push-up position with hands on two dumbbells, one dumbbell pulled to the ribs, side view |
| 4 | item | `#9` `upright row` / `a row in name only.` / stars 1.5 | standing, barbell pulled to the chest with elbows high, front view |
| 5 | tier | tile `C` + `tier` / `you can do better` | — (script) |
| 6 | item | `#8` `inverted row` / `great for beginners, then it gets easy.` / stars 2.5 | hanging under a low bar in a rack, body straight, chest pulled to the bar, side view |
| 7 | item | `#7` `pendlay row` / `strict and explosive. better for strength than size.` / stars 2.5 | torso parallel to the floor, barbell starting from the floor, side view |
| 8 | **harda slide** | `the top 6 are next` 👀 / `rowing the same` / `weight since may?` (marker) / `harda shows last week’s sets, so you can beat them.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `solid picks` | — (script) |
| 10 | item | `#6` `barbell row` / `a thick back, if you stop standing up.` / stars 3 | bent over, barbell pulled to the stomach, side view |
| 11 | item | `#5` `meadows row` / `one end of a barbell, one happy lat.` / stars 3.5 | staggered stance next to a landmine barbell, pulling its end with one hand, side view |
| 12 | tier | tile `A` + `tier` / `worth your time` | — (script) |
| 13 | item | `#4` `single-arm dumbbell row` / `knee on the bench, pull to your hip.` / stars 4 | one knee and hand on a flat bench, dumbbell pulled to the hip, side view |
| 14 | item | `#3` `seated cable row` / `smooth from start to finish.` / stars 4.5 | seated at a cable row, V-handle at the stomach, rear three-quarter view |
| 15 | tier | tile `S` + `tier` / `the best of the best` | — (script) |
| 16 | item | `#2` `chest-supported t-bar row` / `go heavy without your lower back.` / stars 5 | lying chest-down on a T-bar row machine pad, pulling the handles, side view |
| 17 | item | `#1` `chest-supported machine row` / `just you and your back. nothing else to think about.` / stars 5 | seated in a row machine with the chest on the pad, elbows back, rear three-quarter view |
| 18 | ending | `thicker back? harda shows if the sets are there.` (marker: `if the sets are there.`) / `log your workouts and check your muscle balance.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-18.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0151-phone.zip`.
