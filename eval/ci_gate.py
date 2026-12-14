"""CI retrieval gate: fail when recall@5 on the AI Act fixture drops below eval/thresholds.yaml.

    python eval/ci_gate.py      # make ci-local; the same steps as the retrieval-gate job in .github/workflows/ci.yml

Steps: embed the committed AI Act legal-unit chunks (eval/fixtures/aia_legal_unit.jsonl), load them into
pgvector (PG_DSN, default the compose Postgres on 5433) in their own table chunks_ci, build HNSW, run hybrid
retrieval (vector + Postgres keyword, RRF; no reranker, to keep CI fast) for eval/ci_questions.jsonl, and
compare mean recall@5 (docs/EVAL.md section 5) with recall_at_5_min. Exit 1 below it, or when it is not set.
chunks_ci is separate from chunks_legal_unit, so the full-corpus table the API and the eval use is never touched.

The fixture is the regulation == "AIA" rows of data/chunks/legal_unit.jsonl. ci_questions.jsonl holds the 23
verified dev questions with an AI Act expected article; for the 9 cross-regulation ones expected_articles is cut to
the AI Act article (the original list is kept in ci_trimmed_from), as the fixture has no GDPR or MDR text.
"""
import json
import sys
import time
from pathlib import Path

import yaml

from rvs.ingest.embed import embed_passages
from rvs.retrieve.hybrid import retrieve
from rvs.stores.pgvector_store import PgVectorStore
from run_eval import TOP_K, mean_scores, recall_at_5  # eval/ is on sys.path when run as python eval/ci_gate.py

EVAL = Path(__file__).parent
FIXTURE = EVAL / "fixtures" / "aia_legal_unit.jsonl"
QUESTIONS = EVAL / "ci_questions.jsonl"
THRESHOLDS = EVAL / "thresholds.yaml"
TABLE = "ci"       # strategy name, so the table is chunks_ci
MODE = "hybrid"


def main() -> None:
    chunks = [json.loads(line) for line in FIXTURE.open()]
    start = time.perf_counter()
    vectors = embed_passages([c["text"] for c in chunks])
    embed_s = time.perf_counter() - start
    store = PgVectorStore(TABLE, "hnsw")
    store.reset(TABLE)
    store.upsert(chunks, vectors)
    info = store.build_index()
    print(f"fixture: {info['rows']} chunks embedded in {embed_s:.1f} s, pgvector {info['pgvector']} HNSW on chunks_ci")

    rows = []
    for q in map(json.loads, QUESTIONS.open()):
        hits, _ = retrieve(q["question"], store, TABLE, MODE, None, TOP_K)
        ranked = [h.payload["articles"] for h in hits]
        rows.append((q["expected_articles"], ranked))
        if recall_at_5(q["expected_articles"], ranked) < 1:
            print(f"  {q['id']} recall@5 {recall_at_5(q['expected_articles'], ranked):.2f} | expected "
                  f"{q['expected_articles']} | top 5 {[h.chunk_id for h in hits[:5]]}")
    recall, mrr, n = mean_scores(rows)
    print(f"{MODE}, {n} questions: recall@5 {recall:.4f} | MRR {mrr:.4f}")

    minimum = (yaml.safe_load(THRESHOLDS.read_text()) or {}).get("recall_at_5_min") if THRESHOLDS.exists() else None
    if minimum is None:
        sys.exit(f"FAIL: no recall_at_5_min in {THRESHOLDS}")
    if recall < minimum:
        sys.exit(f"FAIL: recall@5 {recall:.4f} is below recall_at_5_min {minimum}")
    print(f"PASS: recall@5 {recall:.4f} >= recall_at_5_min {minimum}")


if __name__ == "__main__":
    main()
