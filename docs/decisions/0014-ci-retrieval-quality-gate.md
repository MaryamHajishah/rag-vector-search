---
status: accepted
date: 2026-11-29
decision-makers: Maryam Hajishah
---

# CI quality gate: pgvector service, AI Act subset, recall@5 minimum 0.43

Recorded 11 Dec 2026 (retroactive). The question set and the minimum were superseded on 13 Dec 2026 by record 0022; the
rest is in force.

## Context and Problem Statement

A change to chunking, embedding or retrieval code can lower retrieval quality without breaking a unit test. CI on
GitHub should fail when that happens, within a free runner's time and without the 2,209-chunk corpus, whose HTML is
not committed (record 0001).

## Considered Options

* The gate setup: a `pgvector/pgvector:pg16` service container; the 759 AI Act legal-unit chunks committed in
  `eval/fixtures/aia_legal_unit.jsonl`; bge-small; pgvector HNSW; hybrid retrieval without the reranker; 16 questions in
  `eval/ci_questions.jsonl` (9 AI Act only, 7 cross-regulation questions scored on their AI Act article only)
  (`RESULTS.md`, "CI gate"). Measured by `make ci-local`: recall@5 0.5312, MRR 0.4688 (`RESULTS.md`, "CI gate";
  `eval/thresholds.yaml`).
* Minimum = measured minus 0.05, rounded down
* Minimum = measured minus 0.10, rounded down: 0.43
* The reranker in CI: left out to keep CI fast (project notes, 29 Nov 2026); it takes about 6 s per query on legal
  units on the laptop CPU (`RESULTS.md`, "Retrieval").
* The full three-act corpus in CI: not measured; the fixture is the AI Act part only.

## Decision Outcome

Chosen option: "AI Act fixture, hybrid without reranker, minimum 0.43", because one question going from 1 to 0 costs
1/16 = 0.0625 of recall@5, so a 0.05 margin would fail on a single near-tie flip (`eval/thresholds.yaml`). The
margin was changed from 0.05 to 0.10 on 29 Nov (project notes, 29 Nov 2026).

`.github/workflows/ci.yml` runs three jobs on pushes to `main` and on pull requests: `test` (pytest; the services
tests are skipped), `retrieval-gate` (`python eval/ci_gate.py`) and `image` (Docker build).

### Consequences

* Good, because a large retrieval regression fails the build; the first CI run on GitHub passed all three jobs in
  3 min 19 s (project notes, 29 Nov 2026).
* Good, because `make ci-local` runs the same gate against the compose Postgres; the project owner's rerun gave the same recall@5
  0.5312 and MRR 0.4688 (`RESULTS.md`, "CI gate").
* Bad, because the gate tests bge-small hybrid retrieval on the AI Act only, not the path the answers use (bge-base
  article mode over all three acts, record 0005), so a regression there is not caught.
* Bad, because with 16 questions and a 0.10 margin it only catches large drops.
* Bad, because embedding the fixture takes about a minute per run (63.0 s and 64.9 s; `RESULTS.md`, "CI gate").

## More Information

* After the superscript fix of 1 Dec the gate still passed with recall@5 0.5312 (`RESULTS.md`, "v2 retrieval
  improvements").
* The workflow warns that Node 20 is deprecated for `actions/checkout@v4`, `actions/setup-python@v5` and
  `actions/cache@v4` (project notes, 29 Nov 2026).
* Related: record 0003 (bge-base for answers), record 0005 (article mode).
