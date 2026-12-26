# Codex task — LW-CAR-0147 "back tier list no pull-ups" (style S2)

First read `carousels/RUN-RU.md` (how this run works). Exact copy: `carousels/LW-CAR-0147/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 24 slides: 17 need a generated figure, 7 are built completely by the script. The look is the one from before LW-CAR-0100: white line-drawn anatomical figure, thin coral marker strip behind the lower part of the words, small stars, lots of empty space. Look at `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0027/outputs/`. **Never use LW-CAR-0120 … 0141 as a reference.**

## Figures
- Male mannequin in #2A2A2A shorts, white with fine grey linework, faceless.
- Coloured muscles: on every item slide the lats and mid back: filled #F26445 (this makes the remake look new).
- Plain black / grey equipment, no brands or readable text, flat #F0F1EB background.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0147` builds slides 2, 6, 10, 11, 16, 20, 24. Do not generate these.
2. For each of the slides 1, 3, 4, 5, 7, 8, 9, 12, 13, 14, 15, 17, 18, 19, 21, 22, 23: send the **full, unshortened** text of `carousels/LW-CAR-0147/prompts/slide-NN.txt` to the image tool **with both reference images named on its first line attached**. The result is a figure without any text.
3. `python3 tools/s2_slides.py place LW-CAR-0147 <slide number> <path of the generated image>` adds the logo, headline, marker, stars and body text and saves `outputs/slide-NN.png`.
4. After the last slide: `python3 tools/s2_slides.py pack LW-CAR-0147` makes `LW-CAR-0147-phone.zip` (JPGs + caption).
5. Commit and push (rules in `RUN-RU.md`). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `back tier list` / `no pull-ups` (marker) / `(cables & machines only)` | rear view from the waist up, seated at a lat pulldown machine, bar pulled to the upper chest; lats and mid back filled #F26445 |
| 2 | tier | tile `F` + `tier` / `skip these` | — (script) |
| 3 | item | `#16` `cable upright row` / `that’s your shoulders and traps. wrong day.` / stars 1 | standing at a low cable, straight bar pulled to the chest with elbows high, front view |
| 4 | item | `#15` `behind-the-neck pulldown` / `same muscle, angrier shoulders.` / stars 1.5 | seated at a lat pulldown machine, bar behind the neck, rear view |
| 5 | item | `#14` `cable shrug` / `just traps. nice traps, though.` / stars 1.5 | standing between two low cables, shoulders shrugged up, front view |
| 6 | tier | tile `C` + `tier` / `you can do better` | — (script) |
| 7 | item | `#13` `standing cable row` / `you spend the whole set trying not to tip over.` / stars 2 | standing facing a cable at stomach height, pulling a handle to the body, side view |
| 8 | item | `#12` `underhand pulldown` / `your biceps want in on this one.` / stars 2.5 | seated at a lat pulldown machine, close underhand grip, bar at the chest, side view |
| 9 | item | `#11` `straight-arm pulldown` / `you’ll feel it. then it’s over.` / stars 2.5 | standing at a high cable, straight arms pushing a bar down to the thighs, side view |
| 10 | **harda slide** | `the top 10 are next` 👀 / `zero pull-ups?` / `still a big back.` (marker) / `harda logs every row and pulldown you do.` | — (script, phone strip) |
| 11 | tier | tile `B` + `tier` / `solid picks` | — (script) |
| 12 | item | `#10` `close-grip pulldown` / `easy to load, easy to lean back too far.` / stars 3 | seated at a lat pulldown machine, pulling a V-handle to the chest, side view |
| 13 | item | `#9` `wide-grip cable row` / `elbows out for your upper back.` / stars 3 | seated at a cable row, wide bar pulled to the chest, elbows out, rear three-quarter view |
| 14 | item | `#8` `kneeling cable pulldown` / `one side at a time, a nice long stretch.` / stars 3.5 | half-kneeling next to a high cable, pulling one handle down to the ribs, side view |
| 15 | item | `#7` `seated cable row` / `a classic. stop rocking like you’re in a boat.` / stars 3.5 | seated at a cable row, V-handle at the stomach, torso upright, side view |
| 16 | tier | tile `A` + `tier` / `worth your time` | — (script) |
| 17 | item | `#6` `neutral-grip pulldown` / `palms facing each other. strong and comfy.` / stars 4 | seated at a lat pulldown machine, neutral-grip bar at the chest, front three-quarter view |
| 18 | item | `#5` `pullover machine` / `lats without your biceps stealing the work.` / stars 4 | seated in a pullover machine, elbows on the pads, bar at the stomach, side view |
| 19 | item | `#4` `single-arm cable row` / `reach forward, then pull to your hip.` / stars 4.5 | seated at a cable row, one handle pulled to the hip, side view |
| 20 | tier | tile `S` + `tier` / `build your back on these` | — (script) |
| 21 | item | `#3` `chest-supported t-bar row` / `heavy rows, and your lower back stays out of it.` / stars 5 | lying chest-down on a T-bar row machine pad, handles pulled up, side view |
| 22 | item | `#2` `chest-supported row machine` / `chest on the pad. nowhere to cheat.` / stars 5 | seated in a row machine, chest on the pad, handles pulled back, side view |
| 23 | item | `#1` `lat pulldown` / `easy to learn, easy to load. your back’s first choice.` / stars 5 | seated at a lat pulldown machine, wide bar at the upper chest, rear three-quarter view |
| 24 | ending | `you can’t see your back. harda can show you the numbers.` (marker: `harda can show you`) / `log your sets and check your muscle balance.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-24.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`), `LW-CAR-0147-phone.zip`.
