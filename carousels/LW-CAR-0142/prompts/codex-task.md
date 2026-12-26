# Codex task — LW-CAR-0142 "biceps tier list no dumbbells" (style S2)

First read `carousels/RUN-RU.md` (how this run works). Exact copy: `carousels/LW-CAR-0142/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 24 slides: 17 need a generated figure, 7 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- Male mannequin in #2A2A2A shorts, white with fine grey linework, faceless.
- Coloured muscles: on every item slide the biceps: filled #F26445 (this makes the remake look new).
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0142` builds slides 2, 6, 10, 11, 16, 20, 24. Do not generate these.
2. For each of the slides 1, 3, 4, 5, 7, 8, 9, 12, 13, 14, 15, 17, 18, 19, 21, 22, 23: send the **full, unshortened** text of `carousels/LW-CAR-0142/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0142 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0142` makes `LW-CAR-0142-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-RU.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `biceps tier list` / `no dumbbells` (marker) / `(cables & machines only)` | front view from the thighs up, standing between two cable towers, both arms out to the sides curling two high cable handles toward the head; both biceps filled #F26445 |
| 2 | tier | tile `F` + `tier` / `skip these` | — (script) |
| 3 | item | `#16` `cable curl 21s` / `you’ll lose count before your biceps get tired.` / stars 1 | standing at a low cable, straight bar halfway up, front three-quarter view |
| 4 | item | `#15` `reverse cable curl` / `a forearm exercise that got lost.` / stars 1.5 | standing at a low cable, overhand grip on a straight bar, elbows bent, side view |
| 5 | item | `#14` `underhand pulldown` / `great for your back. your biceps just came along.` / stars 1.5 | seated at a lat pulldown machine, underhand grip, bar at the upper chest, front three-quarter view |
| 6 | tier | tile `C` + `tier` / `you can do better` | — (script) |
| 7 | item | `#13` `squatting cable curl` / `elbows on your knees. looks cool, feels awkward.` / stars 2 | in a deep squat facing a low cable, elbows resting on the inner knees, curling a short bar, side view |
| 8 | item | `#12` `high cable curl` / `the double biceps pose with cables. fun, but hard to load.` / stars 2.5 | standing between two high cables, arms out to the sides, one handle in each hand, curling toward the head, front view |
| 9 | item | `#11` `rope hammer curl` / `thicker arms, but not your biceps’ favorite.` / stars 2.5 | standing at a low cable, curling a rope with palms facing each other, side view |
| 10 | **harda slide** | `the top 10 are next` 👀 / `no dumbbells?` / `no problem.` (marker) / `harda logs your cable and machine sets too.` | — (script, phone strip) |
| 11 | tier | tile `B` + `tier` / `solid picks` | — (script) |
| 12 | item | `#10` `single-arm cable curl` / `one arm at a time. no hiding the weak side.` / stars 3 | standing next to a low cable, curling one handle, other hand on the hip, front three-quarter view |
| 13 | item | `#9` `ez-bar cable curl` / `kind to your wrists, tension all the way up.` / stars 3 | standing at a low cable, curling an EZ-bar attachment, front three-quarter view |
| 14 | item | `#8` `cable drag curl` / `elbows go back, the bar slides up your body.` / stars 3.5 | standing at a low cable, elbows pulled behind the body, straight bar close to the stomach, side view |
| 15 | item | `#7` `lying cable curl` / `flat on the floor, so there’s nothing to swing.` / stars 3.5 | lying on the back on the floor, feet toward a low cable, curling a straight bar, side view |
| 16 | tier | tile `A` + `tier` / `worth your time` | — (script) |
| 17 | item | `#6` `seated curl machine` / `sit down, pick a weight, no excuses.` / stars 4 | seated in a biceps curl machine, both arms on the pad, handles halfway up, side view |
| 18 | item | `#5` `cable preacher curl` / `the preacher bench, but still heavy at the top.` / stars 4 | seated at a preacher bench placed in front of a low cable, curling a short bar, side view |
| 19 | item | `#4` `straight-bar cable curl` / `the simple one. step close, keep your elbows still.` / stars 4.5 | standing upright at a low cable, straight bar at chest height, elbows at the sides, side view |
| 20 | tier | tile `S` + `tier` / `build your biceps on these` | — (script) |
| 21 | item | `#3` `incline cable curl` / `bench, low cable, arms behind you. a deep stretch.` / stars 5 | sitting back on an incline bench with a low cable behind it, arms hanging back, curling two handles, side view |
| 22 | item | `#2` `bayesian cable curl` / `one arm behind your body. it did win our first list.` / stars 5 | facing away from a low cable, one arm behind the body, curling one handle, side view |
| 23 | item | `#1` `preacher curl machine` / `your arms are locked in. the only way out is up.` / stars 5 | seated in a preacher curl machine, upper arms flat on the pad, handles near the top, front three-quarter view |
| 24 | ending | `your biceps don’t remember last week. harda does.` (marker: `harda does.`) / `log every set and see if your arms keep up.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-24.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0142-phone.zip`.
