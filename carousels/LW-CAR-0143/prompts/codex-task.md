# Codex task — LW-CAR-0143 "glute exercises ranked" (style S2)

First read `carousels/RUN-RU.md` (how this run works). Exact copy: `carousels/LW-CAR-0143/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 24 slides: 17 need a generated figure, 7 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- **female** mannequin in a #2A2A2A sports bra and shorts, as in LW-CAR-0027, white with fine grey linework, faceless.
- Coloured muscles: on every item slide the glutes (as a flat anatomical overlay on the opaque shorts): filled #F26445 (this makes the remake look new).
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0143` builds slides 2, 6, 10, 11, 16, 20, 24. Do not generate these.
2. For each of the slides 1, 3, 4, 5, 7, 8, 9, 12, 13, 14, 15, 17, 18, 19, 21, 22, 23: send the **full, unshortened** text of `carousels/LW-CAR-0143/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0143 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0143` makes `LW-CAR-0143-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-RU.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `glute exercises` / `ranked` (marker) / `(one pair of dumbbells)` | side view, full body, shoulders on a bench, hips locked out at the top of a hip thrust with one dumbbell on the hips; glutes filled #F26445 as an anatomical overlay on the shorts |
| 2 | tier | tile `F` + `tier` / `save your energy` | — (script) |
| 3 | item | `#16` `dumbbell donkey kick` / `the dumbbell falls before your glutes feel it.` / stars 1 | on hands and knees on a mat, small dumbbell held behind one bent knee, that leg lifted, side view |
| 4 | item | `#15` `dumbbell swing` / `a cardio move in disguise.` / stars 1.5 | standing, one dumbbell held with both hands swung to chest height, side view |
| 5 | item | `#14` `curtsy lunge` / `tangled feet, wobbly knees, not much load.` / stars 1.5 | one leg crossed behind the other in a low lunge, dumbbells at the sides, front view |
| 6 | tier | tile `C` + `tier` / `you can do better` | — (script) |
| 7 | item | `#13` `lateral lunge` / `more inner thigh than glutes.` / stars 2 | wide side lunge onto one bent leg, one dumbbell held at the chest, front view |
| 8 | item | `#12` `goblet squat` / `a good squat. mostly for your quads.` / stars 2.5 | deep squat holding one dumbbell vertically at the chest, front three-quarter view |
| 9 | item | `#11` `dumbbell frog pump` / `a huge burn from a tiny load.` / stars 2.5 | lying on the back, soles of the feet together, knees out, hips up, dumbbell on the hips, side view |
| 10 | **harda slide** | `the top 10 are next` 👀 / `two dumbbells` / `are enough.` (marker) / `harda logs every set and shows if your legs keep up.` | — (script, phone strip) |
| 11 | tier | tile `B` + `tier` / `solid picks` | — (script) |
| 12 | item | `#10` `dumbbell sumo squat` / `wide feet, toes out, sit deep.` / stars 3 | wide stance squat, one dumbbell hanging between the legs from both hands, front view |
| 13 | item | `#9` `dumbbell step-up` / `high step, slow down. no jumping off the back foot.` / stars 3 | one foot on a high box, driving up, dumbbells at the sides, side view |
| 14 | item | `#8` `dumbbell glute bridge` / `a hip thrust for people without a bench.` / stars 3.5 | lying on the floor, knees bent, hips up, one dumbbell on the hips, side view |
| 15 | item | `#7` `long-step walking lunge` / `you’ll feel it on the stairs tomorrow.` / stars 3.5 | deep walking lunge with a long step, dumbbells at the sides, side view |
| 16 | tier | tile `A` + `tier` / `worth your time` | — (script) |
| 17 | item | `#6` `b-stance rdl` / `one leg works. the other one is just for balance.` / stars 4 | hinged forward, one foot slightly behind on its toes, dumbbells at shin height, side view |
| 18 | item | `#5` `deficit reverse lunge` / `stand on a plate, step back, go deeper.` / stars 4 | front foot on a low plate, back leg stepping behind into a deep lunge, dumbbells at the sides, side view |
| 19 | item | `#4` `dumbbell rdl` / `push your hips back like you’re closing a car door.` / stars 4.5 | hips pushed back, flat back, dumbbells at mid-shin, side view |
| 20 | tier | tile `S` + `tier` / `build your glutes on these` | — (script) |
| 21 | item | `#3` `single-leg hip thrust` / `one leg makes a light dumbbell feel very heavy.` / stars 5 | shoulders on a bench, one foot on the floor, the other knee lifted, hips up, dumbbell on the hips, side view |
| 22 | item | `#2` `dumbbell hip thrust` / `back on a bench, pause at the top, repeat.` / stars 5 | shoulders on a bench, both feet on the floor, hips locked out, dumbbell on the hips, front three-quarter view |
| 23 | item | `#1` `bulgarian split squat` / `lean forward a little. hate it now, love it later.` / stars 5 | back foot on a bench, torso leaning forward, deep single-leg squat, dumbbells at the sides, side view |
| 24 | ending | `too easy now? your log says go heavier.` (marker: `go heavier.`) / `harda logs every set, so you see your numbers go up.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-24.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0143-phone.zip`.
