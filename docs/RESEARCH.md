<img src="../assets/editorial/research.svg" alt="Research record" width="100%">

[Home](../README.md) · [Origins](../docs/CONCEPT.md) · [Rules](../docs/RULES.md) · [Research](../docs/RESEARCH.md) · [Current direction](../docs/CURRENT_DIRECTION.md) · [Roadmap](../docs/ROADMAP.md) · [Matches](../experiments/README.md) · [Contribute](../CONTRIBUTING.md)

# Research record

## Documentary basis

The results below draw on two concept documents dated 28 November 2026: *Record Label Wars — Competitive Catalog Engine* v0.1 (pp. 6–16) and *AD/CCE — Relatório de Implementação e Validação* (Implementation and Validation Report) v0.2 (pp. 1–3). They describe the two 11-track selections of RLW-002, the interleaved playlist verified on that occasion and the 121-value curatorial matrix. The PDFs and accompanying personal images are not part of this public distribution; the matrix is reproduced in full in [`experiments/rlw-002-matrix.json`](../experiments/rlw-002-matrix.json).

## Reproduced results

<img src="../assets/editorial/experiment.svg" alt="Sequential assignment 548, optimum 612, threshold 50: 527 points across 7 pairs." width="100%">

| Assignment | Points | Pairs | Mean per pair | Unmatched rows |
|---|---:|---:|---:|---:|
| Sequential (Brazil[i] × USA[i]) | 548 | 11 | 49.82 | 0 |
| Full optimum | 612 | 11 | 55.64 | 0 |
| Threshold 50, optional pairs | 527 | 7 | 75.29 | 4 |

In the full optimal assignment, four of the eleven pairs fall below the exploratory threshold of 50. There are two tied optima at 612 points, both with four pairs below 50, so the pairs returned by `src/matching.py` may differ from those published in the v0.1 document (p. 13) without changing the total. Automated tests verify both assignments.

With threshold 50 and optional pairs, the mean increases as the denominator falls from 11 to 7. The means in the table are therefore not directly comparable; total points and number of pairs need to be read together.

## Score provenance

According to the v0.1 document (p. 12), the scores were obtained through Jaccard similarity over manually assigned descriptors, with effective weights of 37.5% for genre, 25% for vocal profile and 37.5% for identity and structure. The raw descriptors were not preserved, so score generation cannot be reproduced, and none of the scores resulted from acoustic measurement.

The means reported in the dialogue that produced the matrix (49.75 and 55.70) differ slightly from those recalculated from the 121 published integers (49.82 and 55.64). The cause is unknown. The integer matrix is the reproducible input and reference for any comparison.

## Limitations

No acoustic analysis or learning-to-rank was performed. Historical eligibility of each recording and correspondence between digital versions and original releases remain under audit.

The exact dynamic programming used in the prototype is suitable for small matrices such as 11 × 11 and was limited to 16 rows and 16 columns. Acoustic analysis would require access to authorized audio. The laboratory's central hypothesis concerns the discovery experience; a higher mathematical score alone does not confirm it.

## Open questions

1. **Historical relationships.** Record each relationship with source, date of consultation, evidence and status: pending, supported, conflicting or rejected.
2. **Documented curation and conversational assistants.** Compare the two using equivalent tasks and resources, measuring accuracy, rule violations, consistency, required corrections and perceived utility.
3. **Listening format.** Compare conventional listening, pairs with explicit relationships and the same pairs with a competitive narrative, isolating each intervention. Before any confirmatory study, define familiarity, metrics, minimum relevant effect, equivalence margin, randomization and handling of attrition.
4. **Licenses and terms.** Establish the terms of use for each source. Public accessibility does not itself constitute a license for reuse.

A small exploratory pilot does not establish efficacy, and the absence of a statistically significant difference does not demonstrate equivalence. No personal data will be collected without clear information and appropriate consent.

## Historical AD/CCE v0.2 protocol (p. 3)

<img src="../assets/editorial/validation-design.svg" alt="Proposed A/B/C protocol: conventional order, explicit pairs and the same pairs with competition." width="100%">

