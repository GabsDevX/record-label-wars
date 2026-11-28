"""Deterministic evidence-based candidate checks; no external services."""
import argparse
import json
from pathlib import Path

VERSION = '0.1.0'
FIELDS = ('release_year', 'release_label', 'original_release', 'same_recording')


def assess(candidate, policy):
    """Evaluate one proposed release; review flags are human assertions.

    A PASS on a criterion is conditional on the supplied evidence. Overall
    eligibility requires reviewed evidence for every criterion. Missing or
    conflicting evidence is not silently converted into rejection or approval.
    """
    start, end = policy['years']
    if type(start) is not int or type(end) is not int or start > end:
        raise ValueError('invalid year range')
    labels = policy['allowed_labels']
    if not isinstance(labels, list) or not labels or any(not isinstance(x, str) or not x.strip() for x in labels):
        raise ValueError('invalid label list')
    closed = policy.get('label_scope_complete', False)
    if type(closed) is not bool:
        raise ValueError('label_scope_complete must be boolean')
    claims = candidate['claims']
    if not isinstance(claims, list):
        raise ValueError('claims must be a list')
    if claims and not candidate.get('release_id'):
        raise ValueError('claims require a proposed release_id')
    for claim in claims:
        field = claim['field']
        value = claim['value']
        if field not in FIELDS or not isinstance(claim['source'], str) or not claim['source'].strip() or type(claim['reviewed']) is not bool:
            raise ValueError('invalid claim or provenance')
        if field == 'release_year' and type(value) is not int:
            raise ValueError('release_year must be an integer')
        if field == 'release_label' and (not isinstance(value, str) or not value.strip()):
            raise ValueError('release_label must be a nonempty string')
        if field in ('original_release', 'same_recording') and type(value) is not bool:
            raise ValueError('identity claims must be boolean')
    checks = {}
    for field in FIELDS:
        evidence = [c for c in claims if c['field'] == field]
        values = list(dict.fromkeys(c['value'] for c in evidence))
        reviewed = bool(evidence) and all(c['reviewed'] for c in evidence)
        if field == 'release_year':
            decisions = {start <= v <= end for v in values}
        elif field == 'release_label':
            decisions = {True if v in labels else False if closed else None for v in values}
        else:
            decisions = set(values)
        if not decisions:
            status = 'MISSING'
        elif len(decisions) > 1:
            status = 'CONFLICT'
        elif decisions == {None}:
            status = 'UNRESOLVED'
        else:
            status = 'PASS' if decisions == {True} else 'FAIL'
        checks[field] = {'status': status, 'values': values, 'reviewed': reviewed,
                         'evidence': evidence, 'divergent_values': len(values) > 1}
    if any(c['status'] == 'FAIL' and c['reviewed'] for c in checks.values()):
        verdict = 'INELIGIBLE'
    elif all(c['status'] == 'PASS' and c['reviewed'] for c in checks.values()):
        verdict = 'ELIGIBLE'
    else:
        verdict = 'PENDING'
    return {'track_id': candidate['track_id'], 'artist': candidate['artist'],
            'track': candidate['track'], 'release_id': candidate.get('release_id'),
            'policy_id': policy['id'], 'engine_version': VERSION,
            'verdict': verdict, 'checks': checks}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, required=True)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding='utf-8'))
        results = [assess(c, data['policies'][c['team']]) for c in data['candidates']]
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.error(str(exc))
    print(json.dumps(results, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
