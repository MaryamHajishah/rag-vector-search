"""Score one retrieval setting on the verified questions; append one JSON line to eval/results/runs.jsonl and write a run
record (runs/<run_id>.json, aggregates only).

    python eval/run_eval.py --store pgvector --index hnsw --strategy legal_unit --mode hybrid_rerank

recall@5 and MRR follow docs/EVAL.md section 5 and use answerable questions only. Latency covers all
scored questions after 3 warm-up queries: "search" is the vector store call alone, "keyword" the
Postgres full-text query (BM25 in article mode), "rerank" the cross-encoder (plus the RRF step, microseconds), "e2e" the whole
retrieve() call including the query embedding.

It scores the dev split by default, validation only as a logged look (--look N) and final only with --final-exam
(rvs.eval.splits). The runs of 28 Nov to 1 Dec 2026 in RESULTS.md scored every split of their file together.
--questions PATH scores another question file (its name is stored in the run, so summarize.py keeps v1 and v2 apart).
--top-k N returns more hits per query (recall ceilings at 20 and 50); recall@5 and MRR do not change with it.

--regulation-filter oracle: only questions whose expected articles all sit in one regulation, each
searched with that regulation as filter, to show what a perfect filter would add.
"""
import argparse
import datetime as dt
import json
import logging
from pathlib import Path

import numpy as np

import stats
from rvs.eval.runs import dataset, record, shown
from rvs.eval.schema import load_questions
from rvs.eval.splits import add_options, choose, pick
from rvs.ingest.embed import MODELS
from rvs.retrieve import article
from rvs.retrieve.hybrid import CANDIDATES, MODES, RRF_K, retrieve, store_model
from rvs.retrieve.rerank import MODEL as RERANKER
from rvs.stores.build import STRATEGIES, open_store

QUESTIONS = Path(__file__).parent / "questions.jsonl"
RUNS = Path(__file__).parent / "results" / "runs.jsonl"
TOP_K = 10    # MRR looks at the top 10; recall@5 at the first 5 of them
WARMUP = 3    # untimed queries first: model load, first connection, caches

log = logging.getLogger("run_eval")


def recall_at_5(expected: list[str], ranked: list[list[str]]) -> float:
    """Share of the expected article keys that appear in the `articles` of the top 5 chunks."""
    found = {a for articles in ranked[:5] for a in articles} & set(expected)
    return len(found) / len(expected)


def reciprocal_rank(expected: list[str], ranked: list[list[str]], k: int = TOP_K) -> float:
    """1 / rank of the first chunk covering any expected article in the top k, else 0."""
    for rank, articles in enumerate(ranked[:k], 1):
        if set(articles) & set(expected):
            return 1 / rank
    return 0.0


def mean_scores(rows: list[tuple[list[str], list[list[str]]]]) -> tuple[float, float, int]:
    """(mean recall@5, MRR, answerable count) over (expected, ranked) pairs; unanswerable ones are skipped."""
    scored = [(recall_at_5(e, r), reciprocal_rank(e, r)) for e, r in rows if e]
    return float(np.mean([s[0] for s in scored])), float(np.mean([s[1] for s in scored])), len(scored)


