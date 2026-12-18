# Can Fake Images Improve Real Models?

A computer vision study of synthetic training data for CIFAR-10 classification. Stable Diffusion generates class-conditioned images, reviewed selections enter training, and classifiers are evaluated on held-out real images.

The completed experiment tests whether synthetic images can replace real training examples while keeping the dataset size and training budget fixed.

## Experiment setup

| Component | Configuration |
| --- | --- |
| Dataset | CIFAR-10, ten classes, 32 × 32 RGB images |
| Training size | 5,000 images, 500 per class |
| Validation size | 1,000 real images, 100 per class |
| Real-data split | Fixed training/validation indices, split seed 42 |
| Classifier | Two convolution layers with 32/64 channels, max pooling, and a 128-unit hidden layer |
| Initialization | Fresh random weights, paired within each training seed |
| Framework | PyTorch and Torchvision |
| Training | Adam, learning rate 0.001, batch size 64, 15 epochs |
| Training seeds | 42, 43, 44 |
| Update budget | 79 updates per epoch, 1,185 per run |
| Synthetic images | Stable Diffusion 1.5, reviewed at original and training resolution |
| Primary metric | Real-validation accuracy at the final epoch |
| Secondary metric | Best-checkpoint real-validation accuracy |

The four conditions contain 0, 100, 250, or 500 synthetic images. Each condition totals 5,000 training images. Real and synthetic subsets remain balanced by class, and validation images are excluded from every training subset.

## Completed replacement results

All 12 runs completed across four conditions and three seeds. Values below are means ± sample standard deviation across seeds.

| Real images | Synthetic images | Synthetic share | Final validation accuracy | Paired change from real-only |
| ---: | ---: | ---: | ---: | ---: |
| 5,000 | 0 | 0% | 55.27% ± 1.10 | 0.00 percentage points |
| 4,900 | 100 | 2% | 54.67% ± 1.08 | −0.60 percentage points |
| 4,750 | 250 | 5% | 55.70% ± 1.31 | +0.43 percentage points |
| 4,500 | 500 | 10% | 54.53% ± 0.55 | −0.73 percentage points |

Replacing 250 images gave the highest mean final-epoch accuracy among these tested amounts. Its paired gains were +0.7, +0.3, and +0.3 percentage points. The 100- and 500-image conditions reduced the mean final-epoch score.

Best-checkpoint mean accuracies were 56.53%, 55.83%, 56.10%, and 55.33% for 0, 100, 250, and 500 replacements respectively. The real-only condition therefore had the highest mean best-checkpoint accuracy.

These findings concern one real-data split, one reviewed synthetic pool, three training seeds, and this classifier. All reported scores use real validation data. Official test accuracy has not been measured. The random-versus-quality selection comparison has not been trained in this sweep.

![Final validation accuracy across synthetic replacement amounts](results/replacement_pool_v3/figures/final_accuracy_by_synthetic_share.png)

Per-seed scores, histories, confusion matrices, frozen manifests, and verification records are available in the [completed results](results/replacement_pool_v3/README.md). The [evidence index](results/EVIDENCE_INDEX.md) links earlier experiments and their recorded outcomes.

## Run in Google Colab

