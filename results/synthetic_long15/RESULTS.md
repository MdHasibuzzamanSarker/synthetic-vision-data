# Fifteen-epoch paired CIFAR-10 results

Verified November 30, 2026 from `cifar10_synthetic_long15.zip`. All six runs completed 15 epochs on a Tesla T4. Scores below are the best validation checkpoint within each run, not official test accuracy.

| Seed | Real only | Real + 100 synthetic | Paired difference |
| --- | ---: | ---: | ---: |
| 42 | 56.6% | 56.0% | -0.6 percentage points |
| 43 | 57.1% | 56.2% | -0.9 percentage points |
| 44 | 55.9% | 57.4% | +1.5 percentage points |
| Mean ± sample SD | 56.53% ± 0.60 | 56.53% ± 0.76 | 0.00 points mean; SD 1.31 |

## What this means

Adding this fixed pool of 100 synthetic images produced no average best-validation gain across three seeds. It helped one seed and hurt two. This supports a limited conclusion about this dataset, selection and training setup; it does not show that synthetic data never helps. Do not claim statistical equivalence or significance from three seeds.

Longer training raised both conditions above the earlier three-epoch scores. The 15-epoch runs are a separate follow-up, not additional seeds to pool with the earlier experiment. The same split, synthetic selection and recorded software/backend were used. Final-epoch mean validation accuracy was 55.27% real-only and 53.73% mixed, below the mean best-checkpoint scores. Best epochs were 11/11/14 real-only and 10/11/12 mixed. Training continued improving on the training data while validation loss increased, consistent with overfitting; simply adding epochs is not an established solution.

## Controls and limits

5,000 balanced real training images; the mixed arm adds ten synthetic images per class. A fixed 1,000-image real validation set has no training overlap. Within each seed, initial weights match; seeds 42/43/44 have distinct initial weights. Same two-convolution CNN, Adam 0.001, batch 64, fixed channel normalization 0.5 and no augmentation. Equal epochs entail 1,185 versus 1,200 optimizer updates. The official test set remains untouched. Amount and selection-strategy sweeps remain unfinished. Responsible project reviewer: Hasib; attribution details remain in `../REVIEW_STATUS.md`.

## Evidence and checks

`artifact_verification.json` records archive/file hashes and checks: ZIP CRC, 15 complete epochs for all six runs, split and selection hashes, weight initialization pairing, update counts, best/final history consistency, checkpoint presence, confusion-matrix totals and recomputed summary statistics. Each runtime metric reports checkpoint reload verification; the local audit independently cross-checks the exported counts/logs but does not reload models. The original ZIP retains all six weights outside Git. Numerical figures are in `figures/`; generated-image examples remain outside Git.

The six recorded training durations total 173.98 seconds (about 2 minutes 54 seconds), excluding setup, downloads and figure export. The earlier 15–40 minute estimate was conservative; these small CNN runs were much faster.

Use `accuracy_by_condition.png`, `paired_seed_results.png`, `learning_curves.png` and `validation_confusion.png` in slides. Error bars represent sample standard deviation, not confidence intervals.
