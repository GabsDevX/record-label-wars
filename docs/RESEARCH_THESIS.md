# Auditable Curatorial Discovery
## CCE — Research Thesis & Technical Hypotheses

**Research prospectus · 28 November 2026 · v0.1 · Proposed, not validated**

[Home](../README.md) · [Current direction](CURRENT_DIRECTION.md) · [Research record](RESEARCH.md) · [Documentary eligibility](ELIGIBILITY.md)

### Abstract

The Competitive Catalog Engine (CCE) investigates an evidence-grounded, parametrizable approach to musical discovery. The proposed architecture combines symbolic representations of musical and discographic knowledge, deterministic association scoring and constrained combinatorial selection. Its objective is to let a listener or curator formulate an intention, inspect the grounds of each proposed association, revise the criteria and reproduce the resulting listening experience. The research contribution under investigation is the joint operationalization of provenance, historical identity, curatorial agency and reusable human knowledge. No new mathematical algorithm, superiority over commercial recommenders or empirical effectiveness is claimed at this stage.

## 1. Origin and status of the thesis

An external AI-assisted assessment supplied by the maintainer on 28 November 2026 (Google; exact model and original response URL not recorded) independently articulated four potential differentiators: structural explainability, parametric listener control, phonographic identity resolution and computational reuse of curation. This prospectus develops those propositions into testable research questions. It is not peer review, proof of novelty or a change to the approved development scope.

The founding experience involved discovering Roy Hamilton through Elvis Presley and recalling Evaldo Braga through perceived interpretive affinity. The link between Hamilton and Braga is a curator's aesthetic observation, not evidence of direct influence. It motivates an experiment in discovery across national, linguistic and temporal catalog boundaries. Neither a CCE-generated Hamilton–Braga association nor the failure of any competing service to produce it has been demonstrated.

The existing prototype supplies exact assignment over a small matrix and documentary eligibility checks. The RLW-002 matrix contains 121 illustrative scores over 22 recordings. Its original descriptors are unavailable; score generation and listener benefit have not been validated. The remaining capabilities discussed here are proposed.

## 2. Research positioning and contribution

Explainable recommendation, knowledge-based recommenders, knowledge graphs and interactive preference elicitation are established research fields. Music-specific explainability and the separation of recording, work and release also have precedents. The candidate contribution of CCE is therefore an architecture and empirical evaluation of their combination in historical, explicitly curated listening sessions, rather than the invention of these components.

The contrast with commercial streaming must be formulated as an empirical question. Spotify publicly describes personalization controls, feedback and mechanisms for steering recommendations. Its internal ranking functions, feature weights and complete data pipelines are not available for independent examination here. Claims that its recommendations have no explanations, offer no user control, always confuse historical identity, or cannot bridge specific artists are not established. The relevant comparison is whether CCE exposes the particular decision criteria, provenance, uncertainties and reproducible calculations required for a defined curatorial task.

**Working technical definition:** CCE is a proposed hybrid symbolic and combinatorial engine for musical discovery, combining user-adjustable criteria, evidence-grounded catalog identity, inspectable associations and constrained selection.

## 3. Four research axes

### R1 — Structural explainability and traceability

A recommendation should expose the attributes, relationship types, source references, weights, rule decisions and software/data versions actually used. An explanation is faithful when the recorded calculation produces the reported score; historical support is a separate question requiring adequate evidence.

A documented influence, a shared label, a human-rated interpretive affinity and a computed similarity are different kinds of statement. Their provenance and uncertainty must remain distinguishable. A citation supports only the claim it actually establishes; an aesthetic judgment does not become a historical fact through citation.

**H1:** For matched curatorial tasks, the proposed engine increases the proportion of auditable, correctly supported claims and reduces unresolved explanation discrepancies compared with a general-purpose assistant.

### R2 — Parametric curatorial agency

The listener should be able to specify scope, hard constraints, feature weights and thresholds without having to reconstruct the entire catalog. A curator can publish these parameters as part of a session that another listener may experience without having to configure them.

For a fixed eligible universe, a candidate scoring model is:

```text
S(i,j;w) = sum_k(w_k * s_k(i,j)) / sum_k(w_k)
```

Here each component similarity is normalized to [0,1], weights are nonnegative with positive sum, and the aggregation and missing-value policy are versioned. The formula applies when the required components are available. Unknown values must not silently become zero; incomplete comparisons must expose coverage, abstain or use an explicitly declared alternative policy. Typed evidence, ordinal descriptors and categorical descriptors may require different component functions. This is a candidate specification, not the implemented association algorithm.

