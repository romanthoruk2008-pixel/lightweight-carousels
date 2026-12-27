# Codex task — LW-CAR-0174 "you’re doing it wrong" (style S2)

First read `carousels/RUN-LIGHT-9.md` (how this run works). Exact copy: `carousels/LW-CAR-0174/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 11 slides: 9 need a generated figure, 2 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- Male mannequin in #2A2A2A shorts, white with fine grey linework, faceless.
- Coloured muscles: only where the table says.
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0174` builds slides 6, 11. Do not generate these.
2. For each of the slides 1, 2, 3, 4, 5, 7, 8, 9, 10: send the **full, unshortened** text of `carousels/LW-CAR-0174/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0174 <slide number> <path of the generated image>` adds the logo, headline, marker and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0174` makes `LW-CAR-0174-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-LIGHT-9.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `you’re doing it` / `wrong` (marker) / `(the 1-second fix)` | full body, side view, struggling with a badly rounded barbell row, a second figure watching with a hand on the chin; no coloured muscles |
| 2 | step | `fix your` `squat` (marker) / `heels coming up? push the whole foot into the floor.` | barbell back squat at the bottom with correct form, heels flat, side view; quads filled #F26445 |
| 3 | step | `fix your` `bench press` (marker) / `elbows straight out? bring them in a little.` | flat barbell bench press with correct form, elbows at about 45 degrees, front three-quarter view; chest filled #F26445 |
| 4 | step | `fix your` `lat pulldown` (marker) / `pulling with your hands? drive the elbows down.` | seated at a lat pulldown machine, bar at the upper chest, elbows down, rear three-quarter view; lats filled #F26445 |
| 5 | step | `fix your` `biceps curl` (marker) / `elbows swinging? pin them to your sides.` | standing barbell curl with the elbows at the sides, side view; biceps filled #F26445 |
| 6 | harda slide | `same mistake` / `every week?` / `not anymore.` / `fix it, log it in harda, then add weight.` | — (script, phone strip) |
| 7 | step | `fix your` `rdl` (marker) / `turning it into a squat? push the hips back.` | barbell at mid-shin, hips pushed far back, soft knees, flat back, side view; hamstrings filled #F26445 |
| 8 | step | `fix your` `lateral raise` (marker) / `shrugging? go lighter, lead with the elbows.` | standing dumbbell lateral raise at shoulder height, front view; side delts filled #F26445 |
| 9 | step | `fix your` `plank` (marker) / `hips sinking? squeeze your glutes.` | forearm plank with a straight body, side view; abs filled #F26445 |
| 10 | step | `fix your` `cable row` (marker) / `rocking back and forth? sit still, pull to your stomach.` | seated cable row with an upright torso, side view; mid back filled #F26445 |
| 11 | ending | `good form first. then beat last week.` / `harda logs every set, so you know what to beat.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-11.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0174-phone.zip`.