1. Open [the replacement notebook in Colab](https://colab.research.google.com/github/MdHasibuzzamanSarker/synthetic-vision-data/blob/main/notebooks/cifar10_replacement.ipynb).
2. Select a GPU runtime. The recorded runs used a Tesla T4.
3. Obtain the reviewed image archive `synthetic_amount_selection_v3.zip`.
4. Run the notebook cells in order and upload the archive when prompted.
5. Download the exported result ZIP before the runtime ends.

The notebook verifies the frozen synthetic manifest and the canonical real-data split before training. The expected synthetic manifest SHA-256 is:

```text
74c6548e7e7d88fcd085ba1fca055e8c44af5212d4dc01652cee65ebe2d1ee5e
```

Image archives and model checkpoints are stored separately from the tracked repository. Reproducing the completed scores requires the exact reviewed archive. New generations create a new experimental pool and should receive their own manifests and run records.

## Local setup and checks

Clone the repository and create a Python environment:

```bash
git clone https://github.com/MdHasibuzzamanSarker/synthetic-vision-data.git
cd synthetic-vision-data
python -m venv .venv
```

Activate the environment using the command for your shell:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# Linux or macOS
source .venv/bin/activate
```

Install the classification and analysis packages:

```bash
python -m pip install torch torchvision numpy pillow matplotlib
python -m unittest discover -s tests -v
```

The three test modules cover synthetic selection, CIFAR label extraction, and fixed-total replacement splits. Generation notebooks include their additional Diffusers setup. Runtime package versions and device details are recorded in experiment metrics.

## Recreate splits and synthetic selections

Create the canonical real split from the trusted official CIFAR-10 Python training batches:

```bash
python scripts/make_cifar10_split.py --cifar-dir /path/to/cifar-10-batches-py --output splits/regenerated.json
```

The canonical split is stored in [splits/cifar10_seed42.json](splits/cifar10_seed42.json). Its SHA-256 is:

```text
247d5c65e4d427008038e79862f23f8f183a8f600033b4ddba056abd1ccc5b54
```

To build selections from a new generated pool, supply the pool manifest, completed review CSV, and image directory:

```bash
python scripts/build_synthetic_experiment.py --manifest /path/to/manifest.json --review /path/to/review.csv --image-root /path/to/images --output-dir /path/to/selected_pool --zip-path /path/to/selected_pool.zip
```

The script checks image integrity and builds balanced selections. Its CLI options are listed by `python scripts/build_synthetic_experiment.py --help`. The replacement-subset logic is implemented in `scripts/make_replacement_split.py`.

## Notebooks

| Notebook | Purpose |
| --- | --- |
| [cifar10_baseline.ipynb](notebooks/cifar10_baseline.ipynb) | Three-epoch real-only pipeline pilot |
| [generate_synthetic_samples.ipynb](notebooks/generate_synthetic_samples.ipynb) | Initial synthetic generation |
| [generate_synthetic_samples_v2.ipynb](notebooks/generate_synthetic_samples_v2.ipynb) | Second generation batch |
| [generate_synthetic_pool.ipynb](notebooks/generate_synthetic_pool.ipynb) | Larger candidate-pool generation |
| [cifar10_synthetic_smoke.ipynb](notebooks/cifar10_synthetic_smoke.ipynb) | Initial real-plus-synthetic comparison |
| [cifar10_synthetic_repeat.ipynb](notebooks/cifar10_synthetic_repeat.ipynb) | Repeated additive comparison |
| [cifar10_long_training.ipynb](notebooks/cifar10_long_training.ipynb) | Fifteen-epoch additive comparison |
| [cifar10_amount_selection.ipynb](notebooks/cifar10_amount_selection.ipynb) | Additive amount/selection workflow |
| [cifar10_replacement.ipynb](notebooks/cifar10_replacement.ipynb) | Fixed-total replacement sweep |

## Repository layout

```text
notebooks/       Generation and training notebooks
scripts/         Split, selection, and dataset-packaging utilities
splits/          Canonical real-data split
tests/           Dataset and selection checks
results/         Metrics, reviews, frozen manifests, figures, and verification
PROJECT_PLAN.md  Project decisions and experiment history
```

The [fixed-total protocol](results/FIXED_TOTAL_PROTOCOL.md) describes the controls and metric choices. Earlier additive and replacement pilots retain their own result folders.

## Verify exported results

Given the completed replacement result archive, run:

```bash
python results/replacement_pool_v3/verify_results.py /path/to/cifar10_replacement_500_20261210_050620.zip
```

The verifier checks recorded hashes, run counts, training budgets, confusion matrices, and summary statistics. Archive details and validation outcomes are recorded in [verification.json](results/replacement_pool_v3/verification.json).

## Dataset and model references

- [CIFAR-10 dataset](https://www.cs.toronto.edu/~kriz/cifar.html)
- [Stable Diffusion 1.5 model card](https://huggingface.co/stable-diffusion-v1-5/stable-diffusion-v1-5)
- [PyTorch](https://pytorch.org/)
