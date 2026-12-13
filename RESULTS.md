# Results

All numbers below come from runs on one laptop between 27 and 29 Nov 2026. Each table names the command that
produced it; the raw outputs are in `eval/results/*.jsonl` (gitignored, so a rerun recreates them).
The `python` commands need the venv active and `export PYTHONPATH=src`; the `make` targets set it themselves.

## Setup

| | |
|---|---|
| Machine | Intel Core i7-10510U, no GPU, 15 GiB RAM. Everything runs on the CPU |
| Corpus | AI Act (EU) 2024/1689, GDPR (EU) 2016/679, MDR (EU) 2017/745: English HTML from EUR-Lex, downloaded 27 Nov 2026 (URLs and SHA-256 in `data/manifest.json`) |
| Embeddings | `BAAI/bge-small-en-v1.5`, 384 dimensions, normalized; query prefix on queries only |
| Stores | PostgreSQL 16 + pgvector 0.8.7 (exact, HNSW, IVFFlat); Qdrant v1.20.2 (HNSW) |
| Reranker | `BAAI/bge-reranker-base`, top 20 reranked, 5 kept |
| Generator | `qwen2.5:3b` in Ollama 0.40.19 (CPU), temperature 0, seed 0 |
| Judge | Gemini `gemini-3.6-flash`, free tier |
| Run dates | retrieval runs 28 Nov 2026 (15:36 to 17:23 UTC), three rows rerun by Mari on 29 Nov 2026; answers, judge and CI gate 29 Nov 2026 |

## Eval set

40 questions in `eval/questions.jsonl`: 20 dev, 20 test; 32 answerable, 8 unanswerable. Claude Code drafted
them and Claude (chat) checked every expected article against the passage text. No legal expert checked them,
so the eval set itself may contain errors. Retrieval metrics use the 32 answerable questions of both splits;
the dev split alone calibrates the refusal threshold.

## Corpus and chunks

From `make chunk`. Legal-unit chunks are recitals, article paragraphs and annex sections, with a context prefix
(regulation, article, title). Fixed windows are 512 bge tokens with 64 overlap and carry no prefix. Both cover the
same text.

| Regulation | Recitals | Articles | Annexes | Legal-unit chunks | Fixed windows | Tokens |
|---|---|---|---|---|---|---|
| AIA | 180 | 113 | 13 | 759 | 239 | 106,306 |
| GDPR | 173 | 99 | 0 | 573 | 139 | 62,034 |
| MDR | 101 | 123 | 17 | 877 | 267 | 118,848 |
| Total | | | | 2,209 | 645 | |

No chunk is over 512 tokens and none is empty.

## Embedding

From `make embed`, first run (encoding time only).

| Strategy | Chunks | Seconds | Seconds per 1,000 chunks |
|---|---|---|---|
| legal_unit | 2,209 | 131.9 | 59.7 |
| fixed | 645 | 116.1 | 180.1 |

A second run embeds nothing (2,854 cache hits, 0.21 s wall time).

## Index build

From `make index`. Insert time for pgvector includes the tsvector column and its GIN index; build time includes
`ANALYZE`. Qdrant build time runs from switching indexing on until every vector is indexed.

| Store / index | Strategy | Rows | Insert s | Build s | Settings |
|---|---|---|---|---|---|
| pgvector exact | legal_unit | 2209 | 0.60 | 0.05 | no index |
| pgvector IVFFlat | legal_unit | 2209 | 0.52 | 0.14 | lists 47 |
| pgvector HNSW | legal_unit | 2209 | 0.57 | 0.54 | m 16, ef_construction 100 |
| Qdrant HNSW | legal_unit | 2209 | 0.69 | 0.28 | m 16, ef_construct 100 |
| pgvector exact | fixed | 645 | 0.43 | 0.02 | no index |
| pgvector IVFFlat | fixed | 645 | 0.41 | 0.04 | lists 25 |
| pgvector HNSW | fixed | 645 | 0.41 | 0.18 | m 16, ef_construction 100 |
| Qdrant HNSW | fixed | 645 | 0.23 | 0.23 | m 16, ef_construct 100 |

- pgvector: at 2,209 rows the planner prices a full scan plus sort (cost 414.30) below the HNSW index (645.21) and
  would search exactly. The ANN modes therefore run with `SET LOCAL enable_seqscan = off` to force the index.
- Qdrant: by default, segments under 10,000 KB get no HNSW index and small searches are brute-forced. 2,209
  vectors are about 3,300 KB, so `indexing_threshold` is lowered to 1 KB and `full_scan_threshold` to 10 KB, the
  smallest value Qdrant accepts. HNSW is then really built (`indexed_vectors_count` 2209) and used.

## Retrieval

From `make eval-grid` followed by `python eval/summarize.py` (latest run of each setting). 32 answerable
questions, top 10 retrieved. Latency in ms, p50 / p95, after 3 warm-up queries: "search" is the vector store call,
"keyword" the Postgres full-text query, "end-to-end" the whole retrieval including the query embedding.
overlap@10 is the share of exact search's top 10 that a run also returns.
Rows marked † are from Mari's own rerun (`make eval-cv`, 29 Nov 2026); their recall@5 and MRR matched the
earlier grid run exactly, and only latency changed.

| Strategy | Store / index | Mode | recall@5 | MRR | overlap@10 | Search | Keyword | Rerank | End-to-end |
|---|---|---|---|---|---|---|---|---|---|
| legal_unit | pgvector exact | vector | 0.646 | 0.601 | 1.000 | 12.4 / 15.4 | | | 35.3 / 43.2 |
| legal_unit | pgvector exact | hybrid | 0.646 | 0.593 | 1.000 | 12.6 / 15.2 | 1.3 / 4.0 | | 35.3 / 45.2 |
| legal_unit | pgvector exact | hybrid_rerank | 0.677 | 0.611 | 1.000 | 12.8 / 17.2 | 0.9 / 1.5 | 5959.9 / 8056.5 | 5992.1 / 8093.5 |
| legal_unit | pgvector HNSW † | vector | 0.646 | 0.601 | 0.997 | 4.0 / 4.2 | | | 23.2 / 28.7 |
| legal_unit | pgvector HNSW | hybrid | 0.646 | 0.593 | 0.997 | 4.3 / 7.9 | 0.9 / 1.9 | | 26.6 / 37.1 |
| legal_unit | pgvector HNSW † | hybrid_rerank | 0.677 | 0.612 | 0.995 | 4.6 / 6.4 | 1.0 / 1.6 | 5806.9 / 7727.4 | 5834.4 / 7752.5 |
| legal_unit | pgvector IVFFlat (probes 1) | vector | 0.490 | 0.443 | 0.518 | 3.4 / 3.9 | | | 23.4 / 29.2 |
| legal_unit | pgvector IVFFlat (probes 7) | vector | 0.646 | 0.602 | 0.927 | 3.7 / 4.2 | | | 23.9 / 30.1 |
| legal_unit | pgvector IVFFlat (probes 7) | hybrid | 0.646 | 0.595 | 0.927 | 4.0 / 4.4 | 3.7 / 4.3 | | 27.8 / 33.5 |
| legal_unit | pgvector IVFFlat (probes 7) | hybrid_rerank | 0.661 | 0.586 | 0.905 | 4.3 / 7.3 | 0.9 / 1.7 | 5857.1 / 7734.5 | 5883.2 / 7768.1 |
| legal_unit | Qdrant HNSW † | vector | 0.646 | 0.601 | 1.000 | 5.0 / 8.6 | | | 24.4 / 28.3 |
| legal_unit | Qdrant HNSW | hybrid | 0.646 | 0.593 | 1.000 | 5.7 / 8.7 | 1.1 / 2.9 | | 28.7 / 47.9 |
| legal_unit | Qdrant HNSW | hybrid_rerank | 0.677 | 0.611 | 1.000 | 5.1 / 45.9 | 1.0 / 1.6 | 5739.4 / 7606.1 | 5764.7 / 7629.0 |
| fixed | pgvector exact | vector | 0.464 | 0.453 | 1.000 | 5.8 / 7.2 | | | 26.6 / 33.7 |
| fixed | pgvector exact | hybrid | 0.464 | 0.457 | 1.000 | 6.5 / 9.8 | 0.9 / 1.4 | | 29.2 / 34.6 |
| fixed | pgvector exact | hybrid_rerank | 0.604 | 0.535 | 1.000 | 7.3 / 11.9 | 1.0 / 1.8 | 12061.5 / 13394.3 | 12092.6 / 13442.1 |
| fixed | pgvector HNSW | vector | 0.464 | 0.453 | 1.000 | 4.3 / 5.5 | | | 26.8 / 32.2 |
| fixed | pgvector HNSW | hybrid | 0.464 | 0.457 | 1.000 | 4.8 / 5.7 | 3.5 / 3.9 | | 28.8 / 36.4 |
| fixed | pgvector HNSW | hybrid_rerank | 0.604 | 0.535 | 0.997 | 5.4 / 11.1 | 1.0 / 3.3 | 11504.6 / 13590.8 | 11551.9 / 13614.9 |
| fixed | pgvector IVFFlat (probes 1) | vector | 0.448 | 0.365 | 0.555 | 3.7 / 4.8 | | | 23.2 / 28.8 |
| fixed | pgvector IVFFlat (probes 5) | vector | 0.464 | 0.443 | 0.935 | 4.3 / 22.9 | | | 30.1 / 64.2 |
| fixed | pgvector IVFFlat (probes 5) | hybrid | 0.464 | 0.447 | 0.937 | 5.9 / 17.4 | 4.0 / 7.2 | | 36.3 / 68.3 |
| fixed | pgvector IVFFlat (probes 5) | hybrid_rerank | 0.635 | 0.550 | 0.927 | 5.2 / 10.3 | 1.0 / 2.8 | 11348.8 / 14725.8 | 11384.5 / 14750.1 |
| fixed | Qdrant HNSW | vector | 0.464 | 0.453 | 1.000 | 4.8 / 7.7 | | | 29.8 / 37.4 |
| fixed | Qdrant HNSW | hybrid | 0.464 | 0.457 | 1.000 | 7.6 / 10.3 | 1.1 / 1.9 | | 30.2 / 40.7 |
| fixed | Qdrant HNSW | hybrid_rerank | 0.604 | 0.535 | 0.995 | 7.7 / 47.6 | 1.1 / 3.1 | 11634.7 / 14458.0 | 11665.8 / 14486.1 |

