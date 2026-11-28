<img src="../assets/editorial/direction.svg" alt="Project direction — v0.3" width="100%">

[Home](../README.md) · [Origins](../docs/CONCEPT.md) · [Rules](../docs/RULES.md) · [Research](../docs/RESEARCH.md) · [Current direction](../docs/CURRENT_DIRECTION.md) · [Matches](../experiments/README.md) · [Contribute](../CONTRIBUTING.md)

# Current direction — v0.3 (28 November 2026)

This document consolidates the decisions I made after the two concept documents that preceded the repository: *Record Label Wars — Competitive Catalog Engine* (v0.1) and *AD/CCE — Relatório de Implementação e Validação* (Implementation and Validation Report, v0.2). Both remain records of the project's evolution, but not specifications: where this text differs from them, this text prevails. Nothing here describes a validated product, and changes of scope require my approval.

## Identity and boundaries

Record Label Wars is an open, recreational laboratory, independent of my other projects. I do not intend to turn it into another startup or let it compete for attention with my principal work. There is no monetization plan in progress, affiliation, partnership, authorized commercial integration or delivery schedule. The MIT license covers only the original code; it does not transfer third-party rights and, like any MIT license, allows others to reuse the code, including for commercial purposes.

The project grew out of curiosity and the pleasure of listening, without any academic requirement behind it. Competition is an optional format. I am interested in investigating listeners' autonomy to follow meaningful musical relationships and share their discoveries with others. The Football Manager analogy helped me think about lineups and rules, but does not imply building a complete game.

## Naming — decision of 28 November 2026

I retained **Record Label Wars** as the name of the repository, the laboratory and the competitive format. *Wars* denotes artistic rivalry in a figurative sense. **CCE (Competitive Catalog Engine)** is the name of the technical core under development, and **AD (Associative Discovery)** is the name of the discovery format. AD and RLW are distinct, complementary experiences that may eventually use the same core. This distinction is conceptual and does not mean that every module already exists.

If CCE is eventually published as an independent API or library, it may acquire an identity of its own without renaming the laboratory or rewriting its history. This decision does not change the v0.1 rules, RLW identifiers, playlists, matrices, results or licenses, and does not establish a commercial plan.

## AD, CCE and RLW

<img src="../assets/editorial/identity-map.svg" alt="CCE core under development; AD discovery and RLW competitive experience." width="100%">

**AD (Associative Discovery)** is discovery and rediscovery guided by explicit relationships between recordings, artists or contexts. In the original experimental design, the format requires an anchor familiar to the listener and an unfamiliar destination. Rediscovery of forgotten repertoire was proposed as a later extension and is not part of the original test.

**CCE (Competitive Catalog Engine)** is the engine, independent of the experiences that use it, responsible for eligibility, association, selection, grouping and matching under constraints. Compatibility in CCE never means artistic superiority.

**RLW (Record Label Wars)** is the first community-oriented, competitive experience, organized through versioned rules, lineups and human adjudication. Seasons and ongoing social participation are possibilities, not available features.

## Decisions subsequent to the concept documents

1. **Primary audience.** The project is intended first for enthusiasts exploring influences, eras, artists and record labels. Supporting novice listeners and creating alongside experienced musicians are possible directions, but specialized acoustic analysis is not an MVP requirement.
2. **Documented knowledge.** Relationships between recordings are typed: historical influence, label affiliation, recording version, aesthetic association and cultural context. A subjective association does not establish influence. Each relationship records sources, authorized excerpts or paraphrases, discrepancies and uncertainty. An AI model's verbal confidence does not count as evidence.
3. **Recording identity.** Works, sound recordings, releases and digital editions are distinct entities. ISRC, ISWC, catalog numbers, UPC/EAN and external identifiers refer to different entities, and none alone establishes ownership or acoustic identity. Matching metadata across several databases does not mean those databases are independent sources.
4. **Streaming services.** Spotify and other services are external playback destinations, not historical authorities. The prototype uses public hyperlinks and does not require an API, embedded player, hosted audio, acoustic extraction, scraping or training on streaming content. Any future integration depends on review and applicable authorization. A public link does not constitute a license for commercial use or data collection.
5. **Community.** Community here means participation around repertoire: matches, criteria, comments and documented contributions, respecting participants' privacy. Audience size is not the objective. Each listener may use their preferred playback service. A dedicated community interface is deferred; for now, the environment is GitHub.
6. **Benchmark.** CCE must be compared with a well-instructed general-purpose assistant connected to a catalog, not merely with a conventional playlist. Spotify already recommends music, and the project claims neither novelty nor superiority without that comparison. The difference I intend to demonstrate lies in verifiability, persistent rules and the curatorial agency of the person assembling the match.
7. **Immediate scope.** Current work is limited to documenting existing experiments and building a small proof of concept for provenance, eligibility and matching. A dedicated API, extensive knowledge graph, frontend, social features, MIR and embeddings are deferred, contingent on demonstrated utility, available resources and appropriate rights.

## Current status

The experimental rules remain at v0.1. The v0.3 consolidation changes the direction of research, not the rules of matches already recorded.

The records of both matches, the 121-value curatorial matrix, exact assignment for small matrices and automated tests are implemented. The RLW-002 interleaved playlist was verified during the original experience (v0.1 document, p. 7); it follows sequential interleaving and is not the result of optimization or acoustic analysis. Historical auditing, recovery of the original descriptors, verification of the recording masters (the relationship between each digital edition and the original recording) and listener tests remain pending.

## Next minimum deliverable

The 22 RLW-002 recordings will be the pilot dataset for documentation and testing, not a training corpus. The objective is to document a small set of relationships and eligibility decisions, with sources and the status of each; reproduce the mathematical results; and retain the possibility of unmatched candidates. No relationship or recording will be approved without sufficient evidence, and no dependency, automated collection or new product enters the project without demonstrated need.

See also [research and validation](RESEARCH.md), [rules](RULES.md) and [match records](../experiments/README.md).
