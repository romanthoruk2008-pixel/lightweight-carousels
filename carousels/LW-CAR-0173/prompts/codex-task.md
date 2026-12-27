# Codex task — LW-CAR-0173 "only 5 exercises for life" (style S2)

First read `carousels/RUN-LIGHT-9.md` (how this run works). Exact copy: `carousels/LW-CAR-0173/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 10 slides: 8 need a generated figure, 2 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- Male mannequin in #2A2A2A shorts, white with fine grey linework, faceless.
- Coloured muscles: only where the table says.
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0173` builds slides 6, 10. Do not generate these.
2. For each of the slides 1, 2, 3, 4, 5, 7, 8, 9: send the **full, unshortened** text of `carousels/LW-CAR-0173/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0173 <slide number> <path of the generated image>` adds the logo, headline, marker and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0173` makes `LW-CAR-0173-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-LIGHT-9.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `only 5 exercises` / `for life` (marker) / `(what would you pick?)` | full body, front view, standing with crossed arms, a barbell, two dumbbells and a pull-up bar behind; no coloured muscles |
| 2 | step | `so close:` `biceps curls` (marker) / `you’ll get some from pull-ups. it hurts, we know.` | standing dumbbell curl, front view; biceps filled #F26445 |
| 3 | step | `so close:` `lateral raises` (marker) / `great muscle, but only five spots.` | standing dumbbell lateral raise, front view; side delts filled #F26445 |
| 4 | step | `#5` `overhead press` (marker) / `shoulders, triceps, and you stay standing.` | standing barbell overhead press, bar locked out, front view; shoulders filled #F26445 |
| 5 | step | `#4` `romanian deadlift` (marker) / `the whole back of your legs in one move.` | barbell at mid-shin, hips pushed back, flat back, side view; hamstrings and glutes filled #F26445 (glutes as an overlay on the shorts) |
| 6 | harda slide | `the top 3 are next` / `what’s your` / `#1?` / `whatever you pick, harda logs it.` | — (script, phone strip) |
| 7 | step | `#3` `incline press` (marker) / `chest and shoulders from one bench.` | lying on a low incline bench, pressing two dumbbells, front three-quarter view; upper chest filled #F26445 |
| 8 | step | `#2` `pull-ups` (marker) / `back, biceps and grip. all you need is a bar.` | pull-up with the chin over the bar, rear view; lats filled #F26445 |
| 9 | step | `#1` `squats` (marker) / `any kind you like. legs carry everything else.` | barbell back squat at the bottom, front three-quarter view; quads filled #F26445 |
| 10 | ending | `5 exercises, one log. that’s a plan.` / `harda tracks every set and shows your muscle balance.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-10.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0173-phone.zip`.