For example, 40% vocal affinity, 35% musical style and 25% interpretive expressiveness are illustrative preferences, not validated or inherited weights. The historical matrix used different reported weights.

**H2:** Under identical candidate availability, explicit weight and constraint changes produce reproducible, directionally interpretable changes in results, and listeners achieve their stated discovery intent more effectively than under a fixed ranking. Sensitivity, discontinuities due to constrained assignment and ties must be reported; a ranking need not change for every parameter change.

### R3 — Phonographic identity and historical eligibility

Distinguish musical work, recorded performance or sound recording, release, edition and external playback entry. Identifiers such as ISRC, ISWC, catalog numbers and platform IDs are evidence about different entities, not interchangeable keys. Identifier agreement alone does not authenticate a recording or establish its original release date.

The engine should retain competing identity claims and their provenance, and return pending or conflicting states when evidence is insufficient. Historical label affiliation is evaluated against the applicable rule and period, independently of present digital distribution.

**H3:** On an independently audited set of recordings and editions, explicit identity resolution reduces incorrect historical eligibility decisions and version conflation compared with using playback metadata alone, without hiding unresolved cases.

### R4 — Computational reuse of curatorial knowledge

Represent individual descriptors and typed relationships once, together with source, reviewer, uncertainty, vocabulary version and reuse permissions. Reuse these records across multiple candidate pools, weights and listening sessions. Pair-specific judgments and historical influence edges may still require separate work.

For fixed-size per-record descriptors, individual annotation can grow approximately with catalog size n instead of requiring up to n(n−1)/2 manual pair assessments in an unrestricted catalog. This is a hypothesis about human workload, not a claim of linear computational complexity: exhaustive pair scoring remains quadratic in n for constant-size descriptors, and relationship evidence and validation can introduce additional costs. The 11 × 11 pilot has 121 cross-side pairs, not all possible unordered pairs of 22 recordings.

**H4:** Across repeated sessions over overlapping catalogs, reusable descriptions reduce human effort per accepted association while retaining independently assessed quality.

## 4. Architecture under investigation

```mermaid
flowchart TD
    A[Authorized documentary sources and human annotations] --> B[Identity and evidence registry]
    B --> C[Versioned eligibility rules]
    B --> D[Typed relationships and descriptor vocabulary]
    E[Curatorial intent and explicit weights] --> C
    E --> F[Association scoring]
    D --> F
    C --> G[Constrained selection and matching]
    F --> G
    G --> H[Session package]
    H --> I[External licensed playback]
    H --> J[Decision trace and research evaluation]
```

The evidence registry records knowledge independently of the playback service. The session package should record the candidate universe, identity references, rules, weights, missing-data policy, score decomposition, selection method, rejected or unresolved candidates and version identifiers. Deterministic computation does not guarantee correct premises; quality depends on documentary evidence and calibrated observations.

A small JSON-based representation is sufficient for the first experiments. Graph semantics may be useful without deploying a graph database. A dedicated knowledge-graph infrastructure requires demonstrated need and a separate implementation decision.

### Descriptor calibration

Documentary attributes, musicological observations and interpretive assessments must be distinguished. Human-assigned descriptors should use controlled definitions, ordinal or categorical scales, and where practicable reference recordings illustrating the categories. Preserve disagreements rather than silently averaging them into certainty. Assess inter-rater agreement using weighted Cohen's kappa for two ordinal raters or an appropriate multi-rater statistic such as ordinal Krippendorff's alpha; report sample size, uncertainty and missing judgments. These are proposed methods, not results or approved thresholds.

## 5. Measurement prospectus

