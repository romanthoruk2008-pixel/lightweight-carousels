# Codex task — LW-CAR-0159 "why you started the gym" (style S2)

First read `carousels/RUN-RU.md` (how this run works). Exact copy: `carousels/LW-CAR-0159/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 18 slides: 11 need a generated figure, 7 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- Mannequins in plain white t-shirts and #2A2A2A shorts, as in LW-CAR-0076, white with fine grey linework, faceless.
- Coloured muscles: none on item slides; on the cover as the table says.
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0159` builds slides 2, 5, 8, 9, 12, 15, 18. Do not generate these.
2. For each of the slides 1, 3, 4, 6, 7, 10, 11, 13, 14, 16, 17: send the **full, unshortened** text of `carousels/LW-CAR-0159/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0159 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0159` makes `LW-CAR-0159-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-RU.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `why you started` / `the gym` (marker) / `(ranked by how long you’ll last)` | full body, rear view, standing with a gym bag in front of an open plain glass gym door; no coloured muscles |
| 2 | tier | tile `F` + `tier` / `gone in a week` | — (script) |
| 3 | item | `#10` `new year’s resolution` / `see you in february. maybe.` / stars 1 | walking in with a gym bag and one fist up, full of energy, side view |
| 4 | item | `#9` `you bought new shoes` / `they look great in the closet.` / stars 1.5 | seated on a bench, admiring one plain white training shoe in the hand, front view |
| 5 | tier | tile `C` + `tier` / `a month, tops` | — (script) |
| 6 | item | `#8` `summer is in 3 weeks` / `okay. next summer, then.` / stars 2 | running on a treadmill in a panic, side view |
| 7 | item | `#7` `a friend dragged you in` / `the friend quit first.` / stars 2.5 | one figure pulling a second, unwilling figure by the arm, side view |
| 8 | **harda slide** | `the top 6 are next` 👀 / `reasons fade.` / `habits don’t.` (marker) / `harda shows how many workouts you’ve already done.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `surprisingly strong` | — (script) |
| 10 | item | `#6` `your ex` / `came for revenge. stayed for the pump.` / stars 3 | curling a heavy dumbbell with full focus, front three-quarter view |
| 11 | item | `#5` `an old photo of you` / `one look and you booked a session.` / stars 3.5 | standing, looking at a small plain photo card held in one hand (back of the card visible), front view |
| 12 | tier | tile `A` + `tier` / `you’ll last` | — (script) |
| 13 | item | `#4` `the stairs won` / `one flight. that was the sign.` / stars 4 | bent over with hands on the knees at the top of a short staircase, side view |
| 14 | item | `#3` `to clear your head` / `one hour with no emails.` / stars 4.5 | seated on a bench with headphones on, calm, hands relaxed, front view |
| 15 | tier | tile `S` + `tier` / `here for life` | — (script) |
| 16 | item | `#2` `to feel strong` / `the mirror is just a bonus.` / stars 5 | standing tall at the top of a barbell deadlift, front view |
| 17 | item | `#1` `you just like it` / `no reason needed. see you tomorrow.` / stars 5 | walking into the gym with a bag on the shoulder, one hand waving, front view |
| 18 | ending | `whatever got you here, don’t stop now.` (marker: `don’t stop now.`) / `log your workouts in harda and watch them add up.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-18.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0159-phone.zip`.
