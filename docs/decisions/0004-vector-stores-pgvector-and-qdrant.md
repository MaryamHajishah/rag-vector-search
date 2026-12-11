---
status: accepted
date: 2026-11-28
decision-makers: Maryam Hajishah
---

# Vector stores: pgvector and Qdrant behind one VectorStore interface

Recorded 11 Dec 2026 (retroactive).

## Context and Problem Statement

The project started as a comparison of vector databases on the same chunks. Which stores and index types are built,
with which settings, and which one serves the answers? At 2,209 legal-unit chunks both stores also needed settings
that make them really use their approximate index.

## Considered Options

Legal-unit chunks, bge-small, vector mode, 32 answerable questions of eval set v1, top 10 (`RESULTS.md`,
"Retrieval"). Search latency is p50 / p95 in ms for the store call only. Rows marked † are from the project owner's rerun of
29 Nov.

| Store / index | Settings | recall@5 | MRR | overlap@10 with exact | Search ms |
|---|---|---|---|---|---|
| pgvector exact | no index | 0.646 | 0.601 | 1.000 | 12.4 / 15.4 |
| pgvector HNSW † | m 16, ef_construction 100, ef_search 64 | 0.646 | 0.601 | 0.997 | 4.0 / 4.2 |
| pgvector IVFFlat | lists 47, probes 1 | 0.490 | 0.443 | 0.518 | 3.4 / 3.9 |
| pgvector IVFFlat | lists 47, probes 7 | 0.646 | 0.602 | 0.927 | 3.7 / 4.2 |
| Qdrant HNSW † | m 16, ef_construct 100, hnsw_ef 64 | 0.646 | 0.601 | 1.000 | 5.0 / 8.6 |

Index settings and build times: `RESULTS.md`, "Index build".

## Decision Outcome

Chosen option: "both stores behind one `VectorStore` interface, pgvector HNSW for answers". Both stores hold the
same chunks and vectors behind `reset`, `upsert`, `search` and `delete` (`src/rvs/stores/base.py`), so every
retrieval mode runs on either. HNSW uses the same graph settings in both, so they are compared fairly. Answers use
pgvector HNSW (`RETRIEVAL_STORE=pgvector`, `RETRIEVAL_INDEX=hnsw` in `.env.example`).

Settings that came out of the measurements:

* pgvector ANN modes run with `SET LOCAL enable_seqscan = off`. At 2,209 rows the planner prices a full scan plus
  sort (cost 414.30) below the HNSW index (cost 645.21) and would otherwise search exactly (`RESULTS.md`, "Index
  build").
* Filtered pgvector queries use `iterative_scan = relaxed_order` for HNSW and IVFFlat, so a regulation filter still
  returns k rows (project notes, 28 Nov 2026). pgvector is 0.8.7 (`RESULTS.md`, "Setup").
* Qdrant `indexing_threshold` 1 KB and `full_scan_threshold` 10 KB. With the defaults, segments under 10,000 KB get no
  HNSW index; the 2,209 vectors are about 3,300 KB. With these values `indexed_vectors_count` is 2209 (`RESULTS.md`,
  "Index build"). Qdrant is pinned to v1.20.2 and queried over gRPC (project notes, 28 Nov 2026).
* IVFFlat uses lists = √rows and is searched with 1 probe and with √lists probes, to show the trade-off.
* overlap@10 against exact search judges an index, because recall@5 can move by chance (`RESULTS.md`, "Retrieval").

### Consequences

* Good, because HNSW in both stores returns almost the same lists as exact search (overlap@10 0.995 to 1.000), so
  the store choice does not change retrieval quality (`RESULTS.md`, "Retrieval"). In article mode both stores give
  the same recall@5 and MRR (`RESULTS.md`, "Final configuration, built in both stores").
* Bad, because two stores must be built and kept in step: `make index` builds 8 bge-small combinations and 2 bge-base
  stores, and `make sync` updates both (record 0015).
* Bad, because the planner override and the Qdrant thresholds are non-default settings that only make sense at this
  corpus size and must be revisited if it grows.
* Bad, because IVFFlat recall varies between builds (legal-unit probes 1 went from 0.536 to 0.490 between two builds;
  `RESULTS.md`, "Retrieval"), and a pgvector table keeps only one ANN index, so each mode is rebuilt before it runs.

## More Information

* Code: `src/rvs/stores/` (`base.py`, `pgvector_store.py`, `qdrant_store.py`, `build.py`).
* Search latency of the two HNSW stores is within run-to-run noise: p50 Qdrant 3.6 ms against pgvector 5.5 ms in the
  grid run, 5.0 ms against 4.0 ms in the rerun (`RESULTS.md`, "Retrieval").
* pgvector serves the answers because Postgres was already needed for the v1 keyword search (PostgreSQL full-text)
  and the CI gate runs a pgvector service (record 0014); Qdrant is the comparison store (project notes, 27 Nov 2026).
* Related: record 0005 (retrieval mode), record 0015 (incremental re-ingestion).
