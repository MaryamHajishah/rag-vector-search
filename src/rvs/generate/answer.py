"""Answer a question from the indexed regulations, citing chunk ids, or refuse.

    python -m rvs.generate.answer "When is an AI system considered high-risk?"

Settings come from .env (python-dotenv): RETRIEVAL_STORE / _INDEX / _STRATEGY / _MODE, REFUSAL_THRESHOLD,
LLM_PROVIDER (ollama | gemini), OLLAMA_URL, OLLAMA_MODEL, GEMINI_MODEL (key: GEMINI_API_KEY).
Every call appends one JSON line to logs/queries.jsonl (question cut to 80 characters).
"""
import argparse
import datetime as dt
import json
import logging
import os
import re
import time
from pathlib import Path

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[3]
load_dotenv(ROOT / ".env")  # before the store modules read PG_DSN and QDRANT_URL

import httpx  # noqa: E402

from rvs.ingest.embed import model as embedder  # noqa: E402
from rvs.retrieve.hybrid import retrieve  # noqa: E402
from rvs.stores.build import open_store  # noqa: E402

TOP_K = 5
REFUSAL = "Not covered by the indexed regulations."
NOT_COVERED = "NOT_COVERED"
LOG_PATH = ROOT / "logs" / "queries.jsonl"
OLLAMA_OPTIONS = {"temperature": 0,     # greedy decoding: same input, same answer (CPU threading may still vary it)
                  "seed": 0,            # fixed sampler seed, for the same reason
                  "num_ctx": 4096,      # 5 chunks of at most 512 tokens + rules + question fit; the default may be smaller
                  "num_predict": 512}   # cap on answer tokens; answers are asked to be at most five sentences
GEMINI_RETRY_WAITS_S = (20, 40, 60)  # free tier: on a 429 wait and retry, at most 3 times (per-minute limits reset in 60 s)
GEMINI_TIMEOUT_MS = 180_000
GEMINI_BLOCKED = {"SAFETY", "BLOCKLIST", "PROHIBITED_CONTENT", "SPII"}  # finish reasons that mean the API refused
# USD per (input token, output token). Gemini runs on the free tier, so its calls cost nothing.
PRICES = {"ollama": (0.0, 0.0), "gemini": (0.0, 0.0)}

SYSTEM = """You answer questions about three EU regulations: the AI Act (AIA), the GDPR and the Medical Device Regulation (MDR).
Rules:
1. Answer only from the context passages in the user message. Do not use outside knowledge.
2. Cite every claim with the id of the passage that supports it, in square brackets, for example [AIA:art:6:1]. Use only ids that appear in the context.
3. If the context does not answer the question, reply exactly NOT_COVERED and nothing else.
Keep the answer short: at most five sentences."""

CHUNK_ID = re.compile(r"^(AIA|GDPR|MDR):(art|rct|anx|fx):[A-Za-z0-9:]+$")
BRACKETS = re.compile(r"\[([^\[\]]+)\]")
log = logging.getLogger("rvs.queries")
_store = None


def settings() -> dict:
    s = {"store": os.environ.get("RETRIEVAL_STORE", "pgvector"), "index": os.environ.get("RETRIEVAL_INDEX", "hnsw"),
         "strategy": os.environ.get("RETRIEVAL_STRATEGY", "legal_unit"), "mode": os.environ.get("RETRIEVAL_MODE", "vector"),
         "provider": os.environ.get("LLM_PROVIDER", "ollama"), "threshold": os.environ.get("REFUSAL_THRESHOLD", "")}
    if s["mode"] == "hybrid":
        raise SystemExit("RETRIEVAL_MODE=hybrid has no refusal score (RRF ranks only); use vector or hybrid_rerank")
    if s["provider"] not in PRICES:
        raise SystemExit(f"LLM_PROVIDER must be one of {sorted(PRICES)}")
    s["model"] = os.environ.get("OLLAMA_MODEL" if s["provider"] == "ollama" else "GEMINI_MODEL", "")
    return s


