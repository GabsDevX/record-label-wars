<img src="../assets/editorial/direction.svg" alt="Project direction — v0.4" width="100%">

[Home](../README.md) · [Origins](../docs/CONCEPT.md) · [Rules](../docs/RULES.md) · [Research](../docs/RESEARCH.md) · [Current direction](../docs/CURRENT_DIRECTION.md) · [Roadmap](../docs/ROADMAP.md) · [Matches](../experiments/README.md) · [Contribute](../CONTRIBUTING.md)

# Roadmap — Vol. I: Experimental Sessions (2026)

The aim of Record Label Wars is to develop a technology for creating, sharing and reproducing music-discovery experiences driven by explicit curatorial criteria. CCE is what I am building; music discovery is what I am investigating; the laboratory is where the two meet. Competition between record labels is the first application of the technology, and MusicBrainz, Spotify and Shazam are auxiliary resources rather than the product.

This roadmap sequences that work over a deliberately small universe. The demo numbering is a working proposal and may change as each stage reveals what the next one needs. It sets an order of work, not deadlines. Scope decisions remain governed by [the current direction](CURRENT_DIRECTION.md).

## Architecture

<img src="../assets/editorial/identity-map.svg" alt="Intended architecture: the Record Label Wars laboratory hosts two experiences, AD and RLW, which rely on the CCE engine for identification, eligibility, association and matching; MusicBrainz, Spotify and Shazam are auxiliary sources and references." width="100%">

**AD (Associative Discovery)** is discovery through musical relationships. **RLW (Record Label Wars)** is competitive listening between catalogs. Both rely on **CCE (Competitive Catalog Engine)**, which performs four functions in sequence:

| Function | Question it answers | State |
|---|---|---|
| Identification | Which recording, release and digital edition is this? | Demo 02 |
| Eligibility | Does this recording satisfy the declared scope and evidence requirements? | Implemented (Demo 01) |
| Association | How strongly, and why, are two recordings related? | Demo 03 |
| Matching | Which pairs or sequences make the best listening session under the constraints? | Implemented for supplied matrices (`src/matching.py`) |

External services sit below the engine and are subject to their own terms of use. MusicBrainz is a candidate source of release and recording metadata. Spotify is currently the playback destination for the published playlists. Shazam is a technological reference for recording identification; nothing in the project uses it, and any use of acoustic recognition would require a separate decision. This is the intended architecture, not a description of what is already built.

## Stages

| Stage | Name | Focus | State |
|---|---|---|---|
| — | Founding experiments | RLW-001 and RLW-002, first rules, matching algorithm | Carried out |
| Demo 01 | Eligibility Engine | Documentary eligibility | Implemented |
| Demo 02 | Catalog Identity & Evidence | Identity and reusable knowledge | Next priority |
| Demo 03 | Association Engine | Calibrated descriptors, similarity and associative discovery | Planned |
| Demo 04 | Curatorial Engine | Integration and session generation | Planned |
| Study E1 | Engineering Benchmark | Comparative assessment and continuation decision | Validation |
| Demo 05 | Listening Experience | Experimental listening interface | Conditional on E1 |
| Study E2 | Listening Validation | Assessment with real listeners | Validation |

### 1. Founding experiments

**State:** carried out as initial curatorial sessions.

Sun × Chess (RLW-001) and Philips/Polydor × Columbia/Epic (RLW-002) produced the first rules, the 121-score historical matrix and the exact matching algorithm. RLW-001 has a recorded individual result. RLW-002 has lineups and a matrix but no final result, and the eligibility of its recordings is still under audit. See [match records](../experiments/README.md).

### 2. Demo 01 — Eligibility Engine

