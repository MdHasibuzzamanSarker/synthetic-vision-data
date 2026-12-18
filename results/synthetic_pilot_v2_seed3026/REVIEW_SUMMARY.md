# Synthetic pilot v2: initial quality review

November 29, 2026. Reviewer: **Codex (AI visual review; human partner check pending)**.

## Outcome

100 attempts produced **98 saved candidates and 2 generator-filtered attempts**. Initial AI review accepted **95** and rejected **3** saved candidates. The original manifest, images, and downloaded ZIP remain unchanged. Per-image decisions are in `quality_review.csv`; accepted image records and provenance checksums are in `accepted_manifest.json`.

| Class | Accepted | Rejected | Filtered |
| --- | ---: | ---: | ---: |
| airplane | 10 | 0 | 0 |
| automobile | 10 | 0 | 0 |
| bird | 9 | 1 | 0 |
| cat | 10 | 0 | 0 |
| deer | 6 | 2 | 2 |
| dog | 10 | 0 | 0 |
| frog | 10 | 0 | 0 |
| horse | 10 | 0 | 0 |
| ship | 10 | 0 | 0 |
| truck | 10 | 0 | 0 |

## What changed and why

`notebooks/generate_synthetic_samples_v2.ipynb` requests a large centered subject, uses specific subject descriptions and two views, and discourages tiny/distant objects. This responds to poor framing in batch one. Seeds are 3026–3125, with separate image IDs and output directory `data/synthetic_pilot_v2_seed3026/`. Stable Diffusion 1.5 revision `451f4fe16113bff5a5d2269ed5ad43b0592e9a14`, 512-pixel originals, 25 steps, guidance 7.5, safety checker, and LANCZOS 32-pixel copies are retained. Configuration and prompts are recorded in `run_config.json` and `manifest.json`.

The checked local notebook's code cells were run as one appended runner in the existing Colab notebook after reconnecting a fresh T4 runtime and reinstalling the same libraries with user approval. The notebook's original batch-one cells were preserved.

## Review method and limits

Inspected all ten paired contact sheets, including enlarged actual 32 x 32 copies. Additionally opened full originals for airplane 000/004/006/007, bird 004, cat 007, deer 000/005/006/008, horse 005, and truck 008. Used the same batch-one rule: accept a recognizable intended class without severe identity-obscuring artifacts; reject an unclear/wrong class, absent target, severe distortion, or indistinct target after resizing. Minor imperfections and partial framing alone do not cause rejection.

Rejected bird 004 for insufficient detail at training resolution, deer 006 for its dark head blending into the tree, and deer 008 for an ambiguous antelope-like body and malformed antlers. Deer 002/009 were filtered by the generator and have no saved images. A generator filter flag is not an independent assessment of the prompt or of class quality.

Accepted candidates still contain flaws. Partners should particularly recheck airplane 004's unusual cropped wing, deer 000's facial artifacts, cat 007's framing, horse 005's picture frame, and truck 008's cropped cab. Horse 005 was retained because the horse remains recognizable; the frame is a possible domain shortcut to discuss before freezing the main selection rule. Do not silently add a new style rule to only one batch.

ZIP integrity, all 196 image hashes, RGB PNG format, 512/32 dimensions, 100 attempt records, and ten attempts per class passed. No exact image duplicates were found within this batch; visual review found no obvious duplicate requiring rejection. No exhaustive embedding or pairwise similarity analysis was performed. Neither validation/test images nor model performance informed selection.

## Comparison and next step

Batch one accepted 68/100 attempts; batch two accepted 95/100 attempts (95/98 saved candidates). This is a descriptive result from subjective AI review. Both prompts and seeds changed, so it does not isolate the effect of framing, establish a general acceptance rate, or show a training accuracy gain.

This batch is not class balanced. It could supply at most six accepted images per class (60 total) on its own; no subset has been selected. Combining the two reviewed pools would give 163 provisional accepts and at most ten per class (100 total), limited by deer. Human partner review remains pending. Agree on the final review rule, resolve borderline candidates across both batches, then select a balanced smoke-test pool or generate more candidates toward the planned larger experiments. The three-epoch real-only baseline remains the comparison reference; synthetic training has not run.

Downloaded archive: `~/Downloads/synthetic_pilot_v2_seed3026.zip` (44,376,793 bytes). Images remain outside Git under the ignored `data/` directory.
