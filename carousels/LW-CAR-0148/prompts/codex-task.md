# Codex task — LW-CAR-0148 "shoulder tier list dumbbells only" (style S2)

First read `carousels/RUN-RU.md` (how this run works). Exact copy: `carousels/LW-CAR-0148/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 20 slides: 13 need a generated figure, 7 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- Male mannequin in #2A2A2A shorts, white with fine grey linework, faceless.
- Coloured muscles: on every item slide the shoulders (delts): filled #F26445 (this makes the remake look new).
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0148` builds slides 2, 5, 8, 9, 13, 17, 20. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 12, 14, 15, 16, 18, 19: send the **full, unshortened** text of `carousels/LW-CAR-0148/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0148 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0148` makes `LW-CAR-0148-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-RU.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `shoulder tier list` / `dumbbells only` (marker) / `(for boulder shoulders)` | rear three-quarter view from the waist up, both arms out at the top of a dumbbell lateral raise; all three delt heads filled #F26445 |
| 2 | tier | tile `F` + `tier` / `skip these` | — (script) |
| 3 | item | `#12` `double front raise` / `your presses already did this job.` / stars 1 | standing, both dumbbells raised straight in front to shoulder height, side view |
| 4 | item | `#11` `dumbbell upright row` / `there’s a nicer way to hit your side delts.` / stars 1.5 | standing, two dumbbells pulled up to the chest with elbows high, front view |
| 5 | tier | tile `C` + `tier` / `you can do better` | — (script) |
| 6 | item | `#10` `dumbbell shrug` / `those are traps, friend.` / stars 2 | standing, dumbbells at the sides, shoulders shrugged up, front view |
| 7 | item | `#9` `arnold press` / `a cool name and a lot of twisting.` / stars 2.5 | seated on a bench, two dumbbells in front of the face with palms toward the head, front view |
| 8 | **harda slide** | `the top 8 are next` 👀 / `wide shoulders` / `take a while.` (marker) / `harda keeps every set, so you can see them coming.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `solid picks` | — (script) |
| 10 | item | `#8` `standing dumbbell press` / `strong core, lighter weights.` / stars 3 | standing, pressing two dumbbells overhead, front view |
| 11 | item | `#7` `bent-over rear delt fly` / `great, once you stop swinging.` / stars 3 | bent over with a flat back, arms out to the sides with dumbbells, front view |
| 12 | item | `#6` `y-raise` / `light weights, big humility.` / stars 3.5 | lying chest-down on an incline bench, arms raised in a Y with light dumbbells, side view |
| 13 | tier | tile `A` + `tier` / `worth your time` | — (script) |
| 14 | item | `#5` `leaning lateral raise` / `hold a rack, lean out, no easy part left.` / stars 4 | one hand on a squat rack, body leaning away, other arm raising a dumbbell to the side, front view |
| 15 | item | `#4` `chest-supported rear fly` / `lie on an incline bench. cheating is over.` / stars 4 | lying chest-down on an incline bench, arms out to the sides with dumbbells, rear three-quarter view |
| 16 | item | `#3` `seated dumbbell press` / `back on the pad, push heavy.` / stars 4.5 | seated on an upright bench, pressing two dumbbells overhead, front three-quarter view |
| 17 | tier | tile `S` + `tier` / `build your shoulders on these` | — (script) |
| 18 | item | `#2` `dumbbell lateral raise` / `wide shoulders start here. do more of these.` / stars 5 | standing, both arms out to the sides at shoulder height with dumbbells, front view |
| 19 | item | `#1` `lying lateral raise` / `sideways on an incline bench. tiny weight, unreal burn.` / stars 5 | lying sideways on an incline bench, top arm raising a dumbbell to the side, front view |
| 20 | ending | `boulders are built one logged set at a time.` (marker: `one logged set`) / `track it in harda and check your muscle balance.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-20.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0148-phone.zip`.