What the table shows:

- Legal-unit chunks beat fixed windows: recall@5 0.646 against 0.464 in vector mode on every store.
- pgvector HNSW and Qdrant HNSW return almost the same lists as exact search (overlap@10 0.995 to 1.000), so
  their recall equals exact recall. Search latency of the two HNSW stores is within run-to-run noise on this
  laptop: p50 Qdrant 3.6 ms vs pgvector 5.5 ms in the grid run, but 5.0 ms vs 4.0 ms in the rerun. Neither store is
  faster in a way these runs can show. Exact search is consistently slower (p50 12.4 ms on 2,209 rows), and the
  query embedding (about 19 ms) dominates end-to-end time in vector mode.
- IVFFlat with one probe misses about half of exact's top 10 (overlap 0.518 and 0.555). With probes = √lists
  (7 and 5) overlap is 0.927 to 0.937. IVFFlat recall also varies from build to build because its k-means
  clustering differs: between two builds in Subplan 5, legal_unit probes 1 went from 0.536 to 0.490 and fixed
  probes 5 from 0.464 to 0.495. overlap@10 against exact is the measure of an index; recall@5 depends on labels
  and can move by chance when an index returns less similar chunks.
- Hybrid is about the same as vector. `websearch_to_tsquery` joins every question word with AND, and on the
  user-worded questions this matched a chunk for only 1 of 40 questions (legal_unit), so the keyword list is
  almost always empty. A one-off OR variant matched all 40 but lowered hybrid recall@5 on exact search to 0.521
  (legal_unit) and 0.438 (fixed). The AND version stays, reported as a finding.
- The reranker adds +0.031 recall@5 on legal units (better on 4 questions, worse on 4) and +0.140 on fixed
  windows (better on 7, worse on 1), at about 6 s per query on legal units and 11 to 12 s on fixed windows on this
  CPU. It is opt-in (`RETRIEVAL_MODE=hybrid_rerank`); answers use vector mode.

### Regulation filter

From `python eval/run_eval.py --store pgvector --index exact --strategy legal_unit --mode hybrid_rerank
--regulation-filter oracle` and `python eval/summarize.py`. The 24 answerable questions whose expected articles all
sit in one regulation, each searched with that regulation as a filter: recall@5 0.799 without the filter and
0.799 with it, MRR 0.696 and 0.689. A perfect regulation filter adds nothing on these questions.

## Refusal and citations

Answers use legal_unit, pgvector HNSW, vector mode and `qwen2.5:3b`. The system refuses without calling the
LLM when the top cosine score is below `REFUSAL_THRESHOLD`, and also when the LLM replies `NOT_COVERED`.

- Threshold 0.7229, from `python eval/calibrate_refusal.py` on the dev split only: 19 of 20 dev questions on the
  right side (0.950). The one miss is q07, an answerable question at 0.621. The threshold was not retuned on test.
- Test split, from `python eval/answer_eval.py` (20 questions: 16 answerable, 4 unanswerable):

| Metric | Value |
|---|---|
| Refusal accuracy (unanswerable questions refused) | 1.000 (4/4) |
| False refusal rate (answerable questions refused) | 0.375 (6/16) |
| Citation correctness (answered: a cited chunk covers an expected article, no cited id outside the context) | 0.700 (7/10) |

Of the 10 refusals on test, 6 came from the threshold and 4 from the model replying `NOT_COVERED`. The 24 LLM
calls in this run took 11.3 s to 80.7 s each (median 44.2 s) on this CPU; this was not a latency run.

## Faithfulness judge

From `python eval/judge.py` (`eval/results/judge_run1.jsonl`), one run on 29 Nov 2026.

- 20 answered items (10 test, 10 dev) in `eval/labels.csv`. The reference label says whether every claim in the
  answer is supported by its context. **Claude (chat) made the reference labels, not Mari and not a legal
  expert**, so the numbers below measure agreement between two LLMs (Claude and Gemini), not the judge's accuracy
  against a person.
- Judge: `gemini-3.6-flash`, which sees the question, the context and the answer, never the label.

| | Value |
|---|---|
| Agreement | 0.900 (18/20) |
| Cohen's kappa | 0.783 |
| (reference, judge) counts | (0, 0): 6, (0, 1): 2, (1, 1): 12 |
| Disagreements | q12 and q01, both labelled 0 (not faithful) by Claude and 1 by Gemini |
| Tokens | 27,055 in, 8,857 out (thinking included) |
| Cost | $0 on the free tier; $0.0535 at paid prices (gemini-3.6-flash, $0.75 / $3.75 per 1M tokens, 29 Nov 2026) |

- gemini-3.6-flash ignores `temperature`, so verdicts can change between runs. Only one run was made (see Not run).
- On the Gemini free tier, Google may use prompts to improve its products. The prompts here are public EU law
  and generated answers.

## Generator comparison

`qwen2.5:3b` (Ollama on this CPU, the default) and `gemini-3.1-flash-lite` (Gemini API, free tier) answer the same
20 test questions with the same retrieval (legal_unit, pgvector HNSW, vector), prompt and refusal threshold
(0.7229), so the 6 refusals below the threshold are the same for both. Qwen answers: `eval/results/answers.jsonl`.
Gemini answers, 29 Nov 2026, temperature 0 (the API accepted it for this model):

    python eval/answer_eval.py --provider gemini --model gemini-3.1-flash-lite --out eval/results/answers_gemini-3.1-flash-lite.jsonl --no-labels