| Dimension | Candidate metric | Operational definition |
|---|---|---|
| Reproducibility | Exact replay rate | Identical semantic outputs / repeated runs with identical versioned inputs; document tie handling |
| Explanation fidelity | Trace consistency | Scored associations whose component values, aggregation and rule trace reconstruct the reported decision / evaluated associations |
| Documentary accuracy | Supported-claim precision and coverage | Independently supported factual claims / assessed factual claims; separately report verified, disputed, unsupported and unassessed counts |
| Identity resolution | Precision, recall, coverage | Correct accepted identities / accepted identities; correct accepted identities / auditable reference identities; accepted identities / candidates |
| Eligibility | Decision error and abstention rates | Incorrect decisions / adjudicated decisions; pending or conflicting decisions / all candidates |
| Parametric control | Intent satisfaction and sensitivity | Predefined constraints satisfied; ranking changes under controlled weight perturbations, including rank correlation and top-k overlap |
| Annotation quality | Inter-rater agreement | Agreement statistic appropriate to the scale, with uncertainty and missingness |
| Knowledge reuse | Human effort and reuse rate | Active review minutes and new annotations per session; reused eligible evidence records / records used, reported with quality |
| Discovery quality | Relevant unfamiliar discoveries at k | Listener-confirmed unfamiliar and relevant candidates among top k; familiarity assessed before exposure |
| Popularity exposure | Exposure by predeclared popularity strata | Distribution of recommended exposure relative to eligible catalog composition, using lawful and documented popularity proxies |
| Performance | Time and memory | Wall-clock runtime, latency distributions and memory under declared hardware, catalog size and workload |

No popularity feature does not imply neutrality: source availability, annotator preferences and candidate selection may introduce bias. No metric is a result, acceptance threshold or guarantee. Select primary endpoints, comparison margins and sampling plans before data collection. Report uncertainty, denominators and failures, including abstentions. Do not optimize one metric by silently degrading another.

## 6. Evaluation strategy

1. **Component verification:** identity resolution, evidence validation, score decomposition, missingness and replay; synthetic tests plus a separately audited reference set.
2. **Engineering benchmark:** use the same RLW-002 candidates, criteria, lawful source access and time budgets for CCE, a well-instructed general-purpose assistant, and a simple deterministic baseline where feasible. Record model and prompt versions. Use independent adjudication, preferably blinded to method when practicable. Compare annotation/setup costs separately from recurring session costs.
3. **Associative discovery case:** use a documented anchor and small candidate pool outside the fixed RLW lineups. Include negative or ambiguous examples and avoid constructing the entire evaluation around the known Hamilton–Braga association. Assess top-k relevance and novelty independently.
4. **Ablations:** compare versions with and without documentary constraints, typed relationships or calibrated descriptors where meaningful and lawful. Keep the candidate universe and other settings fixed. This tests which components contribute value rather than merely comparing packages.
5. **Listener evaluation:** follow the separate protocols in [RESEARCH.md](RESEARCH.md); distinguish the value of discovery, explicit pairing and competition. A small exploratory sample cannot establish superiority or equivalence.

A comparison with Spotify's user-facing recommendations can be a complementary study, not a substitute for the controlled engineering benchmark. Record the product surface, region, available controls, account conditions, candidate availability and collection permissions; avoid inferring proprietary internal behavior. A failed or inconclusive benchmark should trigger investigation of the engine and data rather than an automatic claim of improvement.

## 7. Longer-term AI research

A future hybrid AI system could use a language model to propose candidate entities, typed relations and descriptors from lawfully accessible texts; interpret a listener's natural-language intent into explicit criteria; or verbalize a computed decision trace. The model would propose, not certify. Human review and evidence checks would govern admission of claims; deterministic rules and scoring would remain separately executable.

A possible experimental comparison is human-only annotation versus LLM-assisted annotation under equal review standards. Measure extraction precision and recall against an adjudicated reference, unsupported-claim rate, review effort, disagreement and downstream ranking quality. Evaluate proposed interpretations of intent against explicit user confirmation. An explanation generated by an LLM must not add factual claims or reasons absent from the trace.

Knowledge graph inference, learned ranking and other machine-learning methods are future candidates, not implementation commitments. Training would require suitable rights, consent where applicable, documented datasets, leakage controls and held-out evaluation. No audio extraction, scraping or training on streaming content is authorized by this prospectus. The 22 pilot recordings are a documentation and testing set, not a training corpus.

## 8. Relationship to development

The identity and evidence work supports R1, R3 and R4; the association stage supports R1, R2 and R4; end-to-end selection enables the engineering benchmark. The subsequent listening experience and listener studies investigate discovery and agency. The research axes are not new demo numbers. This prospectus does not introduce a Demo 07, a dedicated AI workstream, a commercial obligation or a new dependency. The current direction and approved roadmap govern implementation.

## 9. Initial literature and contextual references

These references establish relevant prior work and public product capabilities; they are a starting point, not a systematic novelty review.

