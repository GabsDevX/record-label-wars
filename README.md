<picture>
  <source media="(max-width: 600px)" srcset="assets/editorial/cover-mobile.svg">
  <img src="assets/editorial/cover.svg" alt="Record Label Wars — comparative listening, curation and algorithms" width="100%">
</picture>

<p align="center"><code>Python 3.10+</code> &nbsp; <code>MIT</code> &nbsp; <code>Open music research</code></p>

<p align="center"><a href="https://gabsdevx.github.io/record-label-wars/"><strong>CCE Live Lab — Interactive matching experiment</strong></a> &nbsp; · &nbsp; <a href="#live-lab">Local preview</a></p>

Record Label Wars is an open laboratory for musical experimentation, bringing together repertoire discovery, the history of the recording industry, curation, comparative listening and combinatorial optimization.

The project grew out of an investigation into aviation that led me to Elvis Presley's Lockheed JetStar. An interest in his life, the management of his career and his musical influences led me to Roy Hamilton, an American rhythm and blues and gospel singer whose interpretations influenced Elvis, particularly in his ballads.

Hamilton's vocal intensity and dramatic delivery reminded me of Evaldo Braga, a Brazilian singer known as "O Ídolo Negro" (The Black Idol), who rose to national prominence in the early 1970s with his romantic repertoire. The affinity I perceived between the two performers sparked my interest in the aesthetic connections between Brazilian and American music, as well as the record labels that helped shape those traditions.

This exploration produced the first comparative selections, the formulation of curatorial criteria and, eventually, an investigation into computational methods for selecting and matching recordings.

Each match brings together two catalogs defined by label, period and, where applicable, country. The lineups are heard through licensed streaming services; the repository holds the criteria, lineups, compatibility matrix, code and outstanding documentary questions. The playlists can be enjoyed on their own. Readers who wish to explore further will find the rules, data and methodology here.

## Matches and playlists

<img src="assets/editorial/rlw-001.svg" alt="RLW-001: Sun Records versus Chess Records, 1954–1959, 22 tracks; individual ratings of 4.8 and 4.5." width="100%">

