import json
import unittest
from pathlib import Path
from src.matching import match


class MatchingTests(unittest.TestCase):
    def setUp(self):
        self.scores = json.loads((Path(__file__).resolve().parents[1] / 'experiments/rlw-002-matrix.json').read_text())['scores']

    def test_published_totals(self):
        self.assertEqual(sum(self.scores[i][i] for i in range(11)), 548)
        total, pairs = match(self.scores)
        self.assertEqual(total, 612)
        self.assertEqual(len(pairs), 11)
        self.assertEqual(len({j for _, j in pairs}), 11)
        self.assertEqual(sum(self.scores[i][j] >= 50 for i, j in pairs), 7)

    def test_threshold(self):
        total, pairs = match(self.scores, 50)
        self.assertTrue(all(self.scores[i][j] >= 50 for i, j in pairs))
        self.assertEqual(len({i for i, _ in pairs}), len(pairs))
        self.assertEqual(len({j for _, j in pairs}), len(pairs))
        self.assertLess(len(pairs), 11)

    def test_can_leave_unmatched(self):
        self.assertEqual(match([[3]], 50), (0, ()))
        self.assertEqual(match([[3]]), (3, ((0, 0),)))

    def test_rejects_ragged(self):
        with self.assertRaises(ValueError):
            match([[1, 2], [3]])
