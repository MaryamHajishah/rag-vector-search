"""Load one strategy's chunks and cached vectors into one store and build its index.

    python -m rvs.stores.build --store pgvector --index hnsw --strategy legal_unit

Prints rows, insert seconds and index build seconds (measured separately).
"""
import argparse
import json
import logging
import time
from pathlib import Path

import numpy as np

from rvs.ingest.embed import MODELS, cache_dir, load_cache

STRATEGIES = ("legal_unit", "fixed")
log = logging.getLogger("build")


def load(data: Path, strategy: str, model: str = "bge_small") -> tuple[list[dict], np.ndarray]:
    """The strategy's chunks and their vectors from the embedding cache, in the same order."""
    with (data / "chunks" / f"{strategy}.jsonl").open() as f:
        chunks = [json.loads(line) for line in f]
    cached, hashes = load_cache(cache_dir(data, MODELS[model]))
    row = {h: i for i, h in enumerate(hashes)}
    missing = [c["chunk_id"] for c in chunks if c["content_hash"] not in row]
    if missing:
        raise SystemExit(f"{len(missing)} chunks have no cached vector (first {missing[0]}); run make embed")
    return chunks, cached[[row[c["content_hash"]] for c in chunks]]


def open_store(store: str, index: str, strategy: str, probes: int | None = None, model: str = "bge_small"):
    if store == "qdrant":
        from rvs.stores.qdrant_store import QdrantStore
        return QdrantStore(strategy, model=model)
    from rvs.stores.pgvector_store import PgVectorStore
    return PgVectorStore(strategy, index, probes, model=model)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--store", choices=("pgvector", "qdrant"), required=True)
    ap.add_argument("--index", choices=("exact", "hnsw", "ivfflat"), default="hnsw")
    ap.add_argument("--strategy", choices=STRATEGIES, required=True)
    ap.add_argument("--model", choices=MODELS, default="bge_small", help="embedding model (rvs.ingest.embed.MODELS)")
    ap.add_argument("--data", default="data", type=Path)
    args = ap.parse_args()
    if args.store == "qdrant" and args.index != "hnsw":
        ap.error("Qdrant has only an HNSW index (--index hnsw)")

    chunks, vectors = load(args.data, args.strategy, args.model)
    store = open_store(args.store, args.index, args.strategy, model=args.model)
    store.reset(args.strategy, vectors.shape[1])
    start = time.perf_counter()
    store.upsert(chunks, vectors)
    insert_s = time.perf_counter() - start
    start = time.perf_counter()
    info = store.build_index()
    index_s = time.perf_counter() - start
    extra = " | ".join(f"{k} {v}" for k, v in info.items() if k != "rows")
    log.info("%s %s %s %s: rows %d | insert %.2f s | index build %.2f s | %s", args.store, args.index,
             args.strategy, args.model, info["rows"], insert_s, index_s, extra)


if __name__ == "__main__":
    logging.basicConfig(level=logging.WARNING, format="%(message)s")
    log.setLevel(logging.INFO)
    main()
