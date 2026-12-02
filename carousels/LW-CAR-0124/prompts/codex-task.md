# Codex task — LW-CAR-0124 "hamstrings tier list" (style S2)

First read `carousels/CODEX-SERIES-RULES.md` and `docs/DESIGN-STYLES.md` (style **S2**). Exact copy: `carousels/LW-CAR-0124/copy.json` (content_version 1.0). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/charming-einstein-xgejky`.

**What this is.** Our own hamstrings tier list. 20 slides. **Same layouts, type, colours, tier tiles and stars as the approved LW-CAR-0022 (legs) and LW-CAR-0023 (biceps) tier lists**: cover → slide 1, tier dividers → slide 2, item slides → slide 3, ending → slide 19 of `carousels/LW-CAR-0023/outputs/`. Every word comes from this file and copy.json.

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
| 1 | cover | `hamstrings` / `tier list` (marker) / `(ranked worst to best)` | rear view, full body, standing, hamstrings filled #F26445 |
| 2 | tier | tile `F` + `tier` / `skip these` | — |
| 3 | item | `#12` `kettlebell swings` / `great for conditioning, not for hamstring size.` / stars 1 | swinging a kettlebell to chest height, side view |
| 4 | item | `#11` `light good mornings` / `more lower back than hamstrings for most people.` / stars 1.5 | barbell on the back, hinging forward, side view |
| 5 | tier | tile `C` + `tier` / `you can do better` | — |
| 6 | item | `#10` `glute ham raise` / `great, but very hard and most gyms don’t have one.` / stars 2.5 | on a glute ham raise bench, lowering forward, side view |
| 7 | item | `#9` `nordic curl` / `brutally hard. few people can do enough reps.` / stars 2.5 | kneeling, feet held, lowering the torso forward, side view |
| 8 | **harda slide** | **paste the ready file `carousels/LW-CAR-0124/assets/cta.png` unchanged** | — |
| 9 | tier | tile `B` + `tier` / `solid picks` | — |
| 10 | item | `#8` `conventional deadlift` / `strong, but more back and glutes than hamstrings.` / stars 3 | conventional barbell deadlift at the top, side view |
| 11 | item | `#7` `single-leg rdl` / `a good stretch, but balance limits the weight.` / stars 3 | standing on one leg, hinging forward with a dumbbell, side view |
| 12 | item | `#6` `stiff-leg deadlift` / `a solid stretch with straighter legs.` / stars 3.5 | barbell stiff-leg deadlift, legs almost straight, side view |
| 13 | tier | tile `A` + `tier` / `worth your time` | — |
| 14 | item | `#5` `lying leg curl` / `easy to learn and easy to load.` / stars 4 | lying leg curl machine, heels curled toward the glutes, side view |
| 15 | item | `#4` `45° back extension` / `hips do the work, hamstrings under stretch.` / stars 4 | 45-degree back extension bench at the top, side view |
| 16 | item | `#3` `db romanian deadlift` / `a deep stretch and easy on the back.` / stars 4.5 | holding two dumbbells, hip hinge with a flat back, side view |
| 17 | tier | tile `S` + `tier` / `build your hamstrings on these` | — |
| 18 | item | `#2` `romanian deadlift` / `the best hinge for hamstrings. heavy and deep.` / stars 5 | barbell hip hinge with a flat back, bar at mid-shin, side view |
| 19 | item | `#1` `seated leg curl` / `trains them in a long stretch. the best curl you can do.` / stars 5 | seated leg curl machine, side view |
| 20 | ending | see below | phone strip |

### Slide 8 — Harda slide (ready file)
Copy `carousels/LW-CAR-0124/assets/cta.png` to `outputs/slide-08.png` **unchanged**. Do not regenerate or edit it.

### Slide 20 — product ending (same composition as `carousels/LW-CAR-0023/outputs/slide-19.png`)
- Headline, large, lowercase, heaviest grotesk, #2A2A2A, left-aligned, with **#F26445 marker bars** under `every set` and `your legs keep up`:
  `harda tracks every set and shows if your legs keep up.`
- Body, regular #2A2A2A: `log your workouts and check your muscle balance.`
- Generate only the background, logo area and text. Then paste the ready strip `assets/phone/harda-phone-hand-muscle-balance.png` 1:1 across the full width, its top edge at least 40 px below the last line of body text (it may run off the bottom edge). Never generate or redraw a phone or app UI.

Keep lowercase, hyphens, colons and apostrophes exactly. Do not add capitals or punctuation. A long item name may wrap onto two lines with the marker bar under each line.

## Output
- `outputs/slide-01.png` … `slide-20.png` (1080 x 1350, opaque RGB), `caption.txt` (verbatim from `copy.json` → `caption.text`), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`).
- **Phone ZIP:** also save every slide as JPG (quality 95) and pack them with `caption.txt` using the plain zip tool, no compression: `cd outputs-jpg && zip -0 -X ../LW-CAR-0124-phone.zip *.jpg caption.txt`. This is the ZIP the owner downloads on the phone.
