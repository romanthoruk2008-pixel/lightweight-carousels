# Codex task — LW-CAR-0188 "types of people in their winter arc" (style S3, winter)

First read `carousels/RUN-WINTER-2.md` (how this run works). Exact copy: `carousels/LW-CAR-0188/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 19 slides: 12 need a generated figure, 7 are built completely by the script. The look: a black winter night with falling snow, the white line-drawn shirtless figure in front of it, white text, coral marker strip behind the lower part of the words. The script builds the snow and all text; the image tool draws only the figure.

## Figures
- Shirtless male mannequin in charcoal shorts, white with fine grey linework, faceless.
- Coloured muscles: none on item slides; on the cover as the table says.
- Mid-grey equipment that stays visible on black, no brands or readable text. Transparent or flat #0D0E12 background, no snow in the generated image.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0188` builds slides 2, 5, 8, 9, 13, 16, 19. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 12, 14, 15, 17, 18: send the **full, unshortened** text of `carousels/LW-CAR-0188/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0188 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0188` makes `LW-CAR-0188-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-WINTER-2.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `types of people in` / `their winter arc` (marker) / `(tag a friend)` | three shirtless figures from the thighs up standing side by side, one flexing, one with crossed arms, one holding a plain phone; no coloured muscles |
| 2 | tier | tile `F` + `tier` / `all talk` | — (script) |
| 3 | item | `#11` `the announcer` / `posted day 1. there was no day 2.` / stars 1 | talking into a plain phone held at arm’s length, one fist up, front view |
| 4 | item | `#10` `the hoodie collector` / `five hoodies, two workouts.` / stars 1.5 | holding an armful of folded plain hoodies up to the chin, front view |
| 5 | tier | tile `C` + `tier` / `are you okay?` | — (script) |
| 6 | item | `#9` `the 4am one` / `up at 4, asleep in a meeting by 10.` / stars 2 | sleeping seated at a small desk with the head on folded arms, side view |
| 7 | item | `#8` `the ice bath one` / `will tell you about it for an hour.` / stars 2.5 | sitting in a plain round tub full of ice cubes, arms crossed on the chest, front view |
| 8 | **harda slide** | `the top 7 are next` 👀 / `which one` / `are you?` (marker) / `harda has the numbers. no hiding.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `trying` | — (script) |
| 10 | item | `#7` `the quote machine` / `knows every speech. forgets leg day.` / stars 3 | standing on a plain box with one arm raised like a speaker, front view |
| 11 | item | `#6` `the monk` / `no phone, no sugar, no friends.` / stars 3 | sitting cross-legged on the snow, eyes-closed calm posture, hands on the knees, front view |
| 12 | item | `#5` `the late starter` / `joined in december. already ahead of you.` / stars 3.5 | running to catch up with a gym bag in one hand, side view |
| 13 | tier | tile `A` + `tier` / `respect` | — (script) |
| 14 | item | `#4` `the duo` / `one wants to quit, the other says no. then they switch.` / stars 4 | one figure pulling a second tired figure forward by the arm, side view |
| 15 | item | `#3` `the quiet one` / `nobody knew. then the jacket came off.` / stars 4.5 | standing with a plain jacket held in one hand over the shoulder, very muscular, front view |
| 16 | tier | tile `S` + `tier` / `final boss` | — (script) |
| 17 | item | `#2` `the one who tracks it all` / `remembers october. beat it in every lift.` / stars 5 | standing next to a loaded barbell on a rack, typing on a plain phone (screen not visible), front three-quarter view |
| 18 | item | `#1` `the one with no arc` / `trains in july. trains in january. same face.` / stars 5 | barbell deadlift at the top, calm posture, front view |
| 19 | ending | `be the quiet one with the longest log.` (marker: `the longest log.`) / `harda tracks every set you lift.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-19.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0188-phone.zip`.
