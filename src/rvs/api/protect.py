"""Protection of the HTTP API: shared key, body size, request limits, one request at a time, fixed error texts and a query
log without question text (docs/decisions/0031-protection-of-the-api-and-the-repository.md).

Everything here is per process and in memory: a restart resets the counters, and two workers would each have their own.
"""
import collections
import contextlib
import hmac
import json
import logging
import math
import os
import threading
import time
from typing import Annotated

import psycopg
from fastapi import HTTPException, Security
from fastapi.responses import JSONResponse
from fastapi.security import APIKeyHeader
from grpc import RpcError
from qdrant_client.http.exceptions import ApiException

from rvs.generate import answer as A  # it loads .env, so it comes before the settings below
from rvs.llm.client import Paused
from rvs.retrieve import keyword

MAX_TEXT = 1_000           # characters of a question or query; the longest question of the dataset has 212
MAX_BODY = 16 * 1024       # bytes; 1,000 characters need at most 12,000 bytes, even as \uXXXX pairs
LOCK_WAIT_S = 30           # one request may hold the lock for minutes (provider retries); the others do not wait that long
MINUTE, DAY = 60, 86_400
# Requests per window (seconds). ASK_PER_DAY protects the free Gemini quota; one /ask can need two calls (citation retry).
LIMITS = {"search": {MINUTE: 60}, "ask": {MINUTE: 10, DAY: int(os.environ.get("ASK_PER_DAY") or 200)}}
DATABASE_ERRORS = (psycopg.Error, RpcError, ApiException)
log = logging.getLogger("rvs.api")
# One shared database connection and one CPU for the models: requests run one at a time, so two
# requests never interleave transactions on the same psycopg connection.
_lock = threading.Lock()
_key_header = APIKeyHeader(name="X-API-Key", auto_error=False)   # auto_error off: the cases below have their own status


def require_key(sent: Annotated[str | None, Security(_key_header)]) -> None:
    """Closed by default: without API_KEY in the environment nothing is served."""
    expected = os.environ.get("API_KEY", "")
    if not expected:
        raise HTTPException(503, "API_KEY is not set")
    # bytes, because compare_digest raises on text with non-ASCII characters
    if not hmac.compare_digest((sent or "").encode(), expected.encode()):
        raise HTTPException(401, "Missing or wrong X-API-Key")


class BodyLimit:
    """ASGI middleware: 413 for a body above MAX_BODY. It counts the bytes that arrive, because a chunked request has no
    Content-Length, and hands the body on only when all of it fits."""

    def __init__(self, app):
        self.app = app

    async def __call__(self, scope, receive, send):
        if scope["type"] != "http":
            return await self.app(scope, receive, send)
        messages, size, more = [], 0, True
        while more:
            message = await receive()
            messages.append(message)
            size += len(message.get("body", b""))
            more = message.get("more_body", False)   # absent when the client has disconnected
            if size > MAX_BODY:
                return await JSONResponse({"detail": "Request body too large"}, 413)(scope, receive, send)

        async def replay():
            return messages.pop(0) if messages else await receive()
        await self.app(scope, replay, send)


class Limiter:
    """Sliding windows: at most n requests in the last 60 s or 24 h. A refused request is not counted."""

    def __init__(self, limits: dict[str, dict[int, int]], clock=time.monotonic):
        self.limits, self.clock = limits, clock
        self.times = collections.defaultdict(collections.deque)
        self.lock = threading.Lock()

    def take(self, name: str) -> None:
        with self.lock:
            now, times, windows = self.clock(), self.times[name], self.limits[name]
            while times and times[0] <= now - max(windows):
                times.popleft()
            waits = [0.0]
            for window, n in windows.items():
                recent = [t for t in times if t > now - window]
                if len(recent) >= n:   # free again when the n-th newest request leaves the window
                    waits.append(recent[-n] + window - now if n else window)
            if max(waits) > 0:
                raise HTTPException(429, "Too many requests", {"Retry-After": str(math.ceil(max(waits)))})
            times.append(now)


limiter = Limiter(LIMITS)


def without_question(record: logging.LogRecord) -> bool:
    """Log filter: drops the question text from a query log line and keeps the line."""
    entry = json.loads(record.msg)
    entry.pop("question_80", None)
    record.msg = json.dumps(entry)
    return True


def drop_connections() -> None:
    """Close and forget the two connections kept between requests: the store's (its chunk list goes with it) and the keyword
    search's. The next request opens new ones, so a restart of the database needs no restart of the API."""
    store, words = A._store, keyword._conn
    A._store = keyword._conn = None
    for kept in (getattr(store, "conn", None) or getattr(store, "client", None), words):   # conn: pgvector, client: Qdrant
        if kept is not None:
            with contextlib.suppress(Exception):   # it is broken already; closing only frees the socket
                kept.close()


@contextlib.contextmanager
def guarded():
    """Runs one request at a time and turns every failure into a fixed text; the details go to the server log only.
    SystemExit (a wrong setting) and Paused (quota used up, provider overloaded) must not reach the server."""
    if not _lock.acquire(timeout=LOCK_WAIT_S):
        raise HTTPException(503, "Busy, try again later")
    # The filter is on only while an API request holds the lock, so eval runs, which never come here, log as before.
    private = os.environ.get("LOG_QUESTIONS") != "1"
    try:
        if private:
            A.log.addFilter(without_question)
        yield
    except Paused as e:
        log.warning("provider paused: %s", e)
        raise HTTPException(503, "The model provider is not available, try again later") from None
    except SystemExit as e:
        log.error("wrong setting: %s", e)
        raise HTTPException(503, "The service is not configured correctly") from None
    except DATABASE_ERRORS:
        log.exception("database error")
        drop_connections()   # still under the lock, so no other request is using them
        raise HTTPException(503, "The database is not available") from None
    except Exception:   # the provider SDK can raise errors of several HTTP libraries, so they are not listed one by one
        log.exception("request failed")
        raise HTTPException(502, "The request could not be completed") from None
    finally:
        A.log.removeFilter(without_question)
        _lock.release()
