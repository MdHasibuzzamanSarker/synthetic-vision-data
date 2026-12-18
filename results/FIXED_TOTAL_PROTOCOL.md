> Current status, December 10, 2026: the full 0/100/250/500 replacement sweep is complete and independently verified. See `replacement_pool_v3/README.md` for scores, interpretation and limits. Earlier pending/pilot notes below are historical.

# Fixed-total synthetic replacement study

Status: first fixed-total 0/100 replacement pilot completed and verified December 2, 2026. Larger 250/500-image conditions remain untested. The older amount/selection training notebook remains additive and must not be used for this protocol.

## Required change and purpose

Keep real + synthetic = 5,000 training images. Increase synthetic count by replacing real images, while holding epochs and other training settings fixed. This tests whether synthetic examples can replace real examples at a fixed dataset size. It also removes the old unequal-update-count issue when all loader and optimizer settings match. It does not guarantee that any ratio will help.

## Proposed first sweep

| Condition | Real | Synthetic | Total | Synthetic share | Per-class real + synthetic |
| --- | ---: | ---: | ---: | ---: | --- |
| Real-only baseline | 5,000 | 0 | 5,000 | 0% | 500 + 0 |
| Replace 100 | 4,900 | 100 | 5,000 | 2% | 490 + 10 |
| Replace 250 | 4,750 | 250 | 5,000 | 5% | 475 + 25 |
| Replace 500 | 4,500 | 500 | 5,000 | 10% | 450 + 50 |

The user specified a fixed total and equal epochs. The user approved proceeding with these proposed counts and a fixed 15-epoch duration on December 2. A broader ratio range may be needed later. Do not silently change the chosen levels after observing validation scores.

## Controls before execution

- Preserve the canonical 5,000 allowed real training indices and separate 1,000 real validation indices. Real subsets may only shrink within the allowed training pool. Never move removed training images into validation.
- Freeze a seeded ordering independently within each real class; retain nested prefixes of 500/490/475/450 examples per class. Save all selected IDs, selection seed and hashes. Data-selection randomness is separate from training seeds.
- Freeze nested balanced synthetic selections of 100/250/500. A new reviewed pool is required for the larger counts. Preserve provenance if the new pool differs from the completed pilot.
- For random versus quality-filtered comparisons, match synthetic counts and reuse identical real subsets. Vary one factor at a time.
- Keep the two-convolution CNN, Adam 0.001, normalization 0.5, batch 64 and no augmentation fixed for the initial comparison. Use drop_last=False and one optimizer update per batch.
- Every 5,000-image arm has ceil(5,000/64) = 79 batches per epoch. At 15 epochs, that is 1,185 updates per run. Assert these counts rather than assuming them.
- Repeat training seeds 42/43/44. Each seed/condition starts from a fresh model and optimizer; initial weights match within a seed. Do not fine-tune one mixture into the next.
- Evaluate on the same real-only validation subset. Fix the recipe before final test evaluation.

## Records and analysis

Log exact real/synthetic counts, synthetic fraction, class counts, manifests and checksums, seed, epochs, optimizer steps, runtime versions/device/time, all epoch metrics, best checkpoint/epoch and confusion matrices. Report accuracy at the fixed final epoch as the primary duration-matched score. Retain best-checkpoint scores as explicitly labeled secondary results. Use the same checkpoint/evaluation rule for every condition.

| Synthetic count | Real count | Epochs | Seed | Updates | Final validation accuracy | Best validation accuracy | Best epoch | Difference from paired real-only baseline |
| ---: | ---: | ---: | ---: | ---: | --- | --- | --- | --- |
| 0 | 5,000 | fixed | each seed | matched | pending | pending | pending | baseline |
| 100 | 4,900 | same | each seed | matched | pending | pending | pending | pending |
| 250 | 4,750 | same | each seed | matched | pending | pending | pending | pending |
| 500 | 4,500 | same | each seed | matched | pending | pending | pending | pending |

Summarize all seed results with means, sample SD and paired differences. Plot synthetic share against real-validation accuracy. Error bars show sample SD, not confidence intervals. A replacement result concerns this fixed-budget tradeoff, not whether additional synthetic data improves a fixed real dataset. More seeds or real-split repetitions can strengthen later evidence.

## Historical boundary

Completed pilots used 5,000 real + 100 synthetic = 5,100 mixed images. Preserve those logs and conclusions. Do not relabel their results as a fixed-total experiment. The new 4,900-real-plus-100-synthetic scores are recorded separately in `replacement_pilot100/`; the earlier additive scores remain historical.

## Work remaining

Prepared `notebooks/cifar10_replacement.ipynb` implements dataset construction and saved metrics. Nine unit tests pass; notebook cells compile; local checks cover the actual reviewed ZIP, canonical split, deterministic nesting, balance, no validation leakage, source hashes and fixture-based result exports. The six-run 0/100 pilot has now completed on T4 and passed downloaded-result verification. Generate/review the larger pool before the 250/500 levels. Execute fresh paired runs and record every outcome, including decreases. The prior additive notebook must not be run as the replacement study.


## Run the available 100-image pilot

Upload ignored `data/cifar10_replacement_pilot_READY.ipynb` to Colab, select T4 GPU, and run all. It embeds the existing reviewed ZIP and downloads CIFAR-10 automatically. Train six fresh runs: 0/100 synthetic at each seed 42/43/44, always 5,000 total images and 15 epochs. Download the timestamped result ZIP before the runtime ends. Verify the six metric logs, final/best checkpoints and confusion matrices before adding results here.

The tracked full-sweep notebook deliberately requires the frozen larger-pool manifest hash. Generate/review the larger pool, package it using `scripts/build_synthetic_experiment.py`, and enter its hash before running all four ratios together. Do not merge the 100-image pilot scores with results from a different pool.

Colab launch status December 2: uploaded the self-contained pilot and requested Run all on T4. Allocation remained pending after a reload/retry; Manage sessions reported "Runtime disconnected — No active sessions." The notebook is saved and open, but no training cell has executed. This is a runtime connection blocker, not a completed experiment.


## First completed replacement result — December 2

The six fresh runs completed after the earlier allocation delay. Primary final-epoch means: 5,000 real 55.27% ± 1.10 points; 4,900 real + 100 synthetic 54.03% ± 1.26 points (sample SD across seeds). Paired mean change −1.23 points; differences −2.2/−2.5/+1.0 points for seeds 42/43/44. Every run has 5,000 training images, 15 epochs and 1,185 optimizer updates. Best-checkpoint secondary means are 56.53% versus 56.07%. These results do not demonstrate an average benefit from this 2% replacement and do not establish a general synthetic-data effect.

See `replacement_pilot100/INTERPRETATION.md`, `scores.csv`, `summary.json`, `verification.json` and figures. Official test data remain untouched. All conditions must run together again when the larger synthetic pool is frozen.
