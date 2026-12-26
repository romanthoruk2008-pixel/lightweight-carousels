# Codex task — LW-CAR-0163 "5 lat pulldowns ranked" (style S2)

First read `carousels/RUN-RU.md` (how this run works). Exact copy: `carousels/LW-CAR-0163/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 12 slides: 6 need a generated figure, 6 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- Male mannequin in #2A2A2A shorts, white with fine grey linework, faceless.
- Coloured muscles: none on item slides; on the cover as the table says.
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0163` builds slides 2, 4, 6, 8, 10, 12. Do not generate these.
2. For each of the slides 1, 3, 5, 7, 9, 11: send the **full, unshortened** text of `carousels/LW-CAR-0163/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0163 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0163` makes `LW-CAR-0163-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-RU.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `5 lat pulldowns` / `ranked` (marker) / `(which grip do you use?)` | rear view from the waist up, seated at a lat pulldown, arms fully stretched overhead on a wide bar; lats filled #F26445 |
| 2 | tier | tile `F` + `tier` / `skip these` | — (script) |
| 3 | item | `#5` `behind-the-neck` / `nobody’s neck asked for this.` / stars 1 | seated at a lat pulldown machine, bar behind the neck, rear view |
| 4 | tier | tile `C` + `tier` / `you can do better` | — (script) |
| 5 | item | `#4` `underhand` / `hello, biceps.` / stars 2.5 | seated at a lat pulldown machine, underhand grip, bar at the chest, front three-quarter view |
| 6 | tier | tile `B` + `tier` / `solid picks` | — (script) |
| 7 | item | `#3` `extra-wide grip` / `a wider grip means a shorter rep. not wider lats.` / stars 3 | seated at a lat pulldown machine, hands at the very ends of a wide bar, rear view |
| 8 | tier | tile `A` + `tier` / `worth your time` | — (script) |
| 9 | item | `#2` `neutral grip` / `palms facing in, elbows down. so smooth.` / stars 4.5 | seated at a lat pulldown machine, neutral-grip bar at the chest, side view |
| 10 | tier | tile `S` + `tier` / `the best one` | — (script) |
| 11 | item | `#1` `single-arm` / `one side, a long stretch, pull to your hip.` / stars 5 | seated sideways to a high cable, one handle pulled down to the hip, rear three-quarter view |
| 12 | ending | `new grip? new number to beat.` (marker: `new number to beat.`) / `log every set in harda and see if your back keeps up.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-12.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0163-phone.zip`.
