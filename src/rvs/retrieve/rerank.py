"""Cross-encoder reranking with BAAI/bge-reranker-base (loaded once, on CPU)."""
from rvs.stores.base import Hit

MODEL = "BAAI/bge-reranker-base"
MAX_LENGTH = 512  # query + passage tokens, the model's limit; a longer pair loses the end of the passage
BATCH_SIZE = 4    # pairs are length-sorted; small batches pad less (20 legal-unit pairs: 6.0 s vs 11.6 s at 20)
_model = None


def model():
    global _model
    if _model is None:
        from sentence_transformers import CrossEncoder
        _model = CrossEncoder(MODEL, max_length=MAX_LENGTH, device="cpu")
    return _model


def rerank(query: str, hits: list[Hit], keep: int = 5) -> list[Hit]:
    """Score every (question, chunk text) pair and return the best `keep`, with the reranker score."""
    if not hits:
        return []
    scores = model().predict([(query, h.payload["text"]) for h in hits], batch_size=BATCH_SIZE,
                             show_progress_bar=False)
    order = sorted(range(len(hits)), key=lambda i: -scores[i])
    return [Hit(hits[i].chunk_id, float(scores[i]), hits[i].payload) for i in order[:keep]]
