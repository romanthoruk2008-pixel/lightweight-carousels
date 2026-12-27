# Codex task — LW-CAR-0206 "build your perfect leg day" (style S2)

First read `carousels/RUN-NEW-FORMATS.md` (how this run works). Exact copy: `carousels/LW-CAR-0206/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 9 slides, 11 generated figures. The script sets every word, badge, line and small body map.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0206` builds slides 2, 6, 9.
2. One figure per slide, slides 1: generate `carousels/LW-CAR-0206/prompts/slide-NN.txt` (full text, both reference images attached), then `python3 tools/s2_slides.py place LW-CAR-0206 NN raw.png`.
3. **Two figures per slide**, slides 3, 4, 5, 7, 8: generate `slide-NN-a.txt` and `slide-NN-b.txt` as two separate images, then
   `python3 tools/s2_slides.py place LW-CAR-0206 NN raw-a.png a` and `python3 tools/s2_slides.py place LW-CAR-0206 NN raw-b.png b`. The slide is saved after the second one.
4. `python3 tools/s2_slides.py pack LW-CAR-0206`, then commit and push (rules in the run file). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `build your perfect` / `leg day` (marker) / `(pick 1 on every slide)` | side view, full body, deep barbell back squat; quads and glutes filled #F26445 (glutes as an overlay on the shorts) |
| 2 | list | `5 jobs,` `1 workout` (marker) / `pick one exercise for each. that’s your whole leg day.` / `quads` `front of your legs` / `hamstrings` `back of your legs` / `glutes` `the big one` / `adductors` `inner thighs` / `calves` `yes, them too` | — (script) |
| 3 | pick | `1 / 5 · pick 1` / `quads` (marker) / `3 sets × 6–10 reps` / A: `hack squat` / B: `leg press` | **a:** on a hack squat machine at the bottom, side view **b:** 45-degree leg press, knees deeply bent, side view |
| 4 | pick | `2 / 5 · pick 1` / `hamstrings` (marker) / `3 sets × 8–12 reps` / A: `romanian deadlift` / B: `seated leg curl` | **a:** barbell at mid-shin, hips pushed back, flat back, side view **b:** seated leg curl machine, heels pulled under the seat, side view |
| 5 | pick | `3 / 5 · pick 1` / `glutes` (marker) / `3 sets × 8–12 reps` / A: `hip thrust` / B: `bulgarian split squat` | **a:** shoulders on a bench, padded barbell on the hips, hips locked out, side view **b:** back foot on a bench, torso leaning forward, deep single-leg squat with dumbbells, side view |
| 6 | **harda slide** | `two more jobs` 👀 / `log what` / `you picked.` (marker) / `harda remembers it for your next leg day.` | — (script, phone strip) |
| 7 | pick | `4 / 5 · pick 1` / `adductors` (marker) / `2 sets × 10–15 reps` / A: `adductor machine` / B: `sumo squat` | **a:** seated in an adductor machine, knees coming together, front three-quarter view **b:** wide stance squat with one dumbbell hanging between the legs, front view |
| 8 | pick | `5 / 5 · pick 1` / `calves` (marker) / `3 sets × 10–15 reps` / A: `standing calf raise` / B: `leg press calf raise` | **a:** standing calf raise machine, up on the toes, side view **b:** 45-degree leg press, legs almost straight, pushing with the toes, side view |
| 9 | ending | `leg day done. now beat it next week.` (marker: `beat it next week.`) / `log it in harda and see what to add.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-09.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json`, `LW-CAR-0206-phone.zip`.