- Zhang, Y., and Chen, X. (2020). *Explainable Recommendation: A Survey and New Perspectives*. [DOI: 10.1561/1500000066](https://doi.org/10.1561/1500000066).
- *Explainability in music recommender systems*. [DOI: 10.1002/aaai.12056](https://doi.org/10.1002/aaai.12056).
- *A Survey on Knowledge Graph-Based Recommender Systems*. [DOI: 10.1109/TKDE.2020.3028705](https://doi.org/10.1109/TKDE.2020.3028705).
- *Knowledge-based recommender systems: overview and research directions*. [Open article](https://pmc.ncbi.nlm.nih.gov/articles/PMC10925703/).
- [MusicBrainz database schema](https://musicbrainz.org/doc/MusicBrainz_Database/Schema), a precedent for differentiated music entities.
- Spotify, [Understanding recommendations](https://www.spotify.com/uk/safetyandprivacy/understanding-recommendations) and [Taste Profile](https://support.spotify.com/us/article/your-taste-profile/), public product documentation consulted on 28 November 2026. These describe available controls; they do not disclose a complete ranking algorithm.

## 10. Open-source technology candidates

The laboratory studies established free and open-source software as a way to reduce duplicated engineering effort and evaluate alternative implementations against a reproducible reference. The original CCE code remains independently developed under MIT. External components are attributed to their respective projects and copyright holders.

The following projects are publicly available in the Spotify FOSS ecosystem. Their repository metadata and LICENSE files were inspected on 28 November 2026. They are technical references and candidates for evaluation, **not installed dependencies, implemented integrations or partnerships**.

| Project | Verified repository license | Technical capability | Proposed use and status |
|---|---|---|---|
| [Voyager](https://github.com/spotify/voyager) | Apache-2.0 | Approximate nearest-neighbor retrieval for Python and Java | Candidate for future retrieval at scale; compare recall, latency and memory against exhaustive search |
| [Annoy](https://github.com/spotify/annoy) | Apache-2.0 | Approximate nearest-neighbor indexing and disk-backed index loading | Comparative retrieval reference; evaluate against the same candidate set and distance definition |
| [Luigi](https://github.com/spotify/luigi) | Apache-2.0 | Batch workflow orchestration and dependency resolution | Architectural reference for evidence-processing pipelines; no workflow dependency needed for Demo 02 |
| [Confidence](https://github.com/spotify/confidence) | Apache-2.0 | Statistical analysis of A/B tests | Candidate for evaluation in engineering and listening studies; independently verify estimator assumptions and suitability |
| [Basic Pitch](https://github.com/spotify/basic-pitch) | Apache-2.0 | Audio-to-MIDI transcription with pitch-bend detection | Future research reference for computational music descriptors, restricted to authorized audio and separately approved research |
| [Pedalboard](https://github.com/spotify/pedalboard) | GPL-3.0 (repository metadata; GNU GPL v3 license text) | Digital audio processing | Future research reference; licensing and architectural review required before adoption or redistribution |

### Integration principles

The immediate 22-recording pilot does not require approximate search, distributed processing or acoustic analysis. Exhaustive scoring remains the reproducible retrieval baseline. If the catalog later grows, evaluate approximate retrieval using recall at k against exact results, runtime, memory, index construction cost and sensitivity to changing weights and eligibility filters. A retrieval library does not replace evidence checks, curatorial scoring or exact decision traces; approximate retrieval may omit valid candidates and must be identified as such.

Workflow tools should only be adopted when the complexity of a measured workload justifies them. Statistical tools must match the study design, including sample structure, randomization, missingness and multiple comparisons. Audio-processing libraries do not establish historical identity or subjective expressiveness merely by extracting a signal feature.

### Licensing and attribution

Apache-2.0 code may generally be used in an MIT-licensed project while retaining the third-party license, applicable copyright and NOTICE material, and marking modified files as required. The original MIT license does not relicense third-party code. GPL-3.0 components require particular review of distribution and combination obligations; do not incorporate them into a distributed build until the maintainer approves a compatible licensing strategy.

Before selecting a dependency, check the license at the exact version or commit, its transitive dependencies, model weights or datasets where applicable, and any required notices. Record versions and evaluation results. The availability of open-source code does not license music catalogs, proprietary recommendation systems, trademarks, streaming APIs or third-party data. No scraping, audio extraction or model training on streaming content is authorized.

References to the original projects acknowledge their provenance; they do not imply sponsorship, endorsement or affiliation. This section is a technology watchlist, not a change to the approved roadmap or a commitment to integrate any library.

**Research status:** all four hypotheses remain open. No benchmark, calibrated descriptor study, AD experiment or AI-assisted extraction study is reported as completed.
