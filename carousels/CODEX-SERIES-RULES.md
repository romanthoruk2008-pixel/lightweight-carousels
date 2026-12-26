# Series rules for every Harda carousel (Codex)

The app is now called **Harda** (owner decision 2026-10-19; formerly Lightweight). Use the name Harda in all slide text and the Harda logo on every slide.

Read this before any `carousels/LW-CAR-XXXX/prompts/codex-task.md`. The task file adds that carousel's slides. If the two ever disagree, the task file and its `copy.json` win.

## Goal
Reproduce the assigned reference carousel 1:1: same slides, order, text, layout, illustrations, poses and equipment. Change only what is listed under "Substitutions". Do not add, remove, rewrite or "improve" anything, including copy that looks wrong. Owner decision: the source's spelling, grammar and debatable fitness claims stay exactly as they are.

## Series master
The approved slides of LW-CAR-0001 (`carousels/LW-CAR-0001/outputs/slide-01.png` … `slide-08.png`, warm-sand version). Match them for colors, Rubik type, the Lightweight wordmark (size and top-left position), illustration style, line weights and the phone ending. Take each slide's **layout** from the assigned reference, because different references are laid out differently.

## Reference images
Each task file lists the reference slide URLs in the **real** order. Use that order, not the order in `references/CAROUSELS.md`. The images are TikTok web-viewer screenshots. The slide is the tall off-white image on the left. Ignore all TikTok UI: the search bar "Знайти схожий контент", the arrows and dots at the bottom, and the dark right panel. The bottom few percent of a slide can be hidden behind the pager, so keep all labels fully visible in your version. Before generating, open the images and confirm you can see them. If you cannot, stop and tell the owner exactly which slide failed. Do not guess.

## Substitutions (approved palette, 2026-10-18)
- Everything bright green in the source → accent **#F26445**. That covers highlighted target muscles, accent words in headlines, "#N" numbers and number badges, short underline bars, dividers, arrows, "OR" badges and "Bonus Tip".
- **Background (owner decision 2026-10-19): no arch.** The big pale arch from the references and from our older slides is the competitor's signature shape, so it is dropped. When a template slide shows the arch, ignore it. Each task file names one of four backgrounds, and the whole carousel uses it. The texture sits behind everything (text, figures, phone):
  - `GRID`: background #F0F1EB with thin grid lines #E1E2DA, 2 px, every 54 px across the whole slide, like a training-log notebook.
  - `DOTS`: background #F0F1EB with small dots #D4D4CC, 6 px diameter, every 45 px.
  - `CLEAN`: plain #F0F1EB, nothing else.
  - `PLATES`: background #F0F1EB with three concentric rings in #EAE0D6 (stroke 26 / 22 / 18 px, radius 520 / 400 / 280 px) centred near the bottom-right corner (x 1010, y 1290), mostly off the canvas, like a weight plate.
  - **Every background is solid and opaque.** First fill the whole 1080 × 1350 canvas with the solid colour **#F0F1EB** (the same off-white as the GRID slides). Then draw the dots / grid lines / rings on top of it. Never leave the background transparent, and never draw a grey-and-white checkerboard (that is how transparency looks in editors). TikTok does not accept transparent images.
  - **Export check before saving:** every PNG must be flattened RGB with no alpha channel and no transparent pixels. If the image tool returns an image with transparency, put it on a solid #F0F1EB layer and flatten it before saving. This applies to the file in `outputs/`, to the ZIP and to anything you show the owner.
  - No progress bar or slide counter on any background.
  - Already generated carousels with the arch (LW-CAR-0001…0010, 0012, 0013) stay as they are. Do not repaint their backgrounds.
