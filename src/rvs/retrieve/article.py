"""Pieces of the `article` mode: weighted fusion, one result per article, recital rules.

Settings chosen on the dev split of eval set v2 (Subplan 13, eval/tune_retrieval.py). cap_recitals was tried there
and lost; it stays for that script only.
"""
from rvs.stores.base import Hit

RRF_K = 60
MODEL = "bge_base"     # key in rvs.ingest.embed.MODELS; also part of the table and collection names
LIST = 50              # chunks taken from the vector list and from the BM25 list
BM25_WEIGHT = 0.25     # against 1 for the vector list
RECITAL_FACTOR = 0.9   # recitals explain articles but rarely answer; a full-weight recital pushed articles out of the top 5


def weighted_rrf(lists: list[tuple[list[str], float]], k: int = RRF_K) -> list[tuple[str, float]]:
    """Reciprocal rank fusion with a weight per list: score(id) = sum of weight / (k + rank). Ties keep first-seen order."""
    scores: dict[str, float] = {}
    for ids, weight in lists:
        if weight:
            for rank, chunk_id in enumerate(ids, 1):
                scores[chunk_id] = scores.get(chunk_id, 0.0) + weight / (k + rank)
    return sorted(scores.items(), key=lambda item: -item[1])


def is_recital(hit: Hit) -> bool:
    return hit.payload["unit_type"] == "recital"


def weigh_recitals(hits: list[Hit], factor: float) -> list[Hit]:
    """Multiply the scores of recitals by `factor` and sort again."""
    return sorted((Hit(h.chunk_id, h.score * factor if is_recital(h) else h.score, h.payload) for h in hits),
                  key=lambda h: -h.score)


def collapse(hits: list[Hit]) -> list[Hit]:
    """One hit per article_key: its best chunk, in the order of the (sorted) input."""
    best: dict[str, Hit] = {}
    for h in hits:
        best.setdefault(h.payload["article_key"], h)
    return list(best.values())


def cap_recitals(hits: list[Hit], top: int, limit: int) -> list[Hit]:
    """At most `limit` recitals among the first `top`; the surplus moves behind them, everything else keeps its order."""
    head, moved, recitals = [], [], 0
    for h in hits:
        if len(head) < top and is_recital(h):
            recitals += 1
            if recitals > limit:
                moved.append(h)
                continue
        head.append(h)
    return head[:top] + moved + head[top:]


def select(vec: list[Hit], bm25: list[Hit]) -> list[Hit]:
    """The article list: fuse, weigh recitals, one chunk per article. The order comes from the fused score; the score
    of a hit is its cosine (0 for a chunk only BM25 found), so refusal can still use a similarity."""
    payload = {h.chunk_id: h.payload for h in bm25 + vec}
    cosine = {h.chunk_id: h.score for h in vec}
    fused = weighted_rrf([([h.chunk_id for h in vec], 1.0), ([h.chunk_id for h in bm25], BM25_WEIGHT)])
    ranked = weigh_recitals([Hit(cid, score, payload[cid]) for cid, score in fused], RECITAL_FACTOR)
    return [Hit(h.chunk_id, cosine.get(h.chunk_id, 0.0), h.payload) for h in collapse(ranked)]
