<img src="../assets/editorial/direction.svg" alt="Project direction — v0.4" width="100%">

[Home](../README.md) · [Origins](../docs/CONCEPT.md) · [Rules](../docs/RULES.md) · [Research](../docs/RESEARCH.md) · [Current direction](../docs/CURRENT_DIRECTION.md) · [Roadmap](../docs/ROADMAP.md) · [Matches](../experiments/README.md) · [Contribute](../CONTRIBUTING.md)

# Current direction — v0.4 (28 November 2026)

This document consolidates the decisions I made after the two concept documents that preceded the repository: *Record Label Wars — Competitive Catalog Engine* (v0.1) and *AD/CCE — Relatório de Implementação e Validação* (Implementation and Validation Report, v0.2). Both remain records of the project's evolution, but not specifications: where this text differs from them, this text prevails. Nothing here describes a validated product, and changes of scope require my approval. Version 0.4 adds the project thesis and the [Vol. I roadmap](ROADMAP.md) to the decisions of v0.3, which remain in force except where noted below.

## Project thesis — decision of 28 November 2026

The aim of Record Label Wars is to develop a technology for creating, sharing and reproducing music-discovery experiences driven by explicit curatorial criteria. CCE is the object of development and music discovery is the object of investigation; the laboratory is where the two meet. Competition between record labels is the first application of that technology. MusicBrainz, Spotify, Shazam and similar services are auxiliary resources, never the product.

The thesis gives the project a technical centre without changing its character. It is still an open laboratory with no commercial plan, and the boundaries below still apply.

## Identity and boundaries

Record Label Wars is an open, recreational laboratory, independent of my other projects. I do not intend to turn it into another startup or let it compete for attention with my principal work. There is no monetization plan in progress, affiliation, partnership, authorized commercial integration or delivery schedule. The MIT license covers only the original code; it does not transfer third-party rights and, like any MIT license, allows others to reuse the code, including for commercial purposes.

The project grew out of curiosity and the pleasure of listening, without any academic requirement behind it. Competition is an optional format. I am interested in investigating listeners' autonomy to follow meaningful musical relationships and share their discoveries with others. The Football Manager analogy helped me think about lineups and rules, but does not imply building a complete game.

## Naming — decision of 28 November 2026

I retained **Record Label Wars** as the name of the repository, the laboratory and the competitive format. *Wars* denotes artistic rivalry in a figurative sense. **CCE (Competitive Catalog Engine)** is the name of the technical core under development, and **AD (Associative Discovery)** is the name of the discovery format. AD and RLW are distinct, complementary experiences that may eventually use the same core. This distinction is conceptual and does not mean that every module already exists.

If CCE is eventually published as an independent API or library, it may acquire an identity of its own without renaming the laboratory or rewriting its history. This decision does not change the v0.1 rules, RLW identifiers, playlists, matrices, results or licenses, and does not establish a commercial plan.

## AD, CCE and RLW

<img src="../assets/editorial/identity-map.svg" alt="Intended architecture: AD and RLW rely on the CCE engine for identification, eligibility, association and matching; MusicBrainz, Spotify and Shazam are auxiliary sources and references." width="100%">

**AD (Associative Discovery)** is discovery and rediscovery guided by explicit relationships between recordings, artists or contexts. In the original experimental design, the format requires an anchor familiar to the listener and an unfamiliar destination. Rediscovery of forgotten repertoire was proposed as a later extension and is not part of the original test.

**CCE (Competitive Catalog Engine)** is the engine, independent of the experiences that use it, responsible for identification, eligibility, association, selection, grouping and matching under constraints. Compatibility in CCE never means artistic superiority.

**RLW (Record Label Wars)** is the first community-oriented, competitive experience, organized through versioned rules, lineups and human adjudication. Seasons and ongoing social participation are possibilities, not available features.

## Decisions subsequent to the concept documents