def store(s: dict):
    """The retrieval store, opened once; the embedding model is loaded here so query timings exclude it."""
    global _store
    if _store is None:
        _store = open_store(s["store"], s["index"], s["strategy"])
        embedder()
    return _store


def search(question: str, s: dict, k: int = TOP_K):
    """(hits, timings). hits[0].score is the refusal score: cosine for vector, reranker score for hybrid_rerank."""
    return retrieve(question, store(s), s["strategy"], s["mode"], k=k)


def parse_citations(text: str, allowed: set[str]) -> tuple[list[str], list[str]]:
    """(cited ids that are in the context, cited ids that are not), each in order of first use.
    A bracket may hold several ids ([AIA:art:6:1, AIA:art:6:2]); brackets without a chunk id are ignored."""
    valid, invalid = [], []
    for group in BRACKETS.findall(text):
        for token in re.split(r"[,;\s]+", group.strip()):
            if CHUNK_ID.match(token):
                target = valid if token in allowed else invalid
                if token not in target:
                    target.append(token)
    return valid, invalid


def prompt(question: str, hits) -> str:
    context = "\n\n".join(f"[{h.chunk_id}] {h.payload['text']}" for h in hits)
    return f"Context:\n{context}\n\nQuestion: {question}"


def call_ollama(system: str, user: str, s: dict) -> dict:
    r = httpx.post(f"{os.environ.get('OLLAMA_URL', 'http://localhost:11434')}/api/chat", timeout=600, json={
        "model": s["model"], "stream": False, "options": OLLAMA_OPTIONS,
        "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]})
    r.raise_for_status()
    d = r.json()
    return {"text": d["message"]["content"], "tokens_in": d.get("prompt_eval_count", 0),
            "tokens_out": d.get("eval_count", 0), "stop_reason": d.get("done_reason")}


def daily_quota(error_json) -> bool:
    """True when a 429's QuotaFailure names a per-day quota (quotaId like GenerateRequestsPerDayPerProjectPerModel-
    FreeTier: 20 requests a day for gemini-3.6-flash). Per-minute quotas reset within 60 s and keep the retries."""
    details = error_json.get("error", {}).get("details", []) if isinstance(error_json, dict) else []
    return any("PerDay" in v.get("quotaId", "") for d in details for v in d.get("violations", []))


def call_gemini(system: str, user: str, s: dict, schema: dict | None = None) -> dict:
    """Gemini API (google-genai). No temperature: from Gemini 3.6 Flash / 3.5 Flash-Lite on, Google deprecates it,
    the API ignores it, and later models reject it. With `schema` (a JSON Schema) the reply is JSON of that shape."""
    from google import genai
    from google.genai import errors, types
    if not s["model"]:
        raise SystemExit("set GEMINI_MODEL in .env")
    json_out = {"response_mime_type": "application/json", "response_json_schema": schema} if schema else {}
    # Key from GEMINI_API_KEY; the SDK itself does not retry. Without a timeout a stuck request waits forever
    # (gemini-3.8-flash hung 18 min); after 180 s it fails instead.
    client = genai.Client(http_options=types.HttpOptions(timeout=GEMINI_TIMEOUT_MS))
    for attempt in range(len(GEMINI_RETRY_WAITS_S) + 1):
        try:
            r = client.models.generate_content(model=s["model"], contents=user,
                                               config=types.GenerateContentConfig(system_instruction=system, **json_out))
            break
        except errors.ClientError as e:
            if e.code == 429 and daily_quota(e.details):  # retrying within a minute cannot help
                raise RuntimeError(f"Gemini {s['model']}: daily free-tier quota used up, retry after midnight "
                                   "Pacific (09:00 Rome)") from e
            if e.code != 429 or attempt == len(GEMINI_RETRY_WAITS_S):
                raise
            logging.getLogger(__name__).warning("Gemini 429 (rate limit), retry %d in %d s",
                                                attempt + 1, GEMINI_RETRY_WAITS_S[attempt])
            time.sleep(GEMINI_RETRY_WAITS_S[attempt])
    finish = r.candidates[0].finish_reason if r.candidates else None
    finish = finish.value if finish else "BLOCKED"  # no candidate: the prompt itself was blocked
    u = r.usage_metadata
    return {"text": r.text or "", "tokens_in": u.prompt_token_count or 0,
            "tokens_out": (u.candidates_token_count or 0) + (u.thoughts_token_count or 0),  # thinking is billed as output
            "stop_reason": "refusal" if finish in GEMINI_BLOCKED | {"BLOCKED"} else finish.lower()}


PROVIDERS = {"ollama": call_ollama, "gemini": call_gemini}


def cost(provider: str, tokens_in: int, tokens_out: int) -> float | None:
    if tokens_in == tokens_out == 0:
        return 0.0  # no LLM call
    price = PRICES[provider]
    return None if price is None else tokens_in * price[0] + tokens_out * price[1]


def log_query(record: dict) -> None:
    if not log.handlers:
        LOG_PATH.parent.mkdir(exist_ok=True)
        handler = logging.FileHandler(LOG_PATH)
        handler.setFormatter(logging.Formatter("%(message)s"))
        log.addHandler(handler)
        log.setLevel(logging.INFO)
        log.propagate = False
    log.info(json.dumps(record))


def answer(question: str) -> dict:
    s = settings()
    if s["threshold"] == "":
        raise SystemExit("REFUSAL_THRESHOLD is not set; run python eval/calibrate_refusal.py")
    store(s)  # one-time store connection and model load, kept out of the timings
    start = time.perf_counter()
    hits, ms = search(question, s)
    top = hits[0].score if hits else float("-inf")
    out = {"text": "", "tokens_in": 0, "tokens_out": 0, "stop_reason": None}
    citations, invalid, reason = [], [], None
    if top < float(s["threshold"]):
        reason = "below_threshold"  # no LLM call
    else:
        t = time.perf_counter()
        out = PROVIDERS[s["provider"]](SYSTEM, prompt(question, hits), s)
        ms["generate"] = 1000 * (time.perf_counter() - t)
        if NOT_COVERED in out["text"]:
            reason = "llm_not_covered"
        elif out["stop_reason"] == "refusal":
            reason = "llm_refusal"
        else:
            citations, invalid = parse_citations(out["text"], {h.chunk_id for h in hits})
    ms["total"] = 1000 * (time.perf_counter() - start)
    timings = {k: (round(ms[k], 1) if k in ms else None)
               for k in ("embed", "search", "keyword", "rerank", "generate", "total")}
    result = {"answer": REFUSAL if reason else out["text"].strip(), "citations": citations,
              "invalid_citations": invalid, "refused": reason is not None, "refusal_reason": reason,
              "top_score": round(top, 4), "context": [h.chunk_id for h in hits], "timings_ms": timings,
              "tokens_in": out["tokens_in"], "tokens_out": out["tokens_out"],
              "cost_usd": cost(s["provider"], out["tokens_in"], out["tokens_out"])}
    log_query({"ts": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "question_80": question[:80],
               **{k: s[k] for k in ("provider", "model", "store", "index", "strategy", "mode")},
               "threshold": float(s["threshold"]),
               **{k: v for k, v in result.items() if k not in ("answer", "context")}})
    return result


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("question")
    r = answer(ap.parse_args().question)
    print(r["answer"])
    print(f"\ncitations: {r['citations']}" + (f" | dropped (not in context): {r['invalid_citations']}"
                                            if r["invalid_citations"] else ""))
    print(f"refused: {r['refused']} ({r['refusal_reason']}) | top score {r['top_score']} | context {r['context']}")
    print(f"timings ms: {r['timings_ms']} | tokens {r['tokens_in']} in / {r['tokens_out']} out | cost_usd {r['cost_usd']}")


if __name__ == "__main__":
    logging.basicConfig(level=logging.WARNING, format="%(message)s")
    main()
