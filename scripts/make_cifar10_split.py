"""Create a reproducible, class-balanced CIFAR-10 train/validation split.

Usage:
    python3 scripts/make_cifar10_split.py \
        --cifar-dir /path/to/cifar-10-batches-py \
        --output splits/cifar10_seed42.json

The output indices refer to the official CIFAR-10 *training* batches in
data_batch_1 through data_batch_5 order. The official test set is untouched.
Only load pickle files from a trusted CIFAR-10 download.
"""

import argparse
import json
import pickletools
import random
from pathlib import Path


NUM_CLASSES = 10


def load_training_labels(cifar_dir: Path) -> list[int]:
    """Read labels without unpickling the NumPy image array in each batch."""
    labels = []
    for batch_number in range(1, 6):
        batch_path = cifar_dir / f"data_batch_{batch_number}"
        batch_labels = []
        reading_labels = False
        with batch_path.open("rb") as file:
            for opcode, value, _ in pickletools.genops(file):
                if opcode.name in {"SHORT_BINSTRING", "BINSTRING", "BINUNICODE"}:
                    if reading_labels:
                        break  # The next dictionary key follows the labels list.
                    reading_labels = value == "labels"
                elif reading_labels and opcode.name in {
                    "BININT1", "BININT2", "BININT", "INT"
                }:
                    batch_labels.append(int(value))
        if not batch_labels:
            raise ValueError(f"{batch_path} has no labels")
        labels.extend(batch_labels)
    return labels


def make_split(
    labels: list[int], train_per_class: int, val_per_class: int, seed: int
) -> dict:
    """Select disjoint training and validation indices for each class."""
    if train_per_class <= 0 or val_per_class <= 0:
        raise ValueError("train_per_class and val_per_class must be positive")

    by_class = {class_id: [] for class_id in range(NUM_CLASSES)}
    for index, label in enumerate(labels):
        if label not in by_class:
            raise ValueError(f"unexpected class label {label} at index {index}")
        by_class[label].append(index)

    rng = random.Random(seed)
    train_indices = []
    val_indices = []
    for class_id, indices in by_class.items():
        needed = train_per_class + val_per_class
        if len(indices) < needed:
            raise ValueError(
                f"class {class_id} has {len(indices)} images; need {needed}"
            )
        chosen = rng.sample(indices, needed)
        train_indices.extend(chosen[:train_per_class])
        val_indices.extend(chosen[train_per_class:])

    return {
        "dataset": "CIFAR-10 training batches 1-5",
        "seed": seed,
        "train_per_class": train_per_class,
        "val_per_class": val_per_class,
        "train_indices": sorted(train_indices),
        "val_indices": sorted(val_indices),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cifar-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--train-per-class", type=int, default=500)
    parser.add_argument("--val-per-class", type=int, default=100)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    labels = load_training_labels(args.cifar_dir)
    split = make_split(
        labels, args.train_per_class, args.val_per_class, args.seed
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(split, indent=2) + "\n")
    print(
        f"Saved {len(split['train_indices'])} train and "
        f"{len(split['val_indices'])} validation indices to {args.output}"
    )


if __name__ == "__main__":
    main()
