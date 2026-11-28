# Codex task — LW-CAR-0139 "gym habits tier list" (style S2)

First read `carousels/CODEX-SERIES-RULES.md` and `docs/DESIGN-STYLES.md` (style **S2**). Exact copy: `carousels/LW-CAR-0139/copy.json` (content_version 1.0). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/charming-einstein-xgejky`.

**What this is.** Our own gym habits tier list, opinions and light humour. 18 slides. **Same layouts, type, colours, tier tiles and stars as the approved LW-CAR-0022 (legs) and LW-CAR-0023 (biceps) tier lists**: cover → slide 1, tier dividers → slide 2, item slides → slide 3, ending → slide 19 of `carousels/LW-CAR-0023/outputs/`. Every word comes from this file and copy.json.

## Look (S2)
- **Background:** solid **#F0F1EB**, opaque, no texture.
- **Logo:** `assets/logo/harda-logo-full.png` at x 48, y 19, 218 x 71, with its own transparency. Top 110 px free of everything else.
- **Figure:** realistic **white / light-grey** anatomical mannequin, bald and faceless, fine grey shading, featureless smooth pelvis, opaque shorts **#2A2A2A**, doing what the table says. Equipment and props black / grey, no brands or readable text. No coloured muscles on any figure.
- **Accent #F26445:** marker bars behind the item name only (not behind `#N`).
- **Type:** headlines very heavy grotesk, tight spacing, lowercase exactly as written, #2A2A2A. Body clean regular sans, #2A2A2A, left-aligned. Tier lines and the cover subtitle italic regular #6B6B6B.
- **Tier tiles:** rounded square, big white bold letter with a soft shadow: `S` #F26445, `A` #FF9A52, `B` #FFD95A, `C` #3FCF5E, `F` #5BDCE3. Stars under the item name: filled #F26445, empty #D6D6D2, a half star half filled.

## Slides (exact text)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `gym habits` / `tier list` (marker) / `(worst to best)` | front view from the thighs up, standing by a squat rack, arms crossed; no coloured muscles |
| 2 | tier | tile `F` + `tier` / `drop these` | — |
| 3 | item | `#10` `ego lifting` / `heavy weight, half reps, sore joints.` / stars 1 | struggling with a too-heavy barbell curl, swinging, front view |
| 4 | item | `#9` `phone breaks between sets` / `a 2-minute rest becomes 15.` / stars 1 | sitting on a bench scrolling a phone (screen not visible), front view |
| 5 | tier | tile `C` + `tier` / `be careful` | — |
| 6 | item | `#8` `failure on every set` / `you can’t recover from that every day.` / stars 2 | collapsing at the end of a bench press, side view |
| 7 | item | `#7` `copying influencer programs` / `their plan isn’t built for you.` / stars 2.5 | looking at a phone and copying a pose, front view |
| 8 | **harda slide** | **paste the ready file `carousels/LW-CAR-0139/assets/cta.png` unchanged** | — |
| 9 | tier | tile `B` + `tier` / `good` | — |
| 10 | item | `#6` `training with a buddy` / `great, if you actually train.` / stars 3 | two figures doing a high five between sets, front view |
| 11 | item | `#5` `stretching after` / `your body says thank you.` / stars 3.5 | stretching the hamstrings on a mat, side view |
| 12 | tier | tile `A` + `tier` / `great` | — |
| 13 | item | `#4` `warming up every time` / `the boring habit that keeps you training.` / stars 4 | squatting with an empty bar, side view |
| 14 | item | `#3` `resting properly` / `a real rest means a stronger next set.` / stars 4.5 | sitting on a bench drinking from a plain water bottle, calm, front view |
| 15 | tier | tile `S` + `tier` / `elite` | — |
| 16 | item | `#2` `sleeping enough` / `you grow while you sleep, not while you lift.` / stars 5 | lying in bed asleep, side view |
| 17 | item | `#1` `tracking every set` / `you can’t beat last week if you don’t remember it.` / stars 5 | standing by a rack, logging on a phone (screen not visible), focused, front view |
| 18 | ending | see below | phone strip |

### Slide 8 — Harda slide (ready file)
Copy `carousels/LW-CAR-0139/assets/cta.png` to `outputs/slide-08.png` **unchanged**. Do not regenerate or edit it.

### Slide 18 — product ending (same composition as `carousels/LW-CAR-0023/outputs/slide-19.png`)
- Headline, large, lowercase, heaviest grotesk, #2A2A2A, left-aligned, with **#F26445 marker bars** under `every set you lift` and `the #1 habit`:
  `harda tracks every set you lift. the #1 habit on this list.`
- Body, regular #2A2A2A: `log your workouts and check your muscle balance.`
- Generate only the background, logo area and text. Then paste the ready strip `assets/phone/harda-phone-hand-muscle-balance.png` 1:1 across the full width, its top edge at least 40 px below the last line of body text (it may run off the bottom edge). Never generate or redraw a phone or app UI.

Keep lowercase, hyphens, colons and apostrophes exactly. Do not add capitals or punctuation. A long item name may wrap onto two lines with the marker bar under each line.

## Output
- `outputs/slide-01.png` … `slide-18.png` (1080 x 1350, opaque RGB), `caption.txt` (verbatim from `copy.json` → `caption.text`), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`).
- **Phone ZIP:** also save every slide as JPG (quality 95) and pack them with `caption.txt` using the plain zip tool, no compression: `cd outputs-jpg && zip -0 -X ../LW-CAR-0139-phone.zip *.jpg caption.txt`. This is the ZIP the owner downloads on the phone.