The table comes from `python eval/compare_generators.py --write-results`; the judge is `gemini-3.6-flash`
(`python eval/judge.py --answers ... --out ...` for Gemini, `judge_run1.jsonl` for qwen, test items only).

<!-- gen-compare:start -->
| Generator | Answered | Citation correctness | Refusal accuracy | False refusal rate | Judged faithful | Median generation ms |
|---|---|---|---|---|---|---|
| qwen2.5:3b (Ollama, local) | 10/20 | 0.700 (7/10) | 1.000 (4/4) | 0.375 (6/16) | 0.700 (7/10) | 44751 |
| gemini-3.1-flash-lite (API) | 9/20 | 0.778 (7/9) | 1.000 (4/4) | 0.438 (7/16) | 1.000 (9/9) | 1441 |
<!-- gen-compare:end -->

- "Judged faithful" is the judge's verdict, not a human label. The judge and the API generator are both Gemini
  models, but different ones, so the judge does not grade its own answers.
- Refusal reasons on test: 6 below the threshold for both; the model replied `NOT_COVERED` 4 times for qwen and 5
  times for Gemini.
- Gemini generation: 14 LLM calls, 879 to 21,319 ms (median 1,441). The maximum includes one 20 s wait after a
  per-minute rate limit. Qwen's times are CPU generation and the Gemini ones include the network, so the median
  compares the two setups, not only the models.
- Free-tier requests used: 16 for gemini-3.1-flash-lite (1 check, 14 answers, 1 rejected by the rate limit).
  The judge needed 9 requests to gemini-3.6-flash for Gemini's 9 answers: 13,126 tokens in and 3,254 out.

## v2 baseline (100 questions)

The sections above are v1 (40 questions). Eval set v2 (`eval/questions_v2.jsonl`) holds the 40 v1 questions plus 60
new ones: 50 dev (40 answerable, 10 not) and 50 test (38 answerable, 12 not). Claude Code drafted the new questions
and Claude (chat) checked them, not a legal expert. "Test (new)" is the 30 test questions added in v2 (22
answerable, 8 not). The 20 v1 test questions were inspected one by one while analysing v1, so "test (new)" is the
clean held-out check.

### Retrieval, v2

From `python eval/run_eval.py --questions eval/questions_v2.jsonl --strategy legal_unit --index hnsw --store ...
--mode ...` (29 Nov 2026, Ollama stopped) and `python eval/summarize.py --questions eval/questions_v2.jsonl`. No
retrieval code changed since v1. Recall@k above 5 is the recall a perfect reordering of the top k could reach; recall
at 20 and 50 comes from a vector run with `--top-k 50`.

| Store | Mode | Split | Answerable | recall@5 | MRR | Recitals in top 5 | recall@10 | recall@20 | recall@50 |
|---|---|---|---|---|---|---|---|---|---|
| pgvector HNSW | vector | dev | 40 | 0.692 | 0.571 | 0.405 | 0.775 | 0.858 | 0.950 |
| pgvector HNSW | vector | test | 38 | 0.658 | 0.641 | 0.405 | 0.789 | 0.803 | 0.868 |
| pgvector HNSW | vector | test (new) | 22 | 0.682 | 0.711 | 0.400 | 0.773 | 0.773 | 0.841 |
| pgvector HNSW | hybrid_rerank | dev | 40 | 0.675 | 0.669 | 0.390 | 0.846 | n/a | n/a |
| pgvector HNSW | hybrid_rerank | test | 38 | 0.711 | 0.699 | 0.347 | 0.803 | n/a | n/a |
| pgvector HNSW | hybrid_rerank | test (new) | 22 | 0.682 | 0.755 | 0.327 | 0.773 | n/a | n/a |
| Qdrant HNSW | vector | dev | 40 | 0.692 | 0.573 | 0.415 | 0.775 | 0.858 | 0.950 |
| Qdrant HNSW | vector | test | 38 | 0.658 | 0.641 | 0.405 | 0.789 | 0.803 | 0.868 |
| Qdrant HNSW | vector | test (new) | 22 | 0.682 | 0.711 | 0.400 | 0.773 | 0.773 | 0.841 |
| Qdrant HNSW | hybrid_rerank | dev | 40 | 0.675 | 0.668 | 0.395 | 0.846 | n/a | n/a |
| Qdrant HNSW | hybrid_rerank | test | 38 | 0.711 | 0.699 | 0.347 | 0.803 | n/a | n/a |
| Qdrant HNSW | hybrid_rerank | test (new) | 22 | 0.682 | 0.755 | 0.327 | 0.773 | n/a | n/a |

Latency over all 100 questions, p50 / p95 in ms:

| Store | Mode | Search | Rerank | End-to-end |
|---|---|---|---|---|
| pgvector HNSW | vector | 4.3 / 5.3 | | 26.0 / 31.5 |
| pgvector HNSW | hybrid_rerank | 4.4 / 5.3 | 5251.5 / 7413.0 | 5276.1 / 7437.5 |
| Qdrant HNSW | vector | 4.8 / 7.0 | | 25.3 / 32.3 |
| Qdrant HNSW | hybrid_rerank | 5.0 / 46.3 | 5212.7 / 7497.4 | 5237.9 / 7520.6 |

### Answers, v2 test

From `python eval/answer_eval.py --questions eval/questions_v2.jsonl --out eval/results/answers_v2_qwen2.5-3b.jsonl
--no-labels`: `qwen2.5:3b`, pgvector HNSW, vector mode, the v1 threshold 0.7229 unchanged. Faithfulness is not judged
on v2 yet, and the dev questions were not answered.

| Metric | Test (50) | Test (new, 30) |
|---|---|---|
| Correct refusal rate (unanswerable refused) | 1.000 (12/12) | 1.000 (8/8) |
| Wrong refusal rate (answerable refused) | 0.342 (13/38) | 0.318 (7/22) |
| Citation correctness (answered questions) | 0.760 (19/25) | 0.800 (12/15) |

Of the 25 refusals, 19 came from the threshold and 6 from `NOT_COVERED`. The 31 LLM calls took 10.7 to 74.5 s (median
36.7 s). A first run stopped at q94 when Ollama returned a 500 and saved nothing; the second saved every answer
as it was made, hit one more 500, and continued after an Ollama restart.

## v2 retrieval improvements

Subplan 13. Every setting was chosen on the dev split; the test split was run once, for the final configuration.
Before this, the superscript bug was fixed: the chunker now writes `10^25` where it wrote `1025` (one legal-unit chunk,
`AIA:art:51:2`, and 84 fixed windows after it changed). The bge-small dev baseline did not change (recall@5 0.692,
MRR 0.571). The CI gate still passes (recall@5 0.5312).

### Dev table

From `python eval/tune_retrieval.py candidates ...` and `... selection ...` (rows also in
`eval/results/tune_dev.jsonl`): exact search in numpy over cached vectors, 40 answerable dev questions. Candidates are
the top 50 of the vector list and the top 50 of BM25 (`rank_bm25`), fused with weighted RRF (k = 60, vector weight 1).
The recall@20 and recall@50 columns are ceilings of the list. Embedding the 2,209 legal-unit chunks took 525.7 s with
bge-base and 1,586.8 s with bge-large on this CPU. Rerank latency is measured once per depth.

