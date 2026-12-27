# Codex task — LW-CAR-0219 "protein tier list by the numbers" (style S2)

First read `carousels/RUN-NEW-FORMATS.md` (how this run works). Exact copy: `carousels/LW-CAR-0219/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 20 slides, 13 generated figures. The script sets every word, badge, line and small body map.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0219` builds slides 2, 5, 8, 9, 13, 17, 20.
2. One figure per slide, slides 1, 3, 4, 6, 7, 10, 11, 12, 14, 15, 16, 18, 19: generate `carousels/LW-CAR-0219/prompts/slide-NN.txt` (full text, both reference images attached), then `python3 tools/s2_slides.py place LW-CAR-0219 NN raw.png`.
4. `python3 tools/s2_slides.py pack LW-CAR-0219`, then commit and push (rules in the run file). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `protein tier list` / `by the numbers` (marker) / `(grams per 100 calories, usda data)` | front view from the waist up, one arm flexed, the other hand holding a plain plate with grilled chicken and shrimp in natural colours; no coloured muscles |
| 2 | tier | tile `F` + `tier` / `not protein, sorry` | — (script) |
| 3 | item | `#12` `peanut butter` (marker) / `4 g per 100 calories. it’s fat with good pr.` / stars 1 | eating from a plain jar of peanut butter with a spoon, front view, from the waist up |
| 4 | item | `#11` `almonds` (marker) / `4 g per 100 calories. a snack, not a source.` / stars 1 | holding a small bowl of almonds, front view, from the waist up |
| 5 | tier | tile `C` + `tier` / `it helps a little` | — (script) |
| 6 | item | `#10` `cheddar` (marker) / `6 g per 100 calories. we still love it.` / stars 2 | holding a plate with slices of yellow cheddar cheese, front view, from the waist up |
| 7 | item | `#9` `lentils` (marker) / `8 g per 100 calories. cheap, filling, half carbs.` / stars 2.5 | holding a bowl of cooked lentils, front view, from the waist up |
| 8 | **harda slide** | `the top 8 are next` 👀 / `eat it, then` / `lift something.` (marker) / `harda logs the lifting part.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `solid` | — (script) |
| 10 | item | `#8` `whole eggs` (marker) / `8 g per 100 calories. the yolk is worth it.` / stars 3 | holding a plate with four halved boiled eggs, front view, from the waist up |
| 11 | item | `#7` `salmon` (marker) / `11 g per 100 calories. and it tastes like a reward.` / stars 3.5 | holding a plate with a salmon fillet, front view, from the waist up |
| 12 | item | `#6` `firm tofu` (marker) / `12 g per 100 calories. better than you think.` / stars 3.5 | holding a plate with cubes of tofu, front view, from the waist up |
| 13 | tier | tile `A` + `tier` / `great` | — (script) |
| 14 | item | `#5` `cottage cheese` (marker) / `17 g per 100 calories. low-fat, straight from the tub.` / stars 4 | holding a plain tub of cottage cheese and a spoon, front view, from the waist up |
| 15 | item | `#4` `greek yogurt` (marker) / `17 g per 100 calories. plain, fat-free. add fruit.` / stars 4 | holding a bowl of plain yogurt with berries, front view, from the waist up |
| 16 | item | `#3` `chicken breast` (marker) / `19 g per 100 calories. still boring, still here.` / stars 4.5 | holding a plate with sliced grilled chicken breast, front view, from the waist up |
| 17 | tier | tile `S` + `tier` / `almost pure protein` | — (script) |
| 18 | item | `#2` `canned tuna` (marker) / `22 g per 100 calories. in water, not in oil.` / stars 5 | holding an open plain can of tuna and a fork, front view, from the waist up |
| 19 | item | `#1` `shrimp` (marker) / `24 g per 100 calories. nobody saw that coming.` / stars 5 | holding a plate full of cooked pink shrimp, front view, from the waist up |
| 20 | ending | `protein builds it. training starts it.` (marker: `training starts it.`) / `harda tracks every set you lift.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-20.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json`, `LW-CAR-0219-phone.zip`.