The v0.2 document proposed three experimental arms. In arm **A**, the same tracks are heard in conventional order, without explicit pairs. In arm **B**, tracks are presented in compatible pairs, their relationship made explicit and listener familiarity assessed beforehand. Arm **C** uses the same pairs, order and interface as B, with teams and voting added. The B − A contrast measures the effect of the comparative package, and C − B the competitive package; neither isolates individual components. The hypotheses were: H1, B exceeds A in saved discoveries; H2, B exceeds A in session completion; H3, C exceeds B in session completion.

The proposed primary metric is session completion, defined as playback of at least 90% of each track. Secondary metrics are saved discoveries, intention to repeat, abandonment and perceived appropriateness of pairs. Planning parameters, not results, were: minimum relevant effect of 10 percentage points, equivalence margin of ±5 pp, alpha of 0.05 and power of 80%. For proportions of 50% versus 60%, the normal approximation indicates 388 participants per arm before adjustments for attrition and multiple contrasts. The equivalence test (TOST) requires its own sample-size calculation. The pilot suggested in the original document comprised 30–60 participants and was exploratory. A later suggestion of 60–100 participants appeared in a product assessment I shared in the conversation of 28 November 2026; it is neither a validated sample-size estimate nor an adopted change.

Practical equivalence requires the 90% confidence interval to lie entirely within the predefined margin (TOST). An inconclusive result does not establish absence of an effect. Demonstrating a true effect of at least 10 pp requires the lower confidence bound to exceed that value; a point estimate above 10 pp accompanied by statistically significant superiority is not the same thing. Hypotheses, multiplicity adjustment, metrics, familiarity criteria, handling of attrition, subgroups and authorized collection methods must be preregistered.

## Validation proposed in direction v0.3

The [current direction](CURRENT_DIRECTION.md) separates validation into two distinct studies. Neither has been conducted or preregistered.

The **engineering study**, which takes priority, compares CCE-based curation with a general-purpose assistant (for example, ChatGPT with Spotify access), under identical tasks, criteria, lawful access to sources and time conditions. Metrics include source-supported claims, accuracy against an audited reference, eligibility violations, intersession consistency, required human corrections, time and utility. Assessment must be independent, and the availability of a track on streaming must not be treated as proof of historical accuracy. The first test uses the small RLW-002 dataset and is scheduled in the [roadmap](ROADMAP.md) as Study E1, immediately after Demo 04. Its outcome decides whether the project proceeds to a listening interface or revises the engine first.

The subsequent **experience study** preserves the historical A/B/C design described above. An expanded four-arm version was also discussed: conventional Spotify, ChatGPT with Spotify, CCE, and CCE with competition. These arm labels do not correspond to those of the original design. In this version, the contrast between CCE and the assistant measures the system's additional value, and the contrast between CCE and CCE with competition measures the competitive package. Before execution, arms and interventions must be defined explicitly and comparably.

## References and restrictions

- [Spotify Developer Policy](https://developer.spotify.com/policy), cited in the v0.1 document. The document dated 28 November 2026 recorded restrictions on games and on use of platform content in AI models by external developers. Current terms must be checked before any integration, and permissions for the official plugin in conversational assistants do not extend to an independent application.
- [MusicBrainz](https://musicbrainz.org/): candidate source; the license for each dataset and the API terms still require review.
- [IFPI ISRC](https://isrc.ifpi.org/): reference for identifying recordings; it does not establish ownership or acoustic identity.
- [SciPy `linear_sum_assignment`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linear_sum_assignment.html): method used in the recalculation presented in the v0.1 document. The Python prototype solves the same problem using exact dynamic programming.

The prototype uses neither audio nor a streaming API. External links do not waive applicable copyright and contractual obligations.

## Complementary research prospectus

[Auditable Curatorial Discovery — CCE Research Thesis & Technical Hypotheses](RESEARCH_THESIS.md) develops the architectural propositions raised in the external assessment of 28 November 2026 into candidate hypotheses, metrics and future AI research directions. It does not supersede the current direction or the validation protocols above.
