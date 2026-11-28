# Codex task — LW-CAR-0125 "calves tier list" (style S2)

First read `carousels/CODEX-SERIES-RULES.md` and `docs/DESIGN-STYLES.md` (style **S2**). Exact copy: `carousels/LW-CAR-0125/copy.json` (content_version 1.0). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/charming-einstein-xgejky`.

**What this is.** Our own calves tier list. 20 slides. **Same layouts, type, colours, tier tiles and stars as the approved LW-CAR-0022 (legs) and LW-CAR-0023 (biceps) tier lists**: cover → slide 1, tier dividers → slide 2, item slides → slide 3, ending → slide 19 of `carousels/LW-CAR-0023/outputs/`. Every word comes from this file and copy.json.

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
| 1 | cover | `calves` / `tier list` (marker) / `(ranked worst to best)` | rear view, full body, standing on the toes, calves filled #F26445 |
| 2 | tier | tile `F` + `tier` / `skip these` | — |
| 3 | item | `#12` `jump rope for calves` / `great for conditioning, not for calf size.` / stars 1 | skipping a jump rope, front view |
| 4 | item | `#11` `walking on toes` / `it burns, but there’s almost no load.` / stars 1 | walking on the toes, side view |
| 5 | tier | tile `C` + `tier` / `you can do better` | — |
| 6 | item | `#10` `calf raise without a step` / `no stretch at the bottom. half the rep is missing.` / stars 2 | calf raise on flat ground, side view |
| 7 | item | `#9` `bodyweight single-leg raise` / `fine at home, hard to load.` / stars 2.5 | single-leg calf raise on flat ground, holding a wall, side view |
| 8 | **harda slide** | **paste the ready file `carousels/LW-CAR-0125/assets/cta.png` unchanged** | — |
| 9 | tier | tile `B` + `tier` / `solid picks` | — |
| 10 | item | `#8` `farmer’s walk on toes` / `calves and grip at the same time.` / stars 3 | walking on the toes holding heavy dumbbells, side view |
| 11 | item | `#7` `donkey calf raise` / `a great stretch, but rare in most gyms.` / stars 3.5 | on a donkey calf raise machine, hinged forward, side view |
| 12 | item | `#6` `smith machine calf raise` / `easy to load on a step.` / stars 3.5 | smith machine bar on the shoulders, toes on a step, up on the toes, side view |
| 13 | tier | tile `A` + `tier` / `worth your time` | — |
| 14 | item | `#5` `seated calf raise` / `trains the lower calf with bent knees.` / stars 4 | seated calf raise machine, up on the toes, side view |
| 15 | item | `#4` `single-leg db calf raise` / `one leg, a deep stretch, works anywhere.` / stars 4 | one foot on a step, dumbbell in one hand, up on the toes, side view |
| 16 | item | `#3` `hack squat calf raise` / `heavy and stable on a machine you already use.` / stars 4.5 | on a hack squat machine, pushing with the toes, side view |
| 17 | tier | tile `S` + `tier` / `build your calves on these` | — |
| 18 | item | `#2` `leg press calf raise` / `a huge stretch and you can go really heavy.` / stars 5 | seated in a 45-degree leg press, pushing the platform with the toes, side view |
| 19 | item | `#1` `standing calf raise` / `the classic for a reason. full stretch, heavy load.` / stars 5 | standing calf raise machine, up on the toes, side view |
| 20 | ending | see below | phone strip |

### Slide 8 — Harda slide (ready file)
Copy `carousels/LW-CAR-0125/assets/cta.png` to `outputs/slide-08.png` **unchanged**. Do not regenerate or edit it.

### Slide 20 — product ending (same composition as `carousels/LW-CAR-0023/outputs/slide-19.png`)
- Headline, large, lowercase, heaviest grotesk, #2A2A2A, left-aligned, with **#F26445 marker bars** under `every set` and `your legs keep up`:
  `harda tracks every set and shows if your legs keep up.`
- Body, regular #2A2A2A: `log your workouts and check your muscle balance.`
- Generate only the background, logo area and text. Then paste the ready strip `assets/phone/harda-phone-hand-muscle-balance.png` 1:1 across the full width, its top edge at least 40 px below the last line of body text (it may run off the bottom edge). Never generate or redraw a phone or app UI.

Keep lowercase, hyphens, colons and apostrophes exactly. Do not add capitals or punctuation. A long item name may wrap onto two lines with the marker bar under each line.

## Output
- `outputs/slide-01.png` … `slide-20.png` (1080 x 1350, opaque RGB), `caption.txt` (verbatim from `copy.json` → `caption.text`), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`).
- **Phone ZIP:** also save every slide as JPG (quality 95) and pack them with `caption.txt` using the plain zip tool, no compression: `cd outputs-jpg && zip -0 -X ../LW-CAR-0125-phone.zip *.jpg caption.txt`. This is the ZIP the owner downloads on the phone.
