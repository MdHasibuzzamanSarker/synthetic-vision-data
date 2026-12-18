> Historical presentation material. The December 10 fixed-total amount sweep is recorded in `replacement_pool_v3/README.md`; pending-study statements below describe the earlier presentation stage.

# Presentation evidence and next experiments

Updated November 30, 2026. The latest completed experiment is the 15-epoch follow-up; historical pilot scores below remain separate.

## Latest completed result: 15 epochs, three seeds

All six runs finished. Mean best validation accuracy: **56.53% ± 0.60 percentage points real-only**, **56.53% ± 0.76 mixed** (sample SD). Paired changes: **−0.6, −0.9, +1.5 points**; mean **0.00**, sample SD **1.31**. This fixed addition of 100 synthetic images gave no average gain across three seeds. Scores use each run's best validation checkpoint; the official test set remains untouched. Final-epoch means were 55.27% and 53.73%, so identify which score is being shown.

See `synthetic_long15/RESULTS.md`, `artifact_verification.json`, per-seed logs and `figures/`. Use the updated `PRESENTATION_OUTLINE.md` for the talk. No further training is required to present this completed comparison honestly; the broader amount/selection study remains unfinished.

## What the project asks

Can synthetic images improve image classification, and how do the amount and selection of synthetic data affect the result? We started with CIFAR-10 classification to establish a manageable pipeline. Object detection and other datasets remain possible extensions, not completed work.

## What is completed

- Fixed real-data split: 5,000 training images (500/class), 1,000 validation images (100/class), seed 42, no overlap. The official test set has not been evaluated.
- Real-only pilot: small two-convolution CNN, Adam 0.001, batch size 64, three epochs, training seed 42.
- Synthetic generation: Stable Diffusion 1.5, pinned model revision, 512 x 512 originals, 32 x 32 training copies. Two batches of 100 attempts each; batch two uses larger/centered-subject prompts and new seeds.
- First-pass visual reviews: batch one 68 accepted/32 rejected; batch two 95 accepted/3 rejected/2 generator-filtered. This is a descriptive comparison, since both prompts and seeds changed.
- A frozen balanced selection of 100 synthetic images, ten/class, selected before training. All selected image hashes and the real-data split were verified in Colab.
- Paired training in the same T4 runtime, with identical initial model weights and independent optimizers.

## Historical single-seed, three-epoch pilot results

| Epoch | Real-only validation accuracy | Real + 100 synthetic validation accuracy |
| --- | ---: | ---: |
| 1 | 38.7% | 38.1% |
| 2 | 44.4% | 48.1% |
| 3 | 48.7% | 49.3% |

Both best checkpoints were epoch 3. The mixed arm correctly classified 493/1,000 validation images versus 487/1,000 for real-only: an observed **+0.6 percentage points**, or six additional correct predictions. This establishes that our mixed-data training pipeline runs; it does not establish a reliable general improvement.

Limitations: only one training seed, only three epochs, only 100 added synthetic images, and 237 versus 240 optimizer updates at equal epochs. Image review is complete; Hasib is the responsible project reviewer, with Codex review support. The second visual pass occurred after aggregate scores were known and flagged one selected truck for future exclusion, retaining 99 with 14 caution notes. The reported 49.3% still belongs to the original 100-image selection. It is not a score for a cleaned/replacement dataset. There has been no completed comparison of larger synthetic amounts or selection strategies.

## How to explain the code

The split script fixes which real images are used so later comparisons do not silently change the training/validation data. Generation notebooks produce candidates and save prompts, seeds, settings and checksums so we can trace each image. Review CSVs expose label/quality decisions instead of assuming every generated image is correct. The mixed-training notebook verifies a frozen selection and trains both arms with the same initial weights and settings so we can make a small controlled comparison.

## Historical pilot presentation flow (superseded by PRESENTATION_OUTLINE.md)

1. Question and motivation: synthetic data may be useful when real labeled images are limited.
2. Data and method: CIFAR-10 split, generator, resizing, review examples, model and matching settings.
3. Completed evidence: real-only versus mixed accuracy by epoch, and generated-image examples illustrating framing/label problems.
4. Interpretation: six additional correct predictions in this pilot, uncertainty and remaining confounds.
5. Next experiments: repeat training seeds, then compare larger amounts and equal-count selection strategies.

Avoid claiming object detection results, test-set accuracy, statistical significance, or a general synthetic-data benefit from this pilot.

## Next experiments (proposed)

The replacement and three-seed comparison are now completed. Next, generate a larger reviewed balanced pool for the proposed 1,250 / 2,500 / 5,000 additions, freeze the main recipe, and compare amounts and equal-count selection strategies from a common pool. Consider a matched-update control. Use the untouched official test set after model/protocol choices are fixed. Larger counts and selection-strategy comparisons have not run.

## Evidence locations

- `results/synthetic_smoke_seed42/real_only_metrics.json` and `mixed_metrics.json`: full settings and per-epoch logs.
- `results/synthetic_smoke_seed42/comparison.json`: paired result.
- `results/synthetic_smoke_seed42/selection_manifest.json`: frozen 100-image selection and provenance.
- `results/synthetic_smoke_seed42/artifact_verification.json`: downloaded ZIP identity and checks.
- `results/synthetic_smoke_seed42/hasib_review_pass.csv` and `.md`: completed second visual pass under Hasib’s project-review responsibility; review support recorded as Codex.
- `PROJECT_PLAN.md`: decisions, rationale and progress history.
- Downloaded result ZIP contains both checkpoints. Images and weights remain outside Git.

## Final speaker assignments

Per the team’s requested split, the first presenter covers project slides 1–7; Hasib presents slides 8–14. The additional slide 15 is Q&A for both presenters. Speaker labels and note headers were updated in the currently open Presentation 2. Both partners should prepare to answer questions about the whole project.
