# Evidence for the final project report

This index keeps the project stages separate. Use the original logs and frozen manifests when writing the final report; do not pool scores from different datasets or training protocols.

| Stage | Saved evidence | Purpose in the report |
| --- | --- | --- |
| Decisions and changes from the original plan | `../PROJECT_PLAN.md` | Explain why the project narrowed to CIFAR-10 classification, how generation/review changed, and why the final study uses replacement. |
| Initial real-only pilot | `real_only_pilot_seed42/metrics.json` | Establish the first runnable classifier. A single-seed pilot is not the final baseline. |
| Synthetic smoke test | `synthetic_smoke_seed42/` | Demonstrate pipeline integration; distinguish it from controlled evaluation. |
| Repeated additive comparison | `synthetic_repeat_v2/RESULTS.md`, `synthetic_repeat_v2/summary.json` | Preserve the earlier experiment adding synthetic images to real images. Its training budget differs from replacement. |
| Longer additive comparison | `synthetic_long15/RESULTS.md`, `synthetic_long15/summary.json` | Preserve the 15-epoch additive stage and its limitations. |
| Additional image review | `image_review_2026_12_02/README.md` | Explain why visual plausibility alone does not guarantee useful training data. |
| Fixed-total 100-image replacement pilot | `replacement_pilot100/RESULTS.md`, `replacement_pilot100/summary.json` | Report the earlier separately verified replacement pilot, including negative outcomes. |
| New pool generation and review | `synthetic_pool_v3/README.md`, `synthetic_pool_v3/full_integrity_summary.json`, `synthetic_pool_v3/quality_review.csv` | Document all attempts, filtering, per-image decisions, integrity checks, recovery and provenance. |
| Frozen new-pool selections | `amount_selection_v3/experiment_manifest.json` | Identify the exact nested 100/250/500 quality selections and independent random selection. |
| Final fixed-total amount sweep | `replacement_pool_v3/README.md`, `replacement_pool_v3/verification.json`, `amount_selection_v3/training_status.json` | All 12 runs completed and independently verified; retain the full primary and secondary outcomes. |
| Fixed-total evaluation protocol | `FIXED_TOTAL_PROTOCOL.md` | Explain fixed dataset size, epochs, seed pairing, metrics and evaluation limits. |

## Verification before reporting the final sweep

Require all 12 runs, 15 logged epochs and 1,185 optimizer updates each. Check matching initial-weight hashes within each seed, the frozen source/split/protocol hashes, and the exact real/synthetic counts. Recompute final and best checkpoint accuracies from confusion matrices, then recompute mean, sample SD and paired differences from the saved per-seed scores. Keep final-epoch accuracy primary; label best-checkpoint accuracy secondary. Error bars are sample SD across three seeds, not a confidence interval. Preserve results that decrease as well as those that improve. Official-test results must not be claimed unless separately evaluated.

Model checkpoints and image archives remain outside tracked Git results; small metrics, manifests, reviews and figures provide the report evidence. The current training status file is authoritative for whether the new sweep has actually started/completed.
