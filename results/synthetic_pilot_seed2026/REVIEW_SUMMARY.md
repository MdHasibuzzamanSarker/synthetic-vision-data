# Synthetic pilot: initial quality review

Review date: November 29, 2026. Reviewer: **Codex (AI visual review)**. The user's partner has not reviewed or approved these decisions yet.

## Outcome

Reviewed 100 generated candidates. **68 accepted and 32 rejected** in this first pass. No images were deleted or relabeled. The original generated manifest and downloaded ZIP remain unchanged. Decisions are recorded in [quality_review.csv](quality_review.csv); [accepted_manifest.json](accepted_manifest.json) lists the accepted candidates with provenance checksums. Its image paths are relative to the documented image root.

| Class | Accepted | Rejected |
| --- | ---: | ---: |
| airplane | 4 | 6 |
| automobile | 9 | 1 |
| bird | 7 | 3 |
| cat | 10 | 0 |
| deer | 4 | 6 |
| dog | 7 | 3 |
| frog | 8 | 2 |
| horse | 8 | 2 |
| ship | 4 | 6 |
| truck | 7 | 3 |

## Review method

Inspected all ten contact sheets, showing each original as a thumbnail next to an enlarged view of its actual 32 x 32 training copy. Full-size originals were additionally inspected for borderline cases: `01_automobile_003`, `01_automobile_009`, `03_cat_008`, `04_deer_002`, `04_deer_007`, `05_dog_005`, `07_horse_009`, `08_ship_003`, `09_truck_003`, `09_truck_007`, and `09_truck_009`.

Accept when the intended class remains recognizable at training resolution and there is no severe artifact that makes its identity unreliable. Reject wrong or ambiguous class, absent target, severe distortion, or a target that becomes indistinct after resizing. A different viewpoint, minor imperfection, or multiple objects of the same class is not by itself grounds for rejection. These are subjective visual judgments; accepted candidates are not certified as anatomically perfect or guaranteed to improve training.

SHA-256 comparisons found no exact duplicate originals or 32 x 32 copies. Visual review found no obvious near duplicates that required rejection, but no exhaustive pairwise similarity or embedding analysis was performed. Neither validation/test images nor model performance scores were used for selection.

## What this means for training

The main failure is poor framing: many airplane, deer, and ship candidates put a small object in a large scene. Other failures include an empty road, an empty field, a person instead of a deer, and a van with an ambiguous truck label.

The accepted pool is **not class balanced** and is much smaller than the planned synthetic training sets. Do not treat it as the main experiment's final pool. A balanced subset would currently contain at most four accepted images per class (40 total); no such subset has been selected here. Both teammates should check the CSV, especially borderline rejections, before locking the selection rule.

For a subsequent generation pilot, consider prompts that keep the subject prominent in the frame and avoid distant landscape compositions. Record any prompt changes as a new generation configuration, then generate replacement candidates for weak classes. Keep this reviewed pool and its rejection record for the selection-strategy analysis.
