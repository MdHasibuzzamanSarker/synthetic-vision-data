# Revised synthetic pilot: three training seeds

Completed November 29, 2026 on a Colab Tesla T4. This is an exploratory CIFAR-10 classification experiment with a fixed real-data split and one revised synthetic selection.

## Result

| Training seed | Real-only validation accuracy | Real + 100 synthetic | Difference (percentage points) |
| --- | ---: | ---: | ---: |
| 42 | 48.7% | 49.1% | +0.4 |
| 43 | 49.9% | 47.1% | -2.8 |
| 44 | 48.8% | 47.2% | -1.6 |
| Mean | 49.13% | 47.80% | -1.33 |
| Sample SD | 0.67 points | 1.13 points | 1.62 points |

Each number is the best real-validation accuracy within three epochs; all six best checkpoints occurred at epoch 3. The added synthetic images helped in one seed and hurt in two. **The initial small gain did not hold consistently across these seeds.** The mixed condition was lower on average for this specific recipe and selection. This is not a general finding that synthetic data always hurts.

The earlier single-seed run (48.7% versus 49.3%) used a different 100-image manifest, so it is recorded separately and is not pooled into these means. The revised seed-42 mixed score is 49.1%, not 49.3%.

## What changed and why

Preserved 99 original selected records. Replaced distant frontal `09_truck_009` with previously unused `v2_09_truck_001`, whose pickup shape remains recognizable at 32 x 32. Codex inspected the replacement original and enlarged training copy before these runs. Current review status is complete, with Hasib as responsible project reviewer; see `../REVIEW_STATUS.md` for supporting attribution. The revised manifest was frozen before execution: SHA-256 `12d2aaf7fc64434a4199c4d9b8a482bb0f509260c485695a1b10985a687b8ba7`. It still has ten synthetic images per class.

Within each seed, both arms start from matching model-weight hashes, use independent Adam optimizers, the same 5,000 real training images, the same 1,000 real validation images, identical CNN/preprocessing, learning rate 0.001, batch size 64, and three epochs. Initialization hashes differ between seeds 42, 43 and 44. The mixed arm has 5,100 images and 240 optimizer updates versus 5,000 and 237 for real-only. This is 100 added synthetic images, not the proposed main-study 1,250 / 2,500 / 5,000 additions. No official test-set evaluation took place.

## Verification and artifacts

The downloaded `~/Downloads/cifar10_synthetic_repeat_v2.zip` passed ZIP integrity checks. The split and revised selection exactly match repository manifests. Six metric logs, six checkpoint files, three epochs per arm, counts, paired initial weights, distinct seed initializations and all aggregate means/sample SDs were checked. Checkpoints are present but have not been independently loaded or evaluated here. `artifact_verification.json` records the archive hash and checks.

Colab disconnected before execution, requiring a fresh runtime. A slow dataset download was interrupted before training. A temporary standard-library helper downloaded eight byte ranges from the canonical Toronto URL, validated ranges/lengths, and checked full archive MD5 `c58f30108f718f92721af3b95e74349a` before Torchvision loaded the dataset. See `download_audit.json`. This changed transfer speed, not the data or training recipe. No generation-library reinstall was needed.

`summary.json`, `paired_scores.csv` and `seed_*/.../metrics.json` contain the actual results. `figures/` contains presentation-ready numerical PNG/SVG plots and `make_figures.py`, which regenerates them from the saved logs using Matplotlib/NumPy. The generation and example images remain outside Git. The image-review example panel is at `data/presentation_figures/review_examples.png` and inside the downloaded ZIP.

## Limits and next experiment

Three seeds estimate training variation for one fixed generated-image pool. They do not measure variability across different pools, establish statistical significance, or isolate synthetic-image content from the extra optimizer updates/shuffle changes. Image review is by the same assistant, and three epochs are a short pilot. Candidate generation and selection-strategy comparisons are still incomplete.

Next, generate a larger reviewed class-balanced pool, freeze a longer training recipe and budget, and compare added amounts plus equal-count selection strategies. Preserve these negative/mixed outcomes in the presentation. Keep the official test set untouched until model and protocol choices are fixed.
