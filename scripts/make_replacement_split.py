"""Select nested real subsets for balanced 5,000-image replacement conditions."""
from collections import Counter
import random


def build_replacement_splits(labels, train_indices, val_indices,
                             synthetic_counts=(0, 100, 250, 500), seed=142):
    """Return synthetic-count -> retained real indices; never use validation data.

    A single frozen per-class ordering makes larger replacements remove more
    real images without changing the retained examples at equal counts.
    """
    counts = tuple(synthetic_counts)
    if (not counts or any(type(n) is not int for n in counts)
            or counts != tuple(sorted(set(counts))) or counts[0] != 0
            or any(n < 0 or n > 5000 or n % 10 for n in counts)):
        raise ValueError('Synthetic counts must start at 0, ascend uniquely, and be multiples of 10 up to 5000')
    train, val = list(train_indices), list(val_indices)
    for indices in (train, val):
        if any(type(i) is not int or not 0 <= i < len(labels) for i in indices):
            raise ValueError('Invalid image index')
        if len(set(indices)) != len(indices):
            raise ValueError('Duplicate image indices')
    if set(train).intersection(val):
        raise ValueError('Training and validation indices overlap')
    if Counter(labels[i] for i in train) != {c: 500 for c in range(10)}:
        raise ValueError('Real training pool must contain 500 images per class')
    if Counter(labels[i] for i in val) != {c: 100 for c in range(10)}:
        raise ValueError('Validation must contain 100 images per class')
    rng = random.Random(seed)
    ordered = {}
    for label in range(10):
        ordered[label] = sorted(i for i in train if labels[i] == label)
        rng.shuffle(ordered[label])
    return {str(n): sorted(i for c in range(10) for i in ordered[c][:500 - n // 10])
            for n in counts}
