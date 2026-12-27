# Codex task — LW-CAR-0168 "chest tier list no bench press" (style S2)

First read `carousels/RUN-LIGHT-9.md` (how this run works). Exact copy: `carousels/LW-CAR-0168/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 20 slides: 13 need a generated figure, 7 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- Male mannequin in #2A2A2A shorts, white with fine grey linework, faceless.
- Coloured muscles: on every item slide the chest: filled #F26445 (this makes the remake look new).
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0168` builds slides 2, 5, 8, 9, 13, 17, 20. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 12, 14, 15, 16, 18, 19: send the **full, unshortened** text of `carousels/LW-CAR-0168/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0168 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0168` makes `LW-CAR-0168-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-LIGHT-9.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `chest tier list` / `no bench press` (marker) / `(cables & machines)` | front view from the waist up, standing between two cable towers with both handles squeezed together in front of the chest; chest filled #F26445 |
| 2 | tier | tile `F` + `tier` / `skip these` | — (script) |
| 3 | item | `#12` `single-arm cable punch` / `boxing is next door.` / stars 1 | standing with a staggered stance, punching a cable handle forward, side view |
| 4 | item | `#11` `cable pullover` / `your lats answered the call.` / stars 1.5 | standing at a high cable, straight arms pulling a bar down to the thighs, side view |
| 5 | tier | tile `C` + `tier` / `you can do better` | — (script) |
| 6 | item | `#10` `standing cable press` / `half chest, half not falling backwards.` / stars 2 | facing away from two cables, pressing both handles forward, side view |
| 7 | item | `#9` `decline machine press` / `strong and comfy. you still need the upper chest.` / stars 2.5 | seated in a decline chest press machine, pressing handles down and forward, side view |
| 8 | **harda slide** | `the top 8 are next` 👀 / `nobody asked` / `what you bench.` (marker) / `harda did. it logs machines too.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `solid picks` | — (script) |
| 10 | item | `#8` `high-to-low cable fly` / `nice squeeze for the lower chest.` / stars 3 | standing between two high cables, handles meeting low in front of the hips, front view |
| 11 | item | `#7` `smith machine press` / `yes, it’s a bench. no, it doesn’t count.` / stars 3 | lying on a flat bench under a smith machine bar at the chest, side view |
| 12 | item | `#6` `low-to-high cable fly` / `scoop up, like you’re hugging a big tree.` / stars 3.5 | standing between two low cables, handles meeting at eye level, front view |
| 13 | tier | tile `A` + `tier` / `worth your time` | — (script) |
| 14 | item | `#5` `lying cable fly` / `a dumbbell fly that stays hard at the top.` / stars 4 | lying on a flat bench between two low cables, arms wide open, front three-quarter view |
| 15 | item | `#4` `incline machine press` / `upper chest without the balancing act.` / stars 4 | seated in an incline chest press machine, handles at chest height, side view |
| 16 | item | `#3` `seated cable fly` / `sit down and there’s no way to cheat.` / stars 4.5 | seated on an upright bench between two cables, handles meeting in front of the chest, front view |
| 17 | tier | tile `S` + `tier` / `build your chest on these` | — (script) |
| 18 | item | `#2` `pec deck` / `a hug that builds muscle.` / stars 5 | seated in a pec deck machine, pads or handles coming together, front view |
| 19 | item | `#1` `chest press machine` / `push hard, no spotter, no fear.` / stars 5 | seated in a chest press machine, handles at chest height, front three-quarter view |
| 20 | ending | `no bench? no problem. harda counts it all.` (marker: `harda counts it all.`) / `log your sets and see if your chest keeps up.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-20.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0168-phone.zip`.
