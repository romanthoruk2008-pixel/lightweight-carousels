# Codex task — LW-CAR-0131 "glutes tier list (machines only)" (style S2)

First read `carousels/CODEX-SERIES-RULES.md` and `docs/DESIGN-STYLES.md` (style **S2**). Exact copy: `carousels/LW-CAR-0131/copy.json` (content_version 1.0). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/charming-einstein-xgejky`.

**What this is.** A glutes tier list with gym machines only, sister of LW-CAR-0027. 20 slides. **Same layouts, type, colours, tier tiles and stars as the approved LW-CAR-0022 (legs) and LW-CAR-0023 (biceps) tier lists**: cover → slide 1, tier dividers → slide 2, item slides → slide 3, ending → slide 19 of `carousels/LW-CAR-0023/outputs/`. Every word comes from this file and copy.json.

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
| 1 | cover | `glutes tier list` / `machines only` (marker) / `(ranked worst to best)` | rear three-quarter view from the waist to the knees, standing, glutes filled #F26445, opaque #2A2A2A shorts |
| 2 | tier | tile `F` + `tier` / `skip these` | — |
| 3 | item | `#12` `adductor machine` / `inner thighs, not glutes.` / stars 1 | seated hip adductor machine, legs squeezing in, front view |
| 4 | item | `#11` `leg extension` / `all quads, zero glutes.` / stars 1 | seated leg extension machine, side view |
| 5 | tier | tile `C` + `tier` / `you can do better` | — |
| 6 | item | `#10` `seated leg curl` / `mostly hamstrings.` / stars 2 | seated leg curl machine, side view |
| 7 | item | `#9` `kickback machine` / `a nice squeeze, but a short range.` / stars 2.5 | on a glute kickback machine, one leg pushed back, side view |
| 8 | **harda slide** | **paste the ready file `carousels/LW-CAR-0131/assets/cta.png` unchanged** | — |
| 9 | tier | tile `B` + `tier` / `solid picks` | — |
| 10 | item | `#8` `leg press, feet high` / `feet high and wide for more glutes.` / stars 3 | seated 45-degree leg press, feet high on the platform, side view |
| 11 | item | `#7` `cable kickback` / `constant tension, but light.` / stars 3 | at a low cable with an ankle strap, kicking one leg back, side view |
| 12 | item | `#6` `cable pull-through` / `a hip hinge with tension at the top.` / stars 3.5 | facing away from a low cable, pulling a rope through the legs, side view |
| 13 | tier | tile `A` + `tier` / `worth your time` | — |
| 14 | item | `#5` `hip abduction machine` / `the side of your hips. lean forward.` / stars 4 | seated hip abductor machine, legs pushing out, torso leaning forward, front view |
| 15 | item | `#4` `45° back extension` / `round your upper back and push with the hips.` / stars 4 | 45-degree back extension bench, side view |
| 16 | item | `#3` `smith machine hip thrust` / `a stable bar path, easy to load.` / stars 4.5 | upper back on a bench, Smith machine bar across the hips, side view |
| 17 | tier | tile `S` + `tier` / `build your glutes on these` | — |
| 18 | item | `#2` `smith bulgarian split squat` / `a deep stretch with no balancing.` / stars 5 | rear foot on a bench, Smith machine bar on the back, side view |
| 19 | item | `#1` `hip thrust machine` / `heavy, stable and all glutes.` / stars 5 | seated in a plate-loaded hip thrust machine, hips at the top, side view |
| 20 | ending | see below | phone strip |

### Slide 8 — Harda slide (ready file)
Copy `carousels/LW-CAR-0131/assets/cta.png` to `outputs/slide-08.png` **unchanged**. Do not regenerate or edit it.

### Slide 20 — product ending (same composition as `carousels/LW-CAR-0023/outputs/slide-19.png`)
- Headline, large, lowercase, heaviest grotesk, #2A2A2A, left-aligned, with **#F26445 marker bars** under `every set` and `your legs keep up`:
  `harda tracks every set and shows if your legs keep up.`
- Body, regular #2A2A2A: `log your workouts and check your muscle balance.`
- Generate only the background, logo area and text. Then paste the ready strip `assets/phone/harda-phone-hand-muscle-balance.png` 1:1 across the full width, its top edge at least 40 px below the last line of body text (it may run off the bottom edge). Never generate or redraw a phone or app UI.

Keep lowercase, hyphens, colons and apostrophes exactly. Do not add capitals or punctuation. A long item name may wrap onto two lines with the marker bar under each line.

## Output
- `outputs/slide-01.png` … `slide-20.png` (1080 x 1350, opaque RGB), `caption.txt` (verbatim from `copy.json` → `caption.text`), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`).
- **Phone ZIP:** also save every slide as JPG (quality 95) and pack them with `caption.txt` using the plain zip tool, no compression: `cd outputs-jpg && zip -0 -X ../LW-CAR-0131-phone.zip *.jpg caption.txt`. This is the ZIP the owner downloads on the phone.
