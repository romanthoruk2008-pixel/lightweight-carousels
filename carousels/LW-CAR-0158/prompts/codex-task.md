# Codex task — LW-CAR-0158 "gym outfits tier list" (style S2)

First read `carousels/RUN-RU.md` (how this run works). Exact copy: `carousels/LW-CAR-0158/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 18 slides: 11 need a generated figure, 7 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- Mannequins in plain white t-shirts and #2A2A2A shorts, as in LW-CAR-0076, white with fine grey linework, faceless.
- Coloured muscles: none on item slides; on the cover as the table says.
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0158` builds slides 2, 5, 8, 9, 12, 15, 18. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 13, 14, 16, 17: send the **full, unshortened** text of `carousels/LW-CAR-0158/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0158 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0158` makes `LW-CAR-0158-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-RU.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `gym outfits` / `tier list` (marker) / `(be honest)` | full body, front view, standing in an oversized plain hoodie and shorts with a gym bag on one shoulder; no coloured muscles |
| 2 | tier | tile `F` + `tier` / `go home and change` | — (script) |
| 3 | item | `#10` `jeans` / `no pair has ever survived a squat.` / stars 1 | squatting in dark grey jeans and a plain white t-shirt, side view |
| 4 | item | `#9` `flip-flops` / `one dropped plate away from regret.` / stars 1 | standing in shorts, plain t-shirt and black flip-flops, a weight plate on the floor nearby, front view |
| 5 | tier | tile `C` + `tier` / `it’s a choice` | — (script) |
| 6 | item | `#8` `brand-new everything` / `the tags came off in the parking lot.` / stars 2 | standing stiffly in a perfectly matching dark set, new shoes and a towel, front view |
| 7 | item | `#7` `the tank with no sides` / `at this point, it’s a necklace.` / stars 2.5 | wearing a very loose stringer tank top, front three-quarter view |
| 8 | **harda slide** | `the top 6 are next` 👀 / `dressed for it?` / `now lift.` (marker) / `harda doesn’t judge outfits. only skipped leg days.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `solid` | — (script) |
| 10 | item | `#6` `a football shirt` / `your team lost. you still showed up.` / stars 3 | wearing a plain football jersey without text or logos, holding a dumbbell, front view |
| 11 | item | `#5` `the plain black t-shirt` / `you own nine of them.` / stars 3.5 | standing in a plain black t-shirt and shorts, front view |
| 12 | tier | tile `A` + `tier` / `great` | — (script) |
| 13 | item | `#4` `the pump cover` / `it comes off after set two. we all know.` / stars 4 | pulling an oversized grey t-shirt off over a tank top, front view |
| 14 | item | `#3` `an old band t-shirt` / `older than half the people in here.` / stars 4 | wearing a faded plain t-shirt with a worn collar, curling a dumbbell, front view |
| 15 | tier | tile `S` + `tier` / `elite` | — (script) |
| 16 | item | `#2` `the 10-year-old hoodie` / `three holes in it. strongest person in the room.` / stars 5 | deadlifting in an old hoodie with small holes and the hood up, side view |
| 17 | item | `#1` `whatever was clean` / `you showed up. that’s the whole outfit.` / stars 5 | standing relaxed in a wrinkled plain t-shirt, mismatched socks and shorts, front view |
| 18 | ending | `wear anything. just log the workout.` (marker: `log the workout.`) / `harda tracks every set and shows your muscle balance.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-18.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0158-phone.zip`.
