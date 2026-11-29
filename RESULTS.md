# Results

All numbers below come from runs on one laptop between 27 and 29 Nov 2026. Each table names the command that
produced it; the raw outputs are in `eval/results/*.jsonl` (gitignored, so a rerun recreates them).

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

## CI gate

From `make ci-local` (`python eval/ci_gate.py`), the same steps as the `retrieval-gate` job in
`.github/workflows/ci.yml`: the 759 AI Act legal-unit chunks in `eval/fixtures/aia_legal_unit.jsonl`, embedded
(63.0 s and 64.9 s in two runs; 48.4 s in Mari's rerun, which passed with the same recall@5 0.5312 and MRR 0.4688), pgvector HNSW, hybrid without reranker, 16 questions in `eval/ci_questions.jsonl`.
9 questions are AI-Act-only; the other 7 are cross-regulation questions whose expected articles were cut to their
AI Act article, as the fixture has no GDPR or MDR text.

| | Value |
|---|---|
| recall@5 | 0.5312 |
| MRR | 0.4688 |
| Gate minimum (`eval/thresholds.yaml`) | 0.43 (measured minus 0.10, rounded down) |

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
- Answer evaluation with Gemini as the generator: only `qwen2.5:3b` was evaluated.
- Scale tests beyond this corpus (2,209 and 645 chunks), GPU runs, other embedding models, multilingual
  questions, agents or MCP.
- Load tests of the API: it handles one request at a time.