| Candidates | Selection | recall@5 | MRR | recall@20 | recall@50 | recall@5: direct / multi / cross / recital | Recitals in top 5 | Rerank p50 / p95 ms |
|---|---|---|---|---|---|---|---|---|
| BM25 alone | chunks (no selection) | 0.392 | 0.392 | 0.625 | 0.762 | 0.353 / 0.417 / 0.400 / 0.500 | 0.420 |  |
| bge-small alone | chunks (no selection) | 0.692 | 0.571 | 0.858 | 0.950 | 0.882 / 0.467 / 0.550 / 0.833 | 0.405 |  |
| bge-small + BM25 x0.25 | chunks (no selection) | 0.675 | 0.523 | 0.879 | 0.950 | 0.882 / 0.550 / 0.400 / 0.833 | 0.370 |  |
| bge-small + BM25 x0.5 | chunks (no selection) | 0.613 | 0.534 | 0.892 | 0.950 | 0.765 / 0.500 / 0.400 / 0.833 | 0.380 |  |
| bge-small + BM25 x1.0 | chunks (no selection) | 0.592 | 0.567 | 0.875 | 0.950 | 0.647 / 0.517 / 0.500 / 0.833 | 0.395 |  |
| bge-base alone | chunks (no selection) | 0.742 | 0.656 | 0.875 | 0.946 | 0.941 / 0.667 / 0.500 / 0.667 | 0.335 |  |
| bge-base + BM25 x0.25 | chunks (no selection) | 0.667 | 0.606 | 0.933 | 0.946 | 0.824 / 0.567 / 0.500 / 0.667 | 0.340 |  |
| bge-base + BM25 x0.5 | chunks (no selection) | 0.633 | 0.578 | 0.933 | 0.946 | 0.765 / 0.583 / 0.450 / 0.667 | 0.360 |  |
| bge-base + BM25 x1.0 | chunks (no selection) | 0.558 | 0.559 | 0.908 | 0.954 | 0.647 / 0.483 / 0.450 / 0.667 | 0.355 |  |
| bge-large alone | chunks (no selection) | 0.662 | 0.621 | 0.850 | 0.900 | 0.765 / 0.600 / 0.550 / 0.667 | 0.425 |  |
| bge-large + BM25 x0.25 | chunks (no selection) | 0.658 | 0.550 | 0.879 | 0.900 | 0.824 / 0.583 / 0.450 / 0.667 | 0.420 |  |
| bge-large + BM25 x0.5 | chunks (no selection) | 0.621 | 0.538 | 0.879 | 0.900 | 0.765 / 0.483 / 0.450 / 0.833 | 0.385 |  |
| bge-large + BM25 x1.0 | chunks (no selection) | 0.596 | 0.511 | 0.879 | 0.904 | 0.706 / 0.483 / 0.400 / 1.000 | 0.400 |  |
| bge-base + BM25 x1.0 | articles, no recital rule | 0.608 | 0.565 | 0.929 | 0.967 | 0.647 / 0.633 / 0.500 / 0.667 | 0.410 |  |
| bge-base + BM25 x1.0 | articles, max 1 recital | 0.692 | 0.582 | 0.929 | 0.967 | 0.706 / 0.717 / 0.650 / 0.667 | 0.190 |  |
| bge-base + BM25 x1.0 | articles, recitals x0.95 | 0.646 | 0.629 | 0.942 | 0.967 | 0.706 / 0.633 / 0.550 / 0.667 | 0.360 |  |
| bge-base + BM25 x1.0 | articles, recitals x0.9 | 0.667 | 0.638 | 0.942 | 0.975 | 0.706 / 0.717 / 0.550 / 0.667 | 0.320 |  |
| bge-base + BM25 x1.0 | articles, no recital rule, rerank 10 | 0.750 | 0.640 | 0.929 | 0.967 | 0.882 / 0.700 / 0.550 / 0.833 | 0.420 | 3461 / 4834 |
| bge-base + BM25 x1.0 | articles, max 1 recital, rerank 10 | 0.775 | 0.662 | 0.929 | 0.967 | 0.882 / 0.800 / 0.600 / 0.667 | 0.190 |  |
| bge-base + BM25 x1.0 | articles, recitals x0.95, rerank 10 | 0.750 | 0.645 | 0.942 | 0.967 | 0.882 / 0.700 / 0.550 / 0.833 | 0.400 |  |
| bge-base + BM25 x1.0 | articles, recitals x0.9, rerank 10 | 0.725 | 0.649 | 0.942 | 0.975 | 0.824 / 0.750 / 0.500 / 0.833 | 0.370 |  |
| bge-base + BM25 x1.0 | articles, no recital rule, rerank 20 | 0.679 | 0.629 | 0.929 | 0.967 | 0.882 / 0.567 / 0.400 / 0.833 | 0.465 | 6313 / 8134 |
| bge-base + BM25 x1.0 | articles, max 1 recital, rerank 20 | 0.804 | 0.666 | 0.929 | 0.967 | 1.000 / 0.717 / 0.600 / 0.667 | 0.180 |  |
| bge-base + BM25 x1.0 | articles, recitals x0.95, rerank 20 | 0.704 | 0.629 | 0.942 | 0.967 | 0.941 / 0.567 / 0.400 / 0.833 | 0.445 |  |
| bge-base + BM25 x1.0 | articles, recitals x0.9, rerank 20 | 0.704 | 0.632 | 0.942 | 0.975 | 0.941 / 0.567 / 0.400 / 0.833 | 0.425 |  |
| bge-base | articles, no recital rule | 0.754 | 0.660 | 0.938 | 0.946 | 0.941 / 0.717 / 0.500 / 0.667 | 0.420 |  |
| bge-base | articles, max 1 recital | 0.787 | 0.681 | 0.938 | 0.946 | 0.941 / 0.800 / 0.550 / 0.667 | 0.180 |  |
| bge-base | articles, recitals x0.95 | 0.767 | 0.779 | 0.938 | 0.946 | 0.941 / 0.717 / 0.550 / 0.667 | 0.350 |  |
| bge-base | articles, recitals x0.9 | 0.787 | 0.762 | 0.938 | 0.946 | 0.941 / 0.800 / 0.550 / 0.667 | 0.210 |  |
| bge-base | articles, no recital rule, rerank 10 | 0.692 | 0.632 | 0.938 | 0.946 | 0.882 / 0.567 / 0.500 / 0.667 | 0.460 | 3716 / 5632 |
| bge-base | articles, max 1 recital, rerank 10 | 0.779 | 0.654 | 0.938 | 0.946 | 0.941 / 0.717 / 0.600 / 0.667 | 0.180 |  |
| bge-base | articles, recitals x0.95, rerank 10 | 0.692 | 0.632 | 0.938 | 0.946 | 0.882 / 0.567 / 0.500 / 0.667 | 0.430 |  |
| bge-base | articles, recitals x0.9, rerank 10 | 0.692 | 0.618 | 0.938 | 0.946 | 0.882 / 0.567 / 0.500 / 0.667 | 0.385 |  |
| bge-base | articles, no recital rule, rerank 20 | 0.692 | 0.641 | 0.938 | 0.946 | 0.824 / 0.567 / 0.550 / 0.833 | 0.455 | 5734 / 8635 |
| bge-base | articles, max 1 recital, rerank 20 | 0.754 | 0.667 | 0.938 | 0.946 | 0.824 / 0.717 / 0.650 / 0.833 | 0.175 |  |
| bge-base | articles, recitals x0.95, rerank 20 | 0.704 | 0.638 | 0.938 | 0.946 | 0.824 / 0.617 / 0.550 / 0.833 | 0.440 |  |
| bge-base | articles, recitals x0.9, rerank 20 | 0.704 | 0.624 | 0.938 | 0.946 | 0.824 / 0.617 / 0.550 / 0.833 | 0.405 |  |
| bge-base + BM25 x0.25 | articles, no recital rule | 0.704 | 0.614 | 0.933 | 0.954 | 0.824 / 0.717 / 0.500 / 0.667 | 0.410 |  |
| bge-base + BM25 x0.25 | articles, max 1 recital | 0.825 | 0.629 | 0.933 | 0.954 | 0.941 / 0.800 / 0.750 / 0.500 | 0.180 |  |
| bge-base + BM25 x0.25 | articles, recitals x0.95 | 0.804 | 0.684 | 0.946 | 0.954 | 0.941 / 0.717 / 0.700 / 0.667 | 0.330 |  |
| bge-base + BM25 x0.25 | articles, recitals x0.9 | 0.825 | 0.719 | 0.946 | 0.954 | 0.941 / 0.800 / 0.700 / 0.667 | 0.275 |  |
| bge-base + BM25 x0.25 | articles, no recital rule, rerank 10 | 0.754 | 0.639 | 0.933 | 0.954 | 0.941 / 0.667 / 0.500 / 0.833 | 0.430 | 3731 / 5716 |
| bge-base + BM25 x0.25 | articles, max 1 recital, rerank 10 | 0.829 | 0.665 | 0.933 | 0.954 | 1.000 / 0.767 / 0.650 / 0.667 | 0.185 |  |
| bge-base + BM25 x0.25 | articles, recitals x0.95, rerank 10 | 0.779 | 0.639 | 0.946 | 0.954 | 1.000 / 0.667 / 0.500 / 0.833 | 0.415 |  |
| bge-base + BM25 x0.25 | articles, recitals x0.9, rerank 10 | 0.779 | 0.645 | 0.946 | 0.954 | 1.000 / 0.667 / 0.500 / 0.833 | 0.385 |  |
| bge-base + BM25 x0.25 | articles, no recital rule, rerank 20 | 0.717 | 0.593 | 0.933 | 0.954 | 0.882 / 0.617 / 0.500 / 0.833 | 0.470 | 6744 / 9227 |
| bge-base + BM25 x0.25 | articles, max 1 recital, rerank 20 | 0.800 | 0.625 | 0.933 | 0.954 | 0.941 / 0.750 / 0.600 / 0.833 | 0.175 |  |
| bge-base + BM25 x0.25 | articles, recitals x0.95, rerank 20 | 0.704 | 0.604 | 0.946 | 0.954 | 0.824 / 0.617 / 0.550 / 0.833 | 0.450 |  |
| bge-base + BM25 x0.25 | articles, recitals x0.9, rerank 20 | 0.704 | 0.604 | 0.946 | 0.954 | 0.824 / 0.617 / 0.550 / 0.833 | 0.450 |  |
| bge-small | articles, no recital rule | 0.704 | 0.578 | 0.883 | 0.950 | 0.882 / 0.517 / 0.550 / 0.833 | 0.490 |  |
| bge-small | articles, max 1 recital | 0.767 | 0.603 | 0.883 | 0.950 | 0.882 / 0.717 / 0.600 / 0.833 | 0.190 |  |
| bge-small | articles, recitals x0.95 | 0.729 | 0.688 | 0.896 | 0.950 | 0.882 / 0.567 / 0.550 / 1.000 | 0.385 |  |
| bge-small | articles, recitals x0.9 | 0.729 | 0.704 | 0.896 | 0.950 | 0.882 / 0.667 / 0.550 / 0.667 | 0.280 |  |
| bge-small | articles, no recital rule, rerank 10 | 0.700 | 0.668 | 0.883 | 0.950 | 0.882 / 0.550 / 0.500 / 0.833 | 0.485 | 3753 / 5786 |
| bge-small | articles, max 1 recital, rerank 10 | 0.775 | 0.696 | 0.883 | 0.950 | 0.882 / 0.750 / 0.600 / 0.833 | 0.185 |  |
| bge-small | articles, recitals x0.95, rerank 10 | 0.713 | 0.666 | 0.896 | 0.950 | 0.882 / 0.600 / 0.500 / 0.833 | 0.460 |  |
| bge-small | articles, recitals x0.9, rerank 10 | 0.750 | 0.688 | 0.896 | 0.950 | 0.941 / 0.650 / 0.500 / 0.833 | 0.400 |  |
| bge-small | articles, no recital rule, rerank 20 | 0.688 | 0.660 | 0.883 | 0.950 | 0.941 / 0.550 / 0.350 / 0.833 | 0.490 | 6319 / 7921 |
| bge-small | articles, max 1 recital, rerank 20 | 0.800 | 0.708 | 0.883 | 0.950 | 0.941 / 0.700 / 0.650 / 0.833 | 0.185 |  |
| bge-small | articles, recitals x0.95, rerank 20 | 0.700 | 0.666 | 0.896 | 0.950 | 0.941 / 0.550 / 0.400 / 0.833 | 0.480 |  |
| bge-small | articles, recitals x0.9, rerank 20 | 0.700 | 0.653 | 0.896 | 0.950 | 0.941 / 0.550 / 0.400 / 0.833 | 0.460 |  |

