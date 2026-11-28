"""Run explicitly with Python 3.10+ and Node.js: python tests/live_lab_parity.py."""
import json
import random
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.matching import match, validate_matrix_document

matrix = json.loads((ROOT / 'experiments/rlw-002-matrix.json').read_text(encoding='utf-8'))
scores = validate_matrix_document(matrix)
cases = []
expected = []

def add(s, t=None, mode='optimal'):
    cases.append(dict(scores=s, threshold=t, mode=mode))
    if mode == 'sequential':
        pairs = [(i, i) for i in range(min(len(s), len(s[0]) if s else 0))]
        total = sum(s[i][j] for i, j in pairs)
    else:
        total, pairs = match(s, t)
    expected.append(dict(total=total, pairs=[list(p) for p in pairs]))

add(scores, mode='sequential')
add(scores)
for t in range(101):
    add(scores, t)
assert expected[0]['total'] == 548
assert expected[1]['total'] == 612
assert expected[52]['total'] == 527 and len(expected[52]['pairs']) == 7

# Ties, zero and negative values, rectangular optional assignments, empty input.
for s in ([[0,0],[0,0]], [[1,1],[1,1]], [[-1,-2],[-2,-1]],
          [[9,8],[9,0]], [[7,7,1],[7,6,1]], [[],[]], []):
    if len(s) == (len(s[0]) if s else 0):
        add(s)
    for t in (-2, 0, 1, 7, 10):
        add(s, t)
rng = random.Random(20261128)
for _ in range(80):
    n, m = rng.randint(1,5), rng.randint(1,5)
    s = [[rng.randint(-3,12) for _ in range(m)] for _ in range(n)]
    if n == m:
        add(s)
    add(s, rng.randint(-3,13))

out = subprocess.run(['node', str(ROOT / 'tests/matching_parity.mjs')],
                     input=json.dumps(cases), text=True, capture_output=True, check=True)
actual = json.loads(out.stdout)
assert len(actual) == len(expected)
for i, (a, e) in enumerate(zip(actual, expected)):
    assert a == e, (i, cases[i], a, e)
print(f'PASS: {len(cases)} Python/JavaScript cases; identical totals and ordered pairs.')
