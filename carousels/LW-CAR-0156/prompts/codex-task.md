# Codex task — LW-CAR-0156 "what you do between sets" (style S2)

First read `carousels/RUN-RU.md` (how this run works). Exact copy: `carousels/LW-CAR-0156/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 18 slides: 11 need a generated figure, 7 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- Mannequins in plain white t-shirts and #2A2A2A shorts, as in LW-CAR-0076, white with fine grey linework, faceless.
- Coloured muscles: none on item slides; on the cover as the table says.
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0156` builds slides 2, 5, 8, 9, 12, 15, 18. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 13, 14, 16, 17: send the **full, unshortened** text of `carousels/LW-CAR-0156/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0156 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0156` makes `LW-CAR-0156-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-RU.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `what you do` / `between sets` (marker) / `(ranked)` | full body, seated on a flat bench, elbows on the knees, looking down at a plain black phone, a barbell on the rack behind; no coloured muscles |
| 2 | tier | tile `F` + `tier` / `your set got cold` | — (script) |
| 3 | item | `#10` `a full phone call` / `the bench is not your office.` / stars 1 | seated on a bench, talking on a plain phone, one hand gesturing, front three-quarter view |
| 4 | item | `#9` `ten minutes of scrolling` / `“just one more video.”` / stars 1 | lying on a flat bench, holding a plain phone above the face, side view |
| 5 | tier | tile `C` + `tier` / `we’ve all done it` | — (script) |
| 6 | item | `#8` `flexing in the mirror` / `just checking. for the fifth time.` / stars 2 | flexing one biceps in front of a plain standing mirror, rear three-quarter view |
| 7 | item | `#7` `a lap around the gym` / `you’re not going anywhere. you have a route.` / stars 2.5 | walking with hands on the hips past a dumbbell rack, side view |
| 8 | **harda slide** | `the top 6 are next` 👀 / `#1 takes` / `ten seconds.` (marker) / `and almost nobody does it.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `fair enough` | — (script) |
| 10 | item | `#6` `drinking water` / `the most respected reason to rest.` / stars 3 | standing, drinking from a plain bottle, side view |
| 11 | item | `#5` `picking the next song` / `the wrong song can end a set.` / stars 3.5 | standing with black over-ear headphones, tapping a plain phone, front view |
| 12 | tier | tile `A` + `tier` / `good` | — (script) |
| 13 | item | `#4` `letting someone work in` / `you rest, they lift. everybody wins.` / stars 4 | one figure stepping aside with an open hand while a second figure curls a dumbbell, front view |
| 14 | item | `#3` `actually resting` / `sit down. breathe. that’s the job.` / stars 4.5 | seated on a bench, hands on the knees, looking forward, front view |
| 15 | tier | tile `S` + `tier` / `pro` | — (script) |
| 16 | item | `#2` `setting up the next set` / `plates on, clips on, ready to go.` / stars 5 | sliding a plate onto a barbell in a rack, side view |
| 17 | item | `#1` `writing down your set` / `ten seconds now, a better workout next week.` / stars 5 | standing next to a rack, typing on a plain phone (screen not visible), front three-quarter view |
| 18 | ending | `spend ten seconds in harda. then go back to scrolling.` (marker: `ten seconds in harda.`) / `log each set while you rest.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-18.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0156-phone.zip`.
