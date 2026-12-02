# Codex task — LW-CAR-0133 "ranking every bench press variation" (style S2)

First read `carousels/CODEX-SERIES-RULES.md` and `docs/DESIGN-STYLES.md` (style **S2**). Exact copy: `carousels/LW-CAR-0133/copy.json` (content_version 1.0). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/charming-einstein-xgejky`.

**What this is.** Our own ranking every bench press variation, as a tier list. 18 slides. **Same layouts, type, colours, tier tiles and stars as the approved LW-CAR-0022 (legs) and LW-CAR-0023 (biceps) tier lists**: cover → slide 1, tier dividers → slide 2, item slides → slide 3, ending → slide 19 of `carousels/LW-CAR-0023/outputs/`. Every word comes from this file and copy.json.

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
| 1 | cover | `ranking every` / `bench press variation` (marker) / `(worst to best)` | front view from the thighs up, hands on hips, chest filled #F26445 |
| 2 | tier | tile `F` + `tier` / `skip these` | — |
| 3 | item | `#10` `floor press` / `the short range holds you back.` / stars 1.5 | lying on the floor, pressing a barbell, side view |
| 4 | item | `#9` `reverse-grip bench` / `awkward and hard on the wrists.` / stars 1.5 | bench press with an underhand grip, side view |
| 5 | tier | tile `C` + `tier` / `you can do better` | — |
| 6 | item | `#8` `guillotine press` / `a huge stretch, but risky on the shoulders.` / stars 2 | bench press lowering the bar to the neck, side view |
| 7 | item | `#7` `decline bench press` / `a short range, mostly lower chest.` / stars 2.5 | decline barbell bench press, side view |
| 8 | **harda slide** | **paste the ready file `carousels/LW-CAR-0133/assets/cta.png` unchanged** | — |
| 9 | tier | tile `B` + `tier` / `solid picks` | — |
| 10 | item | `#6` `close-grip bench` / `more triceps than chest.` / stars 3 | close-grip barbell bench press, side view |
| 11 | item | `#5` `barbell bench press` / `great for strength, not always for chest size.` / stars 3.5 | barbell bench press in a rack, side view |
| 12 | tier | tile `A` + `tier` / `worth your time` | — |
| 13 | item | `#4` `db bench press` / `a deeper range, each side works alone.` / stars 4 | dumbbell bench press on a flat bench, front three-quarter view |
| 14 | item | `#3` `machine chest press` / `stable and easy to push hard.` / stars 4.5 | seated chest press machine, side view |
| 15 | tier | tile `S` + `tier` / `the best of the best` | — |
| 16 | item | `#2` `incline smith press` / `stable, so you can add weight every week.` / stars 5 | incline bench press in a Smith machine, side view |
| 17 | item | `#1` `low-incline db press` / `a deep stretch and the upper chest working.` / stars 5 | dumbbell press on a low incline bench, front three-quarter view |
| 18 | ending | see below | phone strip |

### Slide 8 — Harda slide (ready file)
Copy `carousels/LW-CAR-0133/assets/cta.png` to `outputs/slide-08.png` **unchanged**. Do not regenerate or edit it.

### Slide 18 — product ending (same composition as `carousels/LW-CAR-0023/outputs/slide-19.png`)
- Headline, large, lowercase, heaviest grotesk, #2A2A2A, left-aligned, with **#F26445 marker bars** under `every set` and `your chest keeps up`:
  `harda tracks every set and shows if your chest keeps up.`
- Body, regular #2A2A2A: `log your workouts and check your muscle balance.`
- Generate only the background, logo area and text. Then paste the ready strip `assets/phone/harda-phone-hand-muscle-balance.png` 1:1 across the full width, its top edge at least 40 px below the last line of body text (it may run off the bottom edge). Never generate or redraw a phone or app UI.

Keep lowercase, hyphens, colons and apostrophes exactly. Do not add capitals or punctuation. A long item name may wrap onto two lines with the marker bar under each line.

## Output
- `outputs/slide-01.png` … `slide-18.png` (1080 x 1350, opaque RGB), `caption.txt` (verbatim from `copy.json` → `caption.text`), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`).
- **Phone ZIP:** also save every slide as JPG (quality 95) and pack them with `caption.txt` using the plain zip tool, no compression: `cd outputs-jpg && zip -0 -X ../LW-CAR-0133-phone.zip *.jpg caption.txt`. This is the ZIP the owner downloads on the phone.