**State:** implemented and merged into `main` (PR #10).

[`src/eligibility.py`](../src/eligibility.py) assesses each candidate against a declared period and label policy, using sourced claims about release year, label, original-release status and recording correspondence. Every criterion returns PASS, FAIL, CONFLICT, MISSING or UNRESOLVED. A candidate is ELIGIBLE only when every criterion passes with evidence reviewed by a person; a single FAIL on a criterion whose evidence has been reviewed makes it INELIGIBLE, even if other criteria are still pending. All other cases remain PENDING. Only the Evaldo Braga case carries evidence so far. Subsidiary and sister-label admission (Amendment 001) is not yet modeled. See [documentary eligibility](ELIGIBILITY.md).

### 3. Demo 02 — Catalog Identity & Evidence

**State:** next priority.

Establish the identity of the 22 pilot recordings: the work, the sound recording, the original release and the digital edition currently linked from the playlists, kept as separate entities. Evidence is stored in a reusable form so that eligibility, association and future matches cite the same records.

- **Deliverable:** a structured documentary base for the 22 recordings and a program that resolves each playlist entry to a recording and release, reporting conflicts instead of choosing silently.
- **Done when:** every pilot recording has an identity record with sources and a status (resolved, conflicting or pending), and the eligibility engine reads its claims from that base.

### 4. Demo 03 — Association Engine

**State:** planned.

Implement calibrated descriptors, typed musical relationships, configurable weights and reproducible score generation. Descriptors are assigned and documented by people, each with its provenance; the engine does not perform acoustic analysis, consistent with the current direction.

Reproducing a matrix mathematically says nothing about the quality of its inputs, so subjective descriptors are calibrated before they feed any score:

- a **controlled vocabulary** for each descriptor, with definitions, so that "vocal intensity" or "romantic ballad" mean the same thing to every contributor;
- **reference recordings** that anchor each point of a scale, chosen and documented in advance;
- **interpretive scales** with stated levels and examples, rather than free numeric judgments;
- **inter-rater agreement**: at least two contributors describe the same recordings independently, agreement is measured per descriptor (for example with Krippendorff's alpha), and descriptors with low agreement are revised or excluded before scoring.

- **Deliverable:** the descriptor vocabulary, scales and reference recordings; independent annotations of the pilot with agreement figures; and a new 11 × 11 matrix computed by the software from the calibrated descriptors and declared weights, published as a new version alongside the historical matrix, which remains unchanged.
- **Done when:** the new matrix can be regenerated from the repository alone, agreement is reported for every descriptor it uses, and its differences from the historical matrix are reported and explained.
- **Discovery case:** the pilot crosses two fixed lineups, so on its own it demonstrates RLW rather than AD. Demo 03 therefore also includes one small AD case: a single anchor recording outside the pilot, a small documented candidate pool, and ranked candidates with scores and reasons.

### 5. Demo 04 — Curatorial Engine

**State:** planned.

Connect identification, eligibility, association, selection and matching into one executable flow.

- **Deliverable:** a command that takes user-defined criteria (scope, weights, threshold) and produces a curatorial session: eligible candidates, pairs or sequence, scores, justifications and sources.
- **Done when:** the RLW-002 pilot can be regenerated end to end from declared criteria, with every decision traceable to evidence or to a stated parameter.

### 6. Study E1 — Engineering Benchmark

**State:** validation, immediately after Demo 04.

Run the [engineering study](RESEARCH.md#validation-proposed-in-direction-v03) at small scale before building an interface: CCE against a well-instructed general-purpose assistant on the same 22 recordings, tasks and criteria. This checks early whether verifiability and persistent rules make a measurable difference, instead of discovering it after five demos.

E1 is a decision point, not a formality. Its metrics and decision criteria are written down before it runs, and its outcome determines the next step:

- **Proceed** to Demo 05 if CCE shows a clear advantage in source-supported claims, eligibility violations or consistency, without unacceptable cost in human corrections or time.
- **Revise the engine** if the advantage is absent or limited to some functions: the weak stages are reworked and E1 is repeated before any interface is built.
- **Reconsider the approach** if the general-purpose assistant performs as well on every criterion; the result is recorded, and the direction is reviewed with the maintainer.

### 7. Demo 05 — Listening Experience

**State:** conditional on the outcome of Study E1.

A working interface for comparative listening, individual assessment and sharing of sessions, reachable by URL and independent of any conversational assistant.

- **Deliverable:** a web application that presents a curatorial session and records a listener's assessments.
- **Boundaries:** playback through links or official players of licensed services; no hosted audio; no collection of listener data without clear information and consent; GitHub remains the place for contribution and discussion.

### 8. Study E2 — Listening Validation

**State:** validation, after Demo 05.

Test the usefulness of CCE-generated sessions with real listeners, comparing them with conventional curation and with general-purpose assistants, following the protocols in the [research record](RESEARCH.md). No hypothesis of efficacy is assumed before this stage.

## A future operation

The intended use is a request made directly to the engine. In the illustration below, a listener names a reference artist, chooses a universe of discovery and sets the weight of each criterion.

| Parameter | Example value |
|---|---|
| Reference artist | Chosen by the listener |
| Discovery universe | A scope defined by label, period, country or genre |
| Vocal affinity | 40% |
| Musical style | 35% |
| Interpretive expressiveness | 25% |

The expected result is a set of musically associated candidates, each with a calculated score, the reasons behind it, sources and listening references. The controls only illustrate the parameters; the association engine has not been built, and these weights are examples, distinct from the 37.5/25/37.5 weights reported for the historical matrix.

The goal is to let other people reproduce, computationally, a path similar to the one that led me from Roy Hamilton to Evaldo Braga, and to find relationships that nobody had noticed before.

## Not in scope for Vol. I

Vol. I does not include a streaming platform, training an AI model, importing millions of tracks, a social network or a competitor to Spotify. The task is to show that the architecture works at reduced scale.

| Immediate scope | |
|---:|---|
| 22 | recordings |
| 121 | possible cross-side pairs |
| 1 | pilot experiment (RLW-002) |

If identification, eligibility, association and reproducible matching hold up in this small universe, the project will have a technical base worth extending.
