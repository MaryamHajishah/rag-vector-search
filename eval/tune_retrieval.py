"""Try retrieval variants on the dev split of eval set v2 (exact search in numpy over cached vectors; only the regulations stage also uses the stores).

    python eval/tune_retrieval.py candidates --models bge_small bge_base
    python eval/tune_retrieval.py selection --model bge_base --bm25-weight 0.5
    python eval/tune_retrieval.py regulations

Reads dev questions only. Appends one row per variant to eval/results/tune_dev.jsonl and prints a Markdown table.
candidates: the fused chunk list (top 50 vector + top 50 BM25, weighted RRF); recall@20/50 are the ceilings of the list.
selection:  one result per article, recital rules and the reranker on that list.
regulations: the regulation rules of Subplan 13b on the article mode's list (exact, pgvector HNSW and Qdrant HNSW).
"""
import argparse
import json
import re
import time
from collections import defaultdict
from pathlib import Path

import numpy as np

from rvs.ingest.embed import MODELS, cache_dir, embed_query
from rvs.retrieve import article
from rvs.retrieve.article import cap_recitals, collapse, weigh_recitals, weighted_rrf
from rvs.retrieve.bm25 import Bm25Index
from rvs.retrieve.rerank import rerank
from rvs.stores.base import Hit
from rvs.stores.build import load, open_store

EVAL = Path(__file__).parent
DATA = EVAL.parent / "data"
QUESTIONS = EVAL / "questions_v2.jsonl"
OUT = EVAL / "results" / "tune_dev.jsonl"
CATEGORIES = ("direct", "multi_article", "cross_regulation", "recital")
BM25_WEIGHTS = (0, 0.25, 0.5, 1.0)
LIST = 50  # chunks taken from each of the two lists
TOP = 5                # the results the regulation rule looks at (the ones recall@5 counts)
REGULATION_FACTOR = 0.9  # variant c of Subplan 13b: other regulations, when the question names exactly one
# Words that name a regulation in a question (Subplan 13b). Word starts must match, so plurals and "AI Act's" count.
REGULATIONS = {"AIA": ("ai act", "artificial intelligence act", "2024/1689"),
               "GDPR": ("gdpr", "general data protection regulation", "2016/679", "personal data"),
               "MDR": ("mdr", "medical device regulation", "2017/745", "medical device")}
NAMED = {reg: re.compile(r"\b(?:" + "|".join(map(re.escape, words)) + ")", re.I) for reg, words in REGULATIONS.items()}


def dev_questions() -> list[dict]:
    return [q for q in map(json.loads, QUESTIONS.open()) if q["verified"] and q["split"] == "dev" and q["expected_articles"]]


def vector_lists(name: str, chunks: list[dict], vectors: np.ndarray, questions: list[dict]) -> list[list[Hit]]:
    out = []
    for q in questions:
        scores = vectors @ embed_query(q["question"], MODELS[name])
        out.append([Hit(chunks[i]["chunk_id"], float(scores[i]), chunks[i]) for i in np.argsort(-scores)[:LIST]])
    return out


def fuse(vec: list[Hit], bm: list[Hit], weight: float, vec_weight: float = 1) -> list[Hit]:
    payload = {h.chunk_id: h.payload for h in vec + bm}
    pairs = weighted_rrf([([h.chunk_id for h in vec], vec_weight), ([h.chunk_id for h in bm], weight)])
    return [Hit(cid, score, payload[cid]) for cid, score in pairs]


def recall(expected: list[str], hits: list[Hit], k: int) -> float:
    return len({a for h in hits[:k] for a in h.payload["articles"]} & set(expected)) / len(expected)


def rr(expected: list[str], hits: list[Hit]) -> float:
    return next((1 / n for n, h in enumerate(hits[:10], 1) if set(h.payload["articles"]) & set(expected)), 0.0)


