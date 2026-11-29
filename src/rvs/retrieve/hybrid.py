"""Retrieval modes: vector, hybrid (vector + keyword fused with RRF) and hybrid_rerank.

vector:        the store's top k for the query embedding.
hybrid:        20 vector + 20 keyword candidates, fused with reciprocal rank fusion (k=60), top k.
hybrid_rerank: the fused top 20 reranked by the cross-encoder, top k.
k is 5 for answers; the eval asks for 10 because MRR looks at the top 10.
"""
import time

from rvs.ingest.embed import embed_query
from rvs.retrieve.keyword import keyword_search
from rvs.retrieve.rerank import rerank
from rvs.stores.base import Hit

MODES = ("vector", "hybrid", "hybrid_rerank")
CANDIDATES = 20  # per list before fusion, and the number of fused chunks the reranker sees
RRF_K = 60       # the constant from the original RRF paper: damps the weight of the very top ranks


def rrf(lists: list[list[str]], k: int = RRF_K) -> list[tuple[str, float]]:
    """Reciprocal rank fusion: score(id) = sum over lists of 1 / (k + rank), rank starting at 1.
    Ties keep first-seen order, so the earlier list (vector) wins a tie."""
    scores: dict[str, float] = {}
    for ids in lists:
        for rank, chunk_id in enumerate(ids, 1):
            scores[chunk_id] = scores.get(chunk_id, 0.0) + 1 / (k + rank)
    return sorted(scores.items(), key=lambda item: -item[1])  # sorted() is stable


def retrieve(query: str, store, strategy: str, mode: str, regulation: str | None = None,
             k: int = 5) -> tuple[list[Hit], dict]:
    """(top k hits, timings in ms: embed, search, keyword, rerank, e2e). Keyword search is Postgres for every store."""
    if mode not in MODES:
        raise ValueError(f"mode must be one of {MODES}")
    ms = {}
    start = time.perf_counter()
    vector = embed_query(query)
    t = time.perf_counter()
    ms["embed"] = 1000 * (t - start)
    if mode == "vector":
        hits = store.search(vector, k, regulation)
        ms["search"] = 1000 * (time.perf_counter() - t)
    else:
        vec_hits = store.search(vector, CANDIDATES, regulation)
        t2 = time.perf_counter()
        kw_hits = keyword_search(query, strategy, CANDIDATES, regulation)
        t3 = time.perf_counter()
        ms["search"], ms["keyword"] = 1000 * (t2 - t), 1000 * (t3 - t2)
        payload = {h.chunk_id: h.payload for h in kw_hits + vec_hits}
        fused = rrf([[h.chunk_id for h in vec_hits], [h.chunk_id for h in kw_hits]])[:CANDIDATES]
        hits = [Hit(chunk_id, score, payload[chunk_id]) for chunk_id, score in fused]
        if mode == "hybrid_rerank":
            hits = rerank(query, hits, keep=k)
            ms["rerank"] = 1000 * (time.perf_counter() - t3)
        hits = hits[:k]
    ms["e2e"] = 1000 * (time.perf_counter() - start)
    return hits, ms
