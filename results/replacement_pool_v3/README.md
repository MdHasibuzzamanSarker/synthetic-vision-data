# Verified full fixed-total replacement sweep

Completed December 10, 2026. All 12 fresh models finished: four synthetic counts × seeds 42/43/44, each with 5,000 training images, 500 examples per class, 15 epochs and 1,185 Adam updates. Validation uses the same 1,000 real images, with no training overlap. The official test set was not evaluated.

## Primary result: fixed-final-epoch accuracy

| Real images | Synthetic images | Synthetic share | Mean accuracy ± sample SD | Mean paired change from real-only |
| ---: | ---: | ---: | ---: | ---: |
| 5,000 | 0 | 0% | 55.27% ± 1.10 points | 0.00 points |
| 4,900 | 100 | 2% | 54.67% ± 1.08 points | −0.60 points |
| 4,750 | 250 | 5% | 55.70% ± 1.31 points | +0.43 points |
| 4,500 | 500 | 10% | 54.53% ± 0.55 points | −0.73 points |

Replacing 250 real images with reviewed synthetic images produced a small final-epoch gain in all three paired seeds: +0.7, +0.3 and +0.3 percentage points. Increasing synthetic count did not steadily improve accuracy: 100 and 500 replacements lowered the mean. The highest mean among these tested amounts is 250; this is an exploratory observation on this validation split, not a generally optimal ratio.

Best-checkpoint accuracy is secondary and gives a different picture: real-only 56.53%, 100 replacements 55.83%, 250 replacements 56.10%, and 500 replacements 55.33%. Thus the small final-epoch improvement at 250 does not establish that synthetic replacement outperforms the best real-only checkpoint. Preserve both metrics; do not choose a metric after seeing which one favors synthetic data.

## Saved evidence

- `scores.csv`: all 12 per-seed results, elapsed training times and paired differences.
- `summary.json` and `RESULTS.md`: generated aggregates and tables.
- `seed_*/synthetic_*/metrics.json`: every epoch's loss/accuracy and update counts, environment, initialization hash and checkpoint metadata.
- `seed_*/synthetic_*/*confusion_matrix.json`: final and best-checkpoint real-validation counts and per-class accuracy.
- `protocol.json`, `cifar10_seed42.json`, `real_replacement_manifest.json`, `experiment_manifest.json`: exact frozen comparison, splits and selections.
- `figures/`: primary and secondary charts plus their reproduction script.
- `verification.json`: archive and member hashes plus verification outcomes.
- `verify_results.py`: read-only independent ZIP verification. Run `python3 results/replacement_pool_v3/verify_results.py /path/to/cifar10_replacement_500_20261210_050620.zip` from the repository.

Full export with 24 checkpoints: `~/Downloads/cifar10_replacement_500_20261210_050620.zip`, 48,986,399 bytes. Keep this archive; checkpoint weights are intentionally omitted from tracked small results. Use the exact byte count/hash in `verification.json` as authoritative if an archive is copied or renamed.

Archive SHA-256: `ee67ebbc31de75be973eeeb0a0eb5d91e2b32d88ee6c8e34ebec54d0d893f345`.
Source manifest SHA-256: `74c6548e7e7d88fcd085ba1fca055e8c44af5212d4dc01652cee65ebe2d1ee5e`.
Protocol SHA-256: `59c2eda70e7585ccd94101aebedff6ed47db8ea49a73d8312786eaf0b6bd091d`.

## Verification and limits

Verified ZIP CRC, all source/protocol/split hashes, 12 completed runs, 180 epoch records, equal image/update budgets, matching initial weights within each seed and distinct weights across seeds. Independently recomputed all 24 confusion-matrix accuracies, CSV values, means, sample SDs and paired differences. Using the MD5-verified official CIFAR archive, independently reconstructed the retained real subsets and verified per-class balance and zero validation overlap. Checkpoints were reloaded and evaluated inside Colab; local verification checked their archive presence/hashes and the resulting confusion matrices, without repeating a local Torch forward pass.

Three seeds, one real split, one selected synthetic pool and one small classifier limit generalization. Error bars show sample SD, not confidence intervals. Quality review is subjective and does not guarantee usefulness. The pool includes a separately regenerated truck class and a recorded Pillow-version difference. Near duplicates were not assessed. The independent random 500-image selection was packaged but not trained in this amount sweep; do not claim a quality-versus-random result. Earlier additive and 100-image replacement pilots remain separate experiments.

The training notebook is saved at https://colab.research.google.com/drive/1QdsQcTcdiRGJVxND6P-aCJ0kLmxUUlPe . Because a second session was blocked, its code was executed in a separate namespace inside the existing GPU session at https://colab.research.google.com/drive/1aZLP6XZTGObxJak7WZWrvW2jMs0HEiJC . Generation cells were not rerun. See `../EVIDENCE_INDEX.md` and `../../PROJECT_PLAN.md` for the project history.
