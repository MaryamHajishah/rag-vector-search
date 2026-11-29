"""The API with FastAPI's TestClient: a fake store and a fixed query vector, so no database or model is needed."""
import numpy as np
import pytest
from fastapi.testclient import TestClient

from rvs.api import main as M
from rvs.stores.base import Hit

client = TestClient(M.app)


class FakeStore:
    """Two AIA chunks and one GDPR chunk; records the last search call."""
    def __init__(self):
        self.calls = []
        self.hits = [Hit(f"{reg}:art:{n}:1", score, {"regulation": reg, "article_key": f"{reg}:art:{n}",
                                                      "articles": [f"{reg}:art:{n}"], "title": f"Article {n}",
                                                      "text": f"{reg} Article {n} ..."})
                     for reg, n, score in (("AIA", 50, 0.91), ("AIA", 52, 0.88), ("GDPR", 13, 0.80))]

    def search(self, vector, k, regulation=None):
        self.calls.append((k, regulation))
        return [h for h in self.hits if regulation in (None, h.payload["regulation"])][:k]


@pytest.fixture
def fake(monkeypatch):
    store = FakeStore()
    monkeypatch.setenv("RETRIEVAL_MODE", "vector")
    monkeypatch.setattr(M.A, "store", lambda s: store)
    monkeypatch.setattr("rvs.retrieve.hybrid.embed_query", lambda text: np.zeros(384, np.float32))
    return store


@pytest.mark.parametrize("pg, qd, status", [(True, True, 200), (True, False, 503), (False, True, 503)])
def test_health_checks_both_databases(monkeypatch, pg, qd, status):
    monkeypatch.setattr(M, "postgres_ok", lambda: pg)
    monkeypatch.setattr(M, "qdrant_ok", lambda: qd)
    r = client.get("/health")
    assert r.status_code == status
    assert r.json() == {"status": "ok" if status == 200 else "unavailable", "postgres": pg, "qdrant": qd}


def test_search_returns_hits_with_score_and_payload(fake):
    r = client.post("/search", json={"query": "transparency obligations for chatbots", "k": 2, "regulation": "AIA"})
    assert r.status_code == 200
    body = r.json()
    assert fake.calls == [(2, "AIA")]   # k and the filter reach the store
    assert [h["chunk_id"] for h in body["hits"]] == ["AIA:art:50:1", "AIA:art:52:1"]
    assert set(body["hits"][0]) == {"chunk_id", "score", "regulation", "article_key", "articles", "title", "text"}
    assert body["hits"][0]["score"] == pytest.approx(0.91)
    assert {"embed", "search", "e2e"} <= set(body["timings_ms"])


def test_search_defaults_to_5_without_filter(fake):
    assert client.post("/search", json={"query": "q"}).status_code == 200
    assert fake.calls == [(5, None)]


@pytest.mark.parametrize("path, body", [
    ("/search", {"query": ""}), ("/search", {"query": "   "}), ("/search", {}),
    ("/search", {"query": "q", "k": 0}), ("/search", {"query": "q", "regulation": "HIPAA"}),
    ("/ask", {"question": ""}), ("/ask", {"question": " \n"}), ("/ask", {})])
def test_empty_or_invalid_input_is_422(fake, path, body):
    assert client.post(path, json=body).status_code == 422
    assert fake.calls == []   # rejected before any retrieval


def test_ask_returns_the_answer_dict(monkeypatch):
    result = {"answer": "Users must be told [AIA:art:50:1].", "citations": ["AIA:art:50:1"], "invalid_citations": [],
              "refused": False, "refusal_reason": None, "top_score": 0.91, "context": ["AIA:art:50:1"],
              "timings_ms": {"embed": 10.0, "search": 2.0, "keyword": None, "rerank": None, "generate": 900.0,
                             "total": 912.0}, "tokens_in": 800, "tokens_out": 20, "cost_usd": 0.0}
    monkeypatch.setattr(M.A, "answer", lambda question: result)
    r = client.post("/ask", json={"question": "Do chatbots have to say they are AI?"})
    assert r.status_code == 200 and r.json() == result