- bge-base beats bge-small and bge-large on dev recall@5. bge-large alone is below bge-base alone on recall@5, MRR,
  recall@20 and recall@50, and costs three times the embedding time.
- The Part 1 rule (highest dev recall@50) points to bge-base + BM25 x1.0 (0.954, against 0.946 for bge-base alone,
  a difference of one third of one question). Its recall@5 is the lowest of the bge-base variants, so Part 2 was also
  run for bge-base alone, bge-base + BM25 x0.25 and bge-small. Choosing among 48 selection rows on 40 questions
  overfits a little: expect test to be below dev.
- Final configuration: bge-base + BM25 x0.25, recitals x0.9, one result per article, no reranker (dev recall@5 0.825,
  MRR 0.719). Dev recall@5 differences under 0.025 count as ties, decided by MRR, then latency. The reranker row with
  the best recall@5 (max 1 recital, rerank 10: 0.829, MRR 0.665) costs a median 3.7 s per query, and is one such tie.

### Final configuration, built in both stores

From `python eval/run_eval.py --mode article --questions eval/questions_v2.jsonl` (1 Dec 2026, Ollama stopped). Tables
and collections `chunks_legal_unit_bge_base`, HNSW m 16, ef_construction 100, search ef 64. The baseline rows are from
"v2 baseline" (bge-small, vector mode). pgvector and Qdrant give the same recall@5 and MRR.

| Mode | Split | Answerable | recall@5 | MRR | Recitals in top 5 | recall@10 |
|---|---|---|---|---|---|---|
| vector, baseline | dev | 40 | 0.692 | 0.571 | 0.405 | 0.775 |
| article | dev | 40 | 0.838 | 0.719 | 0.275 | 0.912 |
| vector, baseline | test | 38 | 0.658 | 0.641 | 0.405 | 0.789 |
| article | test | 38 | 0.789 | 0.737 | 0.226 | 0.855 |
| vector, baseline | test (new) | 22 | 0.682 | 0.711 | 0.400 | 0.773 |
| article | test (new) | 22 | 0.773 | 0.758 | 0.200 | 0.818 |

Recall@5 on test rose by 0.131 and misses the 0.85 target; MRR rose by 0.096 and misses 0.75 on all test questions.
Dev is 0.838 here and 0.825 in the dev table: HNSW skips one irrelevant chunk that exact search returns, which moves one
question (q63) up.

| Store | Search p50 / p95 ms | BM25 p50 / p95 ms | End-to-end p50 / p95 ms |
|---|---|---|---|
| pgvector HNSW | 6.1 / 21.3 | 6.6 / 13.2 | 72.7 / 142.3 |
| Qdrant HNSW | 8.6 / 11.7 | 6.2 / 9.8 | 68.4 / 107.1 |

The refusal threshold 0.7229 was calibrated for bge-small cosines. bge-base cosines are lower: on dev the same threshold
would refuse 24 of 40 answerable questions in article mode, so it must be recalibrated (Subplan 14) before answers use it.

### Regulation rules (Subplan 13b), tried and rejected

From `python eval/tune_retrieval.py regulations` (dev only, rows in `eval/results/tune_dev.jsonl`). A fixed keyword map
detects the regulations a question names ("AI Act", "GDPR", "personal data", "medical device", the act numbers).
Variant a is the article mode above; b puts the best result of every named regulation into the top 5 when a question
names two or more; c is b plus scores of the other regulations x0.9 when exactly one is named.

| Variant | Search | recall@5 | MRR | recall@8 | recall@10 | Cross-regulation recall@5 | Rule ms per question |
|---|---|---|---|---|---|---|---|
| a. no rule (kept) | exact | 0.825 | 0.719 | 0.887 | 0.912 | 0.700 | 0.020 |
| b. best result per named regulation | exact | 0.825 | 0.719 | 0.887 | 0.912 | 0.700 | 0.017 |
| c. b + others x0.9 | exact | 0.838 | 0.719 | 0.900 | 0.912 | 0.750 | 0.047 |
| a. no rule (kept) | pgvector HNSW | 0.838 | 0.719 | 0.887 | 0.912 | 0.700 | 0.025 |
| b. best result per named regulation | pgvector HNSW | 0.838 | 0.719 | 0.887 | 0.912 | 0.700 | 0.018 |
| c. b + others x0.9 | pgvector HNSW | 0.850 | 0.719 | 0.900 | 0.912 | 0.750 | 0.041 |

