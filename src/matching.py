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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--threshold', type=float, default=None,
                        help='minimum score for a pair; enables unmatched rows')
    parser.add_argument('--matrix', type=Path, default=DEFAULT_MATRIX,
                        help='JSON file with rows, columns and scores')
    args = parser.parse_args()
    data = json.loads(args.matrix.read_text(encoding='utf-8'))
    scores = data['scores']
    total, pairs = match(scores, args.threshold)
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
