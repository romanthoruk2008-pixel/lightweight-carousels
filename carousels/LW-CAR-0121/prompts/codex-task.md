# Codex task — LW-CAR-0121 "shoulders tier list" (style S2)

First read `carousels/CODEX-SERIES-RULES.md` and `docs/DESIGN-STYLES.md` (style **S2**). Exact copy: `carousels/LW-CAR-0121/copy.json` (content_version 1.0). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/charming-einstein-xgejky`.

**What this is.** Our own shoulders tier list. 20 slides. **Same layouts, type, colours, tier tiles and stars as the approved LW-CAR-0022 (legs) and LW-CAR-0023 (biceps) tier lists**: cover → slide 1, tier dividers → slide 2, item slides → slide 3, ending → slide 19 of `carousels/LW-CAR-0023/outputs/`. Every word comes from this file and copy.json.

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
| 1 | cover | `shoulders` / `tier list` (marker) / `(ranked worst to best)` | front view from the waist up, arms slightly away from the body, all three delts filled #F26445 |
| 2 | tier | tile `F` + `tier` / `skip these` | — |
| 3 | item | `#12` `front raise` / `your front delts already work on every press.` / stars 1 | standing front raise with two dumbbells, front view |
| 4 | item | `#11` `narrow upright row` / `hard on the shoulder joint for a lot of people.` / stars 1.5 | standing, barbell pulled up to the chin with a narrow grip, front view |
| 5 | tier | tile `C` + `tier` / `you can do better` | — |
| 6 | item | `#10` `arnold press` / `fancy, but not better than a normal press.` / stars 2.5 | seated, rotating two dumbbells while pressing up, front view |
| 7 | item | `#9` `band pull-apart` / `a great warm-up, too light to build size.` / stars 2.5 | standing, pulling a resistance band apart at chest height, front view |
| 8 | **harda slide** | **paste the ready file `carousels/LW-CAR-0121/assets/cta.png` unchanged** | — |
| 9 | tier | tile `B` + `tier` / `solid picks` | — |
| 10 | item | `#8` `barbell overhead press` / `strong and classic, but your back and triceps limit it.` / stars 3 | standing barbell overhead press at the top, side view |
| 11 | item | `#7` `db lateral raise` / `the go-to for side delts, if you don’t swing.` / stars 3.5 | standing dumbbell lateral raise at shoulder height, front view |
| 12 | item | `#6` `face pull` / `rear delts and healthy shoulders in one move.` / stars 3.5 | standing at a high cable with a rope, pulling it toward the face, side view |
| 13 | tier | tile `A` + `tier` / `worth your time` | — |
| 14 | item | `#5` `seated db press` / `stable, easy to load, great for front delts.` / stars 4 | seated dumbbell shoulder press on an upright bench, front view |
| 15 | item | `#4` `reverse pec deck` / `the easiest way to hit your rear delts.` / stars 4 | seated reverse pec deck, arms opening wide, rear view |
| 16 | item | `#3` `machine shoulder press` / `nothing to balance, just push.` / stars 4.5 | seated shoulder press machine, handles pressed up, front three-quarter view |
| 17 | tier | tile `S` + `tier` / `build your shoulders on these` | — |
| 18 | item | `#2` `machine lateral raise` / `constant tension on the side delts, easy to progress.` / stars 5 | seated lateral raise machine, arms out to the sides, front view |
| 19 | item | `#1` `cable lateral raise` / `tension at the bottom where dumbbells give none.` / stars 5 | standing side-on to a low cable, raising one arm out to the side, front view |
| 20 | ending | see below | phone strip |

### Slide 8 — Harda slide (ready file)
Copy `carousels/LW-CAR-0121/assets/cta.png` to `outputs/slide-08.png` **unchanged**. Do not regenerate or edit it.

### Slide 20 — product ending (same composition as `carousels/LW-CAR-0023/outputs/slide-19.png`)
- Headline, large, lowercase, heaviest grotesk, #2A2A2A, left-aligned, with **#F26445 marker bars** under `every set you lift` and `your shoulders keep up`:
  `harda tracks every set you lift and shows if your shoulders keep up.`
- Body, regular #2A2A2A: `log your workouts and check your muscle balance.`
- Generate only the background, logo area and text. Then paste the ready strip `assets/phone/harda-phone-hand-muscle-balance.png` 1:1 across the full width, its top edge at least 40 px below the last line of body text (it may run off the bottom edge). Never generate or redraw a phone or app UI.

Keep lowercase, hyphens, colons and apostrophes exactly. Do not add capitals or punctuation. A long item name may wrap onto two lines with the marker bar under each line.

## Output
- `outputs/slide-01.png` … `slide-20.png` (1080 x 1350, opaque RGB), `caption.txt` (verbatim from `copy.json` → `caption.text`), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`).
- **Phone ZIP:** also save every slide as JPG (quality 95) and pack them with `caption.txt` using the plain zip tool, no compression: `cd outputs-jpg && zip -0 -X ../LW-CAR-0121-phone.zip *.jpg caption.txt`. This is the ZIP the owner downloads on the phone.