Qdrant gives the pgvector numbers. b never fires on dev: every question that names two regulations already has both in
its top 5. c gains one expected key in one question (q79), through a detection miss ("AI system" is not in the map).
By the tie rule (recall@5 differences under 0.025 are ties, then MRR, then latency) a is kept. Recall at more
articles, for the article mode (from the runs above; test computed from the stored test run, not rerun):

| Split | recall@5 | recall@8 | recall@10 |
|---|---|---|---|
| dev | 0.838 | 0.887 | 0.912 |
| test | 0.789 | 0.842 | 0.855 |
| test (new) | 0.773 | 0.818 | 0.818 |

## v2 refusals and prompt

Subplan 14, qwen2.5:3b on native Ollama (CPU, `num_gpu` 0, `num_ctx` 8192), article mode on pgvector HNSW, the 50 dev
questions of eval set v2 (40 answerable, 10 unanswerable). From `python eval/answer_eval.py --questions
eval/questions_v2.jsonl --split dev --no-labels --out eval/results/answers_v2_<run>.jsonl` with `--k`, `--prompt`,
`--refusal`, `--floor`, `--citation`. Context recall@k is the share of expected articles among the k articles passed
to the LLM. Citation correctness counts answered answerable questions with a cited chunk of an expected article and no
id outside the context. Prompt v2 answers the covered part and ends with a "Not covered:" line (a partial answer,
counted as answered), keeps conditions and numbers, cites after every sentence, retries once without citations, and
replies `NOT_COVERED` only when no passage is relevant. Citations like `[AI Act:AIA:art:99:3]` (a label before the id,
written by qwen) count as that id.

| Part | Setting | Wrong refusals | Correct refusals | Citation correctness | Answered without citation | Partial answers | Context recall@k | Check s (median) | Generate s (median) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | prompt v1, k 5, no floor, inline | 0.275 (11/40) | 1.000 (10/10) | 0.552 (16/29) | 0.172 (5/29) | 0.000 (0/29) | 0.838 | – | 40 |
| 3/4 | prompt v2, k 5, floor 0.6185, inline | 0.025 (1/40) | 0.500 (5/10) | 0.615 (24/39) | 0.000 (0/39) | 0.410 (16/39) | 0.838 | – | 11 |
| 4 | prompt v2, k 8, floor 0.6185, inline | 0.025 (1/40) | 0.500 (5/10) | 0.564 (22/39) | 0.026 (1/39) | 0.385 (15/39) | 0.887 | – | 28 |
| 4/5a | prompt v2, k 10, floor 0.6185, inline (chosen) | 0.025 (1/40) | 0.500 (5/10) | 0.641 (25/39) | 0.000 (0/39) | 0.436 (17/39) | 0.912 | – | 85 |
| 5b | prompt v2, k 10, floor 0.6185, sufficiency check | 0.675 (27/40) | 1.000 (10/10) | 0.692 (9/13) | 0.000 (0/13) | 0.154 (2/13) | 0.912 | 71 | 58 |

- Floor (Part 2): the best bge-base cosine of the article-mode top 5. Answerable dev questions start at 0.546 (q47),
  then 0.6185; at 0.6185 one answerable question is below it, and 5 of the 10 unanswerable ones (0.547 to 0.601) are
  refused without an LLM call. Unanswerable top scores reach 0.665, so the floor cannot do more.
- Prompt v2 never replied `NOT_COVERED` on dev: the other 5 unanswerable questions got a partial or full answer. The
  floor makes all refusals of the v2 rows.
- k: refusals equal at 5, 8 and 10; citation correctness 0.615, 0.564, 0.641. k 10 is chosen (k 8 was run because
  5 and 10 differ by more than 0.025). The rows differ by one or two questions, so k is weakly determined.
- Sufficiency check (Part 5b, after Joren et al., ICLR 2025): one extra qwen call answering YES, PARTIAL or NO. It
  refuses all 10 unanswerable questions but also 27 of 40 answerable ones (it said NO to 26 answerable questions), so
  it is not used.
- Post-hoc citation (Part 6, after arXiv 2509.21557): stopped after 11 dev questions by an out-of-memory kill of
  Ollama. On those 11 it cited correctly 5 times, against 7 for the same questions without it, and took 58 to 164 s
  extra per answer; not kept.
- Chosen on dev: floor 0.6185, k 10, prompt v2, inline refusal, no post-hoc pass (in `.env`). It does not meet the
  refusal target (correct refusals 0.500 against 0.95) or the citation target (0.641 against 0.90). The test split
  was not run (see Not run).
- Generation times were measured under different memory pressure (the laptop was swapping during some runs, and the
  k 5 run was resumed after a restart), so they are not comparable between rows. Peak memory of Ollama's model
  process: 6.25 GB (Part 1), 6.35 GB (post-hoc run). The growth comes from llama-server's prompt cache (log:
  "cache state: 52 prompts, 3984.615 MiB (limits: 8192.000 MiB ...)"); it was killed twice by the kernel's
  out-of-memory killer (4 and 8 Dec).
- An earlier Part 1 run used bge-small vector mode by mistake (`.env` still said `RETRIEVAL_MODE=vector`); it is kept
  as `answers_v2_dev_p1_v1_k5_vectormode.jsonl` and not used.

## v2 cascade and citation rule

Subplan 14b. Same harness as "v2 refusals and prompt" (qwen2.5:3b on native Ollama, article mode on pgvector HNSW,
k 10, floor 0.6185). Ollama now starts with `LLAMA_ARG_CACHE_RAM=0` (`make llm-up`), which disables llama-server's
prompt cache: over 15 dev questions its memory stayed at 2,377 to 2,381 MB (6.3 GB before), and a whole run peaked
at 2.44 GB. Prompt v3 adds "cite the article paragraph or annex section; a recital only when no article supports the
claim" and lists articles and annexes before recitals. The cascade refuses below the floor, asks
`gemini-3.1-flash-lite` "Do these passages contain the information needed to answer the question? YES, PARTIAL or
NO" for questions whose best cosine lies between the floor and 0.67 (above the highest unanswerable dev score, 0.665),
refuses on NO, and lets qwen answer otherwise. Only these grey-zone questions and their passages go to Google (free
tier: Google may use them to improve its products).

Dev (50 questions, from `python eval/answer_eval.py --questions eval/questions_v2.jsonl --split dev --no-labels ...`):

| Part | Setting (k 10, floor 0.6185) | Wrong refusals | Correct refusals | Citation correctness | Answered without citation | Partial answers | Context recall@10 | qwen calls | Check s (median) |
|---|---|---|---|---|---|---|---|---|---|
| 14 (reference) | prompt v2, inline refusal | 0.025 (1/40) | 0.500 (5/10) | 0.641 (25/39) | 0.000 (0/39) | 0.436 (17/39) | 0.912 | 44 | – |
| 1 | prompt v3 (cite the article, recitals last) | 0.025 (1/40) | 0.500 (5/10) | 0.436 (17/39) | 0.103 (4/39) | 0.410 (16/39) | 0.912 | 44 | – |
| 2 (chosen) | prompt v2, cascade (flash-lite check in the grey zone) | 0.150 (6/40) | 1.000 (10/10) | 0.618 (21/34) | 0.029 (1/34) | 0.324 (11/34) | 0.912 | 34 | 1.4 |

- Prompt v3 lowered citation correctness (0.436 against 0.641) and left 4 answers without a citation: qwen still cited
  recitals (q07 `GDPR:rct:65`, q43 `AIA:rct:138`). Not kept.
