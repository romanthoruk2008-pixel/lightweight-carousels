# Codex task — LW-CAR-0172 "gym equipment tier list" (style S2)

First read `carousels/RUN-LIGHT-9.md` (how this run works). Exact copy: `carousels/LW-CAR-0172/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 20 slides: 13 need a generated figure, 7 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- Male mannequin in #2A2A2A shorts, white with fine grey linework, faceless.
- Coloured muscles: none on item slides; on the cover as the table says.
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0172` builds slides 2, 5, 8, 9, 13, 17, 20. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 12, 14, 15, 16, 18, 19: send the **full, unshortened** text of `carousels/LW-CAR-0172/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0172 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0172` makes `LW-CAR-0172-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-LIGHT-9.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `gym equipment` / `tier list` (marker) / `(if you could keep one)` | full body, front view, standing with crossed arms between a dumbbell rack on one side and a cable tower on the other; no coloured muscles |
| 2 | tier | tile `F` + `tier` / `nobody would notice` | — (script) |
| 3 | item | `#12` `the ab roller chair` / `it’s been a coat rack for years.` / stars 1 | sitting confused on an old-fashioned ab chair machine, side view |
| 4 | item | `#11` `balance ball` / `mostly for sitting and bouncing.` / stars 1.5 | sitting on a large plain grey exercise ball, front view |
| 5 | tier | tile `C` + `tier` / `nice to have` | — (script) |
| 6 | item | `#10` `battle ropes` / `great for videos.` / stars 2 | half squat, making waves with two heavy ropes, front view |
| 7 | item | `#9` `resistance bands` / `perfect for hotels.` / stars 2.5 | standing on a band, curling it, front view |
| 8 | **harda slide** | `the top 8 are next` 👀 / `pick only one.` / `now track it.` (marker) / `harda logs every machine and every dumbbell.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `useful` | — (script) |
| 10 | item | `#8` `kettlebells` / `fun, and there’s only one heavy enough.` / stars 3 | kettlebell swing at chest height, side view |
| 11 | item | `#7` `smith machine` / `hated online, always busy.` / stars 3.5 | squatting in a smith machine, side view |
| 12 | item | `#6` `leg press` / `no bad days on this one.` / stars 3.5 | 45-degree leg press, knees bent, side view |
| 13 | tier | tile `A` + `tier` / `hard to live without` | — (script) |
| 14 | item | `#5` `pull-up bar` / `one metal bar, one big back.` / stars 4 | pull-up with the chin over the bar, rear view |
| 15 | item | `#4` `barbell and rack` / `the reason gyms exist.` / stars 4.5 | barbell back squat in a rack, side view |
| 16 | item | `#3` `adjustable bench` / `you only notice it when they’re all taken.` / stars 4.5 | incline dumbbell press on an adjustable bench, side view |
| 17 | tier | tile `S` + `tier` / `touch it and we fight` | — (script) |
| 18 | item | `#2` `cable machine` / `every muscle, one machine, endless line.` / stars 5 | standing at a cable tower, pulling a handle, front three-quarter view |
| 19 | item | `#1` `dumbbells` / `if you keep one thing, keep these.` / stars 5 | standing in front of a dumbbell rack, holding two dumbbells at the sides, front view |
| 20 | ending | `any equipment works. if you track it.` (marker: `if you track it.`) / `harda logs every set and shows your muscle balance.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-20.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0172-phone.zip`.
