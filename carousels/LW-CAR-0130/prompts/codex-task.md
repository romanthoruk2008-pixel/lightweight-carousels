# Codex task — LW-CAR-0130 "glutes tier list part 2 (at home)" (style S2)

First read `carousels/CODEX-SERIES-RULES.md` and `docs/DESIGN-STYLES.md` (style **S2**). Exact copy: `carousels/LW-CAR-0130/copy.json` (content_version 1.0). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/charming-einstein-xgejky`.

**What this is.** Part 2 of our second-biggest hit, the glutes tier list (LW-CAR-0027): home exercises, no equipment. 20 slides. **Same layouts, type, colours, tier tiles and stars as the approved LW-CAR-0022 (legs) and LW-CAR-0023 (biceps) tier lists**: cover → slide 1, tier dividers → slide 2, item slides → slide 3, ending → slide 19 of `carousels/LW-CAR-0023/outputs/`. Every word comes from this file and copy.json.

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
| 1 | cover | `glutes tier list` / `part 2` (marker) / `(at home, no equipment)` | rear three-quarter view from the waist to the knees, standing, glutes filled #F26445, opaque #2A2A2A shorts |
| 2 | tier | tile `F` + `tier` / `skip these` | — |
| 3 | item | `#12` `donkey kicks` / `too light to grow anything.` / stars 1 | on all fours, kicking one leg back, side view |
| 4 | item | `#11` `fire hydrants` / `it burns, but barely loads the glutes.` / stars 1.5 | on all fours, lifting one knee out to the side, rear view |
| 5 | tier | tile `C` + `tier` / `you can do better` | — |
| 6 | item | `#10` `clamshells` / `a good warm-up, too light to build size.` / stars 2 | lying on the side, knees bent, opening the top knee, side view |
| 7 | item | `#9` `bodyweight squats` / `fine to start, quickly too easy.` / stars 2.5 | bodyweight squat at the bottom, side view |
| 8 | **harda slide** | **paste the ready file `carousels/LW-CAR-0130/assets/cta.png` unchanged** | — |
| 9 | tier | tile `B` + `tier` / `solid picks` | — |
| 10 | item | `#8` `glute bridge` / `easy and safe. add a pause at the top.` / stars 3 | lying on the back, knees bent, hips lifted, side view |
| 11 | item | `#7` `step-ups on a chair` / `lean forward and push through the heel.` / stars 3 | stepping up onto a sturdy chair, side view |
| 12 | item | `#6` `frog pumps` / `a huge squeeze. a great finisher.` / stars 3.5 | lying on the back, soles together, hips lifted, side view |
| 13 | tier | tile `A` + `tier` / `worth your time` | — |
| 14 | item | `#5` `reverse lunges` / `deep and easy on the knees.` / stars 4 | stepping back into a deep lunge, side view |
| 15 | item | `#4` `single-leg glute bridge` / `one side at a time, much harder.` / stars 4 | lying on the back, one leg raised, hips lifted, side view |
| 16 | item | `#3` `single-leg rdl` / `a deep stretch for glutes and hamstrings.` / stars 4.5 | standing on one leg, hinging forward, side view |
| 17 | tier | tile `S` + `tier` / `build your glutes on these` | — |
| 18 | item | `#2` `bulgarian split squat` / `lean forward and go deep. the best home glute move.` / stars 5 | rear foot on a sofa, front knee bent deep, torso leaning forward, side view |
| 19 | item | `#1` `single-leg hip thrust` / `back on the couch, one leg at a time, all glutes.` / stars 5 | upper back on a sofa, one foot on the floor, hips at the top, side view |
| 20 | ending | see below | phone strip |

### Slide 8 — Harda slide (ready file)
Copy `carousels/LW-CAR-0130/assets/cta.png` to `outputs/slide-08.png` **unchanged**. Do not regenerate or edit it.

### Slide 20 — product ending (same composition as `carousels/LW-CAR-0023/outputs/slide-19.png`)
- Headline, large, lowercase, heaviest grotesk, #2A2A2A, left-aligned, with **#F26445 marker bars** under `every set` and `at home or in the gym`:
  `harda tracks every set, at home or in the gym.`
- Body, regular #2A2A2A: `log your workouts and check your muscle balance.`
- Generate only the background, logo area and text. Then paste the ready strip `assets/phone/harda-phone-hand-muscle-balance.png` 1:1 across the full width, its top edge at least 40 px below the last line of body text (it may run off the bottom edge). Never generate or redraw a phone or app UI.

Keep lowercase, hyphens, colons and apostrophes exactly. Do not add capitals or punctuation. A long item name may wrap onto two lines with the marker bar under each line.

## Output
- `outputs/slide-01.png` … `slide-20.png` (1080 x 1350, opaque RGB), `caption.txt` (verbatim from `copy.json` → `caption.text`), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`).
- **Phone ZIP:** also save every slide as JPG (quality 95) and pack them with `caption.txt` using the plain zip tool, no compression: `cd outputs-jpg && zip -0 -X ../LW-CAR-0130-phone.zip *.jpg caption.txt`. This is the ZIP the owner downloads on the phone.
