# Codex task — LW-CAR-0149 "lower back tier list" (style S2)

First read `carousels/RUN-RU.md` (how this run works). Exact copy: `carousels/LW-CAR-0149/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 12 slides: 6 need a generated figure, 6 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- Male mannequin in #2A2A2A shorts, white with fine grey linework, faceless.
- Coloured muscles: none on item slides; on the cover as the table says.
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0149` builds slides 2, 4, 6, 8, 10, 12. Do not generate these.
2. For each of the slides 1, 3, 5, 7, 9, 11: send the **full, unshortened** text of `carousels/LW-CAR-0149/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0149 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0149` makes `LW-CAR-0149-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-RU.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `lower back` / `tier list` (marker) / `(the muscle you forgot)` | rear view, full body, standing tall with hands on the hips; lower back muscles along the spine filled #F26445 |
| 2 | tier | tile `F` + `tier` / `skip these` | — (script) |
| 3 | item | `#5` `side bends` / `that’s your obliques. wrong side of the body.` / stars 1 | standing, bending sideways with one dumbbell, front view |
| 4 | tier | tile `C` + `tier` / `you can do better` | — (script) |
| 5 | item | `#4` `superman hold` / `a fine start. you’ll outgrow it fast.` / stars 2.5 | lying face-down on a mat, arms and legs lifted off the floor, side view |
| 6 | tier | tile `B` + `tier` / `solid picks` | — (script) |
| 7 | item | `#3` `good morning` / `it works. start light and learn the hinge first.` / stars 3.5 | barbell on the upper back, hips pushed back, torso leaning forward with a flat back, side view |
| 8 | tier | tile `A` + `tier` / `worth your time` | — (script) |
| 9 | item | `#2` `romanian deadlift` / `your hamstrings move, your lower back holds it all.` / stars 4.5 | barbell at mid-shin, hips back, flat back, side view |
| 10 | tier | tile `S` + `tier` / `train your lower back on this` | — (script) |
| 11 | item | `#1` `back extension` / `the one where your lower back is the star.` / stars 5 | on a 45-degree back extension bench, body in a straight line, arms crossed on the chest, side view |
| 12 | ending | `your lower back called. harda has the log.` (marker: `harda has the log.`) / `track every set and see which muscles you forget.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-12.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0149-phone.zip`.