def settings(store, args) -> dict:
    out = {}
    if args.mode == "article":
        out |= {"list": article.LIST, "rrf_k": article.RRF_K, "bm25_weight": article.BM25_WEIGHT,
                "recital_factor": article.RECITAL_FACTOR, "keyword": "BM25Okapi"}
    elif args.mode != "vector":
        out |= {"candidates": CANDIDATES, "rrf_k": RRF_K, "keyword": "websearch_to_tsquery english, ts_rank_cd"}
    if args.mode == "hybrid_rerank":
        out |= {"reranker": RERANKER}
    if args.store == "qdrant":
        from rvs.stores import qdrant_store as Q
        return out | {"m": Q.HNSW_M, "ef_construct": Q.HNSW_EF_CONSTRUCT, "hnsw_ef": Q.HNSW_EF,
                "indexing_threshold_kb": Q.INDEXING_THRESHOLD_KB, "full_scan_threshold_kb": Q.FULL_SCAN_THRESHOLD_KB}
    from rvs.stores import pgvector_store as P
    out |= {"pgvector": store.version, "iterative_scan": "relaxed_order" if store.iterative else None}
    if args.index == "hnsw":
        out |= {"m": P.HNSW_M, "ef_construction": P.HNSW_EF_CONSTRUCTION, "ef_search": P.HNSW_EF_SEARCH}
    if args.index == "ivfflat":
        out |= {"probes": store.probes}
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--store", choices=("pgvector", "qdrant"), required=True)
    ap.add_argument("--index", choices=("exact", "hnsw", "ivfflat"), default="hnsw")
    ap.add_argument("--strategy", choices=STRATEGIES, required=True)
    ap.add_argument("--mode", choices=MODES, default="vector")
    ap.add_argument("--regulation-filter", choices=("oracle",))
    ap.add_argument("--questions", type=Path, default=QUESTIONS)
    add_options(ap)
    ap.add_argument("--top-k", type=int, default=TOP_K)
    ap.add_argument("--probes", type=int, help="IVFFlat only; default round(sqrt(lists))")
    ap.add_argument("--out", type=Path, default=RUNS)
    args = ap.parse_args()
    if args.store == "qdrant" and args.index != "hnsw":
        ap.error("Qdrant has only an HNSW index (--index hnsw)")

    split = choose(args.split, args.look, args.final_exam)
    questions = [q for q in load_questions(args.questions, args.final_exam, schema="v2") if q["verified"]]
    questions = pick(questions, split, args.questions)
    if args.regulation_filter:  # single-regulation answerable questions, filtered by that regulation
        questions = [q | {"regulation": q["expected_articles"][0].split(":")[0]} for q in questions
                     if len({a.split(":")[0] for a in q["expected_articles"]}) == 1]
    store = open_store(args.store, args.index, args.strategy, args.probes, store_model(args.mode))
    config = {"store": args.store, "index": args.index, "strategy": args.strategy, "mode": args.mode, "top_k": args.top_k,
              "regulation_filter": args.regulation_filter, **settings(store, args)}
    models = {"embedding": MODELS[store_model(args.mode)]} | ({"reranker": RERANKER} if args.mode == "hybrid_rerank" else {})
    with record("run_eval", f"{args.strategy} {args.store} {args.index} {args.mode}", models, config,
                dataset(args.questions, questions, split), look=args.look) as r:
        run = measure(store, questions, args, r["run_id"], split)
        scored = [p for p in run["per_question"] if p["rr"] is not None]
        r |= {"metrics": {"recall_at_5": stats.bootstrap([p["recall_at_5"] for p in scored]),
                          "mrr": stats.bootstrap([p["rr"] for p in scored])},
              "latency_ms": run["latency_ms"], "outcomes": {"file": shown(args.out), "line": r["run_id"]}}   # the file grows
    latency = run["latency_ms"]
    probes = f" probes {run['settings']['probes']}" if args.index == "ivfflat" else ""
    filt = " filter oracle" if args.regulation_filter else ""
    parts = " | ".join(f"{p} p50/p95 {latency[p + '_p50']:.1f}/{latency[p + '_p95']:.1f} ms"
                       for p in ("search", "keyword", "rerank", "e2e") if p + "_p50" in latency)
    log.info("%s %s%s %s %s%s: questions %d (answerable %d) | recall@5 %s | MRR %s | %s", args.store, args.index, probes,
             args.strategy, args.mode, filt, run["questions"], run["answerable"], r["metrics"]["recall_at_5"]["text"],
             r["metrics"]["mrr"]["text"], parts)


def measure(store, questions: list[dict], args, run_id: str, split: str) -> dict:
    """Search every question, score it, and append the run with its per-question results to args.out."""
    for q in questions[:WARMUP]:
        retrieve(q["question"], store, args.strategy, args.mode, q.get("regulation"), args.top_k)

    timings, rows, per_question = [], [], []
    for q in questions:
        hits, ms = retrieve(q["question"], store, args.strategy, args.mode, q.get("regulation"), args.top_k)
        timings.append(ms)
        ranked = [h.payload["articles"] for h in hits]
        rows.append((q["expected_articles"], ranked))
        per_question.append({"id": q["id"], "category": q["category"], "split": q["split"],
                             "recall_at_5": recall_at_5(q["expected_articles"], ranked) if q["expected_articles"] else None,
                             "rr": reciprocal_rank(q["expected_articles"], ranked) if q["expected_articles"] else None,
                             "top": [h.chunk_id for h in hits]})

    recall, mrr, answerable = mean_scores(rows)
    latency = {}
    for part in ("embed", "search", "keyword", "rerank", "e2e"):
        if part in timings[0]:
            p50, p95 = np.percentile([t[part] for t in timings], [50, 95])
            latency |= {f"{part}_p50": round(float(p50), 2), f"{part}_p95": round(float(p95), 2)}
    run = {
        "run_id": run_id, "split": split,
        "timestamp_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        "store": args.store, "index": args.index, "strategy": args.strategy, "mode": args.mode,
        "regulation_filter": args.regulation_filter,
        "model": MODELS[store_model(args.mode)], "top_k": args.top_k, "questions_file": args.questions.name, "settings": settings(store, args),
        "questions": len(questions), "answerable": answerable, "unanswerable": len(questions) - answerable,
        "warmup": WARMUP, "recall_at_5": round(recall, 4), "mrr": round(mrr, 4),
        "latency_ms": latency,
        "per_question": per_question,
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("a") as f:
        f.write(json.dumps(run) + "\n")
    return run


if __name__ == "__main__":
    logging.basicConfig(level=logging.WARNING, format="%(message)s")
    log.setLevel(logging.INFO)
    main()
