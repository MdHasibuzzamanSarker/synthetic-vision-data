# Hasib’s review pass — December 2, 2026

Responsible project reviewer: Hasib. Visual inspection and audit recording for this pass: Codex, at the project owner's request.

## Scope and findings

Re-reviewed all 100 actual RGB 32 × 32 training images from `data/synthetic_repeat_v2.zip`, enlarged with nearest-neighbor interpolation to reveal the existing pixels without smoothing. Inspected six borderline originals: `v2_00_airplane_006`, `02_bird_009`, `06_frog_001`, `06_frog_009`, `v2_06_frog_005`, `09_truck_004`.

- 73 retain: class recognizable with no major issue flagged in this pass.
- 27 retain with caution: small or low-contrast subjects, tight crops, or unusual generated geometry. Specific reasons are recorded per image in `review.csv`.
- 0 definite wrong-class rejections identified in this pass. This does not establish perfect label accuracy, anatomy, realism, or usefulness for training.
- Exactly 10 selected images per class. ZIP CRC, all 100 recorded training-image SHA-256 values, RGB mode, and 32 × 32 dimensions passed. No duplicate training-file hashes were found; near-duplicate similarity was not measured.

The most concerning example for a stricter future quality filter is `02_bird_009`: its bird is recognizable in the original but very small in the actual training image. Airplanes and distant vehicles also lose useful shape information. A strict quality-filtered pool should exclude or replace such weak examples before its selection is frozen. A caution is not a strict quality-pass label.

## Dataset integrity and next step

This is a supplementary review, not a new selection. No pixels, frozen manifests, existing review decisions, training inputs, or historical results were changed. The replacement pilot continues to use the exact frozen 100-image selection; do not silently replace candidates after seeing results. This assessment is not blinded to the known historical aggregate results and is not an independent human review.

The selection-manifest SHA-256 remains `12d2aaf7fc64434a4199c4d9b8a482bb0f509260c485695a1b10985a687b8ba7`.

No new larger synthetic pool was found in the project data folder or matching synthetic Downloads files during this check. This review therefore does not approve 250 or 500 synthetic images. Generate the larger Stable Diffusion pool, review the actual 32-pixel copies with the same criteria, then freeze balanced nested selections before the full replacement sweep. Review contact sheets for this pass remain local in ignored `data/review_dec02/`.
