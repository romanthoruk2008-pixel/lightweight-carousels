# Codex task — LW-CAR-0128 "lats tier list" (style S2)

First read `carousels/CODEX-SERIES-RULES.md` and `docs/DESIGN-STYLES.md` (style **S2**). Exact copy: `carousels/LW-CAR-0128/copy.json` (content_version 1.0). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/charming-einstein-xgejky`.

**What this is.** Our own lats tier list. 20 slides. **Same layouts, type, colours, tier tiles and stars as the approved LW-CAR-0022 (legs) and LW-CAR-0023 (biceps) tier lists**: cover → slide 1, tier dividers → slide 2, item slides → slide 3, ending → slide 19 of `carousels/LW-CAR-0023/outputs/`. Every word comes from this file and copy.json.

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
| 1 | cover | `lats` / `tier list` (marker) / `(ranked worst to best)` | rear view from the waist up, rear lat spread, lats filled #F26445 |
| 2 | tier | tile `F` + `tier` / `skip these` | — |
| 3 | item | `#12` `behind-the-neck pulldown` / `awkward on the shoulders. the front works just as well.` / stars 1.5 | seated lat pulldown, bar pulled behind the head, rear view |
| 4 | item | `#11` `db pullover` / `more chest and triceps than lats for most people.` / stars 1.5 | lying across a bench, one dumbbell held overhead with both hands, side view |
| 5 | tier | tile `C` + `tier` / `you can do better` | — |
| 6 | item | `#10` `straight-arm pulldown` / `a nice feel, but a finisher, not a builder.` / stars 2.5 | standing at a high cable, straight arms pushing a bar down to the thighs, side view |
| 7 | item | `#9` `inverted rows` / `more mid back than lats.` / stars 2.5 | under a low bar, body straight, chest pulled up to the bar, side view |
| 8 | **harda slide** | **paste the ready file `carousels/LW-CAR-0128/assets/cta.png` unchanged** | — |
| 9 | tier | tile `B` + `tier` / `solid picks` | — |
| 10 | item | `#8` `wide-grip pull-ups` / `a too-wide grip shortens the range.` / stars 3 | wide-grip pull-up at the top, rear view |
| 11 | item | `#7` `barbell row` / `more thickness than width.` / stars 3 | bent-over barbell row, bar pulled to the lower chest, side view |
| 12 | item | `#6` `single-arm db row` / `easy to load and great for a weaker side.` / stars 3.5 | one knee on a bench, rowing a dumbbell, side view |
| 13 | tier | tile `A` + `tier` / `worth your time` | — |
| 14 | item | `#5` `chin-ups` / `a big stretch, and easy to add weight.` / stars 4 | chin-up with an underhand grip, chin over the bar, front view |
| 15 | item | `#4` `close-grip pulldown` / `elbows to your sides, all lats.` / stars 4 | seated pulldown with a close V-handle, rear view |
| 16 | item | `#3` `machine pulldown` / `stable, heavy and easy to feel.` / stars 4.5 | seated plate-loaded pulldown machine, handles pulled down, rear view |
| 17 | tier | tile `S` + `tier` / `build your lats on these` | — |
| 18 | item | `#2` `lat pulldown` / `easy to load, easy to feel, great for width.` / stars 5 | seated lat pulldown, wide bar pulled to the upper chest, rear view |
| 19 | item | `#1` `single-arm cable pulldown` / `a huge stretch and your lat does all the work.` / stars 5 | kneeling below a high cable, pulling a single handle down to the side, rear view |
| 20 | ending | see below | phone strip |

### Slide 8 — Harda slide (ready file)
Copy `carousels/LW-CAR-0128/assets/cta.png` to `outputs/slide-08.png` **unchanged**. Do not regenerate or edit it.

### Slide 20 — product ending (same composition as `carousels/LW-CAR-0023/outputs/slide-19.png`)
- Headline, large, lowercase, heaviest grotesk, #2A2A2A, left-aligned, with **#F26445 marker bars** under `every set` and `your back keeps up`:
  `harda tracks every set and shows if your back keeps up.`
- Body, regular #2A2A2A: `log your workouts and check your muscle balance.`
- Generate only the background, logo area and text. Then paste the ready strip `assets/phone/harda-phone-hand-muscle-balance.png` 1:1 across the full width, its top edge at least 40 px below the last line of body text (it may run off the bottom edge). Never generate or redraw a phone or app UI.

Keep lowercase, hyphens, colons and apostrophes exactly. Do not add capitals or punctuation. A long item name may wrap onto two lines with the marker bar under each line.

## Output
- `outputs/slide-01.png` … `slide-20.png` (1080 x 1350, opaque RGB), `caption.txt` (verbatim from `copy.json` → `caption.text`), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`).
- **Phone ZIP:** also save every slide as JPG (quality 95) and pack them with `caption.txt` using the plain zip tool, no compression: `cd outputs-jpg && zip -0 -X ../LW-CAR-0128-phone.zip *.jpg caption.txt`. This is the ZIP the owner downloads on the phone.
