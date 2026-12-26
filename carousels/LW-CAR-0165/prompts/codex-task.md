# Codex task — LW-CAR-0165 "arm exercises tier list" (style S2)

First read `carousels/RUN-RU.md` (how this run works). Exact copy: `carousels/LW-CAR-0165/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 24 slides: 17 need a generated figure, 7 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- Male mannequin in #2A2A2A shorts, white with fine grey linework, faceless.
- Coloured muscles: on every item slide the working arm muscle (biceps, triceps or forearm): filled #F26445 (this makes the remake look new).
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0165` builds slides 2, 6, 10, 11, 16, 20, 24. Do not generate these.
2. For each of the slides 1, 3, 4, 5, 7, 8, 9, 12, 13, 14, 15, 17, 18, 19, 21, 22, 23: send the **full, unshortened** text of `carousels/LW-CAR-0165/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0165 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0165` makes `LW-CAR-0165-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-RU.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `arm exercises` / `tier list` (marker) / `(biceps vs triceps)` | front three-quarter view from the waist up, one arm flexed overhead showing the triceps, the other arm in a biceps pose; biceps and triceps filled #F26445 |
| 2 | tier | tile `F` + `tier` / `skip these` | — (script) |
| 3 | item | `#16` `bench dips` / `two sore shoulders, not much triceps.` / stars 1 | hands on a flat bench behind the body, hips lowered, feet on the floor, side view |
| 4 | item | `#15` `21s` / `counting is the hardest part.` / stars 1 | standing, barbell halfway up, front view |
| 5 | item | `#14` `dumbbell kickback` / `go lighter. no, lighter.` / stars 1.5 | one hand on a bench, one arm extended back with a dumbbell, side view |
| 6 | tier | tile `C` + `tier` / `you can do better` | — (script) |
| 7 | item | `#13` `reverse curl` / `forearms. we said arms. fine.` / stars 2 | standing, overhand grip on a barbell, elbows bent, front view |
| 8 | item | `#12` `concentration curl` / `the most serious pose in the gym.` / stars 2.5 | seated on a bench, elbow on the inner thigh, curling one dumbbell, front three-quarter view |
| 9 | item | `#11` `diamond push-up` / `great on holiday.` / stars 2.5 | push-up with hands together in a diamond shape, side view |
| 10 | **harda slide** | `the top 10 are next` 👀 / `biceps or triceps?` / `your log knows.` (marker) / `harda shows every set your arms got.` | — (script, phone strip) |
| 11 | tier | tile `B` + `tier` / `solid picks` | — (script) |
| 12 | item | `#10` `barbell curl` / `the one everyone learns first.` / stars 3 | standing barbell curl, front view |
| 13 | item | `#9` `close-grip bench press` / `heavy, but your chest wants credit.` / stars 3 | flat bench press with a shoulder-width grip, front three-quarter view |
| 14 | item | `#8` `hammer curl` / `makes your arms look thicker from the front.` / stars 3.5 | standing hammer curl with two dumbbells, front view |
| 15 | item | `#7` `bar pushdown` / `simple, heavy, reliable.` / stars 3.5 | standing at a high cable, pushing a straight bar down, side view |
| 16 | tier | tile `A` + `tier` / `worth your time` | — (script) |
| 17 | item | `#6` `dips` / `stay upright. add weight later.` / stars 4 | on parallel bars, elbows bent, body upright, side view |
| 18 | item | `#5` `ez-bar curl` / `the friendlier bar for your wrists.` / stars 4 | standing EZ-bar curl, front three-quarter view |
| 19 | item | `#4` `skull crusher` / `scary name, great triceps.` / stars 4.5 | lying on a flat bench, EZ bar lowered behind the head, side view |
| 20 | tier | tile `S` + `tier` / `build your arms on these` | — (script) |
| 21 | item | `#3` `incline dumbbell curl` / `arms hang back, ego stays home.` / stars 5 | seated on an incline bench, arms hanging back, curling dumbbells, side view |
| 22 | item | `#2` `preacher curl` / `nowhere to cheat.` / stars 5 | seated at a preacher bench, curling an EZ bar, side view |
| 23 | item | `#1` `overhead cable extension` / `your triceps are the bigger half. stretch them.` / stars 5 | facing away from a cable, rope behind the head, elbows forward, side view |
| 24 | ending | `bigger arms need both sides. harda counts every set.` (marker: `harda counts every set.`) / `log your workouts and see if your arms keep up.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-24.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0165-phone.zip`.
