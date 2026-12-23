"""HTTP API over the same retrieval and answer code the eval uses.

    uvicorn rvs.api.main:app --port 8000

GET  /health   both databases reachable: 200, else 503. No key needed.
POST /search   {query, k=5, regulation?} -> top k chunks with scores and timings
POST /ask      {question} -> the answer() dict (answer, citations, refusal, timings, tokens, cost) and `notice`
/search and /ask need the header X-API-Key (API_KEY in the environment). Key, size and request limits and the error
texts are in rvs.api.protect.
Retrieval settings come from the environment / .env, as for rvs.generate.answer (RETRIEVAL_STORE, _INDEX,
_STRATEGY, _MODE, REFUSAL_THRESHOLD, LLM_PROVIDER, ...). Empty text gives 422.
"""
from typing import Annotated, Literal

import psycopg
from fastapi import Depends, FastAPI
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, StringConstraints

from rvs.generate import answer as A  # first: it loads .env before the store modules read PG_DSN / QDRANT_URL
from rvs.api.protect import MAX_TEXT, BodyLimit, guarded, limiter, require_key
from rvs.retrieve.hybrid import CANDIDATES, retrieve
from rvs.stores.pgvector_store import PG_DSN
from rvs.stores.qdrant_store import QDRANT_URL

Text = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=MAX_TEXT)]  # "" and "   " are rejected
HIT_FIELDS = ("regulation", "article_key", "articles", "title", "text")
NOTICE = ("Based on the AI Act, the GDPR and the MDR as first published in the Official Journal, without later amendments; "
          "check the current text on EUR-Lex.")
app = FastAPI(title="rag-vector-search")
app.add_middleware(BodyLimit)


class SearchRequest(BaseModel):
    query: Text
    k: int = Field(5, ge=1, le=CANDIDATES)  # hybrid modes fuse 20 candidates, so at most 20 come back
    regulation: Literal["AIA", "GDPR", "MDR"] | None = None


class SearchHit(BaseModel):
    chunk_id: str
    score: float  # cosine for vector and article, RRF score for hybrid, reranker score for hybrid_rerank
    regulation: str
    article_key: str
    articles: list[str]
    title: str
    text: str


class SearchResponse(BaseModel):
    hits: list[SearchHit]
    timings_ms: dict[str, float]


class AskRequest(BaseModel):
    question: Text


class AskResponse(BaseModel):
    answer: str
    citations: list[str]
    invalid_citations: list[str]
    refused: bool
    refusal_reason: str | None
    top_score: float
    context: list[str]
    timings_ms: dict[str, float | None]
    tokens_in: int
    tokens_out: int
    cost_usd: float | None
    notice: str


def postgres_ok() -> bool:
    try:
        with psycopg.connect(PG_DSN, connect_timeout=2) as conn:
            conn.execute("SELECT 1")
        return True
    except psycopg.Error:
        return False


def qdrant_ok() -> bool:
    from qdrant_client import QdrantClient
    try:
        client = QdrantClient(url=QDRANT_URL, prefer_grpc=True, timeout=2)  # the gRPC port the store uses
        client.get_collections()
        client.close()
        return True
    except Exception:  # connection refused, timeout or gRPC error: all mean "not reachable"
        return False


@app.get("/health")
def health() -> JSONResponse:
    checks = {"postgres": postgres_ok(), "qdrant": qdrant_ok()}
    ok = all(checks.values())
    return JSONResponse({"status": "ok" if ok else "unavailable", **checks}, status_code=200 if ok else 503)


@app.post("/search", response_model=SearchResponse, dependencies=[Depends(require_key)])
def search(req: SearchRequest) -> dict:
    limiter.take("search")
    with guarded():
        s = A.settings()
        hits, ms = retrieve(req.query, A.store(s), s["strategy"], s["mode"], req.regulation, req.k)
    return {"hits": [{"chunk_id": h.chunk_id, "score": h.score, **{f: h.payload[f] for f in HIT_FIELDS}}
                     for h in hits],
            "timings_ms": {k: round(v, 1) for k, v in ms.items()}}


@app.post("/ask", response_model=AskResponse, dependencies=[Depends(require_key)])
def ask(req: AskRequest) -> dict:
    limiter.take("ask")
    with guarded():
        return A.answer(req.question) | {"notice": NOTICE}
