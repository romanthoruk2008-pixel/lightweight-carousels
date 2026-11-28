# Codex task — LW-CAR-0138 "gym snacks tier list" (style S2)

First read `carousels/CODEX-SERIES-RULES.md` and `docs/DESIGN-STYLES.md` (style **S2**). Exact copy: `carousels/LW-CAR-0138/copy.json` (content_version 1.0). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/charming-einstein-xgejky`.

**What this is.** Our own gym snacks tier list, opinions and light humour. 18 slides. **Same layouts, type, colours, tier tiles and stars as the approved LW-CAR-0022 (legs) and LW-CAR-0023 (biceps) tier lists**: cover → slide 1, tier dividers → slide 2, item slides → slide 3, ending → slide 19 of `carousels/LW-CAR-0023/outputs/`. Every word comes from this file and copy.json.

## Look (S2)
- **Background:** solid **#F0F1EB**, opaque, no texture.
- **Logo:** `assets/logo/harda-logo-full.png` at x 48, y 19, 218 x 71, with its own transparency. Top 110 px free of everything else.
- **Figure:** realistic **white / light-grey** anatomical mannequin, bald and faceless, fine grey shading, featureless smooth pelvis, opaque shorts **#2A2A2A**, doing what the table says. Equipment and props black / grey, no brands or readable text. No coloured muscles on any figure. No brand names, logos or text on any food or packaging.
- **Accent #F26445:** marker bars behind the item name only (not behind `#N`).
- **Type:** headlines very heavy grotesk, tight spacing, lowercase exactly as written, #2A2A2A. Body clean regular sans, #2A2A2A, left-aligned. Tier lines and the cover subtitle italic regular #6B6B6B.
- **Tier tiles:** rounded square, big white bold letter with a soft shadow: `S` #F26445, `A` #FF9A52, `B` #FFD95A, `C` #3FCF5E, `F` #5BDCE3. Stars under the item name: filled #F26445, empty #D6D6D2, a half star half filled.

## Slides (exact text)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `gym snacks` / `tier list` (marker) / `(in our opinion)` | front view from the thighs up, holding a banana in one hand and a plain shaker in the other; no coloured muscles |
| 2 | tier | tile `F` + `tier` / `skip these` | — |
| 3 | item | `#10` `nothing all day` / `running on air is not a plan.` / stars 1 | sitting on a bench with an empty plate, front view |
| 4 | item | `#9` `candy bar` / `tasty now, crash mid-set.` / stars 1 | holding a plain unbranded candy bar, front view |
| 5 | tier | tile `C` + `tier` / `you can do better` | — |
| 6 | item | `#8` `granola bar` / `fine, but often mostly sugar.` / stars 2.5 | holding a plain bar, front view |
| 7 | item | `#7` `protein bar` / `handy, but some are just candy.` / stars 2.5 | holding a plain unbranded bar while walking with a gym bag, side view |
| 8 | **harda slide** | **paste the ready file `carousels/LW-CAR-0138/assets/cta.png` unchanged** | — |
| 9 | tier | tile `B` + `tier` / `solid picks` | — |
| 10 | item | `#6` `trail mix` / `good, just easy to overdo.` / stars 3 | holding a small bowl of nuts and dried fruit, front view |
| 11 | item | `#5` `rice cakes with honey` / `quick, light and easy on the stomach.` / stars 3.5 | holding rice cakes, front view |
| 12 | tier | tile `A` + `tier` / `worth your time` | — |
| 13 | item | `#4` `banana` / `fast, simple and easy to carry.` / stars 4 | peeling a banana, front view |
| 14 | item | `#3` `toast with peanut butter` / `carbs and some protein in one.` / stars 4.5 | holding toast with peanut butter, front view |
| 15 | tier | tile `S` + `tier` / `the best of the best` | — |
| 16 | item | `#2` `shake and a banana` / `fast, simple and easy when you’re busy.` / stars 5 | holding a plain shaker and a banana, front view |
| 17 | item | `#1` `greek yogurt with fruit` / `protein, carbs and it tastes good.` / stars 5 | eating from a bowl of yogurt with berries, sitting, front view |
| 18 | ending | see below | phone strip |

### Slide 8 — Harda slide (ready file)
Copy `carousels/LW-CAR-0138/assets/cta.png` to `outputs/slide-08.png` **unchanged**. Do not regenerate or edit it.

### Slide 18 — product ending (same composition as `carousels/LW-CAR-0023/outputs/slide-19.png`)
- Headline, large, lowercase, heaviest grotesk, #2A2A2A, left-aligned, with **#F26445 marker bars** under `every set you lift` and `up to you`:
  `harda tracks every set you lift. what you eat is up to you.`
- Body, regular #2A2A2A: `log your workouts and keep your training consistent.`
- Generate only the background, logo area and text. Then paste the ready strip `assets/phone/harda-phone-hand-muscle-balance.png` 1:1 across the full width, its top edge at least 40 px below the last line of body text (it may run off the bottom edge). Never generate or redraw a phone or app UI.

Keep lowercase, hyphens, colons and apostrophes exactly. Do not add capitals or punctuation. A long item name may wrap onto two lines with the marker bar under each line.

## Output
- `outputs/slide-01.png` … `slide-18.png` (1080 x 1350, opaque RGB), `caption.txt` (verbatim from `copy.json` → `caption.text`), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`).
- **Phone ZIP:** also save every slide as JPG (quality 95) and pack them with `caption.txt` using the plain zip tool, no compression: `cd outputs-jpg && zip -0 -X ../LW-CAR-0138-phone.zip *.jpg caption.txt`. This is the ZIP the owner downloads on the phone.
