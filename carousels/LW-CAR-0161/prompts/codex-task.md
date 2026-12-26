# Codex task — LW-CAR-0161 "ranking every lunge" (style S2)

First read `carousels/RUN-RU.md` (how this run works). Exact copy: `carousels/LW-CAR-0161/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 18 slides: 11 need a generated figure, 7 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- Male mannequin in #2A2A2A shorts, white with fine grey linework, faceless.
- Coloured muscles: none on item slides; on the cover as the table says.
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0161` builds slides 2, 5, 8, 9, 12, 15, 18. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 13, 14, 16, 17: send the **full, unshortened** text of `carousels/LW-CAR-0161/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0161 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0161` makes `LW-CAR-0161-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-RU.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `ranking every` / `lunge` (marker) / `(worst to best)` | side view, full body, in a deep walking lunge with dumbbells at the sides; quads and glutes filled #F26445 (glutes as an overlay on the shorts) |
| 2 | tier | tile `F` + `tier` / `skip these` | — (script) |
| 3 | item | `#10` `jumping lunge` / `cardio that wanted to be leg day.` / stars 1 | mid-air in a split lunge position, side view |
| 4 | item | `#9` `curtsy lunge` / `tangled feet, not much load.` / stars 1.5 | one leg crossed behind the other in a low lunge, front view |
| 5 | tier | tile `C` + `tier` / `you can do better` | — (script) |
| 6 | item | `#8` `side lunge` / `a nice stretch. not a leg builder.` / stars 2 | wide side lunge onto one bent leg, front view |
| 7 | item | `#7` `front lunge` / `you spend half the rep hitting the brakes.` / stars 2.5 | stepping forward into a lunge with dumbbells, side view |
| 8 | **harda slide** | `the top 6 are next` 👀 / `#1 is the one` / `you’re avoiding.` (marker) / `harda knows when you last did it.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `solid picks` | — (script) |
| 10 | item | `#6` `walking lunge` / `great, if your gym has a hallway.` / stars 3 | deep walking lunge with dumbbells, front three-quarter view |
| 11 | item | `#5` `elevated front foot lunge` / `a small plate, a much deeper rep.` / stars 3.5 | front foot on a low plate, deep lunge, dumbbells at the sides, side view |
| 12 | tier | tile `A` + `tier` / `worth your time` | — (script) |
| 13 | item | `#4` `split squat` / `no steps, no wobble, just work.` / stars 4 | static split stance, back knee near the floor, dumbbells at the sides, side view |
| 14 | item | `#3` `reverse lunge` / `step back, not forward. so much smoother.` / stars 4 | stepping back into a lunge with dumbbells, side view |
| 15 | tier | tile `S` + `tier` / `the best of the best` | — (script) |
| 16 | item | `#2` `smith machine lunge` / `the bar balances. you push.` / stars 5 | reverse lunge inside a smith machine, bar on the shoulders, side view |
| 17 | item | `#1` `bulgarian split squat` / `worst part of your week. best part of your legs.` / stars 5 | back foot on a bench, deep single-leg squat with dumbbells, side view |
| 18 | ending | `harda counts your leg sets. all of them. yes, still two.` (marker: `your leg sets.`) / `log your workouts and check your muscle balance.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-18.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0161-phone.zip`.
