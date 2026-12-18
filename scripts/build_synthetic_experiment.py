#!/usr/bin/env python3
"""Freeze balanced synthetic selections and package their checked training images."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import random
import struct
import zipfile

CLASSES = ['airplane', 'automobile', 'bird', 'cat', 'deer', 'dog', 'frog', 'horse', 'ship', 'truck']


def build_selections(records, reviews, per_class_counts=(10, 25, 50), seed=42):
    """Return nested quality subsets and one equal-count class-valid random subset.

    Quality ordering uses seed; the independent random ordering uses seed + 1.
    All generated candidates must be reviewed before any selection is returned.
    """
    counts = tuple(per_class_counts)
    if not counts or counts != tuple(sorted(set(counts))) or counts[0] <= 0:
        raise ValueError('Per-class counts must be positive, distinct and ascending')
    eligible = {i: [] for i in range(10)}
    quality = {i: [] for i in range(10)}
    seen_ids, seen_hashes = set(), {}
    for row in sorted(records, key=lambda r: r['image_id']):
        image_id = row['image_id']
        if image_id in seen_ids:
            raise ValueError(f'Duplicate image ID: {image_id}')
        seen_ids.add(image_id)
        if row['status'] == 'generator_filtered':
            continue
        if row['status'] != 'generated':
            raise ValueError(f'Unknown generation status: {image_id}')
        review = reviews.get(image_id, {})
        if any(review.get(key) not in ('yes', 'no') for key in ('class_valid', 'quality_pass')):
            raise ValueError(f'Candidate is unreviewed: {image_id}')
        if review['quality_pass'] == 'yes' and review['class_valid'] != 'yes':
            raise ValueError(f'Quality pass requires a valid class: {image_id}')
        label = row['class_id']
        if label not in eligible:
            raise ValueError(f'Invalid class ID: {image_id}')
        if review['class_valid'] == 'no':
            continue
        digest = row['training_sha256']
        if digest in seen_hashes:
            if seen_hashes[digest] != label:
                raise ValueError(f'Identical image assigned different classes: {image_id}')
            continue
        seen_hashes[digest] = label
        eligible[label].append(image_id)
        if review['quality_pass'] == 'yes':
            quality[label].append(image_id)
    for label in range(10):
        if len(quality[label]) < counts[-1]:
            raise ValueError(f'Insufficient quality images for class {label}: {len(quality[label])}; need {counts[-1]}')
    quality_rng, random_rng = random.Random(seed), random.Random(seed + 1)
    result = {f'quality_{count * 10}': [] for count in counts}
    result[f'random_{counts[-1] * 10}'] = []
    for label in range(10):
        quality_rng.shuffle(quality[label])
        for count in counts:
            result[f'quality_{count * 10}'].extend(quality[label][:count])
        result[f'random_{counts[-1] * 10}'].extend(random_rng.sample(eligible[label], counts[-1]))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest', type=Path, required=True)
    parser.add_argument('--review', type=Path, required=True)
    parser.add_argument('--image-root', type=Path, required=True)
    parser.add_argument('--output-dir', type=Path, required=True)
    parser.add_argument('--zip-path', type=Path, required=True)
    args = parser.parse_args()
    records = json.loads(args.manifest.read_text())
    with args.review.open(newline='') as handle:
        review_rows = list(csv.DictReader(handle))
    reviews = {row['image_id']: row for row in review_rows}
    if len(reviews) != len(review_rows):
        raise ValueError('Duplicate review rows')
    selections = build_selections(records, reviews)
    used = set().union(*map(set, selections.values()))
    selected = []
    image_bytes = {}
    for row in sorted(records, key=lambda r: r['image_id']):
        if row['image_id'] not in used:
            continue
        if CLASSES[row['class_id']] != row['class_name']:
            raise ValueError(f'Class name/order mismatch: {row["image_id"]}')
        data = (args.image_root / row['training_path']).read_bytes()
        if hashlib.sha256(data).hexdigest() != row['training_sha256']:
            raise ValueError(f'Image hash mismatch: {row["image_id"]}')
        if data[:8] != b'\x89PNG\r\n\x1a\n' or struct.unpack('>II', data[16:24]) != (32, 32) or data[25] != 2:
            raise ValueError(f'Expected RGB 32-pixel PNG: {row["image_id"]}')
        selected.append(dict(row, class_valid=reviews[row['image_id']]['class_valid'],
                             quality_pass=reviews[row['image_id']]['quality_pass']))
        image_bytes[row['training_path']] = data
    experiment = {
        'experiment': 'cifar10_amount_selection_v3',
        'selection_seed': 42, 'random_selection_seed': 43,
        'classes': CLASSES, 'training_seeds': [42, 43, 44],
        'conditions': {'real_only': [], **selections},
        'source_manifest_sha256': hashlib.sha256(args.manifest.read_bytes()).hexdigest(),
        'source_review_sha256': hashlib.sha256(args.review.read_bytes()).hexdigest(),
        'responsible_project_reviewer': 'Hasib',
        'selection_rule': 'Deduplicate class-valid candidates by training SHA-256 in sorted ID order; per-class shuffled quality prefixes (seed 42); independent class-valid random sample at 500 (seed 43).',
        'images': selected,
    }
    content = (json.dumps(experiment, indent=2) + '\n').encode()
    args.output_dir.mkdir(parents=True, exist_ok=True)
    dest = args.output_dir / 'experiment_manifest.json'
    if dest.exists() and dest.read_bytes() != content:
        raise ValueError('Existing experiment differs: choose a new output directory')
    dest.write_bytes(content)
    args.zip_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(args.zip_path, 'w', zipfile.ZIP_DEFLATED) as archive:
        archive.writestr('experiment_manifest.json', content)
        for name, data in image_bytes.items():
            archive.writestr(name, data)
    print('Frozen manifest SHA-256:', hashlib.sha256(content).hexdigest())
    print('Synthetic counts:', {name: len(ids) for name, ids in experiment['conditions'].items()})
    print('Dataset ZIP:', args.zip_path)


if __name__ == '__main__':
    main()
