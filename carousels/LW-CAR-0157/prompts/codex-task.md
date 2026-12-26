# Codex task — LW-CAR-0157 "gym compliments tier list" (style S2)

First read `carousels/RUN-RU.md` (how this run works). Exact copy: `carousels/LW-CAR-0157/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 18 slides: 11 need a generated figure, 7 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- Mannequins in plain white t-shirts and #2A2A2A shorts, as in LW-CAR-0076, white with fine grey linework, faceless.
- Coloured muscles: none on item slides; on the cover as the table says.
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0157` builds slides 2, 5, 8, 9, 12, 15, 18. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 13, 14, 16, 17: send the **full, unshortened** text of `carousels/LW-CAR-0157/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0157 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0157` makes `LW-CAR-0157-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-RU.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `gym compliments` / `tier list` (marker) / `(which one made your week?)` | two figures in the gym from the waist up, one pointing with approval at the other, who shyly scratches the back of the head; no coloured muscles |
| 2 | tier | tile `F` + `tier` / `thanks, i guess` | — (script) |
| 3 | item | `#10` `“wait, you work out?”` / `three years. but thanks.` / stars 1 | one figure looking surprised at a second figure holding a gym bag, front view |
| 4 | item | `#9` `“you look tired”` / `it’s called leg day.` / stars 1.5 | a figure leaning on a squat rack, exhausted, a second figure looking at them, front view |
| 5 | tier | tile `C` + `tier` / `nice try` | — (script) |
| 6 | item | `#8` `“don’t get too big”` / `not a risk, but thank you.` / stars 2 | one figure holding up a warning finger, the second one flexing a small biceps, front view |
| 7 | item | `#7` `“nice shoes”` / `you wanted to hear about your back.` / stars 2.5 | one figure pointing down at the plain white shoes of a second figure, front view |
| 8 | **harda slide** | `the top 6 are next` 👀 / `want to hear #1?` / `earn it.` (marker) / `harda logs every set until somebody notices.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `we’ll take it` | — (script) |
| 10 | item | `#6` `“can you open this jar?”` / `finally, a real test.` / stars 3 | twisting the lid of a plain jar with both hands, front view, from the waist up |
| 11 | item | `#5` `“how many sets left?”` / `not a compliment. you’ll still count it.` / stars 3.5 | a figure waiting with crossed arms next to a second figure seated on a bench press, front three-quarter view |
| 12 | tier | tile `A` + `tier` / `a great day` | — (script) |
| 13 | item | `#4` `“can you show me how?”` / `you’ve waited your whole life for this one.` / stars 4 | one figure showing a second figure how to hold a dumbbell, front view |
| 14 | item | `#3` `“what’s your routine?”` / `you have a twenty-minute answer ready.` / stars 4.5 | one figure talking with open hands, the second one listening and holding a water bottle, front view |
| 15 | tier | tile `S` + `tier` / `you’ll never forget it` | — (script) |
| 16 | item | `#2` `“is that your warm-up?”` / `it was your top set. say yes.` / stars 5 | a figure standing over a heavily loaded barbell while a second figure points at it, front view |
| 17 | item | `#1` `“did you get bigger?”` / `you’ll think about this for ten years.` / stars 5 | a proud figure with chest out and hands on the hips, a second figure pointing at their arm, front view |
| 18 | ending | `get more compliments. track more sets.` (marker: `track more sets.`) / `harda logs your workouts and shows your progress.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-18.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0157-phone.zip`.
