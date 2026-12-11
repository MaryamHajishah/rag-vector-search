---
status: accepted
date: 2026-11-28
decision-makers: Maryam Hajishah
---

# Chunking by legal unit; fixed 510-token windows kept as the comparison

Recorded 11 Dec 2026 (retroactive).

## Context and Problem Statement

Retrieval and citations work on chunks. The chunks must fit the embedding model's 512-token input without
truncation, and a citation should point at something a reader can find in the act. Should chunks follow the
structure of the acts or be cut into fixed-size windows?

## Considered Options

* Legal units: one chunk per recital, per numbered article paragraph (an article without numbered paragraphs is one
  chunk) and per annex section; a context prefix (regulation, article, title); a unit above 512 tokens is split on
  sentence boundaries into parts (`...:p1`, `...:p2`)
* Fixed windows: the same text in reading order, 510 text tokens plus `[CLS]` and `[SEP]` (512 bge tokens), 64-token
  overlap, no prefix

Measured on 28 Nov 2026 with bge-small, vector mode, top 10, on the 32 answerable questions of eval set v1 (dev and
test together), `RESULTS.md`, "Retrieval":

| Strategy | Chunks | recall@5 | MRR | recall@5 with reranker (pgvector exact) |
|---|---|---|---|---|
| Legal unit | 2,209 | 0.646 | 0.601 | 0.677 |
| Fixed window | 645 | 0.464 | 0.453 | 0.604 |

Chunk counts are from `RESULTS.md`, "Corpus and chunks". The recall@5 and MRR values are the same on pgvector exact,
pgvector HNSW and Qdrant HNSW.

## Decision Outcome

Chosen option: "Legal units", because they scored higher recall@5 in vector mode on every store (0.646 against
0.464), and a recital, article paragraph or annex section is the unit people cite. Fixed windows stay in the v1
tables as the comparison.

### Consequences

* Good, because a chunk id such as `AIA:art:9:2` names the cited paragraph, so citations can be checked at paragraph
  level.
* Bad, because the two strategies differ in the prefix as well as in their boundaries, so the comparison does not
  isolate the boundary effect (`RESULTS.md`, "Corpus and chunks", states this).
* Bad, because one paragraph is often not the paragraph that holds the answer; the answer context later had to be
  widened to whole units (record 0006).
* Bad, because the chunker parses the EUR-Lex markup of each act, which needed its own fix: superscripts were lost
  (`10^25` stored as `1025` in `AIA:art:51:2`) until 1 Dec 2026, when one legal-unit chunk and 84 fixed windows
  changed (`RESULTS.md`, "v2 retrieval improvements").

## More Information

* Code: `src/rvs/ingest/chunk.py` (`MAX_TOKENS = 512`, `WINDOW = 510`, `OVERLAP = 64`), `make chunk`.
* No chunk is over 512 tokens and none is empty (`RESULTS.md`, "Corpus and chunks").
* The 32 questions were drafted and checked by LLMs, not a legal expert (`README.md`, "Eval set").
* Related: record 0001 (corpus), record 0003 (embeddings), record 0006 (context assembly).
