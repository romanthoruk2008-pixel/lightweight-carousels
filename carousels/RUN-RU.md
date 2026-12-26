# Run R–U — 24 lists (S2), pre-0100 look, generate without stopping

Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`. Run `git pull` first and stay on this branch. This file wins over older run and batch files.

Go through the carousels in the order at the bottom of this file. Each one has its own `prompts/codex-task.md`.

## Why this run works differently
The owner likes the slides made before LW-CAR-0100 and not the ones after it. The manifests show the cause: up to LW-CAR-0106 every slide was generated **with an approved slide attached as image reference and a 2,000–5,000 character prompt**. LW-CAR-0120 … 0141 were generated with **no reference image and a ~600 character prompt**, so figures turned grey and 3D, the marker became a full box and the font changed.

So in this run:
1. **The image tool draws only the figure.** All text, marker strips, stars, tier tiles, logo and phone slides come from `tools/s2_slides.py`. Never let the image tool draw text.
2. **Both reference images on the first line of the prompt file are attached to every single generation.** If you cannot attach them, stop and tell the owner. Never generate without them.
3. **The prompt file is sent in full.** Do not shorten, summarise or rewrite `prompts/slide-NN.txt`.
4. Never use LW-CAR-0120 … 0141 as a reference.

## Per carousel
Needs Python 3 with Pillow and NumPy.
```bash
python3 tools/s2_slides.py prepare LW-CAR-XXXX
```
Then for every slide that has a `prompts/slide-NN.txt`: generate the figure (square image, not transparent), then
```bash
python3 tools/s2_slides.py place LW-CAR-XXXX NN /path/to/generated.png
```
At the end:
```bash
python3 tools/s2_slides.py pack LW-CAR-XXXX
```
The script writes `outputs/`, `manifest.json` and the phone ZIP. Do not edit the finished PNGs by hand.

## Never stop
1. Do not ask the owner anything and do not pause for review, except for the missing-reference case above.
2. A failed or blocked slide: at most two more attempts with a supported correction (longer opaque sportswear, neutral pose, plain props), still with the references attached. If it still fails: `python3 tools/s2_slides.py fail LW-CAR-XXXX NN <reason>` and go on.
3. When the image limit is used up: commit and push what exists and stop.
4. No automatic QA, OCR or regeneration of successful slides.

## Commit
- One commit and push per finished carousel: `outputs/`, `manifest.json`, ZIP. Before pushing: `git pull --rebase origin claude/relaxed-galileo-eq3x99`. On a failed push retry 4 times (2, 4, 8, 16 s) with `git -c http.postBuffer=524288000 push`; if it still fails, keep generating and push later.
- Two agents at once: `git pull` first and skip any carousel that already has a `manifest.json`. After `prepare`, commit and push right away so the other agent sees it. The second agent goes through the order from the end.

## Remakes
Remakes of old hits (0142–0148, 0160, 0165) have new exercises, texts, covers and poses, and coloured target muscles. Never copy or reuse a slide image from the old carousel.

## Order
Best guesses first, so the strongest ones exist if the limit runs out.

| # | Carousel | Title | Slides | To generate | Length |
|---|---|---|---|---|---|
| 1 | LW-CAR-0159 | why you started the gym (ranked by how long you’ll last) | 18 | 11 | standard |
| 2 | LW-CAR-0142 | biceps tier list no dumbbells (cables & machines only) | 24 | 17 | long |
| 3 | LW-CAR-0155 | protein sources tier list (in our opinion) | 24 | 17 | long |
| 4 | LW-CAR-0150 | most overrated exercises (more stars = more overrated) | 20 | 13 | standard |
| 5 | LW-CAR-0143 | glute exercises ranked (one pair of dumbbells) | 24 | 17 | long |
| 6 | LW-CAR-0165 | arm exercises tier list (biceps vs triceps) | 24 | 17 | long |
| 7 | LW-CAR-0156 | what you do between sets (ranked) | 18 | 11 | standard |
| 8 | LW-CAR-0163 | 5 lat pulldowns ranked (which grip do you use?) | 12 | 6 | short |
| 9 | LW-CAR-0144 | exercises you keep skipping (ranked by guilt) | 20 | 13 | standard |
| 10 | LW-CAR-0152 | ranking every deadlift (worst to best) | 18 | 11 | standard |
| 11 | LW-CAR-0157 | gym compliments tier list (which one made your week?) | 18 | 11 | standard |
| 12 | LW-CAR-0154 | 5 push-ups ranked (how many can you do?) | 12 | 6 | short |
| 13 | LW-CAR-0146 | chest tier list no barbell (dumbbells only) | 20 | 13 | standard |
| 14 | LW-CAR-0162 | ranking every hip thrust (worst to best) | 18 | 11 | standard |
| 15 | LW-CAR-0160 | workout splits tier list (which one do you run?) | 18 | 11 | standard |
| 16 | LW-CAR-0145 | triceps tier list just dumbbells (no cables, no machines) | 20 | 13 | standard |
| 17 | LW-CAR-0151 | ranking every row variation (worst to best) | 18 | 11 | standard |
| 18 | LW-CAR-0158 | gym outfits tier list (be honest) | 18 | 11 | standard |
| 19 | LW-CAR-0147 | back tier list no pull-ups (cables & machines only) | 24 | 17 | long |
| 20 | LW-CAR-0164 | ranking every lateral raise (worst to best) | 18 | 11 | standard |
| 21 | LW-CAR-0149 | lower back tier list (the muscle you forgot) | 12 | 6 | short |
| 22 | LW-CAR-0148 | shoulder tier list dumbbells only (for boulder shoulders) | 20 | 13 | standard |
| 23 | LW-CAR-0161 | ranking every lunge (worst to best) | 18 | 11 | standard |
| 24 | LW-CAR-0153 | traps tier list (no neck? good.) | 18 | 11 | standard |

Total: 454 slides, 289 generated figures, the rest is built by the script.