[▶ Sun Records](https://open.spotify.com/playlist/1I91FvwNp7GT2vRvBDQJe7) &nbsp; · &nbsp; [▶ Chess Records](https://open.spotify.com/playlist/7skDXFwPbz3AzZkC1pFrvO) &nbsp; · &nbsp; [Match record](experiments/README.md#rlw-001--sun--chess-19541959)

Memphis rockabilly and rock and roll meet Chicago electric blues, doo-wop and R&B in the latter half of the 1950s. Eleven artists per side, one recording per artist. In the listening session that concluded the match, Sun received 4.8 and Chess 4.5. These are one listener's ratings, not a collective score, and further listening sessions using the same selection can be added to the record.

<img src="assets/editorial/rlw-002.svg" alt="RLW-002: Philips / Polydor (Brazil) versus Columbia / Epic (USA), 1971–1973; 22 tracks." width="100%">

[▶ Philips / Polydor (BR)](https://open.spotify.com/playlist/60jvqMWapfyrHSNcI1fffV) &nbsp; · &nbsp; [▶ Columbia / Epic (US)](https://open.spotify.com/playlist/1ukdrPz3411V4DVRdXadHa) &nbsp; · &nbsp; [▶ Listen to the interleaved playlist](https://open.spotify.com/playlist/6mijWmPLUiOatLceRoyw2V)

Two segments of the recording industry between 1971 and 1973: Philips/Polydor in the Brazilian market and Columbia/Epic in the American market. The Brazilian selection ranges from Evaldo Braga to Luiz Melodia, encompassing MPB, soul, rock and romantic song; the American selection ranges from The Manhattans to Loggins & Messina, spanning soul, rock, country and pop. There are eleven artists per side, arranged into eleven rounds of comparative listening. The interleaved playlist contains all 22 tracks, approximately 84 minutes, in the original lineup order, without optimization. The final result has yet to be recorded, and the discographic eligibility of each recording remains under audit.

[Lineups, criteria and history](experiments/README.md) · [Propose a match](https://github.com/GabsDevX/record-label-wars/issues/new)

## AD, RLW and CCE

The aim of the project is a technology for creating, sharing and reproducing music-discovery experiences driven by explicit curatorial criteria. That technology is CCE; the experiences built on it are AD and RLW, and competition between record labels is the first of them.

<img src="assets/editorial/identity-map.svg" alt="Intended architecture: the Record Label Wars laboratory hosts two experiences, AD and RLW, which rely on the CCE engine for identification, eligibility, association and matching; MusicBrainz, Spotify and Shazam are auxiliary sources and references." width="100%">

- **AD — Associative Discovery:** discovery through explicit artistic, historical or cultural relationships between recordings, artists and contexts. In the original experimental design, a recording familiar to the listener serves as an anchor for an unfamiliar one. Rediscovering forgotten repertoire was proposed as a later extension.
- **RLW — Record Label Wars:** curatorial matches with a defined scope, lineups, versioned rules and human judgment. *Wars* denotes artistic rivalry in a figurative sense; voting and scores are optional.
- **CCE — Competitive Catalog Engine:** the engine behind both, organized in four functions: identification, eligibility, association and matching. Eligibility and matching are implemented; identification and association are the next stages. If it eventually becomes an independent API or library, it may acquire a name of its own without altering the laboratory's history.

The difficult part is translating a listener's intentions into explicit criteria without confusing musical affinity with artistic superiority. Labels, periods, recording versions and documentary evidence determine whether a recording may enter the lineup; descriptors and weights guide the choice of its counterpart. MusicBrainz, Spotify and Shazam are auxiliary sources or references, each under its own terms; none of them is the product.

## Matching experiment

<img src="assets/editorial/experiment.svg" alt="11 × 11 matrix: sequential 548; full optimum 612; threshold 50, 527 points across seven pairs." width="100%">

In RLW-002, a matrix of 121 curatorial scores, with each Brazilian artist assessed against each American artist, feeds a maximum-weight bipartite assignment. The prototype solves the problem through exact dynamic programming and allows recordings to remain unmatched when no counterpart reaches the threshold, rather than filling the bracket with weak matches.

| Assignment | Points | Pairs |
|---|---:|---:|
| Sequential | 548 | 11 |
| Full optimum | 612 | 11 |
| Threshold 50, optional pairs | 527 | 7 |

The calculation from the matrix is reproducible; the generation of the scores is not, because the original manual descriptors were not preserved. The scores are illustrative: no acoustic analysis, model training or listener validation has been performed, and historical eligibility remains under audit.

[Methodology and results](docs/RESEARCH.md) · [JSON matrix](experiments/rlw-002-matrix.json) · [Code](src/matching.py)

## Running locally

The code runs on Python 3.10 or later and has no external dependencies.

```bash
git clone https://github.com/GabsDevX/record-label-wars.git
cd record-label-wars
python src/matching.py
python src/matching.py --threshold 50
python src/eligibility.py --input experiments/rlw-002-eligibility.json
python -m unittest discover -s tests -v
```

Another matrix in the same format can be evaluated with:

```bash
python src/matching.py --matrix another-matrix.json
```

## Roadmap and ongoing research

Development follows the [Vol. I roadmap](docs/ROADMAP.md), which works over the 22 RLW-002 recordings as a pilot. The eligibility engine (Demo 01) is implemented; the next stage is catalog identity and evidence (Demo 02), followed by the association engine with calibrated descriptors, the end-to-end curatorial flow, an engineering benchmark that decides whether to proceed, and, depending on its outcome, a listening interface. Two questions guide this work. First, whether curation supported by sources and persistent rules offers something a well-instructed conversational assistant does not. Second, whether listening in pairs, with or without a competitive framework, actually changes the discovery experience.

| Document | Contents |
|---|---|
| [CONCEPT](docs/CONCEPT.md) | Project origins and principles |
| [CURRENT_DIRECTION](docs/CURRENT_DIRECTION.md) | Current direction and decisions subsequent to the concept documents |
| [ROADMAP](docs/ROADMAP.md) | Architecture, demo sequence and scope of Vol. I |
| [ELIGIBILITY](docs/ELIGIBILITY.md) | Documentary eligibility engine (Demo 01) |
| [RULES](docs/RULES.md) | Match rules |
| [RESEARCH](docs/RESEARCH.md) | Methods, results, limitations and validation protocols |
| [RESEARCH THESIS](docs/RESEARCH_THESIS.md) | Technical hypotheses, measurement prospectus and open-source technology candidates |
| [Experiments](experiments/README.md) | Match records and unresolved documentary questions |
| [AGENTS](AGENTS.md) | Instructions for AI agents working in the repository |

## Contributions

Contributions can take many forms. Anyone who has listened to a match can record an assessment or a discovery it prompted. Readers with discographic knowledge can correct a date, label or version. Musicians can propose finer descriptors than those used in the first matrix, and programmers can test alternative matching methods against the same data.

The starting point is [an issue](https://github.com/GabsDevX/record-label-wars/issues/new); the [contribution guide](CONTRIBUTING.md) describes formats and considerations, and the [Code of Conduct](CODE_OF_CONDUCT.md) sets community standards. For now, GitHub is the only collaborative environment: there is no persistent collective voting system or dedicated listening application.

---

Original code under the [MIT](LICENSE) license, which does not cover third-party rights in recordings, compositions, artwork or trademarks. An independent project with no affiliation with record labels or platforms and no current commercial plan. Music is heard through licensed external services (the current links point to Spotify); the repository does not host audio, and the prototype uses no streaming API. Public playlist visibility for other accounts has not yet been confirmed.

<sub>GabsDevX / Record Label Wars</sub>