- Cascade: the grey zone holds 15 dev questions (5 unanswerable); flash-lite said NO to all 5 and to 5 answerable
  ones (q09, q51, q71, q83, q97), PARTIAL to 2, YES to 3. Median check 1.4 s.
- Choice (Subplan 14 order: refusal targets, citations, time): neither design meets both refusal targets; both make 6
  refusal errors on dev (inline: 1 wrong + 5 missed, cascade: 6 wrong). Citation correctness differs by 0.023 (a tie
  under 0.025). The cascade needs 34 qwen calls instead of 44, so it is chosen (`.env`: `REFUSAL_DESIGN=cascade`).

Test, run once with the chosen setup (`python eval/answer_eval.py --questions eval/questions_v2.jsonl --no-labels
--out eval/results/answers_v2_test_cascade.jsonl`, aggregates only):

| Split | Answerable / unanswerable | Wrong refusals | Correct refusals | Citation correctness | Partial answers | Context recall@10 | Grey zone (flash-lite calls) |
|---|---|---|---|---|---|---|---|
| test | 38 / 12 | 0.079 (3/38) | 0.667 (8/12) | 0.600 (21/35) | 0.314 (11/35) | 0.855 | 11 |
| test (new) | 22 / 8 | 0.091 (2/22) | 0.750 (6/8) | 0.700 (14/20) | 0.300 (6/20) | 0.818 | – |

Against the v2 baseline (Subplan 12: bge-small vector mode, threshold 0.7229, prompt v1) wrong refusals fell from 0.342
to 0.079 and correct refusals fell from 1.000 to 0.667; citation correctness was 0.760 there. No target is met on test
(wrong ≤ 0.05, correct ≥ 0.95, citations ≥ 0.90). Of the 11 test refusals, 7 came from the floor and 4 from
flash-lite; median qwen generation 74 s on this CPU.

## v2 generator and faithfulness

Subplan 15. `gemini-3.1-flash-lite` (temperature 0) as generator with the same retrieval and prompt as Subplan 14
(article mode, k 10, floor 0.6185, prompt v2, inline refusal: the generator replies `NOT_COVERED` or a partial
answer), against the two qwen setups. Gemini calls are spaced 5 s (flash-lite) and 13 s (3.6-flash) apart, free tier.
Dev from `python eval/answer_eval.py --questions eval/questions_v2.jsonl --split dev --no-labels --provider gemini
--model gemini-3.1-flash-lite --refusal inline ...`; choice and test from `make s15-resume` (`eval/s15.py`).

| Generator, refusal | Split | Correct refusals | Wrong refusals | Citation correctness | Answered without citation | Partial answers | Context recall@10 | Generate s (median) |
|---|---|---|---|---|---|---|---|---|
| qwen2.5:3b, inline (14) | dev | 0.500 (5/10) | 0.025 (1/40) | 0.641 (25/39) | 0.000 (0/39) | 0.436 (17/39) | 0.912 | 84.5 |
| qwen2.5:3b, cascade (14b) | dev | 1.000 (10/10) | 0.150 (6/40) | 0.618 (21/34) | 0.029 (1/34) | 0.324 (11/34) | 0.912 | 74.0 |
| gemini-3.1-flash-lite, inline (chosen) | dev | 1.000 (10/10) | 0.025 (1/40) | 0.821 (32/39) | 0.000 (0/39) | 0.590 (23/39) | 0.912 | 4.9 |

- Choice (rules section 2 with Mari's refusal preference of 9 Dec: correct refusals first, then wrong refusals,
  citations, latency; coded in `eval/s15.py`, result in `eval/results/s15_choice.json`): only flash-lite meets both
  refusal targets on dev, so it is the generator (`.env`: `LLM_PROVIDER=gemini`, `GEMINI_MODEL=gemini-3.1-flash-lite`).
- Dev citation failures of flash-lite (7 of 39): in 3 the expected articles are not among the 10 retrieved (q25, q57,
  q71), in 4 it cites a recital or AIA Art. 8 although the expected article is in the context (q07, q43, q69, q77).
  With this retrieval the ceiling is 36 of 39 (0.923).

Test, run once with the chosen setup (aggregates only; the qwen cascade test rows are from Subplan 14b):

| Generator, refusal | Split | Correct refusals | Wrong refusals | Citation correctness | Answered without citation | Partial answers | Context recall@10 | Generate s (median) |
|---|---|---|---|---|---|---|---|---|
| qwen2.5:3b, cascade (14b) | test | 0.667 (8/12) | 0.079 (3/38) | 0.600 (21/35) | 0.000 (0/35) | 0.314 (11/35) | 0.855 | 74.1 |
| qwen2.5:3b, cascade (14b) | test (new) | 0.750 (6/8) | 0.091 (2/22) | 0.700 (14/20) | 0.000 (0/20) | 0.300 (6/20) | 0.818 | 71.6 |
| gemini-3.1-flash-lite, inline (chosen) | test | 0.917 (11/12) | 0.053 (2/38) | 0.833 (30/36) | 0.000 (0/36) | 0.361 (13/36) | 0.855 | 5.0 |
| gemini-3.1-flash-lite, inline (chosen) | test (new) | 1.000 (8/8) | 0.045 (1/22) | 0.857 (18/21) | 0.000 (0/21) | 0.381 (8/21) | 0.818 | 4.9 |


Against the Subplan 14b test run (qwen cascade), flash-lite refuses more of the unanswerable questions (11 of 12
against 8), refuses fewer answerable ones (2 against 3) and cites correctly more often (0.833 against 0.600), at about
5 s per answer instead of 74 s on this CPU. Targets on test: correct refusals 0.917 (target 0.95) and wrong refusals
0.053 (target 0.05) miss by one question each; citation correctness 0.833 misses 0.90.

