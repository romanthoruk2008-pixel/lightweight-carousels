# Codex task — LW-CAR-0170 "sorest muscles ranked" (style S2)

First read `carousels/RUN-LIGHT-9.md` (how this run works). Exact copy: `carousels/LW-CAR-0170/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 18 slides: 11 need a generated figure, 7 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- Male mannequin in #2A2A2A shorts, white with fine grey linework, faceless.
- Coloured muscles: the muscles named in the table are filled #F26445.
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0170` builds slides 2, 5, 8, 9, 12, 15, 18. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 13, 14, 16, 17: send the **full, unshortened** text of `carousels/LW-CAR-0170/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0170 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0170` makes `LW-CAR-0170-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-LIGHT-9.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `sorest muscles` / `ranked` (marker) / `(the day after)` | full body, rear three-quarter view, walking stiffly down a short staircase holding the rail; glutes, hamstrings and calves filled #F26445 (glutes as an overlay on the shorts) |
| 2 | tier | tile `F` + `tier` / `you’ll live` | — (script) |
| 3 | item | `#10` `forearms` / `opening a jar gets interesting.` / stars 1 | struggling to open a plain jar, front view, from the waist up; forearms filled #F26445 |
| 4 | item | `#9` `shoulders` / `putting on a t-shirt takes a minute.` / stars 1.5 | stuck with one arm in a plain t-shirt, front view, from the waist up; shoulders filled #F26445 |
| 5 | tier | tile `C` + `tier` / `you notice` | — (script) |
| 6 | item | `#8` `back` / `you find muscles you didn’t know about.` / stars 2.5 | standing, one hand reaching to the upper back, rear view; back filled #F26445 |
| 7 | item | `#7` `biceps` / `your arms no longer go straight.` / stars 2.5 | standing with both arms stuck half bent, front view; biceps filled #F26445 |
| 8 | **harda slide** | `the top 6 are next` 👀 / `sore again?` / `good or bad sign?` (marker) / `check your log before you blame the squats.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `it’s a problem` | — (script) |
| 10 | item | `#6` `triceps` / `washing your hair is a workout.` / stars 3 | both hands reaching to the head with effort, side view, from the waist up; triceps filled #F26445 |
| 11 | item | `#5` `chest` / `every hug hurts.` / stars 3.5 | one hand carefully on the chest, front view, from the waist up; chest filled #F26445 |
| 12 | tier | tile `A` + `tier` / `cancel your plans` | — (script) |
| 13 | item | `#4` `calves` / `you walk like a penguin.` / stars 4 | walking stiffly on flat feet, side view; calves filled #F26445 |
| 14 | item | `#3` `abs` / `please, nobody be funny today.` / stars 4.5 | holding the stomach with both hands and bending forward slightly, front view; abs filled #F26445 |
| 15 | tier | tile `S` + `tier` / `call for help` | — (script) |
| 16 | item | `#2` `glutes` / `sitting down is now a decision.` / stars 5 | lowering very slowly onto a plain chair with both hands on it, side view; glutes filled #F26445 as an overlay on the shorts |
| 17 | item | `#1` `quads` / `stairs. both directions. good luck.` / stars 5 | walking down a short staircase sideways, holding the rail, front view; quads filled #F26445 |
| 18 | ending | `too sore to train? check what you did in harda.` (marker: `check what you did`) / `log your workouts and check your muscle balance.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-18.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0170-phone.zip`.
