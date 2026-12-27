# Winter Arc editions of our hits — 9 carousels on black with snow (S3), figures with a hat

Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`. Run `git pull` first and stay on this branch.

New winter versions of the lists that got the most views on TikTok. Same muscle, but new texts, poses, covers and look. **Never reuse or edit a slide of the old carousel.**

All rules and commands of `carousels/RUN-WINTER-TEST.md` apply (figure only, both reference images attached to every generation, full prompt text, script for everything else), except its "stop after the third one": do the whole list without stopping. Look: `carousels/LW-CAR-0184/outputs/`.

## The hat
- **Every generated figure wears the hat named in its prompt**, on every slide, also when lying down. The reference images show no hat; the hat comes from the text.
- 0197, 0198 and 0199: Santa hat. The others: knitted winter beanie with a pom-pom.
- If a figure comes back without the hat, that counts as a failed attempt: try again (at most two more times).

## Order
0197, 0198 and 0199 first: a Santa hat looks late after the first days of January.

| # | Carousel | Title | Slides | Figures | Hat | 
|---|---|---|---|---|---|
| 1 | LW-CAR-0197 | biceps tier list winter arc edition | 20 | 13 | Santa | 
| 2 | LW-CAR-0198 | glutes tier list winter arc edition | 20 | 13 | Santa | 
| 3 | LW-CAR-0199 | muscles you skip every winter | 18 | 11 | Santa | 
| 4 | LW-CAR-0200 | dumbbell biceps winter arc edition | 20 | 13 | knitted beanie | 
| 5 | LW-CAR-0201 | upper chest winter arc edition | 20 | 13 | knitted beanie | 
| 6 | LW-CAR-0205 | glutes at home winter arc edition | 20 | 13 | knitted beanie | 
| 7 | LW-CAR-0204 | gym machines winter arc edition | 18 | 11 | knitted beanie | 
| 8 | LW-CAR-0202 | hamstrings winter arc edition | 20 | 13 | knitted beanie | 
| 9 | LW-CAR-0203 | pull-up variations winter arc edition | 18 | 11 | knitted beanie | 

Total: 174 slides, 111 generated figures. Each task: `carousels/LW-CAR-XXXX/prompts/codex-task.md`.
