"""BM25 (rank_bm25, BM25Okapi) over the chunk texts of one store, built in memory from the stored chunks.

Unlike the Postgres keyword search (all words must match), BM25 scores a chunk for every query word it contains and
weights rare words more. Plain words only: no stemming, so "fine" does not match "fines".
"""
import re

from rank_bm25 import BM25Okapi

from rvs.stores.base import Hit

# A token is letters and digits, with inner "/", ".", "-", "^" and apostrophes, so 2016/679, 10^25 and
# post-market stay whole.
TOKEN = re.compile(r"[a-z0-9]+(?:[/.^’'-][a-z0-9]+)*")
STOPWORDS = frozenset("""a an and are as at be been by can do does for from had has have how i if in into is it its
may me my no not of on or our shall should so such than that the their them then there these they this those to under
up was we were what when where which who whose why will with would you your""".split())


def tokenize(text: str) -> list[str]:
    return [t for t in TOKEN.findall(text.lower()) if t not in STOPWORDS]


class Bm25Index:
    def __init__(self, chunks: list[dict]):
        self.chunks = chunks
        self.bm25 = BM25Okapi([tokenize(c["text"]) for c in chunks])  # k1 = 1.5, b = 0.75 (library defaults)

    def search(self, query: str, k: int, regulation: str | None = None) -> list[Hit]:
        """Top k chunks with a score above 0, best first (ties by chunk order)."""
        scores = self.bm25.get_scores(tokenize(query))
        order = sorted((i for i, c in enumerate(self.chunks)
                        if scores[i] > 0 and regulation in (None, c["regulation"])), key=lambda i: -scores[i])
        return [Hit(self.chunks[i]["chunk_id"], float(scores[i]), self.chunks[i]) for i in order[:k]]


def index(store) -> Bm25Index:
    """The store's index, built on first use and kept on the store object (a running API must restart after a sync)."""
    if getattr(store, "bm25", None) is None:
        store.bm25 = Bm25Index(store.chunks())
    return store.bm25