def score(name: str, questions: list[dict], lists: list[list[Hit]], **extra) -> dict:
    mean = lambda xs: round(float(np.mean(xs)), 4)  # noqa: E731
    pairs = [(q["expected_articles"], hits) for q, hits in zip(questions, lists)]
    by_cat = defaultdict(list)
    for q, (e, hits) in zip(questions, pairs):
        by_cat[q["category"]].append(recall(e, hits, 5))
    row = {"variant": name, "n": len(pairs), "recall_at_5": mean([recall(e, h, 5) for e, h in pairs]),
           "mrr": mean([rr(e, h) for e, h in pairs]), "recall_at_20": mean([recall(e, h, 20) for e, h in pairs]),
           "recall_at_50": mean([recall(e, h, 50) for e, h in pairs]),
           "category": {c: mean(by_cat[c]) for c in CATEGORIES},
           "recital_share": mean([np.mean([h.payload["unit_type"] == "recital" for h in hits[:5]]) for hits in lists]),
           **extra}
    with OUT.open("a") as f:
        f.write(json.dumps(row) + "\n")
    print(f"| {name} | {row['recall_at_5']:.3f} | {row['mrr']:.3f} | {row['recall_at_20']:.3f} | {row['recall_at_50']:.3f} | "
          + " | ".join(f"{row['category'][c]:.3f}" for c in CATEGORIES)
          + f" | {row['recital_share']:.3f} | {row.get('rerank_ms', '')} |", flush=True)
    return row


def header() -> None:
    print("| variant | recall@5 | MRR | recall@20 | recall@50 | " + " | ".join(CATEGORIES)
          + " | recitals in top 5 | rerank p50 / p95 ms |\n" + "|---" * 11 + "|")


def candidates(args) -> None:
    questions = dev_questions()
    header()
    index = Bm25Index(load(DATA, "legal_unit")[0])
    bm = [index.search(q["question"], LIST) for q in questions]
    score("BM25 alone", questions, bm, stage="candidates")
    for name in args.models:
        chunks, vectors = load(DATA, "legal_unit", name)
        vec = vector_lists(name, chunks, vectors, questions)
        for w in BM25_WEIGHTS:
            score(f"{name} + BM25 x{w}" if w else f"{name} alone", questions,
                  [fuse(v, b, w) for v, b in zip(vec, bm)], stage="candidates", model=name, bm25_weight=w)


def selection(args) -> None:
    questions = dev_questions()
    chunks, vectors = load(DATA, "legal_unit", args.model)
    vec = vector_lists(args.model, chunks, vectors, questions)
    index = Bm25Index(chunks)
    bm = [index.search(q["question"], LIST) for q in questions]
    fused = [fuse(v, b, args.bm25_weight) for v, b in zip(vec, bm)]
    print(f"candidates: {args.model} + BM25 x{args.bm25_weight}")
    header()
    score("chunks, no collapse", questions, fused, stage="selection")
    rules = {"no recital rule": lambda h: collapse(h), "max 1 recital": lambda h: cap_recitals(collapse(h), 5, 1),
             "recitals x0.95": lambda h: collapse(weigh_recitals(h, 0.95)),
             "recitals x0.9": lambda h: collapse(weigh_recitals(h, 0.9))}
    extra = dict(stage="selection", model=args.model, bm25_weight=args.bm25_weight)
    for rule, apply in rules.items():
        score(f"articles, {rule}", questions, [apply(h) for h in fused], rule=rule, rerank=0, **extra)
    cache: dict[tuple[str, str], float] = {}  # (question id, chunk id) -> reranker score, deterministic
    for depth in (10, 20):
        for rule, apply in rules.items():
            lists, times = [], []
            for q, hits in zip(questions, fused):
                pool = collapse(hits) if rule == "max 1 recital" else apply(hits)  # the cap applies to the reranked order
                timed = rule == "no recital rule"  # latency is measured once per depth, on uncached pairs
                todo = [h for h in pool[:depth] if timed or (q["id"], h.chunk_id) not in cache]
                t = time.perf_counter()
                for h in rerank(q["question"], todo, keep=len(todo)):
                    cache[q["id"], h.chunk_id] = h.score
                times += [1000 * (time.perf_counter() - t)] if timed else []
                ranked = sorted(pool[:depth], key=lambda h: -cache[q["id"], h.chunk_id]) + pool[depth:]
                lists.append(cap_recitals(ranked, 5, 1) if rule == "max 1 recital" else ranked)
            ms = {"rerank_ms": "{:.0f} / {:.0f}".format(*np.percentile(times, [50, 95]))} if times else {}
            score(f"articles, {rule}, rerank {depth}", questions, lists, rule=rule, rerank=depth, **ms, **extra)