- Non-highlighted muscles → warm sand **#D9CBBE**, with darker shades of the same sand for shading. No green or sage tint anywhere on the figures. Skin and tendons light ivory (about #F5F0E5). Fine grey linework.
- **Design styles (owner decision 2026-10-19):** see `docs/DESIGN-STYLES.md`. Every task file names its style: `S1` (classic, sand anatomy figure, as LW-CAR-0001), `S2` (white minimal, as LW-CAR-0020: realistic **white / light-grey** mannequin, featureless smooth pelvis, fine grey shading, shorts #2A2A2A) or `S3` (dark, not defined yet). Never mix figure styles in one carousel. There is no logo file for dark backgrounds yet, so do not generate S3 until the owner supplies one.
- Text: dark **#2A2A2A**, grey body **#6B6B6B**, white **#FFFFFF** on badges.
- Font: **Rubik** for all text. Covers use the heaviest weight, titles bold, body regular. Rubik is wider than the sources' condensed cover font. Keep the same line breaks, scale to fit, and tell the owner if a layout cannot match. Never shorten text.
- The Harda logo goes small in the top-left of every slide, from the owner's wordmark file. Never draw or invent a logo.
- **Logo file (owner decision 2026-10-19, new brand name Harda):** the full logo (wordmark "Harda" + app icon) is `assets/logo/harda-logo-full.png` (transparent PNG). Place it top-left at x 48, y 19, **218 x 71 px** on a 1080 x 1350 slide. Insert the file as a layer; never redraw it. Paste it with its own transparency only: no background box or patch under it. Keep the top 110 px of every slide free of other text, pills and badges so nothing touches the logo. The old Lightweight logo file is retired: never use it on new slides.
- The brand name "Arrow" in slide text → "Harda", only where the task file says so.

## Product ending (phone slides)
- The phone shows a **real Harda app screenshot** the owner supplied. It is never generated, redrawn or imitated UI.
- Default screen: the same Progress / "Muscle balance" screenshot used in the approved LW-CAR-0001 slide 8, unless the task file or the owner gives another one.
- Keep the screenshot's original proportions and scale it evenly. The phone is a naturally tall real phone held by the sketch-style line-art hand, and it may run off the bottom edge. Never squash the screen to fit it all in (owner feedback on LW-CAR-0001).
- If you cannot insert the real screenshot cleanly, say so instead of faking it.
- **S2 phone ending asset (owner decision 2026-11-10).** For every S2 ending use one of the ready strips, never a generated or re-composited phone: `assets/phone/harda-phone-hand-muscle-map.png` (screen with the front/back muscle map) or `assets/phone/harda-phone-hand-muscle-balance.png` (Muscle balance radar). Alternate them between carousels (about half each). Each strip is 1080 x 610, a clean drawn phone with the real screenshot and status bar, held by a white hand, on #F0F1EB. Paste it 1:1 across the full width with its top edge at least 40 px below the last line of body text; it may run off the bottom edge. Do not paste the old `approved-phone-hand-strip.png` or `approved-phone-hand-foreground.png` any more: they have seams and a peach-tinted hand.
- **The phone never covers text (2026-10-23).** Place the hand and phone below the last line of body text with a clear gap of at least 40 px; never at a fixed height. Move the phone down (it may run off the bottom edge) or make the headline smaller, never drop text.

## Format and saving
- 1080 × 1350 px PNG per slide, `carousels/LW-CAR-XXXX/outputs/slide-01.png`, `slide-02.png` … in slide order.
- Text must be exactly the strings in copy.json: no extra words, no added punctuation (for example no period after a title that has none), no watermarks or signatures.
- Every line of text must be fully visible, never clipped by the phone, an illustration or the slide edge. If something does not fit, move or shrink the illustration or phone, never the text.
- Commit **one carousel = one commit**: all slides, prompts, `manifest.json`, `caption.txt`, ZIP. If a limit interrupts you, push what exists marked incomplete and record the next slide to generate.
- Manifest per slide: prompt, result file, attempts, errors, save status. Set `agent_visual_review` to `not_performed` and `user_review` to `pending`. Mark `approved` only after the owner says so.
- No automatic QA, OCR, reviewer passes or automatic regenerations. Redo a slide only when the owner asks, and only that slide.
- Slides marked BLOCKED in the task file wait for the owner. Generate everything else.


## Failure retries — owner directive 2026-10-30

For each failed image-generation slide, make up to TWO additional attempts (three attempts total per slide), without pausing for permission. Use a meaningful supported correction, such as opaque sports clothing and neutral instructional overlays after a safety rejection; do not bypass safeguards. Preserve each prompt, error and attempt. Never regenerate a successful slide automatically, and do not add visual QA, OCR or reviewer passes.

If both additional attempts fail, mark that slide failed_after_retries and the carousel incomplete, record the exact missing slide and blocker, then continue the remaining slides and subsequent assigned carousels/packages. Package, commit and push each carousel's actual results, including incomplete results. This directive overrides older batch/task wording that says to stop the whole batch on the first generation error. It does not authorize extra paid APIs, new unassigned batches or invented outputs.

## LW-CAR-0142 and later — owner directive 2026-12-26

Follow `carousels/RUN-RU.md`: figures only from the image tool with the `assets/s2-refs/` images attached, all text by `tools/s2_slides.py`, logo `assets/logo/harda-logo-full-v2.png`. Where this differs from the rules above, RUN-RU.md wins.
