export PYTHONPATH := src
# The generator model, from .env (fallback qwen2.5:3b).
OLLAMA_MODEL ?= $(or $(shell sed -n 's/^OLLAMA_MODEL=//p' .env 2>/dev/null),qwen2.5:3b)

.PHONY: llm-check regression runs s15-resume s15b-resume install up down ps test download chunk embed index eval-baseline eval-grid llm-up llm-down ci-local eval-cv sync compare

# The exact versions of requirements.txt, as CI and the image install them. The CPU build of torch exists only on PyTorch's index.
install:  ; pip install --no-deps "$$(grep ^torch== requirements.txt)" --index-url https://download.pytorch.org/whl/cpu && pip install -r requirements.txt
# Only the databases: the api service is built and started with docker compose up -d --build api.
up:       ; docker compose up -d --wait postgres qdrant
down:     ; docker compose down
# Ollama (profile llm) only for generation; stop it with llm-down before any latency run.
# Native Ollama (rules 11.7; the Docker ollama service is kept in compose but unused: it ran out of memory in the VM).
# LLAMA_ARG_CACHE_RAM=0 reaches Ollama's llama-server and disables its prompt cache, which grew to ~6.3 GB in one
# 50-question run and was OOM-killed (Subplan 14); the log then says "prompt cache is disabled".
OLLAMA_BIN ?= $(HOME)/.local/bin/ollama
llm-up:
	@pgrep -x ollama >/dev/null || { mkdir -p logs; LLAMA_ARG_CACHE_RAM=0 OLLAMA_HOST=127.0.0.1:11434 setsid nohup $(OLLAMA_BIN) serve >> logs/ollama.log 2>&1 & sleep 3; }
	OLLAMA_HOST=127.0.0.1:11434 $(OLLAMA_BIN) pull $(OLLAMA_MODEL)
llm-down:
	-pkill -x ollama; pkill -x llama-server   # by process name: pkill -f "ollama serve" would also match this shell
	-docker compose --profile llm stop ollama
ps:       ; docker compose ps
test:     ; pytest -q
# The CI retrieval gate (.github/workflows/ci.yml, job retrieval-gate) against the compose Postgres.
ci-local: ; python eval/ci_gate.py
# One real call per model provider (gemini, groq, cohere), no cache. Needs the keys in .env.
llm-check: ; python -m rvs.llm.check
# Scores the stored dev answers of setups A and B again and compares every number with eval/results/s15b_choice.json.
regression: ; python eval/regression.py
# All complete run records (runs/*.json) as a Markdown table.
runs:     ; python -m rvs.eval.runs
# Generator comparison table (reads eval/results/*.jsonl, no API calls). Add --write-results by hand to update RESULTS.md.
# It scores v1 test questions, which are validation now: make compare LOOK=N, after look N was logged in docs/LOOKS.md.
compare:  ; python eval/compare_generators.py $(if $(LOOK),--look $(LOOK))
# Subplan 15, resumable: dev answers (Gemini), choice, test answers, judge, spot-check file. Prints S15 DONE or
# S15 PAUSED (exit 75) when a daily Gemini quota stops it; run it again after 09:00 Rome.
s15-resume: ; python eval/s15.py resume
# Subplan 15b, resumable: the chosen setup (eval/results/s15b_choice.json) on v2 test once, Subplan 15's judge to its
# end, then the judge on the chosen setup's test answers and eval/labels_v2b.csv. Prints S15B DONE or S15B PAUSED.
s15b-resume: ; python eval/s15b.py resume
download: ; python -m rvs.ingest.download
chunk:    ; python -m rvs.ingest.chunk
embed:    ; python -m rvs.ingest.embed && python -m rvs.ingest.embed --model bge_base --strategy legal_unit
# Incremental re-ingestion: re-embed and upsert only new or changed legal-unit chunks, delete removed ones,
# in both stores. Needs the stores built by make index.
sync:     ; python -m rvs.ingest.sync --strategy legal_unit && python -m rvs.ingest.sync --strategy legal_unit --model bge_base

# pgvector x 3 indexes x 2 strategies, Qdrant x 2 strategies, then the bge-base stores of the article mode (HNSW). HNSW is built last for pgvector,
# because a table keeps only the index built last.
index:
	set -e; for s in legal_unit fixed; do \
	  for i in exact ivfflat hnsw; do python -m rvs.stores.build --store pgvector --index $$i --strategy $$s; done; \
	  python -m rvs.stores.build --store qdrant --strategy $$s; \
	done; \
	for st in pgvector qdrant; do python -m rvs.stores.build --store $$st --strategy legal_unit --model bge_base; done

# The retrieval runs below score the dev questions of the v1 file. The tables in RESULTS.md (28 Nov to 1 Dec) scored all 40.
# Vector-only baseline: 8 settings plus IVFFlat's second probes value (10 runs). A pgvector table holds
# one ANN index at a time, so each pgvector mode is rebuilt first; Qdrant keeps what `make index` built.
eval-baseline:
	set -e; for s in legal_unit fixed; do \
	  python -m rvs.stores.build --store pgvector --index exact --strategy $$s; \
	  python eval/run_eval.py --store pgvector --index exact --strategy $$s --mode vector; \
	  python -m rvs.stores.build --store pgvector --index ivfflat --strategy $$s; \
	  python eval/run_eval.py --store pgvector --index ivfflat --strategy $$s --mode vector --probes 1; \
	  python eval/run_eval.py --store pgvector --index ivfflat --strategy $$s --mode vector; \
	  python -m rvs.stores.build --store pgvector --index hnsw --strategy $$s; \
	  python eval/run_eval.py --store pgvector --index hnsw --strategy $$s --mode vector; \
	  python eval/run_eval.py --store qdrant --index hnsw --strategy $$s --mode vector; \
	done

# 2 strategies x {pgvector exact, HNSW, IVFFlat (probes = sqrt(lists)), Qdrant} x {vector, hybrid, hybrid_rerank}
# (24 runs), then one run with the oracle regulation filter on the best setting.
eval-grid:
	set -e; for s in legal_unit fixed; do \
	  for i in exact ivfflat hnsw; do \
	    python -m rvs.stores.build --store pgvector --index $$i --strategy $$s; \
	    for m in vector hybrid hybrid_rerank; do python eval/run_eval.py --store pgvector --index $$i --strategy $$s --mode $$m; done; \
	  done; \
	  for m in vector hybrid hybrid_rerank; do python eval/run_eval.py --store qdrant --index hnsw --strategy $$s --mode $$m; done; \
	done
	# Best setting in a trial run of exact search: legal_unit + hybrid_rerank (recall@5 0.677). Exact, because
	# exact, HNSW and Qdrant return the same lists and exact shows the filter effect without ANN noise.
	python eval/run_eval.py --store pgvector --index exact --strategy legal_unit --mode hybrid_rerank --regulation-filter oracle

# Short rerun of the rows the CV line uses (about 5-10 minutes, mostly the reranker). Stops Ollama first, as
# latency runs need. Rebuilds pgvector HNSW on legal_unit; Qdrant keeps the HNSW index that make index built.
eval-cv: llm-down
	set -e; python -m rvs.stores.build --store pgvector --index hnsw --strategy legal_unit; \
	python eval/run_eval.py --store pgvector --index hnsw --strategy legal_unit --mode vector; \
	python eval/run_eval.py --store pgvector --index hnsw --strategy legal_unit --mode hybrid_rerank; \
	python eval/run_eval.py --store qdrant --index hnsw --strategy legal_unit --mode vector
