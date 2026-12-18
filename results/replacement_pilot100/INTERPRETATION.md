# Fixed-total 100-image replacement pilot

Completed in Colab and verified locally December 2, 2026. Runtime timestamps use UTC (run ID `20261203_024901`). The source ZIP, including the 12 checkpoints, remains in Downloads; this folder keeps the small metrics, manifests and figures.

## Main result

At a fixed 5,000-image training budget and 15 epochs, replacing 100 real images with the frozen 100 synthetic images reduced mean final-epoch real-validation accuracy from 55.27% to 54.03% (−1.23 percentage points). Across seeds 42/43/44 the paired differences were −2.2, −2.5 and +1.0 points. The effect did not have the same sign for every seed.

| Seed | 5,000 real: final | 4,900 real + 100 synthetic: final | Difference |
| ---: | ---: | ---: | ---: |
| 42 | 56.4% | 54.2% | −2.2 points |
| 43 | 55.2% | 52.7% | −2.5 points |
| 44 | 54.2% | 55.2% | +1.0 points |
| Mean ± sample SD | 55.27% ± 1.10 points | 54.03% ± 1.26 points | −1.23 ± 1.94 points |

Best-checkpoint accuracy is secondary: 56.53% ± 0.60 points for real-only and 56.07% ± 0.42 points for replacement (paired mean −0.47 points). Do not substitute these for the predeclared final-epoch comparison.

## What this supports

This particular 2% replacement did not improve average final accuracy under this recipe. It does not prove synthetic data is generally harmful, nor establish statistical significance or equivalence. Both arms received 1,185 optimizer updates, removing the prior unequal-update issue. Replacement necessarily reduces real-image exposure. Three seeds, one real split, a small previously reviewed pool and validation-based development limit generalization. The official test set remains untouched.

The 250/500 levels are untested. A new larger pool must be reviewed and frozen, and all four conditions rerun together. Its 100-image subset will differ from this pilot, so this pilot must not be stitched into that new sweep.

## Verification boundary

ZIP CRC, source/split/real-selection/protocol hashes, six complete histories, exact totals/update counts, within-seed initial-weight matching, final/best metric agreement with all 12 confusion matrices, CSV paired differences and independently recomputed means/sample SD passed. Checkpoints were reloaded and checked by the Colab code, as recorded in each metric log. Their payloads are present in the downloaded ZIP; PyTorch checkpoint execution was not repeated locally. See `verification.json`.
