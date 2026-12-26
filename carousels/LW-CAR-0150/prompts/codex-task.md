# Codex task — LW-CAR-0150 "most overrated exercises" (style S2)

First read `carousels/RUN-RU.md` (how this run works). Exact copy: `carousels/LW-CAR-0150/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 20 slides: 13 need a generated figure, 7 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- Male mannequin in #2A2A2A shorts, white with fine grey linework, faceless.
- Coloured muscles: none on item slides; on the cover as the table says.
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0150` builds slides 2, 5, 8, 9, 13, 17, 20. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 12, 14, 15, 16, 18, 19: send the **full, unshortened** text of `carousels/LW-CAR-0150/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0150 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0150` makes `LW-CAR-0150-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-RU.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `most overrated` / `exercises` (marker) / `(more stars = more overrated)` | full body, front view, standing next to a loaded barbell on the floor, shrugging with both palms up; no coloured muscles |
| 2 | tier | tile `F` + `tier` / `worth the hype` | — (script) |
| 3 | item | `#12` `lat pulldown` / `everyone does it. everyone’s right.` / stars 1 | seated at a lat pulldown machine, bar at the upper chest, front three-quarter view |
| 4 | item | `#11` `leg press` / `heavy, stable, zero drama. carry on.` / stars 1 | seated in a 45-degree leg press, knees bent, side view |
| 5 | tier | tile `C` + `tier` / `a little overrated` | — (script) |
| 6 | item | `#10` `pull-ups` / `great. you can still build a back without them.` / stars 2 | pull-up with the chin over the bar, rear view |
| 7 | item | `#9` `hip thrust` / `amazing for glutes. the setup is its own workout.` / stars 2.5 | barbell hip thrust with shoulders on a bench, hips locked out, side view |
| 8 | **harda slide** | `the top 8 are next` 👀 / `your favorite` / `is in here.` (marker) / `whatever you love, harda logs it.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `overrated` | — (script) |
| 10 | item | `#8` `planks` / `after a minute you’re just waiting.` / stars 3 | forearm plank on a mat, side view |
| 11 | item | `#7` `barbell row` / `half back workout, half balancing act.` / stars 3 | bent over, barbell pulled to the stomach, side view |
| 12 | item | `#6` `back squat` / `a great lift. not the only way to grow legs.` / stars 3.5 | barbell back squat at the bottom, side view |
| 13 | tier | tile `A` + `tier` / `very overrated` | — (script) |
| 14 | item | `#5` `burpees` / `invented to make people sad.` / stars 4 | mid-burpee, hands on the floor, legs jumping back, side view |
| 15 | item | `#4` `deadlift` / `huge for strength. for size, it takes more than it gives.` / stars 4 | barbell deadlift just off the floor, side view |
| 16 | item | `#3` `barbell bench press` / `everyone’s favorite number. dumbbells go deeper.` / stars 4.5 | flat barbell bench press, front three-quarter view |
| 17 | tier | tile `S` + `tier` / `sorry, someone had to say it` | — (script) |
| 18 | item | `#2` `muscle-ups` / `a very cool trick. let’s call it that.` / stars 5 | at the top of a muscle-up above a pull-up bar, front view |
| 19 | item | `#1` `crunches` / `500 a day and still no new abs.` / stars 5 | crunch on a mat, hands behind the head, side view |
| 20 | ending | `overrated or not, log it. harda shows what works for you.` (marker: `log it.`) / `track every set and compare month to month.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-20.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0150-phone.zip`.
