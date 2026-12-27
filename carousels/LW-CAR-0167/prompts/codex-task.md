# Codex task — LW-CAR-0167 "glutes tier list one cable" (style S2)

First read `carousels/RUN-LIGHT-9.md` (how this run works). Exact copy: `carousels/LW-CAR-0167/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 18 slides: 11 need a generated figure, 7 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- **female** mannequin in a #2A2A2A sports bra and shorts, as in LW-CAR-0027, white with fine grey linework, faceless.
- Coloured muscles: on every item slide the glutes (as a flat anatomical overlay on the opaque shorts): filled #F26445 (this makes the remake look new).
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0167` builds slides 2, 5, 8, 9, 12, 15, 18. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 13, 14, 16, 17: send the **full, unshortened** text of `carousels/LW-CAR-0167/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0167 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0167` makes `LW-CAR-0167-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-LIGHT-9.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `glutes tier list` / `one cable` (marker) / `(that’s all you need)` | rear three-quarter view, full body, standing at a low cable with an ankle strap, one leg kicked back; glutes filled #F26445 as an overlay on the shorts |
| 2 | tier | tile `F` + `tier` / `skip these` | — (script) |
| 3 | item | `#10` `cable side bend` / `wrong muscle. walk away slowly.` / stars 1 | standing next to a low cable, bending sideways with one handle, front view |
| 4 | item | `#9` `cable front kick` / `hip flexors, not glutes. turn around.` / stars 1.5 | ankle strap on, lifting one straight leg forward at a low cable, side view |
| 5 | tier | tile `C` + `tier` / `you can do better` | — (script) |
| 6 | item | `#8` `cable squat` / `the cable pulls you forward. mostly quads.` / stars 2 | squat facing a low cable, holding a handle at the chest, side view |
| 7 | item | `#7` `cable step-up` / `nice idea, messy setup.` / stars 2.5 | one foot on a box in front of a low cable, holding a handle, side view |
| 8 | **harda slide** | `the top 6 are next` 👀 / `one cable,` / `one log.` (marker) / `harda logs every rep, so both legs get the same.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `solid picks` | — (script) |
| 10 | item | `#6` `cable reverse lunge` / `step back, stay tall, push through the heel.` / stars 3 | facing a low cable, stepping back into a lunge with a handle in one hand, side view |
| 11 | item | `#5` `cable side raise` / `for the side of your glutes. slow wins.` / stars 3.5 | ankle strap on, standing sideways to a low cable, lifting one leg out to the side, front view |
| 12 | tier | tile `A` + `tier` / `worth your time` | — (script) |
| 13 | item | `#4` `cable pull-through` / `rope between your legs, hips to the front.` / stars 4 | facing away from a low cable, hinged forward, pulling a rope between the legs, side view |
| 14 | item | `#3` `bent-over kickback` / `lean on the machine, kick back, no swinging.` / stars 4.5 | leaning forward onto the cable tower, ankle strap on, one leg extended back, side view |
| 15 | tier | tile `S` + `tier` / `build your glutes on these` | — (script) |
| 16 | item | `#2` `diagonal kickback` / `kick back and slightly out. there it is.` / stars 5 | ankle strap on, one leg kicked back and slightly out to the side at a low cable, rear three-quarter view |
| 17 | item | `#1` `cable rdl` / `a deep stretch, and the cable never lets go.` / stars 5 | facing a low cable, hips pushed back, straight bar near the shins, flat back, side view |
| 18 | ending | `glutes love small steps. add one rep every week.` (marker: `add one rep every week.`) / `harda logs every set, so you know what to beat.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-18.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0167-phone.zip`.
