# New formats — 14 light carousels (S2)

Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`. Run `git pull` first and stay on this branch.

Ready workouts ("pick 1 on every slide"), week plans, swaps and lists. The idea of each format comes from the owner's screenshots in `references/images/ARROW-2026-12-27/`. **Do not copy anything from those pictures** and do not attach them: exercises, texts, layout and drawings are ours.

Same light look and same rules as `carousels/RUN-RU.md`: the image tool draws only the figure, both reference images named on the first line are attached to every generation, prompt files are sent in full, the script sets everything else, never stop.

## Step 1 — small body maps (once, 28 images)
They appear in the corner of the "pick" slides and in the week plans, so make them **before** the carousels. For every file in `assets/mini/prompts/`: generate it with its two references, then
```bash
python3 tools/s2_slides.py mini NAME /path/to/generated.png
```
(NAME is the file name without `.txt`, for example `quads`.) Skip a map that already exists in `assets/mini/`. Commit and push them together.

## Step 2 — the carousels
Follow each `carousels/LW-CAR-XXXX/prompts/codex-task.md`. New here: a "pick" or "swap" slide has **two** figures, generated as two separate images and placed one after the other:
```bash
python3 tools/s2_slides.py place LW-CAR-XXXX NN /path/to/figure-a.png a
```
```bash
python3 tools/s2_slides.py place LW-CAR-XXXX NN /path/to/figure-b.png b
```
The script keeps the cut-out parts in `parts/`; commit them too. If one of the two fails after three attempts, mark the slide with `fail` and go on.

## Order

| # | Carousel | Title | Slides | Figures |
|---|---|---|---|---|
| 1 | LW-CAR-0206 | build your perfect leg day | 9 | 11 |
| 2 | LW-CAR-0207 | build your perfect push day | 9 | 11 |
| 3 | LW-CAR-0218 | chest exercises ranked | 20 | 13 |
| 4 | LW-CAR-0208 | build your perfect pull day | 9 | 11 |
| 5 | LW-CAR-0213 | 5 s-tier exercises i started too late | 8 | 6 |
| 6 | LW-CAR-0214 | weak back? let’s fix it | 10 | 7 |
| 7 | LW-CAR-0209 | the only back & biceps day you need | 10 | 13 |
| 8 | LW-CAR-0210 | full body workout 3 days a week | 10 | 13 |
| 9 | LW-CAR-0217 | best push exercises gym or home | 9 | 13 |
| 10 | LW-CAR-0211 | 4-day splits ranked | 16 | 1 |
| 11 | LW-CAR-0212 | the best split for your week | 10 | 1 |
| 12 | LW-CAR-0215 | you’re building your push day wrong | 10 | 7 |
| 13 | LW-CAR-0216 | 7 exercise swaps worth making | 10 | 15 |
| 14 | LW-CAR-0219 | protein tier list by the numbers | 20 | 13 |

Total: 160 slides, 135 figures plus 28 small body maps.
