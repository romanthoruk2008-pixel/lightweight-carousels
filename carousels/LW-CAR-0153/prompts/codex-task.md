# Codex task — LW-CAR-0153 "traps tier list" (style S2)

First read `carousels/RUN-RU.md` (how this run works). Exact copy: `carousels/LW-CAR-0153/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 18 slides: 11 need a generated figure, 7 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- Male mannequin in #2A2A2A shorts, white with fine grey linework, faceless.
- Coloured muscles: none on item slides; on the cover as the table says.
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0153` builds slides 2, 5, 8, 9, 12, 15, 18. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 13, 14, 16, 17: send the **full, unshortened** text of `carousels/LW-CAR-0153/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0153 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0153` makes `LW-CAR-0153-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-RU.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `traps` / `tier list` (marker) / `(no neck? good.)` | rear view from the waist up, standing with dumbbells and shoulders shrugged high; upper and mid traps filled #F26445 |
| 2 | tier | tile `F` + `tier` / `skip these` | — (script) |
| 3 | item | `#10` `shoulder circles` / `rolling does nothing. straight up, straight down.` / stars 1 | standing, dumbbells at the sides, shoulders rolled forward, front view |
| 4 | item | `#9` `narrow upright row` / `your wrists and shoulders want a word.` / stars 1.5 | standing, barbell held with a very narrow grip and pulled to the chest, front view |
| 5 | tier | tile `C` + `tier` / `you can do better` | — (script) |
| 6 | item | `#8` `band shrug` / `light right where you need it heavy.` / stars 2 | standing on a resistance band, shoulders shrugged up, front view |
| 7 | item | `#7` `behind-the-back shrug` / `your glutes are in the way.` / stars 2.5 | standing, barbell held behind the body, shoulders shrugged, side view |
| 8 | **harda slide** | `the top 6 are next` 👀 / `no neck` / `by summer?` (marker) / `shrug heavier every month. harda keeps the numbers.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `solid picks` | — (script) |
| 10 | item | `#6` `face pull` / `more for your rear delts, still nice for mid traps.` / stars 3 | standing at a high cable, rope pulled to the face with elbows high, side view |
| 11 | item | `#5` `barbell shrug` / `heavy, but it rubs your thighs all the way up.` / stars 3.5 | standing, barbell in front of the thighs, shoulders shrugged, front view |
| 12 | tier | tile `A` + `tier` / `worth your time` | — (script) |
| 13 | item | `#4` `dumbbell shrug` / `hold the top for a second. say goodbye to your neck.` / stars 4 | standing, heavy dumbbells at the sides, shoulders shrugged high, front view |
| 14 | item | `#3` `farmer’s carry` / `pick up something heavy. go for a walk.` / stars 4 | walking with a heavy dumbbell in each hand, side view |
| 15 | tier | tile `S` + `tier` / `build your traps on these` | — (script) |
| 16 | item | `#2` `chest-supported shrug` / `lie on an incline bench. hello, mid traps.` / stars 5 | lying chest-down on an incline bench, dumbbells hanging, shoulder blades pulled together, side view |
| 17 | item | `#1` `trap bar shrug` / `heavy, balanced, nothing in the way.` / stars 5 | standing inside a hexagonal trap bar, shoulders shrugged high, front three-quarter view |
| 18 | ending | `harda tracks every shrug. your collars won’t fit anyway.` (marker: `every shrug.`) / `log your workouts and check your muscle balance.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-18.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0153-phone.zip`.