1. **Primary audience.** The project is intended first for enthusiasts exploring influences, eras, artists and record labels. Supporting novice listeners and creating alongside experienced musicians are possible directions, but specialized acoustic analysis is not an MVP requirement.
2. **Documented knowledge.** Relationships between recordings are typed: historical influence, label affiliation, recording version, aesthetic association and cultural context. A subjective association does not establish influence. Each relationship records sources, authorized excerpts or paraphrases, discrepancies and uncertainty. An AI model's verbal confidence does not count as evidence.
3. **Recording identity.** Works, sound recordings, releases and digital editions are distinct entities. ISRC, ISWC, catalog numbers, UPC/EAN and external identifiers refer to different entities, and none alone establishes ownership or acoustic identity. Matching metadata across several databases does not mean those databases are independent sources.
4. **Streaming services.** Spotify and other services are external playback destinations, not historical authorities. The prototype uses public hyperlinks and does not require an API, embedded player, hosted audio, acoustic extraction, scraping or training on streaming content. Any future integration depends on review and applicable authorization. A public link does not constitute a license for commercial use or data collection.
5. **Community.** Community here means participation around repertoire: matches, criteria, comments and documented contributions, respecting participants' privacy. Audience size is not the objective. Each listener may use their preferred playback service. A dedicated community interface is deferred; for now, the environment is GitHub.
6. **Benchmark.** CCE must be compared with a well-instructed general-purpose assistant connected to a catalog, not merely with a conventional playlist. Spotify already recommends music, and the project claims neither novelty nor superiority without that comparison. The difference I intend to demonstrate lies in verifiability, persistent rules and the curatorial agency of the person assembling the match.
7. **Immediate scope.** Current work is limited to documenting existing experiments and building a small proof of concept for identification, provenance, eligibility, association and matching over the 22-recording pilot. A dedicated API, extensive knowledge graph, social features, MIR and embeddings are deferred, contingent on demonstrated utility, available resources and appropriate rights.
8. **Roadmap (added in v0.4).** Development follows the [Vol. I roadmap](ROADMAP.md): eligibility (Demo 01, implemented), catalog identity and evidence (Demo 02), association with calibrated descriptors (Demo 03), the end-to-end curatorial flow (Demo 04), an engineering benchmark against a general-purpose assistant (Study E1), a listening interface (Demo 05) and validation with listeners (Study E2). The listening interface is the one change to decision 7: a frontend is no longer deferred indefinitely, but it is conditional on the outcome of Study E1 and bound by the limits stated in the roadmap. Descriptors in Demo 03 are assigned by people and calibrated for inter-rater agreement; acoustic analysis still requires a separate decision.

## Current status

The experimental rules remain at v0.1. The v0.3 and v0.4 consolidations change the direction of research and development, not the rules of matches already recorded.

The records of both matches, the 121-value curatorial matrix, exact assignment for small matrices, the documentary eligibility engine ([Demo 01](ELIGIBILITY.md)) and automated tests are implemented. The RLW-002 interleaved playlist was verified during the original experience (v0.1 document, p. 7); it follows sequential interleaving and is not the result of optimization or acoustic analysis. Historical auditing, recovery of the original descriptors, verification of the recording masters (the relationship between each digital edition and the original recording) and listener tests remain pending.

## Next minimum deliverable

The 22 RLW-002 recordings are the pilot dataset for documentation and testing, not a training corpus. The next deliverable is Demo 02, catalog identity and evidence: an identity record for each pilot recording, with sources and status, that the eligibility engine and later stages can cite. Beyond it, the objective remains to document a small set of relationships and eligibility decisions, reproduce the mathematical results and retain the possibility of unmatched candidates. No relationship or recording will be approved without sufficient evidence, and no dependency, automated collection or new product enters the project without demonstrated need.

See also the [roadmap](ROADMAP.md), [research and validation](RESEARCH.md), [rules](RULES.md), [documentary eligibility](ELIGIBILITY.md) and [match records](../experiments/README.md).
