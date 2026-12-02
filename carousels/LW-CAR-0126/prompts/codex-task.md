# Codex task — LW-CAR-0126 "forearms tier list" (style S2)

First read `carousels/CODEX-SERIES-RULES.md` and `docs/DESIGN-STYLES.md` (style **S2**). Exact copy: `carousels/LW-CAR-0126/copy.json` (content_version 1.0). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/charming-einstein-xgejky`.

**What this is.** Our own forearms tier list. 20 slides. **Same layouts, type, colours, tier tiles and stars as the approved LW-CAR-0022 (legs) and LW-CAR-0023 (biceps) tier lists**: cover → slide 1, tier dividers → slide 2, item slides → slide 3, ending → slide 19 of `carousels/LW-CAR-0023/outputs/`. Every word comes from this file and copy.json.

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
| 1 | cover | `forearms` / `tier list` (marker) / `(ranked worst to best)` | front view from the waist up, one fist clenched in front of the body, forearms filled #F26445 |
| 2 | tier | tile `F` + `tier` / `skip these` | — |
| 3 | item | `#12` `grip trainer` / `good for grip, not for forearm size.` / stars 1 | squeezing a hand grip trainer, front view |
| 4 | item | `#11` `wrist roller` / `burns fast, but too light to grow much.` / stars 1.5 | rolling a wrist roller with a small weight, front view |
| 5 | tier | tile `C` + `tier` / `you can do better` | — |
| 6 | item | `#10` `plate pinch` / `great grip work, little growth.` / stars 2.5 | pinching two weight plates together at the sides, front view |
| 7 | item | `#9` `behind-the-back wrist curl` / `short range and easy to cheat.` / stars 2.5 | holding a barbell behind the back, curling with the wrists, rear view |
| 8 | **harda slide** | **paste the ready file `carousels/LW-CAR-0126/assets/cta.png` unchanged** | — |
| 9 | tier | tile `B` + `tier` / `solid picks` | — |
| 10 | item | `#8` `dead hang` / `grip strength and happy shoulders in one.` / stars 3 | hanging from a pull-up bar, arms straight, front view |
| 11 | item | `#7` `reverse wrist curl` / `trains the top of the forearm.` / stars 3 | seated, forearms on the thighs, lifting a dumbbell with palms down, side view |
| 12 | item | `#6` `towel pull-ups` / `brutal grip work. few can do many.` / stars 3.5 | pull-up holding two towels hung over the bar, front view |
| 13 | tier | tile `A` + `tier` / `worth your time` | — |
| 14 | item | `#5` `hammer curl` / `thicker forearms and a thicker arm.` / stars 4 | standing hammer curl with dumbbells, palms facing in, front view |
| 15 | item | `#4` `cable wrist curl` / `constant tension and easy to progress.` / stars 4 | kneeling at a low cable, curling a bar with the wrists, side view |
| 16 | item | `#3` `farmer’s carry` / `heavy, simple and great for grip.` / stars 4.5 | walking with a heavy dumbbell in each hand, side view |
| 17 | tier | tile `S` + `tier` / `build your forearms on these` | — |
| 18 | item | `#2` `reverse ez-bar curl` / `builds the top of your forearm, the part people see.` / stars 5 | standing EZ-bar curl with an overhand grip, front view |
| 19 | item | `#1` `db wrist curl` / `full range and a big stretch. the best for the inside.` / stars 5 | seated, forearms on the thighs, curling a dumbbell with the wrist, side view |
| 20 | ending | see below | phone strip |

### Slide 8 — Harda slide (ready file)
Copy `carousels/LW-CAR-0126/assets/cta.png` to `outputs/slide-08.png` **unchanged**. Do not regenerate or edit it.

### Slide 20 — product ending (same composition as `carousels/LW-CAR-0023/outputs/slide-19.png`)
- Headline, large, lowercase, heaviest grotesk, #2A2A2A, left-aligned, with **#F26445 marker bars** under `every set` and `your arms keep up`:
  `harda tracks every set and shows if your arms keep up.`
- Body, regular #2A2A2A: `log your workouts and check your muscle balance.`
- Generate only the background, logo area and text. Then paste the ready strip `assets/phone/harda-phone-hand-muscle-balance.png` 1:1 across the full width, its top edge at least 40 px below the last line of body text (it may run off the bottom edge). Never generate or redraw a phone or app UI.

Keep lowercase, hyphens, colons and apostrophes exactly. Do not add capitals or punctuation. A long item name may wrap onto two lines with the marker bar under each line.

## Output
- `outputs/slide-01.png` … `slide-20.png` (1080 x 1350, opaque RGB), `caption.txt` (verbatim from `copy.json` → `caption.text`), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`).
- **Phone ZIP:** also save every slide as JPG (quality 95) and pack them with `caption.txt` using the plain zip tool, no compression: `cd outputs-jpg && zip -0 -X ../LW-CAR-0126-phone.zip *.jpg caption.txt`. This is the ZIP the owner downloads on the phone.
