# Codex task — LW-CAR-0154 "5 push-ups ranked" (style S2)

First read `carousels/RUN-RU.md` (how this run works). Exact copy: `carousels/LW-CAR-0154/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 12 slides: 6 need a generated figure, 6 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- Male mannequin in #2A2A2A shorts, white with fine grey linework, faceless.
- Coloured muscles: none on item slides; on the cover as the table says.
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0154` builds slides 2, 4, 6, 8, 10, 12. Do not generate these.
2. For each of the slides 1, 3, 5, 7, 9, 11: send the **full, unshortened** text of `carousels/LW-CAR-0154/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0154 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0154` makes `LW-CAR-0154-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-RU.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `5 push-ups` / `ranked` (marker) / `(how many can you do?)` | front three-quarter view, full body, at the top of a push-up on the floor; chest and triceps filled #F26445 |
| 2 | tier | tile `F` + `tier` / `mostly for show` | — (script) |
| 3 | item | `#5` `clap push-up` / `loud, fun, and gone in five reps.` / stars 1 | mid-air above the floor, hands clapping under the chest, side view |
| 4 | tier | tile `C` + `tier` / `you can do better` | — (script) |
| 5 | item | `#4` `knee push-up` / `a great first step. just don’t move in.` / stars 2.5 | push-up with the knees on a mat, side view |
| 6 | tier | tile `B` + `tier` / `solid picks` | — (script) |
| 7 | item | `#3` `diamond push-up` / `more triceps than chest. still a good one.` / stars 3.5 | push-up with hands together in a diamond shape, front three-quarter view |
| 8 | tier | tile `A` + `tier` / `worth your time` | — (script) |
| 9 | item | `#2` `feet-up push-up` / `feet on a bench, more work for your upper chest.` / stars 4 | push-up with the feet on a flat bench and hands on the floor, side view |
| 10 | tier | tile `S` + `tier` / `the best one` | — (script) |
| 11 | item | `#1` `deficit push-up` / `hands on blocks, chest below them. the deepest one.` / stars 5 | push-up with hands on two low blocks, chest between them near the floor, side view |
| 12 | ending | `did 20 today? try 21 next time.` (marker: `try 21 next time.`) / `log your reps in harda, even without a gym.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-12.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0154-phone.zip`.
