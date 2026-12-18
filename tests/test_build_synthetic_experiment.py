import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts/build_synthetic_experiment.py'


class SelectionTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(SCRIPT.exists(), 'Experiment selection helper is not implemented')
        spec = importlib.util.spec_from_file_location('selection', SCRIPT)
        self.module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(self.module)
        self.records, self.reviews = [], {}
        for label in range(10):
            for sample in range(12):
                image_id = f'{label}_{sample:02d}'
                self.records.append({'image_id': image_id, 'class_id': label,
                                     'status': 'generated', 'training_sha256': image_id})
                self.reviews[image_id] = {'class_valid': 'yes' if sample < 10 else 'no',
                                          'quality_pass': 'yes' if sample < 5 else 'no'}

    def test_balanced_nested_quality_sets_and_valid_only_random(self):
        result = self.module.build_selections(self.records, self.reviews, (1, 3, 5), seed=42)
        self.assertEqual(result, self.module.build_selections(list(reversed(self.records)), self.reviews, (1, 3, 5), seed=42))
        for count in (1, 3, 5):
            ids = result[f'quality_{count * 10}']
            self.assertEqual(len(set(ids)), count * 10)
            for label in range(10):
                self.assertEqual(sum(i.startswith(f'{label}_') for i in ids), count)
            self.assertTrue(all(self.reviews[i]['quality_pass'] == 'yes' for i in ids))
        self.assertLess(set(result['quality_10']), set(result['quality_30']))
        self.assertLess(set(result['quality_30']), set(result['quality_50']))
        self.assertEqual(len(set(result['random_50'])), 50)
        self.assertTrue(all(self.reviews[i]['class_valid'] == 'yes' for i in result['random_50']))
        self.assertTrue(any(self.reviews[i]['quality_pass'] == 'no' for i in result['random_50']))

    def test_insufficient_quality_pool_fails_before_training(self):
        self.reviews['9_00']['quality_pass'] = 'no'
        with self.assertRaisesRegex(ValueError, 'class 9'):
            self.module.build_selections(self.records, self.reviews, (1, 3, 5))

    def test_unreviewed_candidate_is_not_silently_used(self):
        self.reviews['0_00']['class_valid'] = 'unreviewed'
        with self.assertRaisesRegex(ValueError, 'unreviewed'):
            self.module.build_selections(self.records, self.reviews, (1, 3, 5))

    def test_filtered_and_duplicate_images_do_not_inflate_pool(self):
        self.records.append(dict(self.records[0], image_id='duplicate'))
        self.reviews['duplicate'] = dict(self.reviews['0_00'])
        self.records.append({'image_id':'filtered','class_id':0,'status':'generator_filtered'})
        result = self.module.build_selections(self.records, self.reviews, (1, 3, 5))
        self.assertNotIn('filtered', sum(result.values(), []))
        self.assertFalse({'0_00', 'duplicate'} <= set(result['quality_50']))


if __name__ == '__main__':
    unittest.main()
