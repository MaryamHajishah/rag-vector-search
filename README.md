# rag-vector-search

The project is being redesigned for production legal question answering: see [`docs/REQUIREMENTS.md`](docs/REQUIREMENTS.md).
Decisions and their evidence are recorded in [`docs/decisions/`](docs/decisions/README.md).

> **Law version.** The answers use the three acts as first published in the Official Journal (AI Act 2024, GDPR 2016, MDR 2017).
> Later amendments are not included. The AI Act was changed by Regulation (EU) 2026/1744, in force since 27 July 2026, and the MDR has also
> been amended, so some answers, dates above all, no longer match the law in force. Check the current text on EUR-Lex. This
> is a research project, not legal advice.

Question answering over three EU regulations (AI Act, GDPR, Medical Device Regulation). Each answer cites the
chunks it used, or the system refuses. The focus is the retrieval layer: the same chunks are indexed in
PostgreSQL + pgvector (exact, HNSW, IVFFlat) and in Qdrant, and vector, hybrid and reranked retrieval are each
measured (recall@5, MRR, p50/p95 latency). Everything runs on a laptop CPU. The numbers are in `RESULTS.md`.

## Architecture

1. `rvs.ingest` downloads the EUR-Lex HTML, splits it into legal units and fixed windows, and embeds them with bge-small and bge-base (disk cache keyed by content hash).
2. `rvs.stores` loads the same chunks into pgvector (one table per strategy) and Qdrant (one collection per strategy).
3. `rvs.retrieve` runs `article` mode (vector + BM25, one result per article) and the v1 modes: vector, Postgres full-text fused with reciprocal rank fusion, and an optional cross-encoder rerank.
4. `rvs.generate.answer` refuses below a cosine floor, otherwise asks the LLM (Ollama, or Gemini) to answer from the top `ANSWER_K` articles with chunk-id citations (a partial answer when the passages cover only part of the question), and logs latency and cost per query.
5. `rvs.api` (FastAPI) serves `/health`, `/search` and `/ask`; `eval/` scores retrieval, answers and an LLM judge, and a CI gate checks recall@5.

## Run

The eval scripts score the dev split. Validation needs `--look N`, with look N logged in `docs/LOOKS.md` first; the final
split needs `--final-exam`.

In order:

    python3.11 -m venv .venv && . .venv/bin/activate   # Python 3.11.5 or newer, as in CI and the image
    export PYTHONPATH=src              # for the python commands below; make sets it itself
    make install                       # CPU torch, then the exact versions of requirements.txt
    cp .env.example .env
    make up                            # Postgres + pgvector, Qdrant
    make download chunk embed index    # corpus, chunks, embeddings, all indexes
    make sync                          # after the chunks change: update both stores in place
    make eval-grid                     # retrieval runs on dev (make eval-baseline: vector mode only)
    python eval/summarize.py           # the retrieval table
    make llm-up                        # native Ollama (~/.local/bin/ollama) with qwen2.5:3b
    python eval/calibrate_refusal.py   # writes REFUSAL_THRESHOLD into .env (dev split)
    python -m rvs.generate.answer "When is an AI system considered high-risk?"
    python eval/answer_eval.py --out eval/results/answers_dev.jsonl   # citations and refusals on dev
    python eval/judge.py --answers eval/results/answers_dev.jsonl --out eval/results/judge_dev.jsonl   # JUDGE_MODEL in .env
    make llm-down                      # before any latency run
    make eval-cv                       # short rerun of the main retrieval rows
    make ci-local                      # the CI retrieval gate
    make llm-check                     # one real call per model provider (docs/PROVIDERS.md)
    make runs                          # the run records (runs/*.json) as a table
    make test

## API (Docker)

    make up
    docker compose up -d --build api   # first set API_KEY in .env (openssl rand -hex 32)
    curl -s localhost:8000/health
    curl -s localhost:8000/ask -H "X-API-Key: <your key>" -H "Content-Type: application/json" \
         -d '{"question": "When is an AI system considered high-risk?"}'

`GET /health` checks that Postgres and Qdrant are reachable. `POST /search` takes `{"query", "k", "regulation"}`
and returns the top chunks with their scores. `POST /ask` takes `{"question"}` and returns the answer with its
citations, or a refusal. Both need the key, accept at most 1,000 characters and are limited per minute
([`SECURITY.md`](SECURITY.md)). With the free Gemini key the service is for your own local use only, and `qwen2.5:3b` is for
non-commercial use only ([`docs/PROVIDERS.md`](docs/PROVIDERS.md), "Terms of use"). Settings come from `.env`. The image does not contain model weights: the API downloads
them on first use into the `hfcache` volume.

## Design choices

- Legal-unit chunks: a recital, article paragraph or annex section is the unit people cite, and each chunk carries
  a context prefix (regulation, article, title). Fixed 512-token windows have no prefix. Legal units scored
  recall@5 0.646 against 0.464.
