# New Formats recovery checkpoint

Recovery completed on 2026-12-27: **LW-CAR-0219 is packed and verified 20/20**, with numbered JPGs, caption, valid CRCs, 1080×1350 RGB images and no missing slides. The run now has 14 complete manifests, 160 slides, 135 figure slots and all 28 required mini maps. [Finished set](../outputs/) · [Phone ZIP](../LW-CAR-0219-phone.zip) · [Structural verification](verification.json).

The eight saved outputs on inaccessible runtimes (slides **1, 3, 4, 6, 7, 10, 11, 12**) could not be recovered from the branch or authorized Library and were honestly **recreated**, using each exact full prompt and exact pair of references. Slides 15, 16, 18 and 19 were generated for the first time. Every saved result, manifest and log was checkpointed promptly with non-force expected-parent updates. All seven scripted slides and the first 13 carousels are unchanged; slide 14 uses the exact original committed raw PNG, without regeneration. No posting occurred. Visual review remains `not_performed`; owner review is pending.

## Historical checkpoint (retained for provenance)

The first 13 carousels are pushed and complete: 140 slides, 122 generated figures and 13 phone ZIPs. All 28 required mini maps are present; the pre-existing lower map was preserved. No posting has occurred.

## Verified remote deliverables

Each manifest reports `complete_pending_owner_review` and no missing slides. All 13 ZIPs were read back from GitHub and checked for expected slide names plus caption, CRCs, 1080×1350 JPEG dimensions, and three colour channels. Detailed blob SHAs and results are in [state.json](state.json).

| Carousel | Slides | Outputs | Download |
|---|---:|---|---|
| LW-CAR-0206 | 9 | [outputs](../../LW-CAR-0206/outputs/) | [phone ZIP](../../LW-CAR-0206/LW-CAR-0206-phone.zip) |
| LW-CAR-0207 | 9 | [outputs](../../LW-CAR-0207/outputs/) | [phone ZIP](../../LW-CAR-0207/LW-CAR-0207-phone.zip) |
| LW-CAR-0218 | 20 | [outputs](../../LW-CAR-0218/outputs/) | [phone ZIP](../../LW-CAR-0218/LW-CAR-0218-phone.zip) |
| LW-CAR-0208 | 9 | [outputs](../../LW-CAR-0208/outputs/) | [phone ZIP](../../LW-CAR-0208/LW-CAR-0208-phone.zip) |
| LW-CAR-0213 | 8 | [outputs](../../LW-CAR-0213/outputs/) | [phone ZIP](../../LW-CAR-0213/LW-CAR-0213-phone.zip) |
| LW-CAR-0214 | 10 | [outputs](../../LW-CAR-0214/outputs/) | [phone ZIP](../../LW-CAR-0214/LW-CAR-0214-phone.zip) |
| LW-CAR-0209 | 10 | [outputs](../../LW-CAR-0209/outputs/) | [phone ZIP](../../LW-CAR-0209/LW-CAR-0209-phone.zip) |
| LW-CAR-0210 | 10 | [outputs](../../LW-CAR-0210/outputs/) | [phone ZIP](../../LW-CAR-0210/LW-CAR-0210-phone.zip) |
| LW-CAR-0217 | 9 | [outputs](../../LW-CAR-0217/outputs/) | [phone ZIP](../../LW-CAR-0217/LW-CAR-0217-phone.zip) |
| LW-CAR-0211 | 16 | [outputs](../../LW-CAR-0211/outputs/) | [phone ZIP](../../LW-CAR-0211/LW-CAR-0211-phone.zip) |
| LW-CAR-0212 | 10 | [outputs](../../LW-CAR-0212/outputs/) | [phone ZIP](../../LW-CAR-0212/LW-CAR-0212-phone.zip) |
| LW-CAR-0215 | 10 | [outputs](../../LW-CAR-0215/outputs/) | [phone ZIP](../../LW-CAR-0215/LW-CAR-0215-phone.zip) |
| LW-CAR-0216 | 10 | [outputs](../../LW-CAR-0216/outputs/) | [phone ZIP](../../LW-CAR-0216/LW-CAR-0216-phone.zip) |

## Original disconnect state (historical)

The original environment `88754d6cc410819183558440d265416a` disconnected while generating 0219 slide 14. Its checkout is `/workspace/new-formats-run`. Environment status reports running/offline, and attachment by its exact ID returned not_found. The available Dot computer is a different workspace and does not contain this checkout. No completed figure was regenerated after this disconnect.

0219 has seven scripted slides pushed. In the original checkout, slides 1, 3, 4, 6, 7, 10, 11 and 12 were successfully rendered and saved, with manifest and generation-log updates, but not yet committed. These eight outputs and their exact raw paths are listed in [state.json](state.json). Preserve them.

Slide 14 returned successfully. Its data URL was retained in memory and uploaded as exact PNG bytes to [slide-14-raw.png](slide-14-raw.png), blob `bc8f1fa0f6ec40239d01a68ef6ee771e3b95193d`. It needs placement, not another generation. Its full original prompt and both reference paths are preserved in state.json.

Only slides 15, 16, 18 and 19 remain ungenerated. The final 0219 phone ZIP has not been built.

## Original recovery plan (superseded by completion above)

1. Inspect and commit the eight already-saved 0219 outputs, manifest and generation log from the original checkout before pulling. Pull/rebase the latest branch; retain the recovery directory from this checkpoint.
2. Place the recovered slide 14 raw PNG with the repository renderer. The existing helper may be used: `python3 /workspace/new-formats-carousel-helper.py save LW-CAR-0219 14 none /workspace/new-formats-run/carousels/LW-CAR-0219/recovery/slide-14-raw.png`.
3. Generate only slides 15, 16, 18 and 19 using their exact full prompt files with both references attached, then place each via `tools/s2_slides.py`.
4. Pack 0219, confirm 20 of 20 and no missing slides, then commit, pull/rebase and non-force push.
5. Verify the fourteenth ZIP and 160-slide/135-figure totals. The 28 mini maps require no additional generation.

The first disconnect caused one unsaved 0211 cover result; after checking that no file existed, a retry succeeded and the full carousel was packed and pushed. This is recorded in its generation log. There are no unresolved three-attempt generation failures among the thirteen completed carousels.

Visual review remains `not_performed`, with owner review pending, in accordance with the run instructions. Structural checks do not verify anatomy, exercise technique, composition or visual quality.
