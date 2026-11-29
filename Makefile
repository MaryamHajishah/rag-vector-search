export PYTHONPATH := src
# The generator model, from .env (fallback qwen2.5:3b).
OLLAMA_MODEL ?= $(or $(shell sed -n 's/^OLLAMA_MODEL=//p' .env 2>/dev/null),qwen2.5:3b)

.PHONY: install up down ps test download chunk embed index eval-baseline eval-grid llm-up llm-down ci-local eval-cv sync

install:  ; pip install torch --index-url https://download.pytorch.org/whl/cpu && pip install -r requirements.txt
# Only the databases: the api service is built and started with docker compose up -d --build api.
up:       ; docker compose up -d --wait postgres qdrant
down:     ; docker compose down
# Ollama (profile llm) only for generation; stop it with llm-down before any latency run.
llm-up:   ; docker compose --profile llm up -d --wait ollama && docker compose exec ollama ollama pull $(OLLAMA_MODEL)
llm-down: ; docker compose --profile llm stop ollama
ps:       ; docker compose ps
test:     ; pytest -q
# The CI retrieval gate (.github/workflows/ci.yml, job retrieval-gate) against the compose Postgres.
ci-local: ; python eval/ci_gate.py
download: ; python -m rvs.ingest.download
chunk:    ; python -m rvs.ingest.chunk
embed:    ; python -m rvs.ingest.embed
# Incremental re-ingestion: re-embed and upsert only new or changed legal-unit chunks, delete removed ones,
# in both stores. Needs the stores built by make index.
sync:     ; python -m rvs.ingest.sync --strategy legal_unit

# pgvector x 3 indexes x 2 strategies, then Qdrant x 2 strategies. HNSW is built last for pgvector,
# because a table keeps only the index built last.
index:
	set -e; for s in legal_unit fixed; do \
	  for i in exact ivfflat hnsw; do python -m rvs.stores.build --store pgvector --index $$i --strategy $$s; done; \
	  python -m rvs.stores.build --store qdrant --strategy $$s; \
	done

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
