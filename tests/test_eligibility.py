import unittest
from src.eligibility import assess


class EligibilityTests(unittest.TestCase):
    def setUp(self):
        self.policy = {'id': 'synthetic', 'years': [1971, 1973],
                       'allowed_labels': ['Example'], 'label_scope_complete': True}
        self.candidate = {'track_id': 'test-01', 'artist': 'Synthetic',
                          'track': 'Example', 'release_id': 'test-release',
                          'claims': [self.claim('release_year', 1971),
                                     self.claim('release_label', 'Example'),
                                     self.claim('original_release', True),
                                     self.claim('same_recording', True)]}

    @staticmethod
    def claim(field, value, reviewed=True):
        return {'field': field, 'value': value, 'source': 'synthetic fixture',
                'reviewed': reviewed}

    def result(self):
        return assess(self.candidate, self.policy)

    def test_all_reviewed(self):
        self.assertEqual(self.result()['verdict'], 'ELIGIBLE')

    def test_date_divergence_within_range(self):
        self.candidate['claims'].append(self.claim('release_year', 1972))
        c = self.result()['checks']['release_year']
        self.assertEqual(c['status'], 'PASS')
        self.assertTrue(c['divergent_values'])
        self.assertEqual(self.result()['verdict'], 'ELIGIBLE')

    def test_date_conflict_changes_with_policy(self):
        self.candidate['claims'].append(self.claim('release_year', 1972))
        self.policy['years'] = [1971, 1971]
        self.assertEqual(self.result()['checks']['release_year']['status'], 'CONFLICT')
        self.assertEqual(self.result()['verdict'], 'PENDING')
        self.policy['years'] = [1973, 1973]
        self.assertEqual(self.result()['verdict'], 'INELIGIBLE')

    def test_unreviewed_claim_prevents_approval(self):
        self.candidate['claims'][0]['reviewed'] = False
        self.assertEqual(self.result()['verdict'], 'PENDING')

    def test_unreviewed_negative_is_pending(self):
        self.candidate['claims'][0] = self.claim('release_year', 1980, False)
        self.assertEqual(self.result()['verdict'], 'PENDING')

    def test_missing_identity(self):
        self.candidate['claims'].pop()
        self.assertEqual(self.result()['checks']['same_recording']['status'], 'MISSING')
        self.assertEqual(self.result()['verdict'], 'PENDING')

    def test_re_recording_excluded(self):
        self.candidate['claims'][-1]['value'] = False
        self.assertEqual(self.result()['verdict'], 'INELIGIBLE')

    def test_label_scope_open_or_closed(self):
        self.candidate['claims'][1]['value'] = 'Other'
        self.assertEqual(self.result()['verdict'], 'INELIGIBLE')
        self.policy['label_scope_complete'] = False
        self.assertEqual(self.result()['checks']['release_label']['status'], 'UNRESOLVED')
        self.assertEqual(self.result()['verdict'], 'PENDING')

    def test_invalid_claim(self):
        self.candidate['claims'][0]['value'] = True
        with self.assertRaises(ValueError):
            self.result()

    def test_no_source(self):
        self.candidate['claims'][0]['source'] = ''
        with self.assertRaises(ValueError):
            self.result()

    def test_no_release_scope(self):
        self.candidate['release_id'] = None
        with self.assertRaises(ValueError):
            self.result()

    def test_empty_evidence(self):
        self.candidate['claims'] = []
        self.candidate['release_id'] = None
        self.assertEqual(self.result()['verdict'], 'PENDING')
