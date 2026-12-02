# Codex task — LW-CAR-0120 "triceps tier list" (style S2)

First read `carousels/CODEX-SERIES-RULES.md` and `docs/DESIGN-STYLES.md` (style **S2**). Exact copy: `carousels/LW-CAR-0120/copy.json` (content_version 1.0). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/charming-einstein-xgejky`.

**What this is.** Our own triceps tier list. 20 slides. **Same layouts, type, colours, tier tiles and stars as the approved LW-CAR-0022 (legs) and LW-CAR-0023 (biceps) tier lists**: cover → slide 1, tier dividers → slide 2, item slides → slide 3, ending → slide 19 of `carousels/LW-CAR-0023/outputs/`. Every word comes from this file and copy.json.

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
| 1 | cover | `triceps` / `tier list` (marker) / `(ranked worst to best)` | rear view from the waist up, both arms flexed down, triceps filled #F26445 |
| 2 | tier | tile `F` + `tier` / `skip these` | — |
| 3 | item | `#12` `tricep kickback` / `light weight and short tension. mostly a pump.` / stars 1 | bent over a bench, kicking one dumbbell back, side view |
| 4 | item | `#11` `bench dips` / `hard on the shoulders for very little triceps work.` / stars 1.5 | hands on a bench behind the body, feet on the floor, dipping, side view |
| 5 | tier | tile `C` + `tier` / `you can do better` | — |
| 6 | item | `#10` `diamond push-ups` / `great at home, but your chest does a lot of it.` / stars 2.5 | push-up with hands close together under the chest, side view |
| 7 | item | `#9` `cable kickback` / `better than dumbbells, still easy to cheat.` / stars 2.5 | bent forward at a low cable, extending one arm back, side view |
| 8 | **harda slide** | **paste the ready file `carousels/LW-CAR-0120/assets/cta.png` unchanged** | — |
| 9 | tier | tile `B` + `tier` / `solid picks` | — |
| 10 | item | `#8` `close-grip bench press` / `heavy and strong, but chest and shoulders help a lot.` / stars 3 | barbell bench press with a narrow grip, side three-quarter view |
| 11 | item | `#7` `bar pushdown` / `simple, easy to load, a solid basic.` / stars 3.5 | standing straight-bar pushdown at a high pulley, elbows at the sides, front view |
| 12 | item | `#6` `db overhead extension` / `nice stretch, but hard to get into with heavy weight.` / stars 3.5 | seated, one dumbbell held overhead in both hands, lowered behind the head, side view |
| 13 | tier | tile `A` + `tier` / `worth your time` | — |
| 14 | item | `#5` `dips` / `heavy and great for size. stay upright for more triceps.` / stars 4 | dip on parallel bars, torso upright, side view |
| 15 | item | `#4` `rope pushdown` / `full lockout and a hard squeeze at the bottom.` / stars 4 | standing rope pushdown at a high pulley, hands spread at the bottom, front view |
| 16 | item | `#3` `skull crushers` / `a big stretch for the long head, and easy to load.` / stars 4.5 | lying on a flat bench, lowering an EZ bar toward the forehead, side view |
| 17 | tier | tile `S` + `tier` / `build your triceps on these` | — |
| 18 | item | `#2` `jm press` / `heavy load and a deep stretch. a hidden gem.` / stars 5 | lying on a flat bench in a Smith machine, lowering the bar toward the upper chest with elbows forward, side view |
| 19 | item | `#1` `overhead cable extension` / `trains the long head in a full stretch, the biggest part of your triceps.` / stars 5 | facing away from a cable with a rope, extending the arms forward and up overhead, side view |
| 20 | ending | see below | phone strip |

### Slide 8 — Harda slide (ready file)
Copy `carousels/LW-CAR-0120/assets/cta.png` to `outputs/slide-08.png` **unchanged**. Do not regenerate or edit it.

### Slide 20 — product ending (same composition as `carousels/LW-CAR-0023/outputs/slide-19.png`)
- Headline, large, lowercase, heaviest grotesk, #2A2A2A, left-aligned, with **#F26445 marker bars** under `every set you lift` and `your arms keep up`:
  `harda tracks every set you lift and shows if your arms keep up.`
- Body, regular #2A2A2A: `log your workouts and check your muscle balance.`
- Generate only the background, logo area and text. Then paste the ready strip `assets/phone/harda-phone-hand-muscle-balance.png` 1:1 across the full width, its top edge at least 40 px below the last line of body text (it may run off the bottom edge). Never generate or redraw a phone or app UI.

Keep lowercase, hyphens, colons and apostrophes exactly. Do not add capitals or punctuation. A long item name may wrap onto two lines with the marker bar under each line.

## Output
- `outputs/slide-01.png` … `slide-20.png` (1080 x 1350, opaque RGB), `caption.txt` (verbatim from `copy.json` → `caption.text`), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`).
- **Phone ZIP:** also save every slide as JPG (quality 95) and pack them with `caption.txt` using the plain zip tool, no compression: `cd outputs-jpg && zip -0 -X ../LW-CAR-0120-phone.zip *.jpg caption.txt`. This is the ZIP the owner downloads on the phone.
