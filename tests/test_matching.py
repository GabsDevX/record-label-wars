import json
import unittest
from pathlib import Path
from src.matching import match, validate_matrix_document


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

    def test_published_assignment_is_optimal(self):
        # Assignment published in the CCE v0.1 document, p. 13 (a tied optimum).
        published = [0, 1, 4, 3, 8, 5, 2, 6, 10, 7, 9]
        self.assertEqual(sorted(published), list(range(11)))
        self.assertEqual(sum(self.scores[i][j] for i, j in enumerate(published)), 612)
        self.assertEqual(sum(self.scores[i][j] < 50 for i, j in enumerate(published)), 4)

    def test_threshold(self):
        total, pairs = match(self.scores, 50)
        self.assertTrue(all(self.scores[i][j] >= 50 for i, j in pairs))
        self.assertEqual(len({i for i, _ in pairs}), len(pairs))
        self.assertEqual(len({j for _, j in pairs}), len(pairs))
        self.assertLess(len(pairs), 11)
        # Values documented in docs/RESEARCH.md.
        self.assertEqual(total, 527)
        self.assertEqual(len(pairs), 7)

    def test_can_leave_unmatched(self):
        self.assertEqual(match([[3]], 50), (0, ()))
        self.assertEqual(match([[3]]), (3, ((0, 0),)))

    def test_rejects_ragged(self):
        with self.assertRaises(ValueError):
            match([[1, 2], [3]])

    def test_rejects_non_numeric(self):
        with self.assertRaises(ValueError):
            match([['a']])
        with self.assertRaises(ValueError):
            match([[True]])

    def test_complete_requires_square(self):
        with self.assertRaises(ValueError):
            match([[1, 2]])
        self.assertEqual(match([[1, 2]], 0), (2, ((0, 1),)))

    def test_rejects_nonfinite_scores_and_threshold(self):
        for value in (float('nan'), float('inf'), float('-inf')):
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    match([[value]])
                with self.assertRaises(ValueError):
                    match([[1]], value)
        with self.assertRaises(ValueError):
            match([[1]], True)

    def test_rectangular_and_empty_optional_matching(self):
        self.assertEqual(match([[2], [3]], 0), (3, ((1, 0),)))
        self.assertEqual(match([], 0), (0, ()))
        self.assertEqual(match([[], []], 0), (0, ()))

    def test_matrix_document_dimensions(self):
        artist = {'artist': 'Example'}
        self.assertEqual(validate_matrix_document({'rows': [artist], 'columns': [artist], 'scores': [[1]]}), [[1]])
        for data in (
            {'rows': [], 'columns': [artist], 'scores': [[1]]},
            {'rows': [artist], 'columns': [], 'scores': [[1]]},
            {'rows': [artist], 'columns': [artist], 'scores': [None]},
            {'rows': [artist], 'columns': [artist], 'scores': []},
            {'rows': [], 'columns': [artist], 'scores': []},
        ):
            with self.subTest(data=data):
                with self.assertRaises(ValueError):
                    validate_matrix_document(data)

    def test_matrix_document_requires_artist_metadata(self):
        for data in (
            {},
            {'rows': [{}], 'columns': [{'artist': 'Example'}], 'scores': [[1]]},
        ):
            with self.subTest(data=data):
                with self.assertRaises(ValueError):
                    validate_matrix_document(data)