- `BAAI/bge-small-en-v1.5` (v1): 384 dimensions and about 60 s per 1,000 legal-unit chunks on this CPU. The retrieval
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
- The default mode is `article` (`RETRIEVAL_MODE`): bge-base vectors and BM25 (weight 0.25) fused with weighted RRF,
  recitals multiplied by 0.9, one result per article, no reranker. It was chosen on the dev split of eval set v2. Test
  recall@5 rose from 0.658 to 0.789 and MRR from 0.641 to 0.737, with a median of about 70 ms per query.
- No cross-reference expansion (adding the articles that the top hits cite): on dev the plain top 10 covers 0.912 of
  the expected articles, while top 5 plus cited articles covers 0.850 to 0.875 and adds 2.5 to 13.5 articles per
  question. Siddig et al. (RAGE-KG 2026) found the same on German statutes: the gain disappears once the added text
  is counted.
- Context assembly (`CONTEXT_EXPAND=unit`, Subplan 15b): retrieval still selects 10 articles by their best paragraph,
  but the model gets each whole article, all parts of a recital, or the whole annex section, in document order, each
  chunk with its own id (at most about 2,500 tokens per unit and 16,000 per context). With one paragraph per article
  the answer paragraph was often missing (the highest AI Act fine is in Art. 99(3), retrieval found 99(7)) and the
  model said the act sets no figure. On dev, whole units removed those claims (4 to 0) and raised citation
  correctness from 0.821 to 0.947, at about three times the input tokens (median 7,200 instead of 2,300) and about
  1 s more per answer. Gemini only: qwen's 8,192-token context does not fit.
- Refusal: below a cosine floor (0.6185) the question is refused without an LLM call; above it the generator replies
  `NOT_COVERED` itself. With qwen as generator, `REFUSAL_DESIGN=cascade` lets `gemini-3.1-flash-lite` check grey-zone
  questions (floor to 0.67) first, because qwen 3B could not judge whether the passages are enough.
- Ollama runs natively on the host (`make llm-up`, CPU only with `num_gpu: 0`). The Docker `ollama` service stays in
  `docker-compose.yml` but is unused: qwen2.5:3b ran out of memory in the 3.9 GB Docker VM.
- `BAAI/bge-base-en-v1.5` (768 dims) for `article` mode, in its own tables and collections (`..._bge_base`). bge-large
  scored lower on dev. The bge-small stores stay for the v1 results.
- The refusal threshold is calibrated on the dev split only and not retuned on test, so the test numbers are not
  fitted to the threshold.
- Generator: `gemini-3.1-flash-lite` is the default (`LLM_PROVIDER=gemini`), chosen on the dev split in Subplan 15:
  it refused all unanswerable dev questions and cited correctly in 0.821 of its answers, where `qwen2.5:3b` reached
  0.500 correct refusals (or 0.15 wrong refusals with the Gemini cascade) and 0.64 citation correctness. The trade-off:
  Gemini sends the question and the retrieved passages to Google (free tier: Google may use them to improve its
  products), while `LLM_PROVIDER=ollama` keeps all text on the laptop. The faithfulness judge is also a Gemini model.
- The LLM judge (Gemini) is checked against reference labels with Cohen's kappa before its verdicts are trusted.
  The reference labels come from Claude, so the kappa is agreement between two LLMs.

## Eval set

The 40 questions in `eval/questions.jsonl` were drafted by Claude Code and checked by Claude against the legal
text, not by a legal expert, so the eval set itself may contain errors. The faithfulness labels in
`eval/labels.csv` were also made by Claude.

`eval/questions_v2.jsonl` adds 60 questions (100 in total, 50 dev and 50 test), drafted and checked the same way.
The quote behind each expected article is in `eval/questions_v2_evidence.jsonl`.

## CI

`.github/workflows/ci.yml` has three jobs: unit tests, a retrieval gate and a Docker image build. The gate embeds
the AI Act chunks in `eval/fixtures/aia_legal_unit.jsonl`, loads them into pgvector with an HNSW index and runs
hybrid retrieval for the 23 dev questions in `eval/ci_questions.jsonl`. Nine of them are cross-regulation questions,
scored on their AI Act article only. The job fails when recall@5 is below the minimum in `eval/thresholds.yaml`.
`make ci-local` runs the same steps against the compose Postgres.

## Reuse of the legal texts

The corpus and the fixture contain text of Regulation (EU) 2024/1689 (AI Act), Regulation (EU) 2016/679 (GDPR)
and Regulation (EU) 2017/745 (MDR) from EUR-Lex. EU legal texts may be reused under Commission Decision
2011/833/EU on the reuse of Commission documents, on condition that the source is acknowledged.
Source: EUR-Lex, © European Union.

## Licence

The code and documentation are under the Apache License 2.0 ([`LICENSE`](LICENSE), [`NOTICE`](NOTICE)). The project's own
evaluation data (questions, key facts, reference answers, adjudication and labels) is under CC BY 4.0.
[`eval/LICENSE.md`](eval/LICENSE.md) says how to credit it and what is not covered: the text of the acts, the second
annotator's replies, and text written by other models.
