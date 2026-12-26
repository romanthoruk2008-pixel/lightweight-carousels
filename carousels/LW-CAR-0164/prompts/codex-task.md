# Codex task — LW-CAR-0164 "ranking every lateral raise" (style S2)

First read `carousels/RUN-RU.md` (how this run works). Exact copy: `carousels/LW-CAR-0164/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 18 slides: 11 need a generated figure, 7 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- Male mannequin in #2A2A2A shorts, white with fine grey linework, faceless.
- Coloured muscles: none on item slides; on the cover as the table says.
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0164` builds slides 2, 5, 8, 9, 12, 15, 18. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 13, 14, 16, 17: send the **full, unshortened** text of `carousels/LW-CAR-0164/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0164 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0164` makes `LW-CAR-0164-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-RU.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `ranking every` / `lateral raise` (marker) / `(worst to best)` | front view from the waist up, both arms out to the sides at shoulder height with dumbbells; side delts filled #F26445 |
| 2 | tier | tile `F` + `tier` / `skip these` | — (script) |
| 3 | item | `#10` `the full-body swing` / `that’s your lower back lifting.` / stars 1 | leaning back and swinging two heavy dumbbells out to the sides, side view |
| 4 | item | `#9` `band raise` / `nothing at the bottom, everything at the top.` / stars 1.5 | standing on a resistance band, arms out to the sides, front view |
| 5 | tier | tile `C` + `tier` / `you can do better` | — (script) |
| 6 | item | `#8` `bent-arm raise` / `shorter arms, heavier weights, same ego.` / stars 2 | elbows bent 90 degrees, dumbbells raised to the sides, front view |
| 7 | item | `#7` `seated dumbbell raise` / `no leg drive. suddenly those are heavy.` / stars 2.5 | seated on the end of a bench, arms out to the sides with dumbbells, front view |
| 8 | **harda slide** | `the top 6 are next` 👀 / `light weights,` / `big shoulders.` (marker) / `harda shows every extra rep you add.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `solid picks` | — (script) |
| 10 | item | `#6` `standing dumbbell raise` / `the classic. lower it slower than you lift it.` / stars 3 | standing, arms out to the sides with dumbbells, front view |
| 11 | item | `#5` `leaning dumbbell raise` / `hold a rack and lean away. more work per rep.` / stars 3.5 | one hand on a rack, body leaning away, other arm raised to the side with a dumbbell, front view |
| 12 | tier | tile `A` + `tier` / `worth your time` | — (script) |
| 13 | item | `#4` `lying incline raise` / `sideways on a bench. take half your usual weight.` / stars 4 | lying sideways on an incline bench, top arm raising a dumbbell, front view |
| 14 | item | `#3` `behind-the-back cable` / `the cable runs behind you. a great stretch.` / stars 4.5 | standing sideways to a low cable, cable running behind the body, outer arm raised to the side, front view |
| 15 | tier | tile `S` + `tier` / `the best of the best` | — (script) |
| 16 | item | `#2` `machine lateral raise` / `elbows on the pads, push out, done.` / stars 5 | seated in a lateral raise machine, elbows on the pads, arms raised, front view |
| 17 | item | `#1` `wrist-height cable` / `set the cable at your hand, not at the floor.` / stars 5 | standing sideways to a cable set at wrist height, outer arm raised to the side, front view |
| 18 | ending | `side delts love more sets. harda counts them.` (marker: `harda counts them.`) / `log your workouts and check your muscle balance.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-18.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0164-phone.zip`.
