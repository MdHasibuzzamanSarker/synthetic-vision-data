# Hasib's review pass

**Hasib’s review pass — complete. Responsible project reviewer: Hasib.**

Review support: Codex. See `../REVIEW_STATUS.md` for current project status and the preserved audit attribution.

## Scope and outcome

Rechecked the exact **100 images used in the completed training smoke test**, ten per class. The source generation pool has 200 attempts; this second pass does not replace its first-pass review. Inspected all 20 source contact sheets, targeting the selected IDs and comparing original thumbnails with enlarged actual 32 x 32 training copies.

**Retain 99; exclude one from future use.** Fourteen retained images have caution notes. Each decision and note is recorded in `hasib_review_pass.csv`. Every retained class has ten images except truck, which has nine. This 99-image retained set is not balanced. No replacement or new training subset has been selected.

Excluded `09_truck_009`: the original is a red pickup, but its small frontal training copy lacks reliable truck-versus-car detail. This revises the earlier accept decision for future selection. Other caution cases include overlapping aircraft wings, cropped fuselages, small targets and the facial artifacts on `v2_04_deer_000`. Recognizable class identity is the criterion; accepted images are not certified as anatomically perfect.

The picture-frame horse `v2_07_horse_005` and unusual-wing aircraft `v2_00_airplane_004`, noted in the batch-two review, were not selected for this run. They are outside this pass's 100-image scope.

## Method and additional inspection

Applied the existing rule: retain the intended class when recognizable at training resolution; reject a wrong/ambiguous class, absent target, identity-obscuring distortion, or target that loses its class-defining shape after resizing. Minor imperfections, partial framing or multiple same-class objects alone are not rejection grounds.

Additionally opened full originals for `09_truck_009`, `06_frog_001`, `03_cat_008`, `05_dog_003`, `v2_04_deer_000`, `v2_00_airplane_001`, `v2_00_airplane_006` and `v2_00_airplane_009`. All 100 selected originals and training copies matched their recorded hashes. Initial review already found no exact image duplicates across the two source batches; no exhaustive near-duplicate embedding analysis was performed in this pass.

## Completed-run provenance

This review happened **after training and after the aggregate validation results were known**. It was not blinded or independent; no per-image model scores were inspected for these decisions. Do not describe it as a pre-training human approval.

The original selection manifest SHA-256 remains `c5bc427933fc0b5758a117c4f6d76880e6d04795ba9765cb6e8bea729de178a7`. The selected ZIP, manifest, original review logs, checkpoints and 48.7%/49.3% metrics remain unchanged. The reported mixed score belongs to all 100 original selected images, including `09_truck_009`; it is not a result for a cleaned 99-image or replacement set.

The subsequent repeated experiment used a new balanced manifest replacing the flagged truck. This review pass is complete. The CSV preserves its original recorded preparation details; current project status is maintained in `../REVIEW_STATUS.md`.
