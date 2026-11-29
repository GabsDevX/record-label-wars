"""Build a static Pages artifact from versioned inputs and the Python eligibility engine."""
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.matching import validate_matrix_document
from src.eligibility import assess

def build():
    site = ROOT / '_site'
    data = site / 'data'
    data.mkdir(parents=True, exist_ok=True)
    matrix_path = ROOT / 'experiments/rlw-002-matrix.json'
    matrix = json.loads(matrix_path.read_text(encoding='utf-8'))
    validate_matrix_document(matrix)
    evidence = json.loads((ROOT / 'experiments/rlw-002-eligibility.json').read_text(encoding='utf-8'))
    candidates = evidence['candidates']
    # Match on the exact team, artist and track; fail rather than guessing identity.
    by_key = {(c['team'], c['artist'], c['track']): c for c in candidates}
    if len(by_key) != len(candidates):
        raise ValueError('duplicate candidate keys')
    result = {}
    used = set()
    for team, key in [('BR','rows'), ('US','columns')]:
        result[key] = []
        for item in matrix[key]:
            k = (team, item['artist'], item['track'])
            if k in used or k not in by_key:
                raise ValueError(f'ambiguous or missing candidate: {k}')
            used.add(k)
            c = by_key[k]
            result[key].append(assess(c, evidence['policies'][team]))
    if used != set(by_key):
        raise ValueError('unmapped eligibility candidates')
    for name in ('index.html', 'technical.html', 'styles.css', 'app.js', 'matching.mjs',
                 'experience.css', 'experience.mjs'):
        shutil.copyfile(ROOT / 'docs' / name, site / name)
    shutil.copyfile(matrix_path, data / 'matrix.json')
    (data / 'eligibility.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    (site / '.nojekyll').touch()
    print(f'Built {site}; {len(used)} candidates.')

if __name__ == '__main__':
    build()
