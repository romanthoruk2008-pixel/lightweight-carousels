# Codex task — LW-CAR-0185 "winter arc results ranked" (style S3, winter)

First read `carousels/RUN-WINTER-2.md` (how this run works). Exact copy: `carousels/LW-CAR-0185/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 18 slides: 11 need a generated figure, 7 are built completely by the script. The look: a black winter night with falling snow, the white line-drawn shirtless figure in front of it, white text, coral marker strip behind the lower part of the words. The script builds the snow and all text; the image tool draws only the figure.

## Figures
- Shirtless male mannequin in charcoal shorts, white with fine grey linework, faceless.
- Coloured muscles: none on item slides; on the cover as the table says.
- Mid-grey equipment that stays visible on black, no brands or readable text. Transparent or flat #0D0E12 background, no snow in the generated image.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0185` builds slides 2, 5, 8, 9, 12, 15, 18. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 13, 14, 16, 17: send the **full, unshortened** text of `carousels/LW-CAR-0185/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0185 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0185` makes `LW-CAR-0185-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-WINTER-2.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `winter arc results` / `ranked` (marker) / `(what did you get?)` | front view from the thighs up, both hands on the hips, chest out, chin up; shoulders, chest and arms filled #F26445 |
| 2 | tier | tile `F` + `tier` / `that’s all?` | — (script) |
| 3 | item | `#10` `400 gym selfies` / `same mirror, same angle, same tuesday.` / stars 1 | taking a mirror-style selfie with a plain phone, front view, from the waist up |
| 4 | item | `#9` `a new water bottle` / `it cost more than your membership.` / stars 1.5 | proudly holding up a huge plain water bottle with both hands, front view |
| 5 | tier | tile `C` + `tier` / `well, okay` | — (script) |
| 6 | item | `#8` `one amazing pump` / `november 14th. you still talk about it.` / stars 2 | looking down at one flexed arm, front view; biceps filled #F26445 |
| 7 | item | `#7` `opinions on cold showers` / `you took four.` / stars 2.5 | talking with one finger raised, a plain towel over the shoulders, front view, from the waist up |
| 8 | **harda slide** | `the top 6 are next` 👀 / `got numbers` / `to prove it?` (marker) / `harda keeps every set you did this winter.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `not bad` | — (script) |
| 10 | item | `#6` `you didn’t quit in october` / `most people did.` / stars 3 | walking calmly through ankle-deep snow with a plain gym bag on the shoulder, side view |
| 11 | item | `#5` `tight jeans` / `it’s your legs. it’s mostly your legs.` / stars 3.5 | struggling to pull plain grey jeans up over the shorts and big thighs, front view |
| 12 | tier | tile `A` + `tier` / `real results` | — (script) |
| 13 | item | `#4` `people noticed` / `“did you change something?” yes. everything.` / stars 4 | a proud figure standing with crossed arms while a second figure points at the shoulders, front view |
| 14 | item | `#3` `your first pull-up` / `one rep. worth the whole winter.` / stars 4.5 | pull-up with the chin over the bar, rear view; back filled #F26445 |
| 15 | tier | tile `S` + `tier` / `you won winter` | — (script) |
| 16 | item | `#2` `your old max is a warm-up` / `read that again.` / stars 5 | flat bench press, lifting a barbell with ease, front three-quarter view; chest filled #F26445 |
| 17 | item | `#1` `you don’t want to stop` / `it’s not an arc anymore. it’s just tuesday.` / stars 5 | walking away through ankle-deep snow with a gym bag, rear view |
| 18 | ending | `the arc ends. the log doesn’t.` (marker: `the log doesn’t.`) / `harda tracks every set and shows your muscle balance.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-18.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0185-phone.zip`.
