# Codex task — LW-CAR-0141 "types of gym bros tier list" (style S2)

First read `carousels/CODEX-SERIES-RULES.md` and `docs/DESIGN-STYLES.md` (style **S2**). Exact copy: `carousels/LW-CAR-0141/copy.json` (content_version 1.0). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/charming-einstein-xgejky`.

**What this is.** Our own types of gym bros tier list, opinions and light humour. 18 slides. **Same layouts, type, colours, tier tiles and stars as the approved LW-CAR-0022 (legs) and LW-CAR-0023 (biceps) tier lists**: cover → slide 1, tier dividers → slide 2, item slides → slide 3, ending → slide 19 of `carousels/LW-CAR-0023/outputs/`. Every word comes from this file and copy.json.

## Look (S2)
- **Background:** solid **#F0F1EB**, opaque, no texture.
- **Logo:** `assets/logo/harda-logo-full.png` at x 48, y 19, 218 x 71, with its own transparency. Top 110 px free of everything else.
- **Figure:** realistic **white / light-grey** anatomical mannequin, bald and faceless, fine grey shading, featureless smooth pelvis, opaque shorts **#2A2A2A**, doing what the table says. Equipment and props black / grey, no brands or readable text. No coloured muscles on any figure. Keep the humour friendly; nobody looks mocked.
- **Accent #F26445:** marker bars behind the item name only (not behind `#N`).
- **Type:** headlines very heavy grotesk, tight spacing, lowercase exactly as written, #2A2A2A. Body clean regular sans, #2A2A2A, left-aligned. Tier lines and the cover subtitle italic regular #6B6B6B.
- **Tier tiles:** rounded square, big white bold letter with a soft shadow: `S` #F26445, `A` #FF9A52, `B` #FFD95A, `C` #3FCF5E, `F` #5BDCE3. Stars under the item name: filled #F26445, empty #D6D6D2, a half star half filled.

## Slides (exact text)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `types of gym bros` / `tier list` (marker) / `(which one are you?)` | two figures from the thighs up giving each other a fist bump; no coloured muscles |
| 2 | tier | tile `F` + `tier` / `please no` | — |
| 3 | item | `#10` `curls in the squat rack` / `the rack is for squats, bro.` / stars 1 | curling a barbell inside a squat rack, front view |
| 4 | item | `#9` `unsolicited advice guy` / `nobody asked. he explains anyway.` / stars 1 | one figure pointing and lecturing a second figure who is mid-set, front view |
| 5 | tier | tile `C` + `tier` / `we see you` | — |
| 6 | item | `#8` `the mirror guy` / `every set, a flex check.` / stars 2 | flexing in a plain mirror, side view |
| 7 | item | `#7` `the grunter` / `the whole gym knows his sets.` / stars 2.5 | deadlifting with the mouth wide open, side view |
| 8 | **harda slide** | **paste the ready file `carousels/LW-CAR-0141/assets/cta.png` unchanged** | — |
| 9 | tier | tile `B` + `tier` / `respect` | — |
| 10 | item | `#6` `headphones on, no talking` / `here to train. that’s it.` / stars 3 | training alone with plain black over-ear headphones, side view |
| 11 | item | `#5` `the 5am guy` / `empty gym, strong coffee, every day.` / stars 3.5 | squatting in an empty gym, a wall clock showing 5:00, side view |
| 12 | tier | tile `A` + `tier` / `legend` | — |
| 13 | item | `#4` `always spots you` / `you ask once, he’s there forever.` / stars 4 | one figure spotting a second figure on a bench press, side view |
| 14 | item | `#3` `re-racks everything` / `leaves the gym better than he found it.` / stars 4.5 | sliding a plate back onto a weight tree, front view |
| 15 | tier | tile `S` + `tier` / `the dream` | — |
| 16 | item | `#2` `the hype man` / `screams ‘one more’ when you need it.` / stars 5 | one figure cheering with fists up next to a second figure squatting, front view |
| 17 | item | `#1` `tracks every set` / `knows his numbers and beats them every week.` / stars 5 | standing by a rack, logging on a phone (screen not visible), front view |
| 18 | ending | see below | phone strip |

### Slide 8 — Harda slide (ready file)
Copy `carousels/LW-CAR-0141/assets/cta.png` to `outputs/slide-08.png` **unchanged**. Do not regenerate or edit it.

### Slide 18 — product ending (same composition as `carousels/LW-CAR-0023/outputs/slide-19.png`)
- Headline, large, lowercase, heaviest grotesk, #2A2A2A, left-aligned, with **#F26445 marker bars** under `every set you lift` and `the #1 gym bro`:
  `harda tracks every set you lift. be the #1 gym bro.`
- Body, regular #2A2A2A: `log your workouts and check your muscle balance.`
- Generate only the background, logo area and text. Then paste the ready strip `assets/phone/harda-phone-hand-muscle-balance.png` 1:1 across the full width, its top edge at least 40 px below the last line of body text (it may run off the bottom edge). Never generate or redraw a phone or app UI.

Keep lowercase, hyphens, colons and apostrophes exactly. Do not add capitals or punctuation. A long item name may wrap onto two lines with the marker bar under each line.

## Output
- `outputs/slide-01.png` … `slide-18.png` (1080 x 1350, opaque RGB), `caption.txt` (verbatim from `copy.json` → `caption.text`), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`).
- **Phone ZIP:** also save every slide as JPG (quality 95) and pack them with `caption.txt` using the plain zip tool, no compression: `cd outputs-jpg && zip -0 -X ../LW-CAR-0141-phone.zip *.jpg caption.txt`. This is the ZIP the owner downloads on the phone.
