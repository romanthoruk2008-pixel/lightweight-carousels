# Codex task — LW-CAR-0169 "exercises that look easy" (style S2)

First read `carousels/RUN-LIGHT-9.md` (how this run works). Exact copy: `carousels/LW-CAR-0169/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 19 slides: 12 need a generated figure, 7 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- Male mannequin in #2A2A2A shorts, white with fine grey linework, faceless.
- Coloured muscles: none on item slides; on the cover as the table says.
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0169` builds slides 2, 5, 8, 9, 12, 16, 19. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 13, 14, 15, 17, 18: send the **full, unshortened** text of `carousels/LW-CAR-0169/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0169 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0169` makes `LW-CAR-0169-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-LIGHT-9.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `exercises that` / `look easy` (marker) / `(until you try them)` | full body, side view, shaking in a wall sit against a plain light wall segment, arms crossed; quads filled #F26445 |
| 2 | tier | tile `F` + `tier` / `okay, these are easy` | — (script) |
| 3 | item | `#11` `seated calf raise` / `you could read a book here.` / stars 1 | seated calf raise machine, relaxed, side view |
| 4 | item | `#10` `glute bridge` / `comfortable, honestly.` / stars 1.5 | lying on a mat, knees bent, hips up, side view |
| 5 | tier | tile `C` + `tier` / `a little spicy` | — (script) |
| 6 | item | `#9` `bird dog` / `why am i wobbling?` / stars 2 | on hands and knees, opposite arm and leg stretched out, side view |
| 7 | item | `#8` `face pull` / `light weight, rude surprise.` / stars 2.5 | standing at a high cable, rope pulled to the face with elbows high, front three-quarter view |
| 8 | **harda slide** | `the top 7 are next` 👀 / `did you try one` / `just now?` (marker) / `write your time down. harda keeps it.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `wait, what?` | — (script) |
| 10 | item | `#7` `farmer’s carry` / `it’s just walking. with screaming hands.` / stars 3 | walking with a heavy dumbbell in each hand, side view |
| 11 | item | `#6` `plank` / `twenty seconds in, time stops.` / stars 3.5 | forearm plank on a mat, side view |
| 12 | tier | tile `A` + `tier` / `humbling` | — (script) |
| 13 | item | `#5` `dead hang` / `just hang there. just try.` / stars 4 | hanging from a pull-up bar with straight arms, front view |
| 14 | item | `#4` `hollow hold` / `lying down has never been this hard.` / stars 4 | lying on the back, arms and legs lifted off the floor, side view |
| 15 | item | `#3` `wall sit` / `a chair without the chair.` / stars 4.5 | back against a plain light wall segment, knees at 90 degrees, side view |
| 16 | tier | tile `S` + `tier` / `pure evil` | — (script) |
| 17 | item | `#2` `copenhagen plank` / `your inner thighs will write you a letter.` / stars 5 | side plank with the top foot on a bench, body straight, front view |
| 18 | item | `#1` `bulgarian split squat` / `one dumbbell, one leg, one regret.` / stars 5 | back foot on a bench, deep single-leg squat with dumbbells, side view |
| 19 | ending | `looks easy? log it. do it again next week.` (marker: `log it.`) / `harda keeps every set, even the humbling ones.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-19.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0169-phone.zip`.
