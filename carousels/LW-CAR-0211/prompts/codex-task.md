# Codex task — LW-CAR-0211 "4-day splits ranked" (style S2)

First read `carousels/RUN-NEW-FORMATS.md` (how this run works). Exact copy: `carousels/LW-CAR-0211/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 16 slides, 1 generated figures. The script sets every word, badge, line and small body map.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0211` builds slides 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16. It needs the small body maps in `assets/mini/`; make those first (see the run file).
2. One figure per slide, slides 1: generate `carousels/LW-CAR-0211/prompts/slide-NN.txt` (full text, both reference images attached), then `python3 tools/s2_slides.py place LW-CAR-0211 NN raw.png`.
4. `python3 tools/s2_slides.py pack LW-CAR-0211`, then commit and push (rules in the run file). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `4-day split` / `tier list` (marker) / `(ranked worst to best)` | full body, front view, standing with crossed arms; no coloured muscles |
| 2 | tier | tile `F` + `tier` / `are you okay?` | — (script) |
| 3 | week plan | `#8` `push / pull, no legs` (marker) / `a great top half. who’s carrying it?` / stars 1 / days: push, pull, rest, push, pull, rest, rest | — (script, small body maps) |
| 4 | week plan | `#7` `chest twice, rest once` (marker) / `we know who you are.` / stars 1.5 / days: chest, back, rest, chest, arms, rest, rest | — (script, small body maps) |
| 5 | tier | tile `C` + `tier` / `it’s okay` | — (script) |
| 6 | week plan | `#6` `bro split` (marker) / `every muscle once, then a week of silence.` / stars 2.5 / days: chest, back, rest, arms, legs, rest, rest | — (script, small body maps) |
| 7 | tier | tile `B` + `tier` / `solid` | — (script) |
| 8 | week plan | `#5` `ppl + full body` (marker) / `push, pull, legs, then a bit of everything.` / stars 3 / days: push, pull, legs, rest, full, rest, rest | — (script, small body maps) |
| 9 | week plan | `#4` `full body × 4` (marker) / `works, if every session stays short.` / stars 3.5 / days: full, full, rest, full, full, rest, rest | — (script, small body maps) |
| 10 | **harda slide** | `the top 3 are next` 👀 / `a split only works` / `if you do it.` (marker) / `harda shows how many days you really did.` | — (script, phone strip) |
| 11 | tier | tile `A` + `tier` / `great` | — (script) |
| 12 | week plan | `#3` `torso / limbs` (marker) / `fresh arms on their own day. fun and balanced.` / stars 4 / days: torso, limbs, rest, torso, limbs, rest, rest | — (script, small body maps) |
| 13 | week plan | `#2` `push + quads / pull + hams` (marker) / `every muscle twice, nothing left out.` / stars 4.5 / days: push, pull, rest, push, pull, rest, rest | — (script, small body maps) |
| 14 | tier | tile `S` + `tier` / `the best of the best` | — (script) |
| 15 | week plan | `#1` `upper / lower` (marker) / `simple, balanced, three days off. hard to beat.` / stars 5 / days: upper, lower, rest, upper, lower, rest, rest | — (script, small body maps) |
| 16 | ending | `pick one. run it for 8 weeks. track it.` (marker: `track it.`) / `set up your split in harda and log every day.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-16.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json`, `LW-CAR-0211-phone.zip`.
