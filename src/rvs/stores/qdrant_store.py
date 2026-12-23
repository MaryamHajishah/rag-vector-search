"""Qdrant: one collection per strategy and embedding model (chunks_legal_unit, chunks_legal_unit_bge_base), cosine, HNSW.

HNSW settings match pgvector (m=16, ef_construct=100, search hnsw_ef=64) for a fair comparison.
Two thresholds are lowered so HNSW is really built and used on collections this small:
  indexing_threshold (server default 10,000 KB): segments smaller than this get no HNSW index.
    One 384-dim float32 vector is 1.5 KB, so 2,209 chunks are about 3,300 KB: never indexed.
  full_scan_threshold (default 10,000 KB): when the vectors to search (after a filter) are fewer
    than this, Qdrant brute-forces them instead of walking the graph.
indexing_threshold is set to 1 KB (less than one vector), full_scan_threshold to 10 KB (about 7
vectors, the smallest value Qdrant accepts). Indexing is off (0) during the bulk upload and
switched on by build_index(), so insert time and index build time are measured separately.
"""
import os
import time
import uuid

import numpy as np
from qdrant_client import QdrantClient, models

from rvs.stores.base import Hit

QDRANT_URL = os.environ.get("QDRANT_URL", "http://localhost:6333")  # same as .env.example; gRPC uses port 6334
HNSW_M, HNSW_EF_CONSTRUCT, HNSW_EF = 16, 100, 64
INDEXING_THRESHOLD_KB = 1
FULL_SCAN_THRESHOLD_KB = 10  # Qdrant rejects values below 10
BATCH = 256  # points per upsert request


def point_id(chunk_id: str) -> str:
    """Qdrant ids must be ints or UUIDs: a UUID derived from the chunk id (any fixed namespace works)."""
    return str(uuid.uuid5(uuid.NAMESPACE_URL, chunk_id))


class QdrantStore:
    def __init__(self, strategy: str, url: str = QDRANT_URL, model: str = "bge_small"):
        self.strategy, self.model = strategy, model
        self.client = QdrantClient(url=url, prefer_grpc=True, timeout=60)  # gRPC on 6334: binary, like psycopg

    @property
    def collection(self) -> str:
        return f"chunks_{self.strategy}" + ("" if self.model == "bge_small" else f"_{self.model}")

    def reset(self, strategy: str, dim: int = 384) -> None:
        """Drop and recreate the collection, with the keyword payload index on regulation."""
        self.strategy = strategy
        if self.client.collection_exists(self.collection):
            self.client.delete_collection(self.collection)
        self.client.create_collection(
            self.collection,
            vectors_config=models.VectorParams(size=dim, distance=models.Distance.COSINE),
            hnsw_config=models.HnswConfigDiff(m=HNSW_M, ef_construct=HNSW_EF_CONSTRUCT,
                                              full_scan_threshold=FULL_SCAN_THRESHOLD_KB),
            optimizers_config=models.OptimizersConfigDiff(indexing_threshold=0),  # off during upload
        )
        # Created before the points, so HNSW also builds its extra links per regulation value.
        self.client.create_payload_index(self.collection, "regulation", models.PayloadSchemaType.KEYWORD)

    def upsert(self, chunks: list[dict], vectors: np.ndarray) -> None:
        for i in range(0, len(chunks), BATCH):
            points = [models.PointStruct(id=point_id(c["chunk_id"]), vector=v.tolist(), payload=c)
                      for c, v in zip(chunks[i:i + BATCH], vectors[i:i + BATCH])]
            self.client.upsert(self.collection, points, wait=True)

    def build_index(self, timeout: float = 600) -> dict:
        """Switch indexing on and wait until every vector is in an HNSW index."""
        self.client.update_collection(
            self.collection, optimizers_config=models.OptimizersConfigDiff(indexing_threshold=INDEXING_THRESHOLD_KB))
        deadline = time.monotonic() + timeout
        while True:
            info = self.client.get_collection(self.collection)
            if info.status == models.CollectionStatus.GREEN and (info.indexed_vectors_count or 0) >= info.points_count:
                return {"rows": info.points_count, "indexed_vectors_count": info.indexed_vectors_count,
                        "segments": info.segments_count}
            if time.monotonic() > deadline:
                raise TimeoutError(f"{self.collection}: {info.indexed_vectors_count} of {info.points_count} indexed")
            time.sleep(0.05)

    def search(self, vector: np.ndarray, k: int, regulation: str | None = None) -> list[Hit]:
        flt = None
        if regulation:
            flt = models.Filter(must=[models.FieldCondition(key="regulation",
                                                            match=models.MatchValue(value=regulation))])
        res = self.client.query_points(self.collection, query=vector.tolist(), query_filter=flt, limit=k,
                                       search_params=models.SearchParams(hnsw_ef=HNSW_EF), with_payload=True)
        return [Hit(p.payload["chunk_id"], p.score, p.payload) for p in res.points]

    def delete(self, chunk_ids: list[str]) -> None:
        self.client.delete(self.collection, models.PointIdsList(points=[point_id(c) for c in chunk_ids]), wait=True)

    def hashes(self) -> dict[str, str]:
        """Scrolls all points, payload fields only (no vectors), 1,000 per page."""
        out, offset = {}, None
        while True:
            points, offset = self.client.scroll(self.collection, limit=1000, offset=offset,
                                                with_payload=["chunk_id", "content_hash"], with_vectors=False)
            out.update({p.payload["chunk_id"]: p.payload["content_hash"] for p in points})
            if offset is None:
                return out

    def chunks(self) -> list[dict]:
        """Every chunk payload without its vector, in chunk_id order (for BM25)."""
        out, offset = [], None
        while True:
            points, offset = self.client.scroll(self.collection, limit=1000, offset=offset, with_payload=True,
                                                with_vectors=False)
            out += [p.payload for p in points]
            if offset is None:
                return sorted(out, key=lambda c: c["chunk_id"])
