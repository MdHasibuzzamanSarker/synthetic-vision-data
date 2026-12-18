# Larger synthetic pool: preparation and run instructions

Current status, December 10, 2026: the larger pool is generated, fully reviewed and frozen, and all 12 fixed-total training runs are complete and independently verified. See `replacement_pool_v3/README.md` for the full results and limitations; the earlier 0/100 pilot remains separately recorded in `replacement_pilot100/`.

## Why these files exist

- `notebooks/generate_synthetic_pool.ipynb` generates up to 1,000 candidates (100 per class), keeping originals, 32-pixel copies, seeds, prompts, safety flags, effective generation batch sizes and file hashes. Extra candidates allow for rejection while targeting 50 accepted images per class. It downloads a ZIP after each class and a final small audit ZIP.
- `scripts/build_synthetic_experiment.py` converts a completed review into frozen balanced selections and a checked dataset ZIP. It refuses incomplete reviews or fewer than 50 quality-passing distinct images in any class. It never uses model scores to select images.
- `notebooks/cifar10_replacement.ipynb` loads the frozen larger-pool ZIP and trains the four fixed-total ratios below with three matched training seeds. `cifar10_amount_selection.ipynb` is the historical additive proposal.
- `tests/test_build_synthetic_experiment.py` checks deterministic selection, class balance, nesting, incomplete/insufficient review, and filtered/duplicate exclusion.

## Generation settings

Stable Diffusion 1.5 revision `451f4fe16113bff5a5d2269ed5ad43b0592e9a14`; 25 inference steps, guidance 7.5, 512-pixel RGB originals and LANCZOS 32-pixel copies. Compact v3 prompts request prominent subjects early; five subject/scene pairs × four views × five lighting conditions produce 100 attempts per class. The tokenizer checks for truncation. Seeds start at 10000, with a separate 10000-seed block per class, avoiding previous IDs/seeds.

Requested generation batch size is four. If CUDA memory is exhausted, halve the group and record the effective size on every record. Batch processing and new compact prompts define a new pool; do not call its pixels an exact reproduction of earlier single-image generation. Safety-filtered attempts have no training images. No paid generation API is used. Runtime/GPU availability may limit execution.

The user previously authorized installing the generation libraries and generating the larger pool. Use the pinned notebook recipe in the temporary Colab runtime. Do not claim the pool exists before generation and downloaded-file verification finish.

## Review and merge

For this completed pool, nine original class ZIPs were preserved and the missing truck class was regenerated separately after runtime expiry. The original master audit was not recovered. Class-specific manifests/configurations were retained and a combined audit was reconstructed explicitly; do not overwrite them by extracting class metadata to shared filenames. See `synthetic_pool_v3/full_integrity_summary.json` for hashes and recovery provenance. All 1,000 attempts were reviewed; 998 images were generated and 742 passed quality checks.

Copy the master review CSV into `results/synthetic_pool_v3/quality_review.csv` and record decisions there. Use `class_valid=yes` when the original visibly shows the intended class. Use `quality_pass=yes` only if that valid class remains useful and identifiable at 32 x 32 without severe identity-obscuring artifacts. Record reasons for failures. Both fields must be yes/no for every generated candidate; unreviewed fields stop selection. Responsible project reviewer: Hasib; review support/provenance follows `REVIEW_STATUS.md`. The completed earlier review does not automatically approve new candidates.

If any class has fewer than 50 quality-passing distinct images, generate and review additional candidates before freezing a new combined pool. Retain rejected attempts and original configurations. No comparison should silently reduce the target counts or use other classes to fill a shortfall.

## Freeze selections

```bash
python3 scripts/build_synthetic_experiment.py \
  --manifest data/synthetic_pool_v3/manifest.json \
  --review results/synthetic_pool_v3/quality_review.csv \
  --image-root data/synthetic_pool_v3 \
  --output-dir results/amount_selection_v3 \
  --zip-path data/synthetic_amount_selection_v3.zip
```

The helper removes exact duplicate training images in sorted image-ID order. Quality sampling uses a per-class shuffled order with seed 42; the 100/250/500-image sets are nested prefixes. The independent random strategy uses seed 43 and the same original-class-valid candidate pool, without requiring the 32-pixel quality pass. Both strategies therefore have label checks; this is not a deliberately wrong-label baseline.

## Current fixed-total training conditions

| Condition | Real images | Synthetic | Synthetic per class | Total | Updates over 15 epochs |
| --- | ---: | ---: | ---: | ---: | ---: |
| Real only | 5,000 | 0 | 0 | 5,000 | 1,185 |
| Quality 100 | 4,900 | 100 | 10 | 5,000 | 1,185 |
| Quality 250 | 4,750 | 250 | 25 | 5,000 | 1,185 |
| Quality 500 | 4,500 | 500 | 50 | 5,000 | 1,185 |

Use training seeds 42, 43, 44: 12 fresh runs. Preserve the canonical 1,000-image real validation split, two-convolution CNN, Adam 0.001, batch size 64, fixed normalization and no augmentation. Retain nested real subsets with selection seed 142. Within each training seed, initialize all conditions with identical weights and independent optimizers. The replacement notebook pins the completed pool's frozen manifest SHA-256 (`74c6548e7e7d88fcd085ba1fca055e8c44af5212d4dc01652cee65ebe2d1ee5e`); changing the source requires an explicitly frozen new experiment.

The packaging helper also exports a random-500 selection for a possible later count-matched selection comparison; the current replacement sweep uses quality selections only to vary synthetic amount. Do not run the historical additive amount notebook as this experiment. Primary scores use the fixed final epoch; best-checkpoint scores are secondary. Report every seed, paired differences, means/sample SD, exact counts and update budgets. Synthetic shares are 0%, 2%, 5% and 10% of the fixed total. The official test set stays untouched.

All four levels must be run together on the newly frozen pool. Do not combine this new pool's 250/500 scores with the completed older 100-image replacement pilot.

## Verification and completion status

All nine unit tests pass. The full export was independently checked for 12 completed runs, 180 epoch records, equal 5,000-image/1,185-update budgets, frozen hashes, paired initialization, 24 final/best confusion matrices and recomputed aggregates. Retained real indices were reconstructed from the verified official CIFAR archive, confirming balance and zero validation overlap. The official test set remains untouched.

Primary final-epoch means are 55.27% (0 synthetic), 54.67% (100), 55.70% (250), and 54.53% (500). The +0.43-point mean at 250 is small; secondary best-checkpoint means favor real-only. The independent random-500 selection remains untrained. See `replacement_pool_v3/README.md`, `replacement_pool_v3/verification.json`, and `EVIDENCE_INDEX.md` for evidence and project history.
