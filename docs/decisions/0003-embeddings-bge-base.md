---
status: accepted
date: 2026-12-01
decision-makers: Maryam Hajishah
---

# Embeddings: bge-base-en-v1.5; bge-small superseded, bge-large rejected

Recorded 11 Dec 2026 (retroactive).

## Context and Problem Statement

Eval set v1 and the v2 baseline used `BAAI/bge-small-en-v1.5` (384 dimensions). On the 40 answerable dev questions
of eval set v2 it reached recall@5 0.692 and MRR 0.571 (`RESULTS.md`, "v2 baseline (100 questions)"), against a
target of 0.85 and 0.75 (record 0011). Would a larger model of the same family find better candidates?

## Considered Options

Dev split of eval set v2, 40 answerable questions, exact search in numpy over cached vectors, plain chunk lists
(`RESULTS.md`, "v2 retrieval improvements", dev table; rows also in `eval/results/tune_dev.jsonl`):

| Model | Dimensions | recall@5 | MRR | recall@20 | recall@50 | Embedding time for 2,209 chunks |
|---|---|---|---|---|---|---|
| bge-small-en-v1.5 | 384 | 0.692 | 0.571 | 0.858 | 0.950 | 131.9 s |
| bge-base-en-v1.5 | 768 | 0.742 | 0.656 | 0.875 | 0.946 | 525.7 s |
| bge-large-en-v1.5 | 1024 | 0.662 | 0.621 | 0.850 | 0.900 | 1,586.8 s |

The bge-small time is from `make embed` on 28 Nov (`RESULTS.md`, "Embedding"); the other two are from the same dev
table section. With article selection the order holds: for "articles, recitals x0.9" without BM25, bge-base reaches
recall@5 0.787 and MRR 0.762 against 0.729 and 0.704 for bge-small (same table).

## Decision Outcome

Chosen option: "bge-base-en-v1.5", because it had the highest dev recall@5 and MRR on its own and in the article
selection rows. bge-large scored below bge-base on recall@5, MRR, recall@20 and recall@50 and took about three times
the embedding time (`RESULTS.md`, "v2 retrieval improvements"), so it was rejected.

bge-small is superseded for answers. It stays for the v1 tables and for the CI gate (record 0014).

### Consequences

* Good, because the article mode built on it (record 0005) raised test recall@5 from 0.658 to 0.789 and MRR from
  0.641 to 0.737 (`RESULTS.md`, "Final configuration, built in both stores").
* Bad, because the corpus takes 525.7 s to embed instead of 131.9 s on this CPU, and the 768-dimension vectors need
  their own tables and collections (`chunks_legal_unit_bge_base`).
* Bad, because bge-base cosines are lower than bge-small ones: the refusal threshold 0.7229, calibrated on
  bge-small, would refuse 24 of 40 answerable dev questions and had to be replaced (record 0009).
* Bad, because the CI gate still embeds with bge-small, so it does not test the model the answers use.

## More Information

* Code: `src/rvs/ingest/embed.py`, `make embed` (both models), `make index` (the `bge_base` stores).
* bge-large was tried because bge-base's dev recall@50 (0.946) was below 0.97, the value the retrieval plan set in
  advance as the trigger for a larger model (project notes, 1 Dec 2026).
* Choosing among 48 selection rows on 40 dev questions overfits a little; test was expected to be below dev
  (`RESULTS.md`, "v2 retrieval improvements").
* Related: record 0005 (retrieval), record 0009 (refusal floor).
