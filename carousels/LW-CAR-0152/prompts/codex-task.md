# Codex task — LW-CAR-0152 "ranking every deadlift" (style S2)

First read `carousels/RUN-RU.md` (how this run works). Exact copy: `carousels/LW-CAR-0152/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 18 slides: 11 need a generated figure, 7 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- Male mannequin in #2A2A2A shorts, white with fine grey linework, faceless.
- Coloured muscles: none on item slides; on the cover as the table says.
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0152` builds slides 2, 5, 8, 9, 12, 15, 18. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 13, 14, 16, 17: send the **full, unshortened** text of `carousels/LW-CAR-0152/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0152 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0152` makes `LW-CAR-0152-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-RU.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `ranking every` / `deadlift` (marker) / `(worst to best)` | front view, full body, standing tall at the top of a barbell deadlift with big plates; forearms, traps and quads filled #F26445 |
| 2 | tier | tile `F` + `tier` / `skip these` | — (script) |
| 3 | item | `#10` `bosu ball deadlift` / `circus tryouts are next door.` / stars 1 | standing on an upside-down half balance ball, holding a light barbell, side view |
| 4 | item | `#9` `behind-the-back deadlift` / `the bar hits your calves the whole way.` / stars 1.5 | barbell held behind the legs, knees bent, side view |
| 5 | tier | tile `C` + `tier` / `you can do better` | — (script) |
| 6 | item | `#8` `kettlebell deadlift` / `the best place to learn. then you outgrow it.` / stars 2 | hinged over one kettlebell between the feet, side view |
| 7 | item | `#7` `snatch-grip deadlift` / `your grip quits long before your back.` / stars 2.5 | barbell deadlift with a very wide grip, front view |
| 8 | **harda slide** | `the top 6 are next` 👀 / `what’s your` / `best deadlift?` (marker) / `if you had to think, log it in harda.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `solid picks` | — (script) |
| 10 | item | `#6` `rack pull` / `huge numbers, short trip.` / stars 3 | barbell starting from safety pins at knee height in a rack, side view |
| 11 | item | `#5` `sumo deadlift` / `yes, it counts. no, we won’t discuss it.` / stars 3 | wide stance deadlift, hands inside the knees, front view |
| 12 | tier | tile `A` + `tier` / `worth your time` | — (script) |
| 13 | item | `#4` `trap bar deadlift` / `handles at your sides. easy to learn, easy to love.` / stars 4 | standing inside a hexagonal trap bar, lifting it, front three-quarter view |
| 14 | item | `#3` `stiff-leg deadlift` / `nearly straight legs, hamstrings on fire.` / stars 4 | nearly straight legs, barbell near the shins, flat back, side view |
| 15 | tier | tile `S` + `tier` / `the best of the best` | — (script) |
| 16 | item | `#2` `conventional deadlift` / `the classic. nothing feels stronger.` / stars 5 | barbell just off the floor, hands outside the knees, side view |
| 17 | item | `#1` `romanian deadlift` / `hips back, slow down. the muscle builder of the family.` / stars 5 | barbell at mid-shin, hips pushed back, soft knees, side view |
| 18 | ending | `harda remembers every pull. even the ugly ones.` (marker: `every pull.`) / `log your sets and see your numbers climb.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-18.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0152-phone.zip`.
