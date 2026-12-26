# Codex task — LW-CAR-0160 "workout splits tier list" (style S2)

First read `carousels/RUN-RU.md` (how this run works). Exact copy: `carousels/LW-CAR-0160/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 18 slides: 11 need a generated figure, 7 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- Male mannequin in #2A2A2A shorts, white with fine grey linework, faceless.
- Coloured muscles: the muscles named in the table are filled #F26445.
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0160` builds slides 2, 5, 8, 9, 12, 15, 18. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 13, 14, 16, 17: send the **full, unshortened** text of `carousels/LW-CAR-0160/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0160 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0160` makes `LW-CAR-0160-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-RU.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `workout splits` / `tier list` (marker) / `(which one do you run?)` | full body, rear three-quarter view, standing in front of a plain wall calendar grid without any text, several empty squares filled #F26445, one hand on the chin; no coloured muscles |
| 2 | tier | tile `F` + `tier` / `not a split` | — (script) |
| 3 | item | `#10` `whatever machine is free` / `not a split. a coincidence.` / stars 1 | standing lost between two machines, scratching the head, front view |
| 4 | item | `#9` `chest every day` / `monday, forever.` / stars 1.5 | flat barbell bench press, front three-quarter view; chest filled #F26445 |
| 5 | tier | tile `C` + `tier` / `it’s okay` | — (script) |
| 6 | item | `#8` `arnold split, 6 days` / `six days a week. hope you like it there.` / stars 2.5 | front double biceps pose; chest, shoulders and arms filled #F26445 |
| 7 | item | `#7` `bro split, 5 days` / `a great pump, then a week of silence.` / stars 2.5 | standing, curling two dumbbells, front view; biceps filled #F26445 |
| 8 | **harda slide** | `the top 6 are next` 👀 / `the best split?` / `the one you track.` (marker) / `set it up in harda and log every day of it.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `solid` | — (script) |
| 10 | item | `#6` `full body, 2 days` / `the least you can do. it still works.` / stars 3 | goblet squat with one dumbbell, front three-quarter view; quads filled #F26445 |
| 11 | item | `#5` `push pull legs, 3 days` / `simple, but every muscle waits a whole week.` / stars 3.5 | standing overhead press with a barbell, front view; shoulders filled #F26445 |
| 12 | tier | tile `A` + `tier` / `great` | — (script) |
| 13 | item | `#4` `full body, 3 days` / `perfect for beginners and busy weeks.` / stars 4 | barbell back squat, side view; quads and glutes filled #F26445 |
| 14 | item | `#3` `push pull legs, 6 days` / `great, if you really show up six times.` / stars 4 | seated cable row, rear three-quarter view; back filled #F26445 |
| 15 | tier | tile `S` + `tier` / `the best of the best` | — (script) |
| 16 | item | `#2` `upper lower + ppl, 5 days` / `five days, every muscle twice.` / stars 5 | lat pulldown, rear view; lats filled #F26445 |
| 17 | item | `#1` `upper / lower, 4 days` / `everything twice, three days off. hard to beat.` / stars 5 | standing relaxed, front view, hands on the hips; all major front muscles filled #F26445 |
| 18 | ending | `pick a split. harda shows if every muscle gets its turn.` (marker: `every muscle gets its turn.`) / `log your workouts and check your muscle balance.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-18.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0160-phone.zip`.
