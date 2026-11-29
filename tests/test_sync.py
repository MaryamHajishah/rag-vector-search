"""Incremental sync on 5 small chunks, in a throwaway table and collection (chunks_sync_test), with the
embedding cache in a temporary folder. The real tables, collections and cache are never touched."""
import hashlib

import pytest

pytestmark = pytest.mark.services

TABLE = "sync_test"
TEXTS = ["Providers of high-risk AI systems shall keep the technical documentation for ten years.",
         "The controller shall notify a personal data breach to the supervisory authority within 72 hours.",
         "A medical device shall bear the CE marking of conformity before it is placed on the market.",
         "Deployers shall inform natural persons that they are interacting with an AI system.",
         "Member States shall lay down rules on penalties applicable to infringements."]
CHANGED = "Beekeepers shall register every hive with the regional veterinary office each spring."
NEW = "Notified bodies shall verify the clinical evaluation of class III devices."


def chunk(i: int, text: str) -> dict:
    return {"chunk_id": f"T:art:{i}", "regulation": "AIA", "unit_type": "article", "article_key": f"T:art:{i}",
            "articles": [f"T:art:{i}"], "paragraph": None, "title": f"title {i}", "text": text,
            "content_hash": hashlib.sha256(text.encode()).hexdigest(), "strategy": TABLE}


@pytest.fixture
def stores():
    from rvs.stores.pgvector_store import PgVectorStore
    from rvs.stores.qdrant_store import QdrantStore
    pg, qd = PgVectorStore(TABLE, "hnsw"), QdrantStore(TABLE)
    for store in (pg, qd):
        store.reset(TABLE)
    yield pg, qd
    pg.conn.execute(f"DROP TABLE IF EXISTS chunks_{TABLE}")
    qd.client.delete_collection(f"chunks_{TABLE}")


def test_sync_writes_only_the_difference(stores, tmp_path):
    from rvs.ingest import sync as S
    from rvs.ingest.embed import embed_query
    v1 = [chunk(i, t) for i, t in enumerate(TEXTS)]
    v2 = v1[:3] + [chunk(3, CHANGED), chunk(5, NEW)]  # 0-2 unchanged, 3 changed, 4 removed, 5 new
    counts = ("new", "changed", "removed", "unchanged")
    for n, store in enumerate(stores):
        first = S.sync_store(store, v1, tmp_path)
        assert {k: first[k] for k in counts} == {"new": 5, "changed": 0, "removed": 0, "unchanged": 0}
        store.build_index()  # the ANN index exists before the update, as in the real stores
        second = S.sync_store(store, v2, tmp_path)
        assert {k: second[k] for k in counts} == {"new": 1, "changed": 1, "removed": 1, "unchanged": 3}
        # the first store embeds 5, then the 2 new texts; the second finds all of them in the cache
        assert (first["embedded"], second["embedded"]) == ((5, 2) if n == 0 else (0, 0))
        assert store.hashes() == {c["chunk_id"]: c["content_hash"] for c in v2}  # T:art:4 is gone
        hit = store.search(embed_query(CHANGED), 1)[0]
        assert hit.chunk_id == "T:art:3" and hit.payload["text"] == CHANGED
        again = S.sync_store(store, v2, tmp_path)
        assert {k: again[k] for k in counts} == {"new": 0, "changed": 0, "removed": 0, "unchanged": 5}
