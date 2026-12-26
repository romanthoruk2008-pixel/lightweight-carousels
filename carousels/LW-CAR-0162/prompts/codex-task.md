# Codex task — LW-CAR-0162 "ranking every hip thrust" (style S2)

First read `carousels/RUN-RU.md` (how this run works). Exact copy: `carousels/LW-CAR-0162/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 18 slides: 11 need a generated figure, 7 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- **female** mannequin in a #2A2A2A sports bra and shorts, as in LW-CAR-0027, white with fine grey linework, faceless.
- Coloured muscles: none on item slides; on the cover as the table says.
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0162` builds slides 2, 5, 8, 9, 12, 15, 18. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 13, 14, 16, 17: send the **full, unshortened** text of `carousels/LW-CAR-0162/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0162 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0162` makes `LW-CAR-0162-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-RU.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `ranking every` / `hip thrust` (marker) / `(worst to best)` | front three-quarter view, full body, shoulders on a bench, barbell with a pad on the hips, hips locked out; glutes filled #F26445 as an overlay on the shorts |
| 2 | tier | tile `F` + `tier` / `skip these` | — (script) |
| 3 | item | `#10` `banded floor bridge` / `a warm-up. a good one, but a warm-up.` / stars 1 | lying on the floor, band around the thighs, hips up, side view |
| 4 | item | `#9` `stability ball hip thrust` / `congrats, now you’re training balance.` / stars 1.5 | shoulders on a large plain grey ball, hips up, side view |
| 5 | tier | tile `C` + `tier` / `you can do better` | — (script) |
| 6 | item | `#8` `frog pump` / `looks odd, burns a lot, loads nothing.` / stars 2 | lying on the back, soles of the feet together, knees out, hips up, front three-quarter view |
| 7 | item | `#7` `single-leg bridge` / `works at home, until it doesn’t.` / stars 2.5 | lying on the floor, one leg straight in the air, hips up, side view |
| 8 | **harda slide** | `the top 6 are next` 👀 / `add 2 reps` / `every week.` (marker) / `harda remembers where you stopped.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `solid picks` | — (script) |
| 10 | item | `#6` `dumbbell hip thrust` / `easy setup. then you run out of dumbbells.` / stars 3 | shoulders on a bench, one dumbbell on the hips, hips up, side view |
| 11 | item | `#5` `b-stance hip thrust` / `one leg pushes, one leg helps.` / stars 3.5 | shoulders on a bench, one foot further forward on its heel, hips up, side view |
| 12 | tier | tile `A` + `tier` / `worth your time` | — (script) |
| 13 | item | `#4` `kas glute bridge` / `tiny range, slow reps, all glutes.` / stars 4 | shoulders on a bench, barbell on the hips, hips just below lockout, side view |
| 14 | item | `#3` `barbell hip thrust` / `the original. bring a pad.` / stars 4.5 | shoulders on a bench, loaded barbell with a thick pad on the hips, hips locked out, side view |
| 15 | tier | tile `S` + `tier` / `the best of the best` | — (script) |
| 16 | item | `#2` `smith machine hip thrust` / `the bar can’t roll away. just push.` / stars 5 | shoulders on a bench under a smith machine bar, hips locked out, side view |
| 17 | item | `#1` `hip thrust machine` / `sit, strap in, go. no setup at all.` / stars 5 | in a hip thrust machine with the belt over the hips, hips locked out, side view |
| 18 | ending | `your glutes grow when your numbers do. track both.` (marker: `track both.`) / `harda logs every set and shows if your legs keep up.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-18.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0162-phone.zip`.
