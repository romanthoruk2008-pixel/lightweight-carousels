# Codex task — LW-CAR-0171 "cheat meals tier list" (style S2)

First read `carousels/RUN-LIGHT-9.md` (how this run works). Exact copy: `carousels/LW-CAR-0171/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 24 slides: 17 need a generated figure, 7 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- Male mannequin in #2A2A2A shorts, white with fine grey linework, faceless.
- Coloured muscles: none on item slides; on the cover as the table says.
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0171` builds slides 2, 6, 10, 11, 16, 20, 24. Do not generate these.
2. For each of the slides 1, 3, 4, 5, 7, 8, 9, 12, 13, 14, 15, 17, 18, 19, 21, 22, 23: send the **full, unshortened** text of `carousels/LW-CAR-0171/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0171 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0171` makes `LW-CAR-0171-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-LIGHT-9.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `cheat meals` / `tier list` (marker) / `(no regrets)` | front view from the waist up, holding a big burger in natural colours with both hands; no coloured muscles |
| 2 | tier | tile `F` + `tier` / `not worth it` | — (script) |
| 3 | item | `#16` `rice cake with chocolate` / `that’s not a cheat. that’s a cry for help.` / stars 1 | holding one plain rice cake with a thin chocolate layer, front view, from the waist up |
| 4 | item | `#15` `diet ice cream` / `tastes like cold air.` / stars 1 | holding a small plain tub and a spoon, front view, from the waist up |
| 5 | item | `#14` `gas station sandwich` / `brave. very brave.` / stars 1.5 | holding a plain wrapped triangle sandwich, front view, from the waist up |
| 6 | tier | tile `C` + `tier` / `it’s okay` | — (script) |
| 7 | item | `#13` `cereal at midnight` / `three bowls. nobody saw.` / stars 2 | eating from a bowl of cereal in one hand, front view, from the waist up |
| 8 | item | `#12` `popcorn` / `half of it is on the floor.` / stars 2 | holding a plain popcorn bucket, front view, from the waist up |
| 9 | item | `#11` `hot dog` / `gone in four bites.` / stars 2.5 | holding a hot dog, front view, from the waist up |
| 10 | **harda slide** | `the top 10 are next` 👀 / `eat first.` / `lift tomorrow.` (marker) / `harda will be there. it doesn’t judge.` | — (script, phone strip) |
| 11 | tier | tile `B` + `tier` / `good choice` | — (script) |
| 12 | item | `#10` `fried chicken` / `technically protein.` / stars 3 | holding a fried chicken drumstick, front view, from the waist up |
| 13 | item | `#9` `donuts` / `one is a snack. six is a lifestyle.` / stars 3 | holding an open plain box with donuts, front view, from the waist up |
| 14 | item | `#8` `pancakes` / `breakfast that needs a nap.` / stars 3.5 | holding a plate with a stack of pancakes, front view, from the waist up |
| 15 | item | `#7` `nachos` / `the best one is always at the bottom.` / stars 3.5 | holding a plate of nachos with cheese, front view, from the waist up |
| 16 | tier | tile `A` + `tier` / `great choice` | — (script) |
| 17 | item | `#6` `pasta` / `call it carb loading.` / stars 4 | twisting spaghetti on a fork over a plate, front view, from the waist up |
| 18 | item | `#5` `ice cream, the real one` / `straight from the tub. as intended.` / stars 4 | holding a plain tub with scoops of ice cream and a spoon, front view, from the waist up |
| 19 | item | `#4` `tacos` / `you ordered three. you wanted eight.` / stars 4.5 | holding a taco in each hand, front view, from the waist up |
| 20 | tier | tile `S` + `tier` / `worth every bite` | — (script) |
| 21 | item | `#3` `sushi` / `expensive, clean, and you’re still hungry.` / stars 5 | holding a plate of sushi and chopsticks, front view, from the waist up |
| 22 | item | `#2` `burger and fries` / `the classic. nobody has ever been sad here.` / stars 5 | holding a tray with a burger and fries, front view, from the waist up |
| 23 | item | `#1` `pizza` / `the king. we don’t take questions.` / stars 5 | seated at a small table with a whole pizza, lifting one slice, front view |
| 24 | ending | `one meal won’t ruin it. one skipped month will.` (marker: `one skipped month will.`) / `log your workouts in harda and keep going.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-24.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0171-phone.zip`.
