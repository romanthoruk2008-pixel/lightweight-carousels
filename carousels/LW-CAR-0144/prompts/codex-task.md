# Codex task — LW-CAR-0144 "exercises you keep skipping" (style S2)

First read `carousels/RUN-RU.md` (how this run works). Exact copy: `carousels/LW-CAR-0144/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 20 slides: 13 need a generated figure, 7 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- Male mannequin in #2A2A2A shorts, white with fine grey linework, faceless.
- Coloured muscles: on every item slide the main muscles this exercise trains: filled #F26445 (this makes the remake look new).
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0144` builds slides 2, 5, 8, 9, 13, 17, 20. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 12, 14, 15, 16, 18, 19: send the **full, unshortened** text of `carousels/LW-CAR-0144/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0144 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0144` makes `LW-CAR-0144-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-RU.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `exercises you` / `keep skipping` (marker) / `(ranked by guilt)` | full body, rear three-quarter view, tiptoeing away from a leg curl machine and looking back over the shoulder at it; hamstrings and calves filled #F26445 |
| 2 | tier | tile `F` + `tier` / `nobody skips these` | — (script) |
| 3 | item | `#12` `bench press` / `there’s a line for it right now.` / stars 1 | flat barbell bench press, bar at the chest, front three-quarter view |
| 4 | item | `#11` `biceps curls` / `somehow there’s always time for curls.` / stars 1 | standing, curling two dumbbells, front view |
| 5 | tier | tile `C` + `tier` / `only on bad days` | — (script) |
| 6 | item | `#10` `lat pulldown` / `the machine was taken. you didn’t wait.` / stars 2 | seated at a lat pulldown machine, bar at the upper chest, rear three-quarter view |
| 7 | item | `#9` `squats` / `“my knee feels weird today.”` / stars 2.5 | barbell back squat at the bottom, side view |
| 8 | **harda slide** | `the top 8 are next` 👀 / `nice excuses.` / `better log.` (marker) / `harda shows which muscles got nothing this month.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `skipped a lot` | — (script) |
| 10 | item | `#8` `lunges` / `you’d honestly rather do anything else.` / stars 3 | walking lunge with dumbbells at the sides, side view |
| 11 | item | `#7` `planks` / `one minute that feels like a whole movie.` / stars 3 | forearm plank on a mat, side view |
| 12 | item | `#6` `leg curls` / `you did leg extensions and called it a day.` / stars 3.5 | lying leg curl machine, heels pulled toward the glutes, side view |
| 13 | tier | tile `A` + `tier` / `almost always skipped` | — (script) |
| 14 | item | `#5` `face pulls` / `you’ll do them next week. you said that last week.` / stars 4 | standing at a high cable, pulling a rope to the face with elbows high, front three-quarter view |
| 15 | item | `#4` `split squats` / `you looked at the bench. you walked away.` / stars 4 | bulgarian split squat with the back foot on a bench, side view |
| 16 | item | `#3` `calf raises` / `leg day ended ten minutes ago, apparently.` / stars 4.5 | standing calf raise machine, up on the toes, side view |
| 17 | tier | tile `S` + `tier` / `who even does these?` | — (script) |
| 18 | item | `#2` `tibialis raises` / `you just had to look up what this is.` / stars 5 | leaning back against a wall, heels on the floor, toes lifted up, side view |
| 19 | item | `#1` `the warm-up set` / `straight to your working weight. every single time.` / stars 5 | standing in front of an empty barbell on a squat rack with small plates on the floor beside it, hands on the hips, front three-quarter view, no coloured muscles |
| 20 | ending | `harda shows what you skipped. sorry in advance.` (marker: `what you skipped.`) / `log your workouts and check your muscle balance.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-20.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0144-phone.zip`.
