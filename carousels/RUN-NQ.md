# Run N–Q — 22 tier lists (S2), generate everything without stopping

Repository: romanthoruk2008-pixel/lightweight-carousels, branch `claude/charming-einstein-xgejky`. Run `git pull` first.

Why these: on TikTok our tier lists get ~20x the views of every other format (biceps 500K, glutes 169K, most skipped 65K). Every carousel here is a tier list or a "ranking every …" list in the approved S2 look.

Do `carousels/BATCH-N.md`, then `BATCH-O.md`, then `BATCH-P.md`, then `BATCH-Q.md`, carousel by carousel, each by its own task file. Read `carousels/CODEX-SERIES-RULES.md` and `docs/DESIGN-STYLES.md` once at the start.

## FIGURE — most important rule (owner feedback 2026-11-29)
The figure must look **exactly like the figures in `carousels/LW-CAR-0023/outputs/slide-03.png` … `slide-18.png` and `carousels/LW-CAR-0027/outputs/`**:
- a **realistic anatomical mannequin** with **every muscle group clearly defined**: visible separations between muscles, fine grey anatomical shading lines, defined abs, chest, delts, arms and legs, like an anatomy model;
- **matte** white / light-grey surface, soft studio light, no gloss;
- athletic, muscular build, bald and faceless, opaque #2A2A2A shorts.

**Never** a smooth, glossy, plastic shop-window mannequin, a toy figure or a figure with a blank smooth torso. LW-CAR-0137 and LW-CAR-0138 came out that way and are wrong.
**For every item slide, attach `carousels/LW-CAR-0023/outputs/slide-03.png` as the image reference** and state in the prompt: "same anatomical muscle-detailed white mannequin as the reference, visible muscle separations and fine grey shading, matte, not a smooth plastic mannequin".

## Layout details (keep identical to LW-CAR-0023)
- Item slides: `#N` black on its own line or before the name, **left-aligned**; the item name in heavy black #2A2A2A with the coral bar **behind the lower part of the text** (never white text on a full coral box, never centred).
- Tier dividers: coloured tile with the letter **on the left**, `tier` to its right, italic line under them, centred block.
- Exactly **5 stars** per item, left-aligned under the name.

## Never stop
1. Never stop to ask the owner anything and never pause for review.
2. A failed slide: retry at most twice with a supported correction (shorts on, neutral pose, plain props). If it still fails, record it as `failed_after_retries` in the manifest and continue with the next slide.
3. A failed carousel: mark it incomplete in its manifest with the missing slides and go to the next one.
4. Only the image tool reporting that the generation limit is used up ends the run. Then save the current slide, write the manifest, commit and push everything, and stop.

## Every carousel
- Look: exactly the approved S2 tier lists `carousels/LW-CAR-0022/outputs/` and `carousels/LW-CAR-0023/outputs/` (white mannequin in #2A2A2A shorts, heavy lowercase grotesk, #F26445 marker bars, tier tiles, stars, Harda logo file).
- **Harda slide (slide 8):** a ready file `carousels/<ID>/assets/cta.png`. Copy it unchanged. Never regenerate it.
- **Ending:** generate text only, then paste `assets/phone/harda-phone-hand-muscle-balance.png` 1:1, at least 40 px below the body text. Never draw a phone or app UI.
- Every word from that carousel's `copy.json`. Lowercase exactly as written.
- Output: `outputs/slide-NN.png`, `caption.txt`, `manifest.json` (`agent_visual_review: not_performed`, `user_review: pending`) **and the phone ZIP**: JPG copies of all slides plus `caption.txt` packed with `zip -0 -X` into `carousels/<ID>/<ID>-phone.zip`.
- **Commit and push after every finished carousel.** Before every push: `git pull --rebase origin claude/charming-einstein-xgejky`. If a push fails, retry 4 times (2, 4, 8, 16 s) with `git -c http.postBuffer=524288000 push`; if it still fails, keep the commit and keep generating, push later.
- No automatic QA, OCR or regeneration of successful slides.

## Two agents at once (optional)
Before starting a carousel, `git pull` and **skip any carousel that already has a `manifest.json`**; when you start one, immediately commit and push a minimal `manifest.json` with `"status": "in_progress"`. A second agent goes Q → P → O → N.
