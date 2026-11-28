# Codex task — LW-CAR-0129 "biceps tier list part 2 (dumbbells only)" (style S2)

First read `carousels/CODEX-SERIES-RULES.md` and `docs/DESIGN-STYLES.md` (style **S2**). Exact copy: `carousels/LW-CAR-0129/copy.json` (content_version 1.0). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/charming-einstein-xgejky`.

**What this is.** Part 2 of our biggest hit, the biceps tier list (LW-CAR-0023): dumbbell exercises only. 20 slides. **Same layouts, type, colours, tier tiles and stars as the approved LW-CAR-0022 (legs) and LW-CAR-0023 (biceps) tier lists**: cover → slide 1, tier dividers → slide 2, item slides → slide 3, ending → slide 19 of `carousels/LW-CAR-0023/outputs/`. Every word comes from this file and copy.json.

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
| 1 | cover | `biceps tier list` / `part 2` (marker) / `(dumbbells only)` | front view from the thighs up, front double biceps pose holding two dumbbells, biceps filled #F26445 |
| 2 | tier | tile `F` + `tier` / `skip these` | — |
| 3 | item | `#12` `db 21s` / `a pump trick, not a builder.` / stars 1 | standing, curling two dumbbells halfway, front view |
| 4 | item | `#11` `drag curl` / `hard to feel and easy to cheat.` / stars 1.5 | standing, dragging two dumbbells up along the body, side view |
| 5 | tier | tile `C` + `tier` / `you can do better` | — |
| 6 | item | `#10` `alternating curl` / `one arm rests while the other swings.` / stars 2.5 | standing alternating dumbbell curl, front view |
| 7 | item | `#9` `cross-body curl` / `fine, but nothing special.` / stars 2.5 | standing, curling one dumbbell across the body, front view |
| 8 | **harda slide** | **paste the ready file `carousels/LW-CAR-0129/assets/cta.png` unchanged** | — |
| 9 | tier | tile `B` + `tier` / `solid picks` | — |
| 10 | item | `#8` `hammer curl` / `thicker arms, a little less biceps.` / stars 3 | standing hammer curl, palms facing in, front view |
| 11 | item | `#7` `seated curl` / `no swinging, just biceps.` / stars 3.5 | seated on the end of a bench, curling two dumbbells, front view |
| 12 | item | `#6` `zottman curl` / `a curl up and a reverse curl down.` / stars 3.5 | standing, dumbbells at the top of a curl with palms turning down, front view |
| 13 | tier | tile `A` + `tier` / `worth your time` | — |
| 14 | item | `#5` `spider curl` / `tension at the top, where it’s usually easy.` / stars 4 | lying chest-down on an incline bench, arms hanging, curling dumbbells, side view |
| 15 | item | `#4` `concentration curl` / `a great squeeze, one arm at a time.` / stars 4 | seated, elbow against the inner thigh, curling one dumbbell, side view |
| 16 | item | `#3` `waiter curl` / `one dumbbell, held by the plate, a constant squeeze.` / stars 4.5 | standing, holding one dumbbell vertically by its top plate, curling it up, side view |
| 17 | tier | tile `S` + `tier` / `build your biceps on these` | — |
| 18 | item | `#2` `db preacher curl` / `no cheating, a big stretch at the bottom.` / stars 5 | one arm on a preacher bench pad, curling a dumbbell, side view |
| 19 | item | `#1` `incline db curl` / `arms behind your body, the deepest stretch dumbbells give.` / stars 5 | seated on an incline bench, arms hanging back, curling two dumbbells, side view |
| 20 | ending | see below | phone strip |

### Slide 8 — Harda slide (ready file)
Copy `carousels/LW-CAR-0129/assets/cta.png` to `outputs/slide-08.png` **unchanged**. Do not regenerate or edit it.

### Slide 20 — product ending (same composition as `carousels/LW-CAR-0023/outputs/slide-19.png`)
- Headline, large, lowercase, heaviest grotesk, #2A2A2A, left-aligned, with **#F26445 marker bars** under `every set` and `your arms keep up`:
  `harda tracks every set and shows if your arms keep up.`
- Body, regular #2A2A2A: `log your workouts and check your muscle balance.`
- Generate only the background, logo area and text. Then paste the ready strip `assets/phone/harda-phone-hand-muscle-balance.png` 1:1 across the full width, its top edge at least 40 px below the last line of body text (it may run off the bottom edge). Never generate or redraw a phone or app UI.

Keep lowercase, hyphens, colons and apostrophes exactly. Do not add capitals or punctuation. A long item name may wrap onto two lines with the marker bar under each line.

## Output
- `outputs/slide-01.png` … `slide-20.png` (1080 x 1350, opaque RGB), `caption.txt` (verbatim from `copy.json` → `caption.text`), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`).
- **Phone ZIP:** also save every slide as JPG (quality 95) and pack them with `caption.txt` using the plain zip tool, no compression: `cd outputs-jpg && zip -0 -X ../LW-CAR-0129-phone.zip *.jpg caption.txt`. This is the ZIP the owner downloads on the phone.
