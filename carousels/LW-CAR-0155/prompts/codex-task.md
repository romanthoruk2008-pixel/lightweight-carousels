# Codex task — LW-CAR-0155 "protein sources tier list" (style S2)

First read `carousels/RUN-RU.md` (how this run works). Exact copy: `carousels/LW-CAR-0155/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 24 slides: 17 need a generated figure, 7 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- Male mannequin in #2A2A2A shorts, white with fine grey linework, faceless.
- Coloured muscles: none on item slides; on the cover as the table says.
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0155` builds slides 2, 6, 10, 11, 16, 20, 24. Do not generate these.
2. For each of the slides 1, 3, 4, 5, 7, 8, 9, 12, 13, 14, 15, 17, 18, 19, 21, 22, 23: send the **full, unshortened** text of `carousels/LW-CAR-0155/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0155 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0155` makes `LW-CAR-0155-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-RU.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `protein sources` / `tier list` (marker) / `(in our opinion)` | front view from the waist up, one arm flexed, the other hand holding a black frying pan with two fried eggs in natural colours; no coloured muscles |
| 2 | tier | tile `F` + `tier` / `nice try` | — (script) |
| 3 | item | `#16` `protein cookies` / `a cookie with good marketing.` / stars 1 | holding up one plain cookie and looking at it, front view, from the waist up |
| 4 | item | `#15` `peanut butter` / `it’s mostly fat. delicious fat.` / stars 1 | eating from a plain jar of peanut butter with a spoon, front view, from the waist up |
| 5 | item | `#14` `protein chips` / `you came for chips. be honest.` / stars 1.5 | hand inside a plain unlabelled chip bag, front view, from the waist up |
| 6 | tier | tile `C` + `tier` / `it’s complicated` | — (script) |
| 7 | item | `#13` `bacon` / `more flavor than protein.` / stars 2 | holding a plate with crispy bacon strips, front view, from the waist up |
| 8 | item | `#12` `protein bar` / `fine in a rush. not dinner.` / stars 2 | from the waist up, side view, holding a small chocolate protein snack bar (candy-bar size, FOOD, one bite missing, plain wrapper peeled down) in one hand close to the face, about to bite it; no gym equipment, no barbell, no dumbbell |
| 9 | item | `#11` `beans` / `cheap and filling. tell your friends first.` / stars 2.5 | holding a bowl of beans, front view, from the waist up |
| 10 | **harda slide** | `the top 10 are next` 👀 / `food is step one.` / `training is step two.` (marker) / `you cook. harda logs the sets.` | — (script, phone strip) |
| 11 | tier | tile `B` + `tier` / `solid` | — (script) |
| 12 | item | `#10` `tofu` / `tastes like whatever you do to it.` / stars 3 | holding a plate with cubes of tofu, front view, from the waist up |
| 13 | item | `#9` `cottage cheese` / `weird texture, great protein.` / stars 3 | holding a plain tub of cottage cheese and a spoon, front view, from the waist up |
| 14 | item | `#8` `canned tuna` / `cheap, easy, and the whole office knows.` / stars 3.5 | holding an open plain can of tuna and a fork, front view, from the waist up |
| 15 | item | `#7` `protein shake` / `two minutes, done. not a personality.` / stars 3.5 | drinking from a plain black shaker, side view, from the waist up |
| 16 | tier | tile `A` + `tier` / `great` | — (script) |
| 17 | item | `#6` `salmon` / `tasty, fancy, hard on the wallet.` / stars 4 | holding a plate with a salmon fillet, front view, from the waist up |
| 18 | item | `#5` `lean beef` / `burgers count if you cook them.` / stars 4 | holding a plate with a lean steak, front view, from the waist up |
| 19 | item | `#4` `greek yogurt` / `breakfast, snack and dessert in one tub.` / stars 4.5 | holding a bowl of plain yogurt and a spoon, front view, from the waist up |
| 20 | tier | tile `S` + `tier` / `undefeated` | — (script) |
| 21 | item | `#3` `chicken thighs` / `the juicy one. dry chicken is a choice.` / stars 5 | holding a plate with roasted chicken thighs, front view, from the waist up |
| 22 | item | `#2` `eggs` / `cheap, fast, good at any hour.` / stars 5 | holding a plate with three fried eggs, front view, from the waist up |
| 23 | item | `#1` `chicken breast` / `boring. undefeated.` / stars 5 | seated at a small table with a plate of grilled chicken breast, knife and fork in hand, front view |
| 24 | ending | `you handle the chicken. harda handles the sets.` (marker: `harda handles the sets.`) / `log your workouts and see your progress.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-24.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0155-phone.zip`.
