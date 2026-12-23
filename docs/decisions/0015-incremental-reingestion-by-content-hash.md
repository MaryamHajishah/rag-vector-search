---
status: accepted
date: 2026-11-29
decision-makers: Maryam Hajishah
---

# Incremental re-ingestion by content hash

Recorded 11 Dec 2026 (retroactive).

## Context and Problem Statement

When the chunk file changes (a parser fix, a new version of an act), both stores must match it again. Re-embedding
the 2,209 legal-unit chunks takes 131.9 s on this CPU (`RESULTS.md`, "Embedding"). Can the stores be updated in
place, touching only what changed?

## Considered Options

Measured on the real legal-unit table and collection, 29 Nov 2026 (`RESULTS.md`, "Incremental re-ingestion"):

* Full rebuild: embedding all 2,209 legal-unit chunks takes 131.9 s; reloading pgvector and building HNSW takes about
  1.1 s (from `make index`).
* Sync by content hash: compare `chunk_id -> content_hash` of the chunk file with each store; embed and upsert only
  new and changed chunks, delete removed ones. One changed paragraph took 0.14 s in pgvector (one text embedded, one
  row upserted, one deleted), excluding 6.2 s to load the embedding model once.

## Decision Outcome

Chosen option: "sync by content hash" (`make sync`), because the cost of a change is the embedding work, and sync
embeds only the changed text. In the test (one word changed in GDPR:art:6:1, the line GDPR:art:94:2 deleted, then the
original restored) both stores reported the expected counts at every step, and afterwards held the same 2,209 chunk
ids and hashes as before, with recall@5 0.646 and MRR 0.601 in both (`RESULTS.md`, "Incremental re-ingestion").

### Consequences

* Good, because a one-paragraph change takes a fraction of a second instead of re-embedding the corpus.
* Good, because each text is embedded at most once: the embedding cache is shared by both stores and both strategies.
* Bad, because IVFFlat lists are not retrained on insert, so sync only warns for a table with an IVFFlat index.
* Bad, because the embedding cache keeps vectors of old texts, so it grows over time.
* Bad, because it is one more code path to keep correct, with its own services test.

## More Information

* Code: `src/rvs/ingest/sync.py`. `make sync` runs it for the bge-small and the bge-base legal-unit stores
  (`Makefile`).
* At this corpus size the database writes are cheap either way, so the saving is the embedding work (`RESULTS.md`,
  "Incremental re-ingestion").
* Related: record 0004 (stores).
