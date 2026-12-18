> Historical presentation material. The December 10 fixed-total amount sweep is recorded in `replacement_pool_v3/README.md`; pending-study statements below describe the earlier presentation stage.

# Presentation outline: Can Fake Images Improve Real Models?

Updated November 30, 2026. Use numerical plots in `synthetic_long15/figures/`. Keep the older pilot results separate.

## Slide 1 — Question

Can adding generated images improve classification on real images? Our completed work is a CIFAR-10 pilot. Object detection and other datasets are potential extensions.

## Slide 2 — Controlled comparison

5,000 real training images versus the same 5,000 plus 100 synthetic images (ten per class). Same fixed 1,000 real validation images; zero train/validation overlap; official test set untouched. Same two-convolution CNN, Adam 0.001, batch 64, normalization 0.5, no augmentation. Fifteen epochs and seeds 42/43/44. Match initial weights within each seed and reset optimizers.

## Slide 3 — Generate and review

Stable Diffusion 1.5; preserve 512-pixel originals and resize training copies to 32 × 32. Log prompts, seeds, model revision and image hashes. Two 100-attempt batches; a balanced 100-image selection was frozen before this experiment. One distant truck had been replaced before the repeated experiments. Responsible project reviewer: Hasib; support/provenance is recorded in `REVIEW_STATUS.md`. Show examples from ignored `data/presentation_figures/long15_review_examples.png`.

## Slide 4 — Why repeat and train longer?

The original single-seed, three-epoch pilot showed +0.6 points with an older selection. The revised three-seed, three-epoch experiment averaged 49.13% real-only versus 47.80% mixed. We extended training to 15 epochs because short runs could miss later learning. Preserve all earlier results; do not pool training durations or selections.

## Slide 5 — Latest completed result

Show `synthetic_long15/figures/accuracy_by_condition.png`.

| Seed | Real only | Real + 100 synthetic | Difference |
| --- | ---: | ---: | ---: |
| 42 | 56.6% | 56.0% | −0.6 points |
| 43 | 57.1% | 56.2% | −0.9 points |
| 44 | 55.9% | 57.4% | +1.5 points |
| Mean ± sample SD | 56.53% ± 0.60 | 56.53% ± 0.76 | 0.00 points mean |

Speaking point: “Both conditions improved with longer training, but adding these 100 synthetic images gave no average best-validation improvement across three seeds.” Scores are each run's best checkpoint, not final test results. Error bars show sample SD.

## Slide 6 — Variation and errors

Show `paired_seed_results.png` and `learning_curves.png`; optionally `validation_confusion.png`. Mixed training helped one seed and hurt two. Best epochs: real-only 11/11/14; mixed 10/11/12. Final-epoch mean validation accuracies were 55.27% and 53.73%; falling performance after the best epoch and increasing validation loss indicate overfitting. More epochs alone are not a guaranteed remedy.

## Slide 7 — What we can and cannot conclude

This particular 100-image addition had no observed average gain. Three seeds do not establish equivalence, statistical significance, or a general conclusion about synthetic images. One synthetic pool, one model and one real-data split. Validation was used for checkpoint selection, so these are not unbiased final test estimates. Equal epochs give 1,185 versus 1,200 updates. Larger amounts and selection strategies have not been compared.

## Slide 8 — Takeaway and remaining work

We built and verified a reproducible generation/review/training pipeline and completed paired experiments. Our results show why one small positive pilot is insufficient. Next research: larger balanced reviewed pools, synthetic-count and equal-count strategy comparisons, and matched-update controls. Evaluate the untouched test set after the protocol is fixed. Present these as future work, not completed findings.

## Questions

- Why CIFAR-10? A manageable classification starting point with ten classes and small inputs.
- Did synthetic data help? One seed improved; two declined; the average best-validation change was zero in the 15-epoch follow-up.
- Is the project complete? The pilot comparison is complete; the broader amount/strategy study is unfinished.
- Should we keep training tonight? We have enough evidence for this presentation. Focus on explaining controls, results and limitations.

Evidence: `synthetic_long15/RESULTS.md`, summary, per-run metrics, frozen manifests, confusion matrices and `artifact_verification.json`. Weights remain in the downloaded ZIP outside Git.
