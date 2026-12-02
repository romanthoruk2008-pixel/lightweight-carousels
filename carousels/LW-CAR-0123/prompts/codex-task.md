# Codex task — LW-CAR-0123 "quads tier list" (style S2)

First read `carousels/CODEX-SERIES-RULES.md` and `docs/DESIGN-STYLES.md` (style **S2**). Exact copy: `carousels/LW-CAR-0123/copy.json` (content_version 1.0). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/charming-einstein-xgejky`.

**What this is.** Our own quads tier list. 20 slides. **Same layouts, type, colours, tier tiles and stars as the approved LW-CAR-0022 (legs) and LW-CAR-0023 (biceps) tier lists**: cover → slide 1, tier dividers → slide 2, item slides → slide 3, ending → slide 19 of `carousels/LW-CAR-0023/outputs/`. Every word comes from this file and copy.json.

## Look (S2)
- **Background:** solid **#F0F1EB**, opaque, no texture.
- **Logo:** `assets/logo/harda-logo-full.png` at x 48, y 19, 218 x 71, with its own transparency. Top 110 px free of everything else.
- **Figure:** realistic **white / light-grey** anatomical mannequin, bald and faceless, fine grey shading, featureless smooth pelvis, opaque shorts **#2A2A2A**, doing what the table says. Equipment and props black / grey, no brands or readable text. No coloured muscles on item slides; on the cover the muscles named in the table are filled #F26445.
- **Accent #F26445:** marker bars behind the item name only (not behind `#N`).
- **Type:** headlines very heavy grotesk, tight spacing, lowercase exactly as written, #2A2A2A. Body clean regular sans, #2A2A2A, left-aligned. Tier lines and the cover subtitle italic regular #6B6B6B.
- **Tier tiles:** rounded square, big white bold letter with a soft shadow: `S` #F26445, `A` #FF9A52, `B` #FFD95A, `C` #3FCF5E, `F` #5BDCE3. Stars under the item name: filled #F26445, empty #D6D6D2, a half star half filled.

## Slides (exact text)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `quads` / `tier list` (marker) / `(ranked worst to best)` | front view, full body, one leg forward and flexed, quads filled #F26445 |
| 2 | tier | tile `F` + `tier` / `skip these` | — |
| 3 | item | `#12` `wall sit` / `it burns, but builds very little muscle.` / stars 1 | back against a wall, knees at 90 degrees, side view |
| 4 | item | `#11` `jump squats` / `fun, but too light to build size.` / stars 1.5 | mid-air in a jump squat, arms swinging, front view |
| 5 | tier | tile `C` + `tier` / `you can do better` | — |
| 6 | item | `#10` `sissy squat` / `a big stretch, but hard on the knees for many people.` / stars 2.5 | sissy squat, knees forward, torso leaning back, side view |
| 7 | item | `#9` `step-ups` / `decent, but balance limits the load.` / stars 2.5 | stepping up onto a box with dumbbells, side view |
| 8 | **harda slide** | **paste the ready file `carousels/LW-CAR-0123/assets/cta.png` unchanged** | — |
| 9 | tier | tile `B` + `tier` / `solid picks` | — |
| 10 | item | `#8` `front squat` / `great quads, but hard to hold the bar.` / stars 3 | front squat with the bar on the front of the shoulders, side view |
| 11 | item | `#7` `walking lunges` / `brutal and effective, just hard to load.` / stars 3 | mid-stride walking lunge with dumbbells, side view |
| 12 | item | `#6` `back squat` / `a classic, but your back often gives out first.` / stars 3.5 | barbell back squat at the bottom, side view |
| 13 | tier | tile `A` + `tier` / `worth your time` | — |
| 14 | item | `#5` `bulgarian split squat` / `a deep stretch, one leg at a time.` / stars 4 | rear foot up on a bench, front knee bent deep, dumbbells in hands, side view |
| 15 | item | `#4` `leg extension` / `the only move that isolates your quads.` / stars 4 | seated leg extension machine, legs straight at the top, side view |
| 16 | item | `#3` `pendulum squat` / `deep knees and a stable back.` / stars 4.5 | on a pendulum squat machine at the bottom, side view |
| 17 | tier | tile `S` + `tier` / `build your quads on these` | — |
| 18 | item | `#2` `leg press` / `heavy, stable and easy to push hard.` / stars 5 | seated 45-degree leg press, knees deeply bent, side view |
| 19 | item | `#1` `hack squat` / `deep, stable and all quads.` / stars 5 | plate-loaded hack squat machine, deep knee bend, side view |
| 20 | ending | see below | phone strip |

### Slide 8 — Harda slide (ready file)
Copy `carousels/LW-CAR-0123/assets/cta.png` to `outputs/slide-08.png` **unchanged**. Do not regenerate or edit it.

### Slide 20 — product ending (same composition as `carousels/LW-CAR-0023/outputs/slide-19.png`)
- Headline, large, lowercase, heaviest grotesk, #2A2A2A, left-aligned, with **#F26445 marker bars** under `every set` and `your legs keep up`:
  `harda tracks every set and shows if your legs keep up.`
- Body, regular #2A2A2A: `log your workouts and check your muscle balance.`
- Generate only the background, logo area and text. Then paste the ready strip `assets/phone/harda-phone-hand-muscle-balance.png` 1:1 across the full width, its top edge at least 40 px below the last line of body text (it may run off the bottom edge). Never generate or redraw a phone or app UI.

Keep lowercase, hyphens, colons and apostrophes exactly. Do not add capitals or punctuation. A long item name may wrap onto two lines with the marker bar under each line.

## Output
- `outputs/slide-01.png` … `slide-20.png` (1080 x 1350, opaque RGB), `caption.txt` (verbatim from `copy.json` → `caption.text`), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`).
- **Phone ZIP:** also save every slide as JPG (quality 95) and pack them with `caption.txt` using the plain zip tool, no compression: `cd outputs-jpg && zip -0 -X ../LW-CAR-0123-phone.zip *.jpg caption.txt`. This is the ZIP the owner downloads on the phone.
