# Codex task — LW-CAR-0187 "winter arc excuses tier list" (style S3, winter)

First read `carousels/RUN-WINTER-2.md` (how this run works). Exact copy: `carousels/LW-CAR-0187/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 18 slides: 11 need a generated figure, 7 are built completely by the script. The look: a black winter night with falling snow, the white line-drawn shirtless figure in front of it, white text, coral marker strip behind the lower part of the words. The script builds the snow and all text; the image tool draws only the figure.

## Figures
- Shirtless male mannequin in charcoal shorts, white with fine grey linework, faceless.
- Coloured muscles: none on item slides; on the cover as the table says.
- Mid-grey equipment that stays visible on black, no brands or readable text. Transparent or flat #0D0E12 background, no snow in the generated image.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0187` builds slides 2, 5, 8, 9, 12, 15, 18. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 13, 14, 16, 17: send the **full, unshortened** text of `carousels/LW-CAR-0187/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0187 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0187` makes `LW-CAR-0187-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-WINTER-2.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `winter arc excuses` / `tier list` (marker) / `(we’ve heard them all)` | full body, front view, shrugging with both palms up, standing in ankle-deep snow, a plain gym bag on the ground; no coloured muscles |
| 2 | tier | tile `F` + `tier` / `not even close` | — (script) |
| 3 | item | `#10` `“it’s dark outside”` / `the gym has lamps.` / stars 1 | pointing up at the dark with one arm, front view |
| 4 | item | `#9` `“it’s too cold”` / `it’s warm inside. that’s the whole point.` / stars 1 | hugging the body with both arms and shivering, standing in ankle-deep snow, front view |
| 5 | tier | tile `C` + `tier` / `we’ve all said it` | — (script) |
| 6 | item | `#8` `“i’ll start in january”` / `which january?` / stars 2 | lying on a plain sofa with one arm behind the head, relaxed, side view |
| 7 | item | `#7` `“my hoodie is in the wash”` / `so is your discipline.` / stars 2.5 | standing next to a plain washing machine, one hand on top of it, front view |
| 8 | **harda slide** | `the top 6 are next` 👀 / `your excuse` / `isn’t in the log.` (marker) / `harda only counts the workouts you did.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `almost` | — (script) |
| 10 | item | `#6` `“the gym is packed”` / `january people. give them three weeks.` / stars 3 | waiting with crossed arms next to a second figure seated on a bench press, front three-quarter view |
| 11 | item | `#5` `“it’s the holidays”` / `the gym is open. your uncle is still talking. go.` / stars 3.5 | seated at a small table with a full plate of food in natural colours, holding the stomach, front view |
| 12 | tier | tile `A` + `tier` / `fair` | — (script) |
| 13 | item | `#4` `“the roads are icy”` / `okay. push-ups at home, then.` / stars 4 | slipping with one leg in the air and arms out, on a small patch of ice, side view |
| 14 | item | `#3` `“my legs still hurt”` / `then it’s upper body day. nice try.` / stars 4.5 | walking stiffly with one hand on the thigh, front view; quads filled #F26445 |
| 15 | tier | tile `S` + `tier` / `valid` | — (script) |
| 16 | item | `#2` `“i have a fever”` / `go to bed. that’s an order.` / stars 5 | lying in a simple bed under a plain blanket with a folded cloth on the forehead, side view |
| 17 | item | `#1` `“i already went today”` / `sorry. carry on, champ.` / stars 5 | standing with a plain towel around the neck and a gym bag in one hand, relaxed, front view |
| 18 | ending | `one workout beats ten good excuses. log it.` (marker: `log it.`) / `harda tracks every set, even the lazy ones.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-18.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0187-phone.zip`.
