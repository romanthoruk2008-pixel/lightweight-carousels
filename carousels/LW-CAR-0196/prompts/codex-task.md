# Codex task — LW-CAR-0196 "read this when you want to skip" (style S3, winter)

First read `carousels/RUN-WINTER-2.md` (how this run works). Exact copy: `carousels/LW-CAR-0196/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 11 slides: 9 need a generated figure, 2 are built completely by the script. The look: a black winter night with falling snow, the white line-drawn shirtless figure in front of it, white text, coral marker strip behind the lower part of the words. The script builds the snow and all text; the image tool draws only the figure.

## Figures
- Shirtless male mannequin in charcoal shorts, white with fine grey linework, faceless.
- Coloured muscles: only where the table says.
- Mid-grey equipment that stays visible on black, no brands or readable text. Transparent or flat #0D0E12 background, no snow in the generated image.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0196` builds slides 7, 11. Do not generate these.
2. For each of the slides 1, 2, 3, 4, 5, 6, 8, 9, 10: send the **full, unshortened** text of `carousels/LW-CAR-0196/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0196 <slide number> <path of the generated image>` adds the logo, headline, marker and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0196` makes `LW-CAR-0196-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-WINTER-2.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `read this when you` / `want to skip` (marker) / `(save it for tomorrow)` | full body, front view, seated on a flat bench, elbows on the knees, looking straight at the viewer; shoulders and arms filled #F26445 |
| 2 | step | `1.` `you don’t have to want it` (marker) / `you just have to put your shoes on.` | seated on a bench, tying a training shoe, front view |
| 3 | step | `2.` `go for ten minutes` (marker) / `still bad after ten? leave. you won’t leave.` | walking through ankle-deep snow with a gym bag, side view |
| 4 | step | `3.` `bad workouts count` (marker) / `they might count double.` | lying on a flat bench after a set, arms hanging down, barbell on the rack above, side view |
| 5 | step | `4.` `nobody regrets going` (marker) / `name one time. exactly.` | standing with a plain towel around the neck, hands on the hips, front view |
| 6 | step | `5.` `slow is still moving` (marker) / `one more rep than last month is progress.` | pull-up halfway up, rear view; back filled #F26445 |
| 7 | harda slide | `still on the couch?` / `beat one` / `number today.` / `harda shows what you did last time.` | — (script, phone strip) |
| 8 | step | `6.` `you’ve done harder things` (marker) / `remember leg day in july?` | 45-degree leg press with big plates, knees deeply bent, side view; quads filled #F26445 |
| 9 | step | `7.` `you’re not starting over` (marker) / `you’re starting with experience.` | standing overhead press with a barbell, front view; shoulders filled #F26445 |
| 10 | step | `8.` `okay. go.` (marker) / `this will still be here when you’re back.` | walking away with a gym bag on the shoulder, ankle-deep snow, rear view |
| 11 | ending | `you read this far. now go train.` / `log it in harda when you’re done.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-11.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0196-phone.zip`.
