# Codex task — LW-CAR-0166 "leg day tier list no squats" (style S2)

First read `carousels/RUN-LIGHT-9.md` (how this run works). Exact copy: `carousels/LW-CAR-0166/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 24 slides: 17 need a generated figure, 7 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- Male mannequin in #2A2A2A shorts, white with fine grey linework, faceless.
- Coloured muscles: on every item slide the main leg muscle this exercise trains: filled #F26445 (this makes the remake look new).
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0166` builds slides 2, 6, 10, 11, 16, 20, 24. Do not generate these.
2. For each of the slides 1, 3, 4, 5, 7, 8, 9, 12, 13, 14, 15, 17, 18, 19, 21, 22, 23: send the **full, unshortened** text of `carousels/LW-CAR-0166/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0166 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0166` makes `LW-CAR-0166-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-LIGHT-9.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `leg day tier list` / `no squats` (marker) / `(machines & dumbbells)` | front three-quarter view, full body, seated in a leg extension machine with both legs straight; quads filled #F26445 |
| 2 | tier | tile `F` + `tier` / `skip these` | — (script) |
| 3 | item | `#16` `adductor squeeze ball` / `a ball between your knees is not leg day.` / stars 1 | seated on a bench, squeezing a plain grey ball between the knees, front view |
| 4 | item | `#15` `bodyweight step-up` / `you already do this. it’s called stairs.` / stars 1.5 | one foot on a box, no weights, side view |
| 5 | item | `#14` `standing leg swing` / `a warm-up wearing a workout costume.` / stars 1.5 | standing on one leg, swinging the other leg forward, one hand on a rack, side view |
| 6 | tier | tile `C` + `tier` / `you can do better` | — (script) |
| 7 | item | `#13` `adductor machine` / `fine for inner thighs. not the main event.` / stars 2 | seated in an adductor machine, knees coming together, front view |
| 8 | item | `#12` `standing leg curl` / `one leg at a time, for half of your evening.` / stars 2.5 | standing single-leg curl machine, one heel lifted toward the glutes, side view |
| 9 | item | `#11` `dumbbell step-up` / `good, until your grip gives up.` / stars 2.5 | one foot on a high box, dumbbells at the sides, side view |
| 10 | **harda slide** | `the top 10 are next` 👀 / `no squats?` / `still leg day.` (marker) / `harda logs every machine set.` | — (script, phone strip) |
| 11 | tier | tile `B` + `tier` / `solid picks` | — (script) |
| 12 | item | `#10` `abduction machine` / `side glutes done, and you get to sit.` / stars 3 | seated in an abduction machine, knees pushed out, front view |
| 13 | item | `#9` `single-leg press` / `shows you which leg has been lazy.` / stars 3 | 45-degree leg press with one foot on the platform, side view |
| 14 | item | `#8` `glute drive machine` / `strap in, push up, hold it.` / stars 3.5 | in a hip thrust machine with the belt over the hips, side view |
| 15 | item | `#7` `lying leg curl` / `simple hamstring work. hips stay down.` / stars 3.5 | lying leg curl machine, heels near the glutes, side view |
| 16 | tier | tile `A` + `tier` / `worth your time` | — (script) |
| 17 | item | `#6` `standing calf machine` / `full stretch, slow reps, no bouncing.` / stars 4 | standing calf raise machine, up on the toes, side view |
| 18 | item | `#5` `dumbbell rdl` / `hips back until your hamstrings complain.` / stars 4 | dumbbells at mid-shin, hips pushed back, flat back, side view |
| 19 | item | `#4` `leg extension` / `all quads, and it burns to the last rep.` / stars 4.5 | seated in a leg extension machine, legs straight, side view |
| 20 | tier | tile `S` + `tier` / `build your legs on these` | — (script) |
| 21 | item | `#3` `bulgarian split squat` / `has squat in the name. we’re counting it.` / stars 5 | back foot on a bench, deep single-leg squat with dumbbells, side view |
| 22 | item | `#2` `seated leg curl` / `hips bent, hamstrings stretched. the best curl.` / stars 5 | seated leg curl machine, heels pulled under the seat, side view |
| 23 | item | `#1` `leg press` / `heavy legs, resting back. thank you, machine.` / stars 5 | 45-degree leg press, knees deeply bent, side view |
| 24 | ending | `skipped squats, not legs. harda can prove it.` (marker: `harda can prove it.`) / `log your sets and check your muscle balance.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-24.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0166-phone.zip`.
