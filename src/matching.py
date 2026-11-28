"""Exact, small-matrix assignment from supplied scores; no streaming data access."""
from functools import lru_cache
import json
from pathlib import Path
import argparse
import math

DEFAULT_MATRIX = Path(__file__).resolve().parents[1] / 'experiments' / 'rlw-002-matrix.json'


def match(scores, threshold=None):
    """Return maximum total score and tuple of (row, column) pairs.

    With threshold=None, require a complete square assignment. Otherwise,
    allow unmatched rows and exclude scores below the threshold. Ties on the
    total prefer more pairs; remaining ties are resolved deterministically,
    so other optimal assignments with the same total may exist.
    """
    n = len(scores)
    m = len(scores[0]) if n else 0
    if any(len(row) != m for row in scores):
        raise ValueError('ragged matrix')
    def finite_number(v):
        return type(v) is int or (type(v) is float and math.isfinite(v))
    if any(not finite_number(v) for row in scores for v in row):
        raise ValueError('scores must be finite numbers')
    if threshold is not None and not finite_number(threshold):
        raise ValueError('threshold must be a finite number')
    if threshold is None and n != m:
        raise ValueError('complete assignment requires square matrix')
    if m > 16 or n > 16:
        raise ValueError('small experiment only: at most 16 rows and columns')

    @lru_cache(None)
    def solve(i, used):
        if i == n:
            return 0, ()
        best = solve(i + 1, used) if threshold is not None else None
        for j, score in enumerate(scores[i]):
            if used & (1 << j) or (threshold is not None and score < threshold):
                continue
            total, pairs = solve(i + 1, used | (1 << j))
            candidate = total + score, ((i, j),) + pairs
            if best is None or (candidate[0], len(candidate[1])) > (best[0], len(best[1])):
                best = candidate
        return best

    return solve(0, 0)


def validate_matrix_document(data):
    """Validate JSON matrix metadata before indexing artist names."""
    if not isinstance(data, dict):
        raise ValueError('matrix document must be a JSON object')
    for key in ('rows', 'columns', 'scores'):
        if not isinstance(data.get(key), list):
            raise ValueError(f'{key} must be a list')
    rows, columns, scores = data['rows'], data['columns'], data['scores']
    if len(rows) != len(scores):
        raise ValueError('rows count must match scores row count')
    if any(not isinstance(row, list) or len(row) != len(columns) for row in scores):
        raise ValueError('columns count must match every scores row width')
    if not scores and columns:
        raise ValueError('empty scores require empty columns')
    for entry in rows + columns:
        if not isinstance(entry, dict) or not isinstance(entry.get('artist'), str):
            raise ValueError('each row and column must have an artist string')
    return scores


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--threshold', type=float, default=None,
                        help='minimum score for a pair; enables unmatched rows')
    parser.add_argument('--matrix', type=Path, default=DEFAULT_MATRIX,
                        help='JSON file with rows, columns and scores')
    args = parser.parse_args()
    try:
        data = json.loads(args.matrix.read_text(encoding='utf-8'))
        scores = validate_matrix_document(data)
        total, pairs = match(scores, args.threshold)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    count = min(len(scores), len(scores[0]) if scores else 0)
    baseline = sum(scores[i][i] for i in range(count))
    print(f'Sequential baseline: {baseline}; pairs: {count}; mean {baseline/count if count else 0:.2f}')
    print(f'Optimal total: {total}; pairs: {len(pairs)}; mean {total/len(pairs) if pairs else 0:.2f}')
    for i, j in pairs:
        print(f"{data['rows'][i]['artist']} × {data['columns'][j]['artist']}: {scores[i][j]}")
    if args.threshold is not None:
        print(f'Unmatched rows: {len(scores)-len(pairs)}; threshold: {args.threshold:g}')
    print('Illustrative scores only; no historical or acoustic validation.')


if __name__ == '__main__':
    main()
