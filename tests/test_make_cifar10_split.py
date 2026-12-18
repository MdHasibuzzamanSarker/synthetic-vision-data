"""Tests for reading labels without loading CIFAR-10 image arrays."""

import tempfile
import unittest
from pathlib import Path

from scripts.make_cifar10_split import load_training_labels


class LoadTrainingLabelsTests(unittest.TestCase):
    def test_reads_labels_when_image_payload_dependency_is_unavailable(self):
        # Protocol 2 pickle: labels are ordinary integers, while the image
        # payload names a module that is intentionally unavailable.
        batch = (
            b"\x80\x02}q\x00(U\x06labels]q\x01(K\x00K\x01K\te"
            b"U\x04datacmissing_numpy\narray\nu."
        )
        with tempfile.TemporaryDirectory() as directory:
            cifar_dir = Path(directory)
            for number in range(1, 6):
                (cifar_dir / f"data_batch_{number}").write_bytes(batch)

            try:
                labels = load_training_labels(cifar_dir)
            except ModuleNotFoundError as error:
                self.fail(f"reading labels imported {error.name}")
            self.assertEqual(labels, [0, 1, 9] * 5)


if __name__ == "__main__":
    unittest.main()
