---
status: accepted
date: 2026-12-01
decision-makers: Maryam Hajishah
---

# Retrieval: article mode (bge-base + BM25 x0.25, weighted RRF, recitals x0.9, one result per article, no reranker)

Recorded 11 Dec 2026 (retroactive).

## Context and Problem Statement

The v2 baseline (bge-small, vector mode) reached recall@5 0.692 and MRR 0.571 on dev, 0.658 and 0.641 on test
(`RESULTS.md`, "v2 baseline (100 questions)"), against targets of 0.85 and 0.75 (record 0011). Recitals filled
0.405 of the dev top 5 (same section), and a perfect reordering of the top 50 would reach only 0.841 on the 22 new
answerable test questions (same section, recall@50), so the candidate list had to improve as well as its order.

## Considered Options

All options were chosen on the 40 answerable dev questions of eval set v2, with exact search in numpy over cached
vectors (`RESULTS.md`, "v2 retrieval improvements", dev table; rows in `eval/results/tune_dev.jsonl`). Candidates
are the top 50 of the vector list and of BM25 (`rank_bm25`), fused with weighted reciprocal rank fusion (k = 60,
vector weight 1). The dev table has 61 rows (counted from `RESULTS.md` on 11 Dec 2026); the deciding ones:

| Candidates | Selection | recall@5 | MRR |
|---|---|---|---|
| bge-small alone (the v2 baseline) | chunks | 0.692 | 0.571 |
| BM25 alone | chunks | 0.392 | 0.392 |
| bge-base alone | chunks | 0.742 | 0.656 |
| bge-base | articles, recitals x0.95 | 0.767 | 0.779 |
| bge-base + BM25 x0.25 | articles, recitals x0.9 | 0.825 | 0.719 |
| bge-base + BM25 x0.25 | articles, max 1 recital, rerank top 10 | 0.829 | 0.665 |
| bge-base + BM25 x1.0 | articles, max 1 recital, rerank top 10 | 0.775 | 0.662 |

The v1 reranked mode on the v2 dev split, for comparison: recall@5 0.675, MRR 0.669 (`RESULTS.md`, "Retrieval, v2",
pgvector HNSW hybrid_rerank).

Regulation rules, tried on 1 Dec on top of the chosen row (`RESULTS.md`, "v2 retrieval improvements", regulation
rules table; pgvector HNSW): a, no rule: recall@5 0.838, MRR 0.719; b, the best result of every regulation a question
names put into the top 5: 0.838, 0.719; c, b plus other regulations' scores x0.9 when one is named: 0.850, 0.719.

Decision rule: the best dev recall@5, ties decided by MRR, then latency, was set before the runs. The tie margin
(dev recall@5 differences under 0.025, one question of 40, count as ties) was fixed on 30 Nov, after the dev rows had
been seen, when the two best rows were within one question of each other (project notes, 30 Nov 2026; the margin is
stated in `RESULTS.md`, "v2 retrieval improvements").

## Decision Outcome

Chosen option: "bge-base + BM25 x0.25, recitals x0.9, one result per article, no reranker" (the `article` mode),
because the best reranker row (0.829) is within 0.025 of it, so the tie goes to the higher MRR (0.719 against
0.665), and the reranker costs a median 3.7 s per query. The regulation rules were rejected: b never fired on dev
(every question naming two regulations already had both in its top 5), and c gained one expected key in one
question (q79) through a detection miss, which is a tie under the rule.

Test split, run once with this configuration (`RESULTS.md`, "Final configuration, built in both stores"):

| Split | Answerable | recall@5 | MRR | recall@10 |
|---|---|---|---|---|
| dev (pgvector HNSW) | 40 | 0.838 | 0.719 | 0.912 |
| test | 38 | 0.789 | 0.737 | 0.855 |
| test, the 30 questions new in v2 | 22 | 0.773 | 0.758 | 0.818 |

### Consequences

* Good, because test recall@5 rose by 0.131 and MRR by 0.096 over the v2 baseline, at a median end-to-end retrieval
  time of 72.7 ms on pgvector (`RESULTS.md`, "Final configuration, built in both stores").
* Bad, because recall@5 misses 0.85 and MRR misses 0.75 on all test questions (same section).
* Bad, because the choice was made among many rows on 40 dev questions, so dev overstates test (0.838 against 0.789).
* Bad, because one result per article passes one paragraph per article to the generator, often not the one with the
  answer; this was found on 10 Dec and fixed in the context step (record 0006).
* Bad, because the test split was used to confirm this decision, one of the four times it was used for decisions
  (record 0018).

## More Information

* Code: `src/rvs/retrieve/article.py` (`BM25_WEIGHT = 0.25`, `RECITAL_FACTOR = 0.9`), `src/rvs/retrieve/bm25.py`;
  `RETRIEVAL_MODE=article` in `.env.example`. The v1 modes (vector, hybrid, hybrid_rerank) stay unchanged.
* Cross-reference expansion (adding the articles the top hits cite) was rejected: on dev the plain top 10 covers
  0.912 of the expected articles, top 5 plus cited articles 0.850 to 0.875 (`README.md`, "Design choices").
* The gold is article-level: a hit counts when its article is expected, not its paragraph. The redesign moves the
  gold to paragraph level (record 0018).
* Related: record 0003 (embeddings), record 0004 (stores), record 0006 (context).
