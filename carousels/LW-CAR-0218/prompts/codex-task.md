# Codex task — LW-CAR-0218 "chest exercises ranked" (style S2)

First read `carousels/RUN-NEW-FORMATS.md` (how this run works). Exact copy: `carousels/LW-CAR-0218/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 20 slides, 13 generated figures. The script sets every word, badge, line and small body map.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0218` builds slides 2, 5, 8, 9, 13, 17, 20.
2. One figure per slide, slides 1, 3, 4, 6, 7, 10, 11, 12, 14, 15, 16, 18, 19: generate `carousels/LW-CAR-0218/prompts/slide-NN.txt` (full text, both reference images attached), then `python3 tools/s2_slides.py place LW-CAR-0218 NN raw.png`.
4. `python3 tools/s2_slides.py pack LW-CAR-0218`, then commit and push (rules in the run file). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `every chest exercise` / `ranked` (marker) / `(sorry in advance, bench)` | front view from the thighs up, arms crossed low in front of the body, chest squeezed; chest filled #F26445 |
| 2 | tier | tile `F` + `tier` / `skip these` | — (script) |
| 3 | item | `#12` `plate squeeze press` (marker) / `ten kilos of plate, zero kilos of progress.` / stars 1 | standing, pressing one weight plate forward between both palms, front three-quarter view |
| 4 | item | `#11` `guillotine press` (marker) / `a barbell above your neck. what could go wrong?` / stars 1.5 | flat bench press with the bar lowered toward the neck, side view |
| 5 | tier | tile `C` + `tier` / `you can do better` | — (script) |
| 6 | item | `#10` `dumbbell pullover` (marker) / `half chest, half lats, fully confused.` / stars 2 | upper back across a flat bench, one dumbbell behind the head, front three-quarter view |
| 7 | item | `#9` `decline barbell press` (marker) / `strong, but upside down.` / stars 2.5 | lying on a decline bench, pressing a barbell, side view |
| 8 | **harda slide** | `the top 8 are next` 👀 / `where is your` / `bench press?` (marker) / `harda knows how long it’s been stuck.` | — (script, phone strip) |
| 9 | tier | tile `B` + `tier` / `solid picks` | — (script) |
| 10 | item | `#8` `push-ups` (marker) / `free, honest, and hard to outgrow with a backpack on.` / stars 3 | push-up with a plain backpack on the back, side view |
| 11 | item | `#7` `barbell bench press` (marker) / `the king of ego. a decent chest builder.` / stars 3.5 | flat barbell bench press, bar at the chest, side view |
| 12 | item | `#6` `standing cable fly` (marker) / `great squeeze, if you stop leaning.` / stars 3.5 | standing between two cables, handles together in front of the chest, front view |
| 13 | tier | tile `A` + `tier` / `worth your time` | — (script) |
| 14 | item | `#5` `weighted dips` (marker) / `lean forward, go deep, add a plate.` / stars 4 | on parallel bars with a weight plate on a belt, body leaning forward, side view |
| 15 | item | `#4` `incline smith press` (marker) / `fixed path, all chest, easy to add weight.` / stars 4 | incline press in a smith machine, front three-quarter view |
| 16 | item | `#3` `flat dumbbell press` (marker) / `deeper than a bar, and no weak side to hide.` / stars 4.5 | lying on a flat bench, two dumbbells at chest level, front three-quarter view |
| 17 | tier | tile `S` + `tier` / `build your chest on these` | — (script) |
| 18 | item | `#2` `seated cable fly` (marker) / `back on the pad, tension from start to finish.` / stars 5 | seated on an upright bench between two cables, arms open, front view |
| 19 | item | `#1` `machine chest press` (marker) / `push until you can’t. nobody has to save you.` / stars 5 | seated in a chest press machine, handles pushed out, front three-quarter view |
| 20 | ending | `ranking is easy. adding a plate isn’t.` (marker: `adding a plate isn’t.`) / `harda logs every set and shows if your chest keeps up.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-20.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json`, `LW-CAR-0218-phone.zip`.
