import importlib.util
from pathlib import Path
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / 'scripts/make_replacement_split.py'


class ReplacementSplitTests(unittest.TestCase):
    def setUp(self):
        self.labels = [label for label in range(10) for _ in range(600)]
        self.train = [label * 600 + i for label in range(10) for i in range(500)]
        self.val = [label * 600 + i for label in range(10) for i in range(500, 600)]

    def build(self, train=None, val=None, counts=(0, 100, 250, 500)):
        self.assertTrue(SCRIPT.exists(), 'Replacement split helper is not implemented')
        spec = importlib.util.spec_from_file_location('replacement', SCRIPT)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module.build_replacement_splits(
            self.labels, self.train if train is None else train,
            self.val if val is None else val, counts, seed=142)

    def test_fixed_total_balance_nesting_and_no_validation_leakage(self):
        result = self.build()
        previous = set(self.train)
        for synthetic in (0, 100, 250, 500):
            retained = result[str(synthetic)]
            self.assertEqual(len(retained) + synthetic, 5000)
            self.assertEqual(len(retained), len(set(retained)))
            self.assertTrue(set(retained) <= previous)
            self.assertTrue(set(retained).isdisjoint(self.val))
            for label in range(10):
                self.assertEqual(sum(self.labels[i] == label for i in retained), 500 - synthetic // 10)
            previous = set(retained)
        self.assertEqual(result, self.build(train=list(reversed(self.train)), val=list(reversed(self.val))))

    def test_leakage_and_duplicate_indices_are_rejected(self):
        with self.assertRaisesRegex(ValueError, 'overlap'):
            self.build(val=self.val[:-1] + [self.train[0]])
        with self.assertRaisesRegex(ValueError, 'Duplicate'):
            self.build(train=self.train[:-1] + [self.train[0]])

    def test_invalid_counts_and_unbalanced_real_pool_are_rejected(self):
        for counts in [(0, 101), (0, -10), (0, 5010), (0, 100, 100), (100, 0)]:
            with self.subTest(counts=counts), self.assertRaises(ValueError):
                self.build(counts=counts)
        with self.assertRaisesRegex(ValueError, '500'):
            self.build(train=self.train[:-1])

    def test_synthetic_only_boundary_and_invalid_index(self):
        self.assertEqual(self.build(counts=(0, 5000))['5000'], [])
        with self.assertRaisesRegex(ValueError, 'index'):
            self.build(train=self.train[:-1] + [-1])


if __name__ == '__main__':
    unittest.main()