Faithfulness: `gemini-3.6-flash` (the Subplan 7 judge) judges every answered test answer of flash-lite (37, free tier
20 a day, resumable with `make s15-resume`). The generator and the judge are both Gemini models, and in Subplan 7 this
judge was lenient on dropped conditions, so its verdicts may favour the generator. Status 10 Dec: 19 of 37 judged
(18 faithful); the rest and the spot check (`eval/labels_v2.csv`, 20 judged answers for Claude to label, then
`python eval/s15.py spot-score` for agreement and Cohen's kappa) follow after the quota reset.

## v2 whole-article context

Subplan 15b. Same generator and refusal as "v2 generator and faithfulness" (`gemini-3.1-flash-lite`, article mode,
k 10, floor 0.6185, inline refusal). Retrieval still selects 10 articles by their best paragraph; with
`CONTEXT_EXPAND=unit` the model gets each whole article, all parts of a recital, or the whole annex section, in
document order, each chunk with its own id (at most about 2,500 tokens per unit and 16,000 per context, tokens
estimated as words x 1.35). Prompt v4 replaces rule 5 of v2 ("say the passages provided do not state it; say the
regulation sets no such figure only when a passage shows that"). Setups: A = Subplan 15 (one paragraph per article,
prompt v2), B = whole units, prompt v2, C = whole units, prompt v4, D = whole units for the top 5 only, prompt v4.

Missing-figure claims count answered answers that say a figure, limit or deadline is not set or stated (regex
`MISSING_FIGURE` in `eval/answer_eval.py`), on questions without `answer_type: no_fixed_value`. Citation correctness
is shown resolved and strict: resolved counts a point-level id such as `[MDR:art:7:a]` as its context chunk
`MDR:art:7` (decided 10 Dec; flash-lite writes such ids once it sees whole articles), strict counts it as an id
outside the context. Correctness labels: every answered dev answer of A to D, identical texts merged (141 rows), was
labelled blind by Claude (chat) against the question's note as correct, partly or wrong
(`eval/correctness_v2_dev.csv`, setups only in `eval/results/correctness_key.json`); they are LLM labels, not a
person's.

Dev (50 questions; `python eval/s15b.py export` and `python eval/s15b.py choose`):

| Setup | Correct refusals | Wrong refusals | Labels correct / partly / wrong | Missing-figure claims | Citation correctness resolved (strict) | Partial answers | Context recall@10 | tokens_in median / max | Generate s (median) |
|---|---|---|---|---|---|---|---|---|---|
| A | 10/10 | 1/40 | 20 / 16 / 3 | 4 | 0.821 (0.821) | 0.590 | 0.912 | 2,315 / 3,691 | 4.8 |
| B (chosen) | 10/10 | 2/40 | 33 / 5 / 0 | 0 | 0.947 (0.921) | 0.237 | 0.912 | 7,172 / 12,165 | 5.8 |
| C | 9/10 | 1/40 | 34 / 6 / 0 | 1 | 0.923 (0.897) | 0.282 | 0.912 | 7,192 / 12,184 | 6.1 |
| D | 10/10 | 1/40 | 31 / 8 / 0 | 1 | 0.923 (0.897) | 0.333 | 0.912 | 4,860 / 7,760 | 5.3 |

- Choice (coded in `eval/s15b.py`, Mari's order of 10 Dec): among setups meeting both refusal targets on dev, fewest
  `wrong` labels, then fewest missing-figure claims, most `correct` labels, citation correctness, latency. C misses
  correct refusals (it answered the unanswerable q39 with "the passages do not state" instead of `NOT_COVERED`); B
  and D have no wrong labels, B has no missing-figure claims, so B is chosen.
- A's 4 missing-figure claims (q03, q09, q43, q71) were false for q03, q09 and q43: the answer paragraph (Art. 99(3),
  Art. 83(5), Art. 57(1)) was not among the 10 paragraphs A sees. With whole units all three are answered and cited
  correctly. q71 stays a retrieval miss: B refuses it, C and D still claim no figure. B's second wrong refusal is q71;
  q47 is refused by the floor in every setup.
- Remaining dev citation failures of B: q25 and q57 (expected articles not retrieved). q55 (MDR Art. 7) is correct
  only when resolved: flash-lite cites the points (a) to (d) as `[MDR:art:7:a]` and so on.

Test, run once with B (`make s15b-resume`, aggregates only), against A's test run (Subplan 15):

| Setup | Split | Correct refusals | Wrong refusals | Citation correctness resolved (strict) | Missing-figure claims | Partial answers | Context recall@10 | tokens_in median | Generate s (median) |
|---|---|---|---|---|---|---|---|---|---|
| A | test | 0.917 (11/12) | 0.053 (2/38) | 0.833 (0.833) | 1 of 37 answered | 0.361 | 0.855 | 2,257 | 5.0 |
| B | test | 0.833 (10/12) | 0.026 (1/38) | 0.919 (0.919) | 2 of 39 answered | 0.270 | 0.855 | 7,128 | 5.0 |
| A | test (new) | 1.000 (8/8) | 0.045 (1/22) | 0.857 (0.857) | 0 of 21 | 0.381 | 0.818 | 2,220 | 5.0 |
| B | test (new) | 0.875 (7/8) | 0.045 (1/22) | 0.905 (0.905) | 1 of 22 | 0.238 | 0.818 | 6,230 | 4.9 |

On test B cites correctly more often (0.919 against 0.833, passing 0.90) and wrongly refuses fewer answerable
questions (1 against 2), but answers 2 of the 12 unanswerable questions (A answered 1), so correct refusals fall
from 0.917 to 0.833. All missing-figure claims on test (A 1, B 2) are on those answered unanswerable questions, none
on answerable ones (aggregate counts). Faithfulness of B's test answers (`gemini-3.6-flash`, 20 a day) waits until
Subplan 15's judge has finished; `make s15b-resume` runs both and exports 10 judged answers (`eval/labels_v2b.csv`)
for a spot check.

## CI gate

From `make ci-local` (`python eval/ci_gate.py`), the same steps as the `retrieval-gate` job in
`.github/workflows/ci.yml`: the 759 AI Act legal-unit chunks in `eval/fixtures/aia_legal_unit.jsonl`, embedded
(67.4 s on 13 Dec), pgvector HNSW, hybrid without reranker, 23 dev questions in `eval/ci_questions.jsonl`.
14 questions are AI-Act-only; the other 9 are cross-regulation questions whose expected articles were cut to their
AI Act article, as the fixture has no GDPR or MDR text.

| | 13 Dec 2026 (23 dev questions) | 29 Nov 2026 (16 questions, replaced) |
|---|---|---|
| recall@5 | 0.5870 | 0.5312 |
| MRR | 0.4591 | 0.4688 |
| Gate minimum (`eval/thresholds.yaml`): measured minus 0.10, rounded down | 0.48 | 0.43 |

The old set had 9 AI-Act-only and 7 cross-regulation questions, 8 of them from the split that is validation now
(`docs/decisions/0022-ci-gate-dev-questions-only.md`). The columns are on different questions and cannot be compared. The
29 Nov gate embedded the fixture in 63.0 s and 64.9 s in two runs; Mari's rerun took 48.4 s and passed with the same
recall@5 0.5312 and MRR 0.4688.

## Incremental re-ingestion

From `make sync` and `python -m rvs.ingest.sync --strategy legal_unit --chunks /tmp/lu_edit.jsonl` on the real
legal_unit table and collection, 29 Nov 2026. The edited copy of the chunk file has one word changed in
GDPR:art:6:1 ("lawful" to "legal") and the line GDPR:art:94:2 deleted. Step 4 syncs the original file back.

| Step | Chunk file | Store | New | Changed | Removed | Unchanged | Newly embedded | Seconds | Rows after |
|---|---|---|---|---|---|---|---|---|---|
| 1 | original | pgvector | 0 | 0 | 0 | 2209 | 0 | 0.01 | 2209 |
| 1 | original | Qdrant | 0 | 0 | 0 | 2209 | 0 | 0.07 | 2209 |
| 2 | edited | pgvector | 0 | 1 | 1 | 2207 | 1 | 0.14 | 2208 |
| 2 | edited | Qdrant | 0 | 1 | 1 | 2207 | 0 | 0.08 | 2208 |
| 3 | edited, again | pgvector | 0 | 0 | 0 | 2208 | 0 | 0.01 | 2208 |
| 3 | edited, again | Qdrant | 0 | 0 | 0 | 2208 | 0 | 0.09 | 2208 |
| 4 | original | pgvector | 1 | 1 | 0 | 2207 | 0 | 0.03 | 2209 |
| 4 | original | Qdrant | 1 | 1 | 0 | 2207 | 0 | 0.08 | 2209 |

- Seconds exclude loading the embedding model, which took 6.2 s once, in step 2. Updating one changed paragraph
  took 0.14 s in pgvector (one text embedded, one row upserted, one deleted). Embedding all 2,209 legal-unit chunks
  takes 131.9 s. At this corpus size the database writes are cheap either way (a full pgvector reload and HNSW
  build takes about 1.1 s, from `make index`), so the saving is the embedding work.
- Each text is embedded at most once: Qdrant embeds nothing in step 2 because the pgvector pass put the new text in
  the embedding cache, and step 4 embeds nothing because both original texts are still cached.
- After step 4 both stores hold the same 2,209 chunk ids and content hashes as before the test, and pgvector holds
  the same embeddings. `python eval/run_eval.py --index hnsw --strategy legal_unit --mode vector --out
  /tmp/check.jsonl` with `--store pgvector` and with `--store qdrant` gives recall@5 0.646 and MRR 0.601 for both.
- The pgvector HNSW index stays in place and takes the inserts and deletes. IVFFlat lists are not retrained on
  insert, so sync prints a warning for a table with an IVFFlat index.

## Not run

- Judge stability across runs. The free tier allows 20 requests a day per model and one judge run needs 20.
- Faithfulness labels by a person, and a check of the eval set by a legal expert.
- Scale tests beyond this corpus (2,209 and 645 chunks), GPU runs, embedding models other than the bge ones above, multilingual
  questions, agents or MCP.
- Load tests of the API: it handles one request at a time.
- Subplan 14 test run of the inline design: not run (Ollama was OOM-killed a second time); Subplan 14b ran test
  once for the cascade instead.
