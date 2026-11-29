# rag-vector-search

Question answering over three EU regulations (AI Act, GDPR, Medical Device Regulation). Each answer cites the
chunks it used, or the system refuses. The focus is the retrieval layer: the same chunks are indexed in
PostgreSQL + pgvector (exact, HNSW, IVFFlat) and in Qdrant, and vector, hybrid and reranked retrieval are each
measured (recall@5, MRR, p50/p95 latency). Everything runs on a laptop CPU. The numbers are in `RESULTS.md`.

## Architecture

1. `rvs.ingest` downloads the EUR-Lex HTML, splits it into legal units and fixed windows, and embeds them with bge-small (disk cache keyed by content hash).
2. `rvs.stores` loads the same chunks into pgvector (one table per strategy) and Qdrant (one collection per strategy).
3. `rvs.retrieve` runs vector search, Postgres full-text search fused with reciprocal rank fusion, and an optional cross-encoder rerank.
4. `rvs.generate.answer` refuses below a calibrated score, otherwise asks the LLM (Ollama, or Gemini) to answer from the top 5 chunks with chunk-id citations, and logs latency and cost per query.
5. `rvs.api` (FastAPI) serves `/health`, `/search` and `/ask`; `eval/` scores retrieval, answers and an LLM judge, and a CI gate checks recall@5.

## Run

In order:

    python3 -m venv .venv && . .venv/bin/activate
    make install                       # CPU torch, then requirements.txt
    cp .env.example .env
    make up                            # Postgres + pgvector, Qdrant
    make download chunk embed index    # corpus, chunks, embeddings, all indexes
    make sync                          # after the chunks change: update both stores in place
    make eval-grid                     # retrieval runs (make eval-baseline: vector mode only)
    python eval/summarize.py           # the retrieval table
    make llm-up                        # Ollama with qwen2.5:3b
    python eval/calibrate_refusal.py   # writes REFUSAL_THRESHOLD into .env (dev split)
    python -m rvs.generate.answer "When is an AI system considered high-risk?"
    python eval/answer_eval.py         # citations and refusals on the test split
    python eval/judge.py               # needs GEMINI_API_KEY and JUDGE_MODEL in .env
    make llm-down                      # before any latency run
    make eval-cv                       # short rerun of the main retrieval rows
    make ci-local                      # the CI retrieval gate
    make test

## API (Docker)

    make up
    docker compose up -d --build api
    curl -s localhost:8000/health

`GET /health` checks that Postgres and Qdrant are reachable. `POST /search` takes `{"query", "k", "regulation"}`
and returns the top chunks with their scores. `POST /ask` takes `{"question"}` and returns the answer with its
citations, or a refusal. Settings come from `.env`. The image does not contain model weights: the API downloads
them on first use into the `hfcache` volume.

## Design choices

- Legal-unit chunks: a recital, article paragraph or annex section is the unit people cite, and each chunk carries
  a context prefix (regulation, article, title). Fixed 512-token windows have no prefix. Legal units scored
  recall@5 0.646 against 0.464.
- `BAAI/bge-small-en-v1.5`: 384 dimensions and about 60 s per 1,000 legal-unit chunks on this CPU. The retrieval
  instruction goes on queries only, so passages are embedded once.
- HNSW with m 16, ef_construction 100 and ef_search 64 in both stores, so pgvector and Qdrant are compared with the
  same graph settings.
- IVFFlat with lists = √rows, searched with 1 probe and with √lists probes, to show the speed and recall trade-off.
  overlap@10 against exact search judges the index, because recall@5 can move by chance.
- pgvector ANN modes set `enable_seqscan = off`: at 2,209 rows the planner would otherwise choose a full scan and
  search exactly.
- Qdrant `indexing_threshold` 1 KB and `full_scan_threshold` 10 KB: with the defaults this small collection gets no
  HNSW index and every search is brute force.
- Reciprocal rank fusion (k = 60) merges the vector and keyword lists by rank, so their different score scales do
  not matter.
- `BAAI/bge-reranker-base` reranks the fused top 20. It adds 0.031 recall@5 on legal units at about 6 s per query,
  so it is opt-in.
- Incremental re-ingestion (`make sync`) compares each store with the chunk file by content hash and only embeds
  and writes new or changed chunks, so one changed paragraph takes 0.14 s instead of re-embedding the corpus.
- The refusal threshold is calibrated on the dev split only and not retuned on test, so the test numbers are not
  fitted to the threshold.
- The LLM judge (Gemini) is checked against reference labels with Cohen's kappa before its verdicts are trusted.
  The reference labels come from Claude, so the kappa is agreement between two LLMs.

## Eval set

The 40 questions in `eval/questions.jsonl` were drafted by Claude Code and checked by Claude against the legal
text, not by a legal expert, so the eval set itself may contain errors. The faithfulness labels in
`eval/labels.csv` were also made by Claude.

## CI

`.github/workflows/ci.yml` has three jobs: unit tests, a retrieval gate and a Docker image build. The gate embeds
the AI Act chunks in `eval/fixtures/aia_legal_unit.jsonl`, loads them into pgvector with an HNSW index and runs
hybrid retrieval for the 16 questions in `eval/ci_questions.jsonl`. Seven of them are cross-regulation questions,
scored on their AI Act article only. The job fails when recall@5 is below the minimum in `eval/thresholds.yaml`.
`make ci-local` runs the same steps against the compose Postgres.

## Reuse of the legal texts

The corpus and the fixture contain text of Regulation (EU) 2024/1689 (AI Act), Regulation (EU) 2016/679 (GDPR)
and Regulation (EU) 2017/745 (MDR) from EUR-Lex. EU legal texts may be reused under Commission Decision
2011/833/EU on the reuse of Commission documents, on condition that the source is acknowledged.
Source: EUR-Lex, © European Union.
