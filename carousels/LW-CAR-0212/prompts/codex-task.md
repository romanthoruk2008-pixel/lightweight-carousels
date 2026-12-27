# Codex task — LW-CAR-0212 "the best split for your week" (style S2)

First read `carousels/RUN-NEW-FORMATS.md` (how this run works). Exact copy: `carousels/LW-CAR-0212/copy.json` (content_version 1.0, frozen). Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`.

**What this is.** 10 slides, 1 generated figures. The script sets every word, badge, line and small body map.

## Steps
1. `python3 tools/s2_slides.py prepare LW-CAR-0212` builds slides 2, 3, 4, 5, 6, 7, 8, 9, 10. It needs the small body maps in `assets/mini/`; make those first (see the run file).
2. One figure per slide, slides 1: generate `carousels/LW-CAR-0212/prompts/slide-NN.txt` (full text, both reference images attached), then `python3 tools/s2_slides.py place LW-CAR-0212 NN raw.png`.
4. `python3 tools/s2_slides.py pack LW-CAR-0212`, then commit and push (rules in the run file). `manifest.json` is written by the script.

## Slides (exact text, set by the script)
| # | Type | Text | Figure |
|---|---|---|---|
| 1 | cover | `the best split` / `for your week` (marker) / `(how many days do you have?)` | full body, front view, standing with one hand on the chin, thinking; no coloured muscles |
| 2 | week plan | `1 day` `full body` (marker) / `one is better than zero. make it count.` / days: rest, rest, full, rest, rest, rest, rest | — (script, small body maps) |
| 3 | week plan | `2 days` `full body × 2` (marker) / `the smallest plan that still works.` / days: full, rest, rest, full, rest, rest, rest | — (script, small body maps) |
| 4 | week plan | `3 days` `full body × 3` (marker) / `perfect for beginners and busy weeks.` / days: full, rest, full, rest, full, rest, rest | — (script, small body maps) |
| 5 | **harda slide** | `more days?` 👀 / `keep going.` / `it gets better.` (marker) / `whatever you pick, harda tracks it.` | — (script, phone strip) |
| 6 | week plan | `4 days` `upper / lower` (marker) / `everything twice, three days off.` / days: upper, lower, rest, upper, lower, rest, rest | — (script, small body maps) |
| 7 | week plan | `5 days` `upper lower + ppl` (marker) / `for people who like it here.` / days: upper, lower, rest, push, pull, legs, rest | — (script, small body maps) |
| 8 | week plan | `6 days` `push pull legs × 2` (marker) / `only if you really show up six times.` / days: push, pull, legs, push, pull, legs, rest | — (script, small body maps) |
| 9 | week plan | `7 days` `take a day off` (marker) / `muscles grow when you rest. go home.` / days: rest, rest, rest, rest, rest, rest, rest | — (script, small body maps) |
| 10 | ending | `the best split is the one you finish.` (marker: `the one you finish.`) / `set it up in harda and log every workout.` | — (script, phone strip) |

## Output
`outputs/slide-01.png` … `slide-10.png` (1080 x 1350, opaque RGB), `caption.txt` (already written), `manifest.json`, `LW-CAR-0212-phone.zip`.
