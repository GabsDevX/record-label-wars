[Home](../README.md) · [Origins](../docs/CONCEPT.md) · [Rules](../docs/RULES.md) · [Research](../docs/RESEARCH.md) · [Current direction](../docs/CURRENT_DIRECTION.md) · [Roadmap](../docs/ROADMAP.md) · [Matches](../experiments/README.md) · [Contribute](../CONTRIBUTING.md)

# CCE — Documentary eligibility 0.1.0

The [eligibility.py](../src/eligibility.py) module evaluates a candidate against a declared policy for period and labels. The JSON input records claims about a proposed release, with source and review status. The result includes the evidence used for each criterion, divergent values, version and decision.

```bash
python src/eligibility.py --input experiments/rlw-002-eligibility.json
python -m unittest discover -s tests -v
```

## Semantics

The four criteria are release year, label, original-release status and recording correspondence. PASS and FAIL are conditional evaluations of the supplied values; CONFLICT means the alternatives do not yield the same decision, MISSING means evidence is absent, and UNRESOLVED indicates a label outside the list whose affiliation may still qualify.

ELIGIBLE requires PASS and declared human review for every criterion. INELIGIBLE requires at least one FAIL with all evidence for that criterion reviewed. Other cases remain PENDING. The reviewed attribute is a human declaration, not automatic certification; the program does not verify URLs, source independence or audio authenticity. Decisions concern individual candidates and proposed releases, not approval of an entire lineup. A year may remain disputed even when all alternatives fall within the scope. The result preserves that discrepancy.

The pilot dataset uses the 22 recordings already registered in the RLW-002 matrix. Only Evaldo Braga's case contains three claims previously reported in the experiments file, not yet reviewed in this module. The other candidates start without evidence. The policy declares the labels of existing selections for testing purposes, without presuming corporate affiliation or resolving Amendment 001. Admission of subsidiaries and sister labels, lineups, reopening and freezing require later modules; the policy does not change the rules.

Unit tests use synthetic records. The real case remains pending even when its year and label are compatible with the scope. The engine does not automatically research sources, generate descriptors or playlists, call AI or Spotify, or change the matching matrix.
