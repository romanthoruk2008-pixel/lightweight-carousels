# Winter Arc and New Year — 12 carousels on black with snow (S3)

Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`. Run `git pull` first and stay on this branch.

Same look as LW-CAR-0182, 0183 and 0184: open `carousels/LW-CAR-0184/outputs/` to see it. All rules and commands of `carousels/RUN-WINTER-TEST.md` apply (figure only, both reference images attached to every generation, full prompt text, script for everything else). The only difference: this is not a test, do all of it without stopping.

## Order
The most urgent ones first.

| # | Carousel | Title | Slides | Figures | Post |
|---|---|---|---|---|---|
| 1 | LW-CAR-0195 | leave this in 2026 | 11 | 9 | by ~January 5, the year is on the cover |
| 2 | LW-CAR-0185 | winter arc results, ranked | 18 | 11 | by ~January 5 |
| 3 | LW-CAR-0186 | how your winter arc really went | 12 | 10 | by ~January 5 |
| 4 | LW-CAR-0191 | start these in the new year | 11 | 9 | by ~January 10 |
| 5 | LW-CAR-0190 | new year gym goals tier list | 18 | 11 | by ~January 10 |
| 6 | LW-CAR-0193 | one year from now you’ll be glad | 11 | 9 | January |
| 7 | LW-CAR-0192 | your first month in the gym | 11 | 9 | January |
| 8 | LW-CAR-0194 | why people quit by february | 11 | 9 | January |
| 9 | LW-CAR-0196 | read this when you want to skip | 11 | 9 | any time |
| 10 | LW-CAR-0188 | types of people in their winter arc | 19 | 12 | January |
| 11 | LW-CAR-0187 | winter arc excuses tier list | 18 | 11 | January |
| 12 | LW-CAR-0189 | winter arc vs summer body | 11 | 9 | January to February |

Total: 162 slides, 118 generated figures. Each task: `carousels/LW-CAR-XXXX/prompts/codex-task.md`.

## One slide to redo (light S2 look)
LW-CAR-0155 slide 8 shows a dumbbell instead of a protein bar, because the old prompt was unclear. The prompt is fixed. Generate `carousels/LW-CAR-0155/prompts/slide-08.txt` again with its two references, then:
```bash
python3 tools/s2_slides.py place LW-CAR-0155 8 /path/to/generated.png
```
```bash
python3 tools/s2_slides.py pack LW-CAR-0155
```
Do not touch its other slides.
