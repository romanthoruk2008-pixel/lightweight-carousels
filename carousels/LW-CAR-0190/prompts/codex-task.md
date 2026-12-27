# Codex task — LW-CAR-0190 "new year gym goals tier list" (style S3, winter)

First read `carousels/RUN-WINTER-2.md` (how this run works). Exact copy: `carousels/LW-CAR-0190/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 18 slides: 11 need a generated figure, 7 are built completely by the script. The look: a black winter night with falling snow, the white line-drawn shirtless figure in front of it, white text, coral marker strip behind the lower part of the words. The script builds the snow and all text; the image tool draws only the figure.

## Figures
- Shirtless male mannequin in charcoal shorts, white with fine grey linework, faceless.
- Coloured muscles: none on item slides; on the cover as the table says.
- Mid-grey equipment that stays visible on black, no brands or readable text. Transparent or flat #0D0E12 background, no snow in the generated image.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0190` builds slides 2, 5, 8, 9, 12, 15, 18. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 13, 14, 16, 17: send the **full, unshortened** text of `carousels/LW-CAR-0190/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0190 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0190` makes `LW-CAR-0190-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-WINTER-2.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `new year gym goals` / `tier list` (marker) / `(be realistic)` | full body, front view, standing with hands on the hips, a loaded barbell on the ground in front; shoulders and chest filled #F26445 |
| 2 | tier | tile `F` + `tier` / `gone by february` | — (script) |
| 3 | item | `#10` `abs in 2 weeks` / `the internet lied to you. again.` / stars 1 | looking down and poking the stomach with one finger, front view |
| 4 | item | `#9` `gym every single day` / `day 9 is where it ends.` / stars 1.5 | walking exhausted, dragging a plain gym bag on the ground, side view |
| 5 | tier | tile `C` + `tier` / `sounds nice` | — (script) |
| 6 | item | `#8` `“get in shape”` / `round is a shape. be specific.` / stars 2 | shrugging with both palms up, front view |
| 7 | item | `#7` `no sugar, ever again` / `there’s cake at work on thursday.` / stars 2.5 | holding up one hand to refuse a slice of cake that a second figure offers on a plate, front view |
| 8 | **harda slide** | `the top 6 are next` 👀 / `#1 has` / `no deadline.` (marker) / `it only needs a log. harda is one.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `getting there` | — (script) |
| 10 | item | `#6` `look like that photo` / `good fuel. bad deadline.` / stars 3 | looking at a small plain photo card held in one hand (back of the card visible), other arm flexed, front view |
| 11 | item | `#5` `bench two plates` / `finally, a goal with a number.` / stars 3.5 | flat bench press with two big plates per side, front three-quarter view; chest filled #F26445 |
| 12 | tier | tile `A` + `tier` / `smart` | — (script) |
| 13 | item | `#4` `your first pull-up` / `one rep. you’ll never forget the day.` / stars 4 | straining halfway up on a pull-up bar, front view |
| 14 | item | `#3` `learn proper form` / `boring in january, strong in june.` / stars 4.5 | bodyweight squat next to a second figure who points at the knees, side view |
| 15 | tier | tile `S` + `tier` / `this one works` | — (script) |
| 16 | item | `#2` `3 workouts a week` / `not heroic. that’s why it works.` / stars 5 | walking calmly with a plain gym bag on the shoulder, side view |
| 17 | item | `#1` `beat last week` / `one more rep. repeat all year.` / stars 5 | barbell overhead press, bar locked out, front view; shoulders filled #F26445 |
| 18 | ending | `new year, same you, more reps.` (marker: `more reps.`) / `log every workout in harda and beat last week.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-18.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0190-phone.zip`.
