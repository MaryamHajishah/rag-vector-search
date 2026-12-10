"""Incremental re-ingestion: bring pgvector and Qdrant in line with a chunk file, writing only what changed.

    python -m rvs.ingest.sync --strategy legal_unit [--chunks data/chunks/legal_unit.jsonl]

Per store, chunk ids are compared by content_hash (sha256 of the text):
  new        in the file only            -> embedded if needed, upserted
  changed    in both, hash differs       -> embedded if needed, upserted (same id, so it replaces the old row)
  removed    in the store only           -> deleted
  unchanged  in both, same hash          -> not touched
Texts go through the embedding cache of rvs.ingest.embed (keyed by content hash), so a text embedded once is never
embedded again; the cache keeps the vectors of old texts, which is harmless. The pgvector ANN index stays as built:
HNSW takes inserts and deletes; IVFFlat lists are not retrained on insert, so an IVFFlat table gets a warning.
"seconds" per store excludes loading the embedding model (printed separately when it happens).
"""
import argparse
import json
import logging
import time
from pathlib import Path

from rvs.ingest.embed import MODEL, MODELS, cache_dir, embed_cached, load_cache
from rvs.ingest.embed import model as embedder
from rvs.stores.build import STRATEGIES

log = logging.getLogger("sync")


def diff(file_hashes: dict[str, str], store_hashes: dict[str, str]) -> dict[str, list[str]]:
    both = file_hashes.keys() & store_hashes.keys()
    return {"new": sorted(file_hashes.keys() - store_hashes.keys()),
            "changed": sorted(c for c in both if file_hashes[c] != store_hashes[c]),
            "removed": sorted(store_hashes.keys() - file_hashes.keys()),
            "unchanged": sorted(c for c in both if file_hashes[c] == store_hashes[c])}


def sync_store(store, chunks: list[dict], cache: Path, name: str = MODEL) -> dict:
    """Upsert the new and changed chunks, delete the removed ones; counts, newly embedded texts and seconds."""
    start = time.perf_counter()
    by_id = {c["chunk_id"]: c for c in chunks}
    d = diff({c["chunk_id"]: c["content_hash"] for c in chunks}, store.hashes())
    todo = [by_id[i] for i in d["new"] + d["changed"]]
    embedded, load_s = 0, 0.0
    if todo:
        if any(c["content_hash"] not in set(load_cache(cache)[1]) for c in todo):
            t = time.perf_counter()
            embedder(name)  # loads the model on the first call of the process, returns at once afterwards
            load_s = time.perf_counter() - t
        embedded = embed_cached(todo, cache, name)["embedded"]
        vectors, hashes = load_cache(cache)
        row = {h: i for i, h in enumerate(hashes)}
        store.upsert(todo, vectors[[row[c["content_hash"]] for c in todo]])
    if d["removed"]:
        store.delete(d["removed"])
    return {**{k: len(v) for k, v in d.items()}, "embedded": embedded,
            "seconds": time.perf_counter() - start - load_s, "model_load_s": load_s}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--strategy", choices=STRATEGIES, required=True)
    ap.add_argument("--chunks", type=Path, help="chunk file (default data/chunks/<strategy>.jsonl)")
    ap.add_argument("--model", choices=MODELS, default="bge_small", help="which tables and collections to sync")
    ap.add_argument("--data", default="data", type=Path, help="data folder holding the embedding cache (emb/)")
    args = ap.parse_args()
    path = args.chunks or args.data / "chunks" / f"{args.strategy}.jsonl"
    chunks = [json.loads(line) for line in path.open()]
    if len({c["chunk_id"] for c in chunks}) != len(chunks):
        raise SystemExit(f"{path}: duplicate chunk ids")

    from rvs.stores.pgvector_store import PgVectorStore
    from rvs.stores.qdrant_store import QdrantStore
    pg = PgVectorStore(args.strategy, model=args.model)  # the index mode matters for search only; the table keeps its ANN index
    if any(name.endswith("_ivfflat") for name in pg.ann_indexes()):
        log.warning("warning: %s has an IVFFlat index; its lists are not retrained on insert, rebuild it with "
                    "python -m rvs.stores.build after large changes", pg.table)
    log.info("%s: %d chunks", path, len(chunks))
    for name, store in (("pgvector", pg), ("qdrant", QdrantStore(args.strategy, model=args.model))):
        s = sync_store(store, chunks, cache_dir(args.data, MODELS[args.model]), MODELS[args.model])
        load = f" (+ model load {s['model_load_s']:.1f} s)" if s["model_load_s"] else ""
        log.info("%s %s: new %d | changed %d | removed %d | unchanged %d | newly embedded %d | %.2f s%s | rows now %d",
                 name, store.table if name == "pgvector" else store.collection, s["new"], s["changed"], s["removed"],
                 s["unchanged"], s["embedded"], s["seconds"], load, len(store.hashes()))


if __name__ == "__main__":
    logging.basicConfig(level=logging.WARNING, format="%(message)s")
    log.setLevel(logging.INFO)
    main()
