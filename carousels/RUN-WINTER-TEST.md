# Winter test — 3 Winter Arc carousels on black with snow (S3)

Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/relaxed-galileo-eq3x99`. Run `git pull` first and stay on this branch.

This is a **test of a new look**. Only these three carousels use it. After the third one, **stop** and give the owner the three carousels. Everything else stays in the light S2 look (`carousels/RUN-RU.md`).

1. **LW-CAR-0182** — you missed the winter arc (start now. here’s the plan), 12 slides, 10 figures: `carousels/LW-CAR-0182/prompts/codex-task.md`
2. **LW-CAR-0183** — winter arc habits tier list, 20 slides, 13 figures: `carousels/LW-CAR-0183/prompts/codex-task.md`
3. **LW-CAR-0184** — winter arc exercises tier list, 20 slides, 13 figures: `carousels/LW-CAR-0184/prompts/codex-task.md`

## How it works
- **The image tool draws only the figure**: white, shirtless, every muscle visible. Transparent background if the tool supports it; otherwise flat #0D0E12.
- `tools/s2_slides.py` builds the black night, the falling snow behind the figure, all text, stars, logo and phone slides. It reads `"theme": "winter"` from `copy.json`; nothing to switch on.
- **Attach both images named on the first line of every prompt file** (`assets/s3-refs/`). If you cannot attach them, stop and tell the owner. Never generate without them.
- Send every `prompts/slide-NN.txt` in full. Do not shorten or rewrite it. No snow and no text in the generated image.

```bash
python3 tools/s2_slides.py prepare LW-CAR-XXXX
```
```bash
python3 tools/s2_slides.py place LW-CAR-XXXX NN /path/to/generated.png
```
```bash
python3 tools/s2_slides.py pack LW-CAR-XXXX
```

## Rules
- Do not pause between the three carousels.
- A failed or blocked slide: at most two more attempts, then `python3 tools/s2_slides.py fail LW-CAR-XXXX NN <reason>` and go on. No automatic QA, OCR or regeneration of successful slides.
- One commit and push per finished carousel: `outputs/`, `manifest.json`, ZIP. Before pushing: `git pull --rebase origin claude/relaxed-galileo-eq3x99`. Another agent may be working on RUN-RU on the same branch; do not touch its carousels.
