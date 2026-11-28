# Codex task — LW-CAR-0135 "ranking every pull-up variation" (style S2)

First read `carousels/CODEX-SERIES-RULES.md` and `docs/DESIGN-STYLES.md` (style **S2**). Exact copy: `carousels/LW-CAR-0135/copy.json` (content_version 1.0). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/charming-einstein-xgejky`.

**What this is.** Our own ranking every pull-up variation, as a tier list. 18 slides. **Same layouts, type, colours, tier tiles and stars as the approved LW-CAR-0022 (legs) and LW-CAR-0023 (biceps) tier lists**: cover → slide 1, tier dividers → slide 2, item slides → slide 3, ending → slide 19 of `carousels/LW-CAR-0023/outputs/`. Every word comes from this file and copy.json.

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
| 1 | cover | `ranking every` / `pull-up variation` (marker) / `(worst to best)` | rear view from the waist up, hanging from a pull-up bar, lats filled #F26445 |
| 2 | tier | tile `F` + `tier` / `skip these` | — |
| 3 | item | `#10` `kipping pull-up` / `momentum does the work.` / stars 1 | swinging pull-up, legs kicking, side view |
| 4 | item | `#9` `behind-the-neck pull-up` / `hard on the shoulders for no reason.` / stars 1.5 | pull-up with the head in front of the bar, rear view |
| 5 | tier | tile `C` + `tier` / `you can do better` | — |
| 6 | item | `#8` `band-assisted pull-up` / `great to learn, too easy at the top.` / stars 2.5 | pull-up with a band under the knees, front view |
| 7 | item | `#7` `negative pull-up` / `great to learn, only half the rep.` / stars 2.5 | lowering slowly from the top of a pull-up, front view |
| 8 | **harda slide** | **paste the ready file `carousels/LW-CAR-0135/assets/cta.png` unchanged** | — |
| 9 | tier | tile `B` + `tier` / `solid picks` | — |
| 10 | item | `#6` `wide-grip pull-up` / `a too-wide grip shortens the range.` / stars 3 | wide-grip pull-up at the top, rear view |
| 11 | item | `#5` `commando pull-up` / `fun, but uneven.` / stars 3 | pull-up with hands one in front of the other, side view |
| 12 | tier | tile `A` + `tier` / `worth your time` | — |
| 13 | item | `#4` `neutral-grip pull-up` / `easy on the elbows, a strong position.` / stars 4 | pull-up on parallel handles, front view |
| 14 | item | `#3` `chin-up` / `biceps help and a big stretch.` / stars 4.5 | chin-up, underhand grip, chin over the bar, front view |
| 15 | tier | tile `S` + `tier` / `the best of the best` | — |
| 16 | item | `#2` `weighted pull-up` / `add weight once they get easy.` / stars 5 | pull-up with a plate hanging from a dip belt, rear view |
| 17 | item | `#1` `full-range pull-up` / `dead hang to chin over the bar, every rep.` / stars 5 | strict pull-up, shoulder-width grip, chin over the bar, rear view |
| 18 | ending | see below | phone strip |

### Slide 8 — Harda slide (ready file)
Copy `carousels/LW-CAR-0135/assets/cta.png` to `outputs/slide-08.png` **unchanged**. Do not regenerate or edit it.

### Slide 18 — product ending (same composition as `carousels/LW-CAR-0023/outputs/slide-19.png`)
- Headline, large, lowercase, heaviest grotesk, #2A2A2A, left-aligned, with **#F26445 marker bars** under `every set` and `your back keeps up`:
  `harda tracks every set and shows if your back keeps up.`
- Body, regular #2A2A2A: `log your workouts and check your muscle balance.`
- Generate only the background, logo area and text. Then paste the ready strip `assets/phone/harda-phone-hand-muscle-balance.png` 1:1 across the full width, its top edge at least 40 px below the last line of body text (it may run off the bottom edge). Never generate or redraw a phone or app UI.

Keep lowercase, hyphens, colons and apostrophes exactly. Do not add capitals or punctuation. A long item name may wrap onto two lines with the marker bar under each line.

## Output
- `outputs/slide-01.png` … `slide-18.png` (1080 x 1350, opaque RGB), `caption.txt` (verbatim from `copy.json` → `caption.text`), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`).
- **Phone ZIP:** also save every slide as JPG (quality 95) and pack them with `caption.txt` using the plain zip tool, no compression: `cd outputs-jpg && zip -0 -X ../LW-CAR-0135-phone.zip *.jpg caption.txt`. This is the ZIP the owner downloads on the phone.
