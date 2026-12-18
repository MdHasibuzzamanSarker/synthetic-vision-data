# Fixed-total replacement results

Primary metric: fixed-final-epoch real validation accuracy. Best-checkpoint scores are secondary.
15 epochs, 5,000 training images per condition, three seeds, 1,185 updates each. Official test set untouched.

| Real | Synthetic | Final accuracy mean ± SD | Best accuracy mean ± SD | Final paired difference |
| ---: | ---: | --- | --- | --- |
| 5000 | 0 | 55.27% ± 1.10 points | 56.53% ± 0.60 points | +0.00 points |
| 4900 | 100 | 54.67% ± 1.08 points | 55.83% ± 0.40 points | -0.60 points |
| 4750 | 250 | 55.70% ± 1.31 points | 56.10% ± 1.18 points | +0.43 points |
| 4500 | 500 | 54.53% ± 0.55 points | 55.33% ± 0.25 points | -0.73 points |

Source kind: reviewed_pool
Protocol SHA-256: 59c2eda70e7585ccd94101aebedff6ed47db8ea49a73d8312786eaf0b6bd091d
Do not combine these scores with older additive pilots or another synthetic selection.
Three seeds and one split/pool do not establish statistical equivalence or a general synthetic-data benefit.