def named_regulations(question: str) -> list[str]:
    return [reg for reg, pattern in NAMED.items() if pattern.search(question)]


def weigh_regulations(hits: list[Hit], named: list[str], factor: float) -> list[Hit]:
    """If exactly one regulation is named, multiply the scores of the others by `factor` and sort again."""
    if len(named) != 1:
        return hits
    return sorted((Hit(h.chunk_id, h.score * (1 if h.payload["regulation"] == named[0] else factor), h.payload)
                   for h in hits), key=lambda h: -h.score)


def cover_regulations(hits: list[Hit], named: list[str], top: int = TOP) -> list[Hit]:
    """If two or more regulations are named, each gets its best result into the first `top`.

    A missing one takes the place of the lowest-ranked result of the regulation with the most results there. The
    newcomer goes to the end of the top (its score is the lowest), the result it replaces to the place just below."""
    if len(named) < 2:
        return hits
    head, rest = hits[:top], hits[top:]
    for reg in named:
        if any(h.payload["regulation"] == reg for h in head):
            continue
        best = next((h for h in rest if h.payload["regulation"] == reg), None)
        if best is None:
            continue
        counts = [h.payload["regulation"] for h in head]
        crowded = max(counts, key=counts.count)
        if counts.count(crowded) < 2:  # nothing over-represented
            continue
        out = [h for h in head if h.payload["regulation"] == crowded][-1]
        head = [h for h in head if h is not out] + [best]
        rest = [out] + [h for h in rest if h is not best]
    return head + rest


def regulations(args) -> None:
    questions = dev_questions()
    for q in (q for q in map(json.loads, QUESTIONS.open()) if q["verified"] and q["split"] == "dev"):
        print(q["id"], q["category"], named_regulations(q["question"]) or "-", q["expected_articles"], sep=" | ")
    chunks, vectors = load(DATA, "legal_unit", article.MODEL)
    index = Bm25Index(chunks)
    bm = [index.search(q["question"], LIST) for q in questions]
    named = [named_regulations(q["question"]) for q in questions]
    lists = {"exact": vector_lists(article.MODEL, chunks, vectors, questions)}
    for name in ("pgvector", "qdrant"):
        store = open_store(name, "hnsw", "legal_unit", model=article.MODEL)
        lists[name] = [store.search(embed_query(q["question"], MODELS[article.MODEL]), LIST) for q in questions]
    for source, vec in lists.items():
        print("\n" + source)
        header()
        fused = [weigh_recitals(fuse(v, b, article.BM25_WEIGHT), article.RECITAL_FACTOR) for v, b in zip(vec, bm)]
        for variant in "abc":
            out, start = [], time.perf_counter()
            for hits, names in zip(fused, named):
                if variant == "c":
                    hits = weigh_regulations(hits, names, REGULATION_FACTOR)
                hits = collapse(hits)
                out.append(hits if variant == "a" else cover_regulations(hits, names))
            ms = 1000 * (time.perf_counter() - start) / len(questions)
            at = {f"recall_at_{k}": round(float(np.mean([recall(q["expected_articles"], h, k)
                                                         for q, h in zip(questions, out)])), 4) for k in (8, 10)}
            row = score(f"variant {variant}", questions, out, stage="regulations", source=source, rule_ms=round(ms, 3), **at)
            print("  recall@8 {recall_at_8:.3f}, recall@10 {recall_at_10:.3f}, rule {rule_ms} ms per question".format(**row))


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="stage", required=True)
    c = sub.add_parser("candidates")
    c.add_argument("--models", nargs="+", choices=MODELS, default=["bge_small", "bge_base"])
    s = sub.add_parser("selection")
    s.add_argument("--model", choices=MODELS, required=True)
    s.add_argument("--bm25-weight", type=float, required=True)
    sub.add_parser("regulations")
    args = ap.parse_args()
    OUT.parent.mkdir(exist_ok=True)
    {"candidates": candidates, "selection": selection, "regulations": regulations}[args.stage](args)


if __name__ == "__main__":
    main()
