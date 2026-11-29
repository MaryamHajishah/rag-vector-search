"""Embed the chunk texts of both strategies with BAAI/bge-small-en-v1.5, cached on disk.

Cache: data/emb/bge-small-en-v1.5/vectors.npy (float32, one row per text) and hashes.json
(the chunk content_hash of each row, same order). Only hashes not in the cache are embedded,
so a second run embeds nothing, and both strategies share one cache.

Passages get no prefix; queries get QUERY_PREFIX. bge was trained for retrieval with an
instruction on the (short) query side only: the prefix moves a question towards the passages
that answer it, while passages are embedded once, without it, and serve every query.
"""
import argparse
import json
import logging
import os
import time
from pathlib import Path

import numpy as np

MODEL = "BAAI/bge-small-en-v1.5"
DIM = 384
BATCH_SIZE = 32
QUERY_PREFIX = "Represent this sentence for searching relevant passages: "
STRATEGIES = ("legal_unit", "fixed")

log = logging.getLogger("embed")
_model = None


def model():
    global _model
    if _model is None:
        from sentence_transformers import SentenceTransformer
        _model = SentenceTransformer(MODEL, device="cpu")
    return _model


def embed_passages(texts: list[str]) -> np.ndarray:
    """Chunk texts as they are (no prefix); unit-length float32 rows of DIM numbers."""
    return model().encode(texts, batch_size=BATCH_SIZE, normalize_embeddings=True,
                          convert_to_numpy=True, show_progress_bar=False).astype(np.float32)


def embed_query(text: str) -> np.ndarray:
    """A question, with the bge retrieval prefix; one unit-length float32 vector."""
    return embed_passages([QUERY_PREFIX + text])[0]


def cache_dir(data: Path) -> Path:
    return data / "emb" / MODEL.split("/")[-1]


def load_cache(path: Path) -> tuple[np.ndarray, list[str]]:
    """(vectors, hashes) with vectors[i] the embedding of the text whose content_hash is hashes[i]."""
    if not (path / "hashes.json").exists():
        return np.zeros((0, DIM), np.float32), []
    vectors = np.load(path / "vectors.npy")
    hashes = json.loads((path / "hashes.json").read_text())
    if len(hashes) != len(vectors):
        raise SystemExit(f"{path}: {len(hashes)} hashes but {len(vectors)} vectors; delete the folder")
    return vectors, hashes


def save_cache(path: Path, vectors: np.ndarray, hashes: list[str]) -> None:
    """Write to temporary files first, so an interrupted run never leaves a half-written cache."""
    path.mkdir(parents=True, exist_ok=True)
    with open(path / "vectors.npy.tmp", "wb") as f:
        np.save(f, vectors)
    (path / "hashes.json.tmp").write_text(json.dumps(hashes))
    os.replace(path / "vectors.npy.tmp", path / "vectors.npy")
    os.replace(path / "hashes.json.tmp", path / "hashes.json")


def embed_cached(chunks: list[dict], path: Path) -> dict:
    """Embed the chunks whose content_hash is not cached yet, append them to the cache, return counts."""
    vectors, hashes = load_cache(path)
    known = set(hashes)
    todo = {}  # content_hash -> text, each new text once
    for c in chunks:
        if c["content_hash"] not in known:
            todo.setdefault(c["content_hash"], c["text"])
    seconds = 0.0
    if todo:
        start = time.perf_counter()
        new = embed_passages(list(todo.values()))
        seconds = time.perf_counter() - start
        save_cache(path, np.concatenate([vectors, new]), hashes + list(todo))
    return {"chunks": len(chunks), "cache_hits": sum(c["content_hash"] in known for c in chunks),
            "embedded": len(todo), "seconds": seconds}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--data", default="data", type=Path)
    args = ap.parse_args()
    path = cache_dir(args.data)

    for strategy in STRATEGIES:
        with (args.data / "chunks" / f"{strategy}.jsonl").open() as f:
            chunks = [json.loads(line) for line in f]
        s = embed_cached(chunks, path)
        per_1000 = f"{1000 * s['seconds'] / s['embedded']:.1f}" if s["embedded"] else "n/a"
        log.info("%s: chunks %d | cache hits %d | newly embedded %d | seconds %.1f | seconds per "
                 "1,000 chunks %s", strategy, s["chunks"], s["cache_hits"], s["embedded"],
                 s["seconds"], per_1000)
    vectors, hashes = load_cache(path)
    log.info("cache %s: %d vectors x %d dims", path, *vectors.shape)


if __name__ == "__main__":
    logging.basicConfig(level=logging.WARNING, format="%(message)s")  # quiet library INFO lines
    log.setLevel(logging.INFO)
    main()
