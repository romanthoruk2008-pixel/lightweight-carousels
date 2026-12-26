# Codex task — LW-CAR-0146 "chest tier list no barbell" (style S2)

First read `carousels/RUN-RU.md` (how this run works). Exact copy: `carousels/LW-CAR-0146/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 20 slides: 13 need a generated figure, 7 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- Male mannequin in #2A2A2A shorts, white with fine grey linework, faceless.
- Coloured muscles: on every item slide the chest: filled #F26445 (this makes the remake look new).
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0146` builds slides 2, 5, 8, 9, 13, 17, 20. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 12, 14, 15, 16, 18, 19: send the **full, unshortened** text of `carousels/LW-CAR-0146/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0146 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0146` makes `LW-CAR-0146-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-RU.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `chest tier list` / `no barbell` (marker) / `(dumbbells only)` | front three-quarter view, lying on a low incline bench, two dumbbells at the bottom of a press beside the chest; chest filled #F26445 |
| 2 | tier | tile `F` + `tier` / `skip these` | — (script) |
| 3 | item | `#12` `around the world` / `a big circle with a tiny weight.` / stars 1 | lying on a flat bench, arms wide out to the sides holding light dumbbells, palms up, front three-quarter view |
| 4 | item | `#11` `standing upward fly` / `your front delts say thank you.` / stars 1.5 | standing, lifting two dumbbells forward and up with palms up, front view |
| 5 | tier | tile `C` + `tier` / `you can do better` | — (script) |
| 6 | item | `#10` `dumbbell pullover` / `your lats think it’s back day.` / stars 2 | upper back across a flat bench, one dumbbell held with both hands behind the head, side view |
| 7 | item | `#9` `dumbbell floor press` / `the floor stops you right before the good part.` / stars 2.5 | lying on the floor, elbows touching the ground, pressing two dumbbells, side view |
| 8 | **harda slide** | `the top 8 are next` 👀 / `bench always taken?` / `grab dumbbells.` (marker) / `harda logs every set, whatever you press.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `solid picks` | — (script) |
| 10 | item | `#8` `squeeze press` / `press them together the whole time. a good finisher.` / stars 3 | lying on a flat bench, two dumbbells squeezed together above the chest, front three-quarter view |
| 11 | item | `#7` `decline dumbbell press` / `strong. getting into position is the real workout.` / stars 3 | lying on a decline bench, pressing two dumbbells, side view |
| 12 | item | `#6` `flat dumbbell fly` / `all stretch, no squeeze. go light, go slow.` / stars 3.5 | lying on a flat bench, arms wide open with slightly bent elbows, front three-quarter view |
| 13 | tier | tile `A` + `tier` / `worth your time` | — (script) |
| 14 | item | `#5` `neutral-grip press` / `palms in. your shoulders will like it.` / stars 4 | lying on a flat bench, pressing two dumbbells with palms facing each other, side view |
| 15 | item | `#4` `incline dumbbell fly` / `a deep stretch for your upper chest.` / stars 4 | lying on an incline bench, arms wide open, front three-quarter view |
| 16 | item | `#3` `deficit push-up` / `hands on the dumbbells, chest below them. brutal.` / stars 4.5 | push-up with hands on two dumbbells, chest lower than the hands, side view |
| 17 | tier | tile `S` + `tier` / `build your chest on these` | — (script) |
| 18 | item | `#2` `flat dumbbell press` / `deeper than a barbell, and both sides have to work.` / stars 5 | lying on a flat bench, two dumbbells at chest level, front three-quarter view |
| 19 | item | `#1` `low-incline press` / `one notch up from flat. that’s the whole trick.` / stars 5 | lying on a slightly raised incline bench, pressing two dumbbells, side view |
| 20 | ending | `same dumbbells as last month? harda will tell you.` (marker: `harda will tell you.`) / `log your sets and see if your chest keeps up.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-20.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0146-phone.zip`.
