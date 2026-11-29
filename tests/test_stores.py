"""Both stores on 50 fixed random unit vectors, in a throwaway table and collection (chunks_test)."""
import numpy as np
import pytest

pytestmark = pytest.mark.services

REGS = ("AIA", "GDPR", "MDR")


@pytest.fixture(scope="module")
def data():
    rng = np.random.default_rng(0)
    vectors = rng.normal(size=(51, 384)).astype(np.float32)
    vectors /= np.linalg.norm(vectors, axis=1, keepdims=True)
    chunks = [{"chunk_id": f"T:{i}", "regulation": REGS[i % 3], "unit_type": "article", "article_key": f"T:{i}",
               "articles": [f"T:{i}"], "paragraph": None, "title": f"title {i}", "text": f"text {i}",
               "content_hash": str(i), "strategy": "test"} for i in range(50)]
    return chunks, vectors[:50], vectors[50]  # the last vector is the query


@pytest.fixture(scope="module")
def stores(data):
    from rvs.stores.pgvector_store import PgVectorStore
    from rvs.stores.qdrant_store import QdrantStore
    chunks, vectors, _ = data
    pg, qd = PgVectorStore("test", "exact"), QdrantStore("test")
    for store in (pg, qd):
        store.reset("test")
        store.upsert(chunks, vectors)
        store.build_index()
    yield pg, qd
    pg.conn.execute("DROP TABLE IF EXISTS chunks_test")
    qd.client.delete_collection("chunks_test")


def test_exact_pgvector_and_qdrant_agree(data, stores):
    chunks, vectors, query = data
    expected = [chunks[i]["chunk_id"] for i in np.argsort(-(vectors @ query))[:5]]  # numpy brute force
    pg, qd = stores
    pg_hits, qd_hits = pg.search(query, 5), qd.search(query, 5)
    assert [h.chunk_id for h in pg_hits] == [h.chunk_id for h in qd_hits] == expected
    assert np.allclose([h.score for h in pg_hits], [h.score for h in qd_hits], atol=1e-4)


def test_regulation_filter(data, stores):
    _, _, query = data
    for store in stores:
        hits = store.search(query, 5, regulation="GDPR")
        assert len(hits) == 5 and {h.payload["regulation"] for h in hits} == {"GDPR"}


def test_delete_removes_ids(data, stores):
    _, _, query = data
    for store in stores:
        gone = [h.chunk_id for h in store.search(query, 2)]
        store.delete(gone)
        assert not set(gone) & {h.chunk_id for h in store.search(query, 50)}
