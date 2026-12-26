# Codex task — LW-CAR-0145 "triceps tier list just dumbbells" (style S2)

First read `carousels/RUN-RU.md` (how this run works). Exact copy: `carousels/LW-CAR-0145/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 20 slides: 13 need a generated figure, 7 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- Male mannequin in #2A2A2A shorts, white with fine grey linework, faceless.
- Coloured muscles: on every item slide the triceps: filled #F26445 (this makes the remake look new).
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0145` builds slides 2, 5, 8, 9, 13, 17, 20. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 12, 14, 15, 16, 18, 19: send the **full, unshortened** text of `carousels/LW-CAR-0145/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0145 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0145` makes `LW-CAR-0145-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-RU.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `triceps tier list` / `just dumbbells` (marker) / `(no cables, no machines)` | rear view from the waist up, seated, both hands holding one heavy dumbbell overhead with elbows bent; both triceps filled #F26445 |
| 2 | tier | tile `F` + `tier` / `skip these` | — (script) |
| 3 | item | `#12` `double kickback` / `two light weights and one sore back.` / stars 1 | bent over, both dumbbells extended back at the same time, side view |
| 4 | item | `#11` `one-arm kickback` / `hard for one second, easy for the rest.` / stars 1.5 | one knee and hand on a bench, one arm extended back with a dumbbell, side view |
| 5 | tier | tile `C` + `tier` / `you can do better` | — (script) |
| 6 | item | `#10` `push-up on dumbbells` / `wobbly, and your chest does most of it.` / stars 2 | push-up with hands close together on two dumbbells, side view |
| 7 | item | `#9` `standing one-arm extension` / `half your focus goes on not falling over.` / stars 2.5 | standing, one dumbbell behind the head, elbow up, front three-quarter view |
| 8 | **harda slide** | `the top 8 are next` 👀 / `same dumbbells,` / `bigger arms?` (marker) / `only if you add reps. harda remembers them for you.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `solid picks` | — (script) |
| 10 | item | `#8` `dumbbell floor press` / `elbows in, lock it out. short but heavy.` / stars 3 | lying on the floor, pressing two dumbbells with elbows close to the body, side view |
| 11 | item | `#7` `close-grip dumbbell press` / `squeeze two dumbbells together and push.` / stars 3.5 | lying on a flat bench, two dumbbells pressed together above the chest, front three-quarter view |
| 12 | item | `#6` `cross-body extension` / `lower it to the other shoulder. easy on the elbows.` / stars 3.5 | lying on a flat bench, one dumbbell lowered across the body toward the opposite shoulder, front three-quarter view |
| 13 | tier | tile `A` + `tier` / `worth your time` | — (script) |
| 14 | item | `#5` `tate press` / `looks weird. your triceps don’t care.` / stars 4 | lying on a flat bench, elbows out, two dumbbells touching the chest with palms facing the feet, front three-quarter view |
| 15 | item | `#4` `dumbbell skull crusher` / `lower them next to your head, not onto your nose.` / stars 4 | lying on a flat bench, two dumbbells lowered beside the head, elbows up, side view |
| 16 | item | `#3` `incline skull crusher` / `the bench goes up, the stretch gets deeper.` / stars 4.5 | lying on an incline bench, two dumbbells lowered behind the head, side view |
| 17 | tier | tile `S` + `tier` / `build your triceps on these` | — (script) |
| 18 | item | `#2` `seated overhead extension` / `one heavy dumbbell, both hands, a huge stretch.` / stars 5 | seated upright on a bench, both hands holding one dumbbell behind the head, side view |
| 19 | item | `#1` `rolling dumbbell extension` / `roll back, stretch, press up. heavy and smooth.` / stars 5 | lying on the floor, elbows moved back past the head, two dumbbells near the shoulders, side view |
| 20 | ending | `just dumbbells. just triceps. just track it.` (marker: `just track it.`) / `harda logs every set and shows if your arms keep up.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-20.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0145-phone.zip`.
