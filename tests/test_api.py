"""The API with FastAPI's TestClient: a fake store and a fixed query vector, so no database or model is needed."""
import json
import logging

import numpy as np
import psycopg
import pytest
from fastapi.testclient import TestClient

from rvs.api import main as M
from rvs.api import protect as P
from rvs.llm.client import DailyQuota, ProviderBusy
from rvs.stores.base import Hit

KEY = "test-key"
client = TestClient(M.app, headers={"X-API-Key": KEY})
no_key = TestClient(M.app)
RESULT = {"answer": "Users must be told [AIA:art:50:1].", "citations": ["AIA:art:50:1"], "invalid_citations": [],
          "refused": False, "refusal_reason": None, "top_score": 0.91, "context": ["AIA:art:50:1"],
          "timings_ms": {"embed": 10.0, "search": 2.0, "keyword": None, "rerank": None, "generate": 900.0,
                         "total": 912.0}, "tokens_in": 800, "tokens_out": 20, "cost_usd": 0.0}


class Clock:
    now = 1000.0

    def __call__(self):
        return self.now


@pytest.fixture(autouse=True)
def clock(monkeypatch):
    """Every test has a key, empty counters and a clock that stands still."""
    c = Clock()
    monkeypatch.setenv("API_KEY", KEY)
    monkeypatch.delenv("LOG_QUESTIONS", raising=False)
    monkeypatch.setattr(M, "limiter", P.Limiter({"search": {60: 60}, "ask": {60: 10, 86_400: 200}}, c))
    return c


@pytest.fixture
def answers(monkeypatch):
    """A fake answer(); records the questions that reach it."""
    asked = []
    monkeypatch.setattr(M.A, "answer", lambda question: asked.append(question) or dict(RESULT))
    return asked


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


def test_ask_returns_the_answer_dict_and_the_notice(answers):
    r = client.post("/ask", json={"question": "Do chatbots have to say they are AI?"})
    assert r.status_code == 200 and r.json() == RESULT | {"notice": M.NOTICE}


BODIES = [("/search", {"query": "q"}), ("/ask", {"question": "q"})]


@pytest.mark.parametrize("path, body", BODIES)
@pytest.mark.parametrize("headers", [{}, {"X-API-Key": ""}, {"X-API-Key": "wrong"}, {"X-API-Key": "sch\u00fcssel".encode()}])
def test_no_key_or_a_wrong_key_is_401(fake, answers, path, body, headers):
    assert no_key.post(path, json=body, headers=headers).status_code == 401
    assert fake.calls == [] and answers == []


@pytest.mark.parametrize("path, body", BODIES)
@pytest.mark.parametrize("value", [None, ""])
def test_without_api_key_in_the_environment_the_api_is_closed(monkeypatch, fake, answers, path, body, value):
    monkeypatch.delenv("API_KEY") if value is None else monkeypatch.setenv("API_KEY", value)
    for headers in ({}, {"X-API-Key": ""}, {"X-API-Key": KEY}):
        r = no_key.post(path, json=body, headers=headers)
        assert r.status_code == 503 and r.json() == {"detail": "API_KEY is not set"}
    assert fake.calls == [] and answers == []


def test_health_needs_no_key(monkeypatch):
    monkeypatch.delenv("API_KEY")
    monkeypatch.setattr(M, "postgres_ok", lambda: True)
    monkeypatch.setattr(M, "qdrant_ok", lambda: True)
    assert no_key.get("/health").status_code == 200


def test_text_of_1000_characters_passes_and_1001_is_422(fake, answers):
    for path, field in (("/search", "query"), ("/ask", "question")):
        assert client.post(path, json={field: "x" * 1000}).status_code == 200
        assert client.post(path, json={field: "x" * 1001}).status_code == 422
    # the longest allowed text in its longest JSON form stays under the body limit
    assert client.post("/ask", json={"question": "\U0001F600" * 1000}).status_code == 200
    assert len(answers) == 2


@pytest.mark.parametrize("chunked", [False, True])
def test_body_above_16_kb_is_413(answers, chunked):
    def send(size):
        body = b'{"question": "q"}'.ljust(size)
        return client.post("/ask", content=iter([body[:9000], body[9000:]]) if chunked else body,
                           headers={"Content-Type": "application/json"}).status_code
    assert send(16 * 1024) == 200
    assert send(16 * 1024 + 1) == 413
    assert len(answers) == 1


@pytest.mark.parametrize("path, body, n", [("/search", {"query": "q"}, 60), ("/ask", {"question": "q"}, 10)])
def test_minute_limit(fake, answers, clock, path, body, n):
    assert {client.post(path, json=body).status_code for _ in range(n)} == {200}
    clock.now += 20
    r = client.post(path, json=body)
    assert r.status_code == 429 and r.headers["Retry-After"] == "40"
    clock.now += 40
    assert client.post(path, json=body).status_code == 200


def test_day_limit_of_ask(fake, answers, clock):
    for _ in range(200):
        assert client.post("/ask", json={"question": "q"}).status_code == 200
        clock.now += 60
    r = client.post("/ask", json={"question": "q"})
    assert r.status_code == 429 and r.headers["Retry-After"] == str(86_400 - 200 * 60)
    assert client.post("/search", json={"query": "q"}).status_code == 200   # /search has no day limit
    clock.now += 86_400 - 200 * 60
    assert client.post("/ask", json={"question": "q"}).status_code == 200
    assert len(answers) == 201


SECRET = "host=10.0.0.1 password=hunter2"


@pytest.mark.parametrize("error, status", [
    (DailyQuota(SECRET), 503), (ProviderBusy(SECRET), 503), (SystemExit(SECRET), 503),
    (psycopg.OperationalError(SECRET), 503), (RuntimeError(SECRET), 502)])
def test_errors_have_a_fixed_text_and_the_server_goes_on(monkeypatch, caplog, answers, error, status):
    works = M.A.answer

    def fails(question):
        raise error
    monkeypatch.setattr(M.A, "answer", fails)
    r = client.post("/ask", json={"question": "q"})
    assert r.status_code == status and SECRET not in r.text
    assert SECRET in caplog.text   # the details are in the server log
    monkeypatch.setattr(M.A, "answer", works)
    assert client.post("/ask", json={"question": "q"}).status_code == 200   # the lock is free again


def test_wrong_setting_in_search_is_503(monkeypatch, fake):
    monkeypatch.setenv("RETRIEVAL_MODE", "hybrid")   # settings() ends with SystemExit
    r = client.post("/search", json={"query": "q"})
    assert r.status_code == 503 and r.json() == {"detail": "The service is not configured correctly"}


def test_a_request_does_not_wait_forever_for_the_lock(monkeypatch, answers):
    monkeypatch.setattr(P, "LOCK_WAIT_S", 0.01)
    with P._lock:
        assert client.post("/ask", json={"question": "q"}).status_code == 503
    assert answers == []
    assert client.post("/ask", json={"question": "q"}).status_code == 200


def test_the_query_log_has_no_question_text_unless_asked(monkeypatch, tmp_path):
    path = tmp_path / "queries.jsonl"
    monkeypatch.setattr(M.A, "LOG_PATH", path)
    monkeypatch.setattr(M.A.log, "handlers", [])   # log_query opens a new file handler

    def fake_answer(question):
        M.A.log_query({"question_80": question[:80], "refused": False})
        return dict(RESULT)
    monkeypatch.setattr(M.A, "answer", fake_answer)
    client.post("/ask", json={"question": "my private question"})
    monkeypatch.setenv("LOG_QUESTIONS", "1")
    client.post("/ask", json={"question": "logged question"})
    monkeypatch.delenv("LOG_QUESTIONS")
    M.A.answer("outside the API")   # as an eval run does
    assert [json.loads(line) for line in path.read_text().splitlines()] == [
        {"refused": False}, {"question_80": "logged question", "refused": False},
        {"question_80": "outside the API", "refused": False}]
    logging.getLogger("rvs.queries").handlers[0].close()


def test_a_database_error_drops_the_stored_connections(monkeypatch, fake):
    """Both kept connections (the store's and the keyword search's) are closed and forgotten."""
    from types import SimpleNamespace

    from rvs.retrieve import keyword

    def lost(vector, k, regulation=None):
        raise psycopg.OperationalError("server closed the connection unexpectedly")
    closed = []
    fake.search, fake.conn = lost, SimpleNamespace(close=lambda: closed.append("store"))
    monkeypatch.setattr(M.A, "_store", fake)
    monkeypatch.setattr(keyword, "_conn", SimpleNamespace(close=lambda: closed.append("keyword")))
    assert client.post("/search", json={"query": "q"}).status_code == 503
    assert M.A._store is None and keyword._conn is None and closed == ["store", "keyword"]


def test_other_errors_keep_the_stored_connection(monkeypatch, fake):
    def fails(vector, k, regulation=None):
        raise RuntimeError("no index")
    fake.search = fails
    monkeypatch.setattr(M.A, "_store", fake)
    assert client.post("/search", json={"query": "q"}).status_code == 502
    assert M.A._store is fake


@pytest.mark.services
def test_search_works_again_after_postgres_closed_the_connections(monkeypatch):
    """What a Postgres restart does to the API: the server ends both sessions. One request fails, the next one works."""
    from rvs.retrieve import hybrid, keyword
    from rvs.stores.pgvector_store import PG_DSN, PgVectorStore
    monkeypatch.setenv("RETRIEVAL_STORE", "pgvector")
    monkeypatch.setenv("RETRIEVAL_INDEX", "exact")
    monkeypatch.setenv("RETRIEVAL_STRATEGY", "api_test")   # the throwaway table chunks_api_test
    monkeypatch.setenv("RETRIEVAL_MODE", "hybrid_rerank")  # the mode that uses both connections
    monkeypatch.setattr(M.A, "embedder", lambda name: None)
    monkeypatch.setattr(hybrid, "embed_query", lambda text: np.eye(384, dtype=np.float32)[0])
    monkeypatch.setattr(hybrid, "rerank", lambda query, hits, keep: hits[:keep])
    monkeypatch.setattr(M.A, "_store", None)
    monkeypatch.setattr(keyword, "_conn", None)
    chunk = {"chunk_id": "T:1", "regulation": "AIA", "unit_type": "article", "article_key": "T:1", "articles": ["T:1"],
             "paragraph": None, "title": "t", "text": "transparency", "content_hash": "1", "strategy": "api_test"}
    admin = PgVectorStore("api_test", "exact")
    try:
        admin.reset("api_test")
        admin.upsert([chunk], np.eye(384, dtype=np.float32)[:1])

        def status():
            return client.post("/search", json={"query": "transparency"}).status_code
        assert status() == 200
        with psycopg.connect(PG_DSN, autocommit=True) as conn:
            for kept in (M.A._store.conn, keyword._conn):
                conn.execute("SELECT pg_terminate_backend(%s)", (kept.info.backend_pid,))
        assert [status(), status()] == [503, 200]
    finally:
        admin.conn.execute("DROP TABLE IF EXISTS chunks_api_test")
        admin.conn.close()
        for kept in (M.A._store and M.A._store.conn, keyword._conn):
            if kept:
                kept.close()
