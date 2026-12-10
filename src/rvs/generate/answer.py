"""Answer a question from the indexed regulations, citing chunk ids, or refuse.

    python -m rvs.generate.answer "When is an AI system considered high-risk?"

Settings come from .env (python-dotenv): RETRIEVAL_STORE / _INDEX / _STRATEGY / _MODE, REFUSAL_THRESHOLD (the floor:
refuse without an LLM call below it), ANSWER_K (articles passed to the LLM), PROMPT_VERSION (v1 | v2),
REFUSAL_DESIGN (inline | check: a separate sufficiency call before answering, Subplan 14 | cascade: that call only
for questions in the grey zone REFUSAL_THRESHOLD..GREY_HIGH, made by Gemini CASCADE_MODEL, Subplan 14b),
PROMPT_VERSION v3 (v2 + cite the article, recitals last in the context, Subplan 14b) | v4 (v2 with rule 5 replaced: say
"the passages do not state it" unless a passage shows the act sets no figure, Subplan 15b), CONTEXT_EXPAND (off | unit:
each retrieved hit is replaced by all chunks of its article, recital or annex section, Subplan 15b), CONTEXT_EXPAND_TOP
(with unit: only the first N hits are expanded, the rest stay single chunks; default 10 = all), CITATION_PASS (inline |
posthoc: a second call re-attaches passage ids to the finished answer, after arXiv 2509.21557), LLM_PROVIDER (ollama | gemini), OLLAMA_URL, OLLAMA_MODEL, GEMINI_MODEL (key: GEMINI_API_KEY).
Every call appends one JSON line to logs/queries.jsonl (question cut to 80 characters).
"""
import argparse
import collections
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
from rvs.ingest.embed import MODELS  # noqa: E402
from rvs.retrieve import bm25  # noqa: E402
from rvs.retrieve.hybrid import retrieve, store_model  # noqa: E402
from rvs.stores.base import Hit  # noqa: E402
from rvs.stores.build import open_store  # noqa: E402

TOP_K = 5   # default ANSWER_K
REFUSAL = "Not covered by the indexed regulations."
NOT_COVERED = "NOT_COVERED"
LOG_PATH = ROOT / "logs" / "queries.jsonl"
OLLAMA_OPTIONS = {"temperature": 0,     # greedy decoding: same input, same answer (CPU threading may still vary it)
                  "seed": 0,            # fixed sampler seed, for the same reason
                  "num_ctx": 8192,      # 10 articles of up to 512 tokens + rules + question fit; the default may be smaller
                  "num_predict": 512,   # cap on answer tokens; answers are asked to be at most five sentences
                  "num_gpu": 0}         # CPU only (rules 11.7): otherwise Ollama tries the 2 GB MX250 through Vulkan
GEMINI_RETRY_WAITS_S = (20, 40, 60)  # free tier: on a 429 wait and retry, at most 3 times (per-minute limits reset in 60 s)
GEMINI_TIMEOUT_MS = 180_000
GEMINI_TEMPERATURE_0 = {"gemini-3.1-flash-lite"}  # models from before Google's deprecation: temperature 0 is sent
# Free-tier pacing (Subplan 15, quota read in AI Studio 9 Dec): at most 15 requests a minute for flash-lite, 5 for
# 3.6-flash, so calls to one model are spaced at least this many seconds apart and the per-minute limit is never hit.
GEMINI_MIN_INTERVAL_S = {"gemini-3.1-flash-lite": 5, "gemini-3.6-flash": 13}
BUSY_EXIT = 76   # exit code of the eval scripts when Gemini stays overloaded (503) after all retries


class GeminiBusy(RuntimeError):
    """Gemini answered 503 ("high demand") to every retry: temporary, the run can resume later."""


GEMINI_429 = collections.Counter()     # per-minute 429s per model (Subplan 15b: longer contexts, more tokens a minute)
GEMINI_CALLS = collections.Counter()   # requests sent per model in this process (printed by the eval scripts)
_last_gemini_call: dict[str, float] = {}
GEMINI_BLOCKED = {"SAFETY", "BLOCKLIST", "PROHIBITED_CONTENT", "SPII"}  # finish reasons that mean the API refused
# USD per (input token, output token). Gemini runs on the free tier, so its calls cost nothing.
PRICES = {"ollama": (0.0, 0.0), "gemini": (0.0, 0.0)}

SYSTEM = """You answer questions about three EU regulations: the AI Act (AIA), the GDPR and the Medical Device Regulation (MDR).
Rules:
1. Answer only from the context passages in the user message. Do not use outside knowledge.
2. Cite every claim with the id of the passage that supports it, in square brackets, for example [AIA:art:6:1]. Use only ids that appear in the context.
3. If the context does not answer the question, reply exactly NOT_COVERED and nothing else.
Keep the answer short: at most five sentences."""

# Prompt v2 (Subplan 14): partial answers instead of all-or-nothing, conditions kept, citation after every sentence.
SYSTEM_V2 = """You answer questions about three EU regulations: the AI Act (AIA), the GDPR and the Medical Device Regulation (MDR).
Rules:
1. Answer only from the context passages in the user message. Do not use outside knowledge.
2. End every sentence with the id of the passage that supports it, in square brackets, for example [AIA:art:6:1]. Use only ids that appear in the context.
3. Keep every condition, number, deadline, exception and connector ("and", "or", "unless") exactly as the passage states it.
4. If the passages answer only part of the question, answer that part, then add a last line that starts with "Not covered:" and names the part they do not answer.
5. If the question asks for a figure or limit that the passages do not set, say that the regulation sets no such figure and cite the passage that governs the topic.
6. Reply exactly NOT_COVERED and nothing else only if no passage is relevant to the question.
Keep the answer short: at most five sentences."""
# Prompt v3 (Subplan 14b): v2 plus a citation rule; its context lists articles and annexes before recitals.
SYSTEM_V3 = SYSTEM_V2.replace("\nKeep the answer short", "\n7. Cite the article paragraph or annex section that states the rule. "
                              "Cite a recital only when no article or annex passage supports the claim.\nKeep the answer short")
# Prompt v4 (Subplan 15b): v2 rule 5 made the model say "the regulation sets no such figure" when the paragraph with the
# figure was simply not in the context (dev q03, q09, q43).
RULE5_V2 = ("5. If the question asks for a figure or limit that the passages do not set, say that the regulation sets no "
            "such figure and cite the passage that governs the topic.")
RULE5_V4 = ("5. If the question asks for a figure, limit or deadline that the passages do not state, say that the passages "
            "provided do not state it and cite the passage that governs the topic. Say that the regulation sets no such "
            "figure only when a passage itself shows that.")
assert RULE5_V2 in SYSTEM_V2
SYSTEM_V4 = SYSTEM_V2.replace(RULE5_V2, RULE5_V4)
SYSTEMS = {"v1": SYSTEM, "v2": SYSTEM_V2, "v3": SYSTEM_V3, "v4": SYSTEM_V4}
# Whole-unit context (CONTEXT_EXPAND=unit). Tokens are estimated as words x 1.35. One unit (article, recital, annex
# section) keeps at most UNIT_CAP tokens around its hit chunk; the context stops taking units at CONTEXT_CAP.
UNIT_CAP = 2500
CONTEXT_CAP = 16000
TOKENS_PER_WORD = 1.35
GREY_HIGH = 0.67   # above the highest unanswerable dev top cosine (0.665, Subplan 14): qwen answers without a check
CASCADE_MODEL = "gemini-3.1-flash-lite"
CITE_REMINDER = ("\n\nYour previous answer had no passage ids. Answer again and end every sentence with the id of its "
                 "passage in square brackets, for example [AIA:art:6:1].")
PARTIAL = re.compile(r"(?im)^\W*not covered:")
# Separate sufficiency check (REFUSAL_DESIGN=check), after Joren et al., "Sufficient Context", ICLR 2025.
CHECK_SYSTEM = ("You check retrieved passages before a question is answered. Do these passages contain the information "
                "needed to answer the question? Reply with one word: YES (all of it), PARTIAL (part of it) or NO (none of it).")
CHECK_OPTIONS = {"num_predict": 4}   # one word
# Post-hoc citation (CITATION_PASS=posthoc): the draft is fixed; the second call may only add ids.
POSTHOC_SYSTEM = """You add citations to an answer that is already written. Copy the answer sentence by sentence without changing, adding or removing any claim, and end every sentence with the id of the context passage that supports it, in square brackets, for example [AIA:art:6:1]. Use only ids that appear in the context. Keep a last line that starts with "Not covered:" unchanged and without an id. Reply with the cited answer only."""

POINT = re.compile(r"[a-z]|[ivx]+")   # a point of a paragraph: (a), (b), ... or (i), (ii), ...
ID_IN_TOKEN = re.compile(r"(AIA|GDPR|MDR):(art|rct|anx|fx):[A-Za-z0-9:]+")
BRACKETS = re.compile(r"\[([^\[\]]+)\]")
log = logging.getLogger("rvs.queries")
_store = None


def settings() -> dict:
    s = {"store": os.environ.get("RETRIEVAL_STORE", "pgvector"), "index": os.environ.get("RETRIEVAL_INDEX", "hnsw"),
         "strategy": os.environ.get("RETRIEVAL_STRATEGY", "legal_unit"), "mode": os.environ.get("RETRIEVAL_MODE", "article"),
         "provider": os.environ.get("LLM_PROVIDER", "ollama"), "threshold": os.environ.get("REFUSAL_THRESHOLD", ""),
         "k": int(os.environ.get("ANSWER_K", TOP_K)), "prompt": os.environ.get("PROMPT_VERSION", "v2"),
         "refusal": os.environ.get("REFUSAL_DESIGN", "inline"), "citation": os.environ.get("CITATION_PASS", "inline"),
         "grey_high": float(os.environ.get("GREY_HIGH", GREY_HIGH)), "expand": os.environ.get("CONTEXT_EXPAND", "off"),
         "expand_top": int(os.environ.get("CONTEXT_EXPAND_TOP", 10)),
         "cascade_model": os.environ.get("CASCADE_MODEL", CASCADE_MODEL)}
    if (s["prompt"] not in SYSTEMS or s["refusal"] not in ("inline", "check", "cascade")
            or s["citation"] not in ("inline", "posthoc") or s["expand"] not in ("off", "unit")):
        raise SystemExit("PROMPT_VERSION must be v1 to v4, REFUSAL_DESIGN inline, check or cascade, "
                         "CITATION_PASS inline or posthoc, CONTEXT_EXPAND off or unit")
    if s["expand"] == "unit" and s["provider"] == "ollama":
        raise SystemExit("CONTEXT_EXPAND=unit needs LLM_PROVIDER=gemini: whole units (up to about 16,000 tokens) do "
                         "not fit qwen's num_ctx of 8192")
    if s["mode"] == "hybrid":
        raise SystemExit("RETRIEVAL_MODE=hybrid has no refusal score (RRF ranks only); use article, vector or hybrid_rerank")
    if s["provider"] not in PRICES:
        raise SystemExit(f"LLM_PROVIDER must be one of {sorted(PRICES)}")
    s["model"] = os.environ.get("OLLAMA_MODEL" if s["provider"] == "ollama" else "GEMINI_MODEL", "")
    return s


def store(s: dict):
    """The retrieval store, opened once; the embedding model is loaded here so query timings exclude it."""
    global _store
    if _store is None:
        name = store_model(s["mode"])
        _store = open_store(s["store"], s["index"], s["strategy"], model=name)
        embedder(MODELS[name])
        if s["mode"] == "article":
            bm25.index(_store)
    return _store


def search(question: str, s: dict, k: int | None = None):
    """(hits, timings): the top ANSWER_K hits unless k is given. The best hit score is the refusal score: cosine for
    vector and article, else the reranker's."""
    return retrieve(question, store(s), s["strategy"], s["mode"], k=k or s["k"])


def top_score(hits) -> float:
    """The refusal score. Article mode orders hits by the fused score, so the best cosine need not come first."""
    return max((h.score for h in hits), default=float("-inf"))


def resolve_point(token: str, allowed: set[str]) -> str | None:
    """The context chunk a point-level id belongs to: [MDR:art:7:a] -> MDR:art:7 when MDR:art:7 is in the context
    (seen from flash-lite with whole articles, Subplan 15b). Points are lower-case letters or roman numerals; only
    trailing points are removed, and the rest must be a context chunk id."""
    parts = token.split(":")
    while len(parts) > 3 and POINT.fullmatch(parts[-1]):
        parts.pop()
        if ":".join(parts) in allowed:
            return ":".join(parts)
    return None


def parse_citations(text: str, allowed: set[str], resolve: bool = True) -> tuple[list[str], list[str]]:
    """(cited ids that are in the context, cited ids that are not), each in order of first use.
    A bracket may hold several ids ([AIA:art:6:1, AIA:art:6:2]); brackets without a chunk id are ignored. An id with
    a label in front ([AI Act:AIA:art:99:3], seen from qwen2.5:3b in Subplan 14) counts as that id. With `resolve`, a
    context chunk id plus a point ([MDR:art:7:a]) counts as that chunk; without it (strict) it is invalid."""
    valid, invalid = [], []
    for group in BRACKETS.findall(text):
        for token in re.split(r"[,;\s]+", group.strip()):
            found = ID_IN_TOKEN.search(token)
            if found:
                token = found.group(0).rstrip(":")
                if resolve and token not in allowed:
                    token = resolve_point(token, allowed) or token
                target = valid if token in allowed else invalid
                if token not in target:
                    target.append(token)
    return valid, invalid


def doc_order(chunk_id: str) -> tuple:
    """Document order inside a unit: numbers compare as numbers (99:2 before 99:10), parts p1, p2 and sections s1, s2
    likewise. Stores list chunks in chunk_id string order, which puts paragraph 10 before 2."""
    key = []
    for part in chunk_id.split(":"):
        m = re.fullmatch(r"([a-z]*)(\d+)", part)
        key.append((1, m.group(1), int(m.group(2))) if m else (0, part, 0))
    return tuple(key)


def unit_key(chunk: dict) -> tuple:
    """Article or recital: its article_key. Annex: article_key and section (`paragraph`), never the whole annex."""
    return (chunk["article_key"], chunk["paragraph"]) if chunk["unit_type"] == "annex" else (chunk["article_key"],)


def estimate_tokens(chunk: dict) -> float:
    return len(chunk["text"].split()) * TOKENS_PER_WORD


def units(store) -> dict[tuple, list[dict]]:
    """Every unit's chunks in document order, built once from the store's chunks (the BM25 index already holds them)."""
    if getattr(store, "units", None) is None:
        grouped: dict[tuple, list[dict]] = collections.defaultdict(list)
        for c in bm25.index(store).chunks:
            grouped[unit_key(c)].append(c)
        store.units = {k: sorted(v, key=lambda c: doc_order(c["chunk_id"])) for k, v in grouped.items()}
    return store.units


def expand_units(hits, unit_chunks: dict[tuple, list[dict]], top: int = 10) -> list:
    """Replace each of the first `top` hits by the chunks of its unit, in document order; later hits stay single chunks.
    Units keep retrieval order. A unit over UNIT_CAP keeps the hit chunk and its nearest neighbours (the earlier one
    first at equal distance); the context stops taking units at CONTEXT_CAP (single chunks count too). Each chunk keeps
    its own id, so citations stay at paragraph level."""
    out, total, seen = [], 0.0, set()
    for n, h in enumerate(hits):
        key = unit_key(h.payload)
        if key in seen:
            continue
        seen.add(key)
        members = (unit_chunks.get(key) or [h.payload]) if n < top else [h.payload]
        ids = [c["chunk_id"] for c in members]
        i = ids.index(h.chunk_id) if h.chunk_id in ids else 0
        members = members if h.chunk_id in ids else [h.payload]
        keep, size = {i}, estimate_tokens(members[i])
        for j in sorted(range(len(members)), key=lambda j: (abs(j - i), j)):
            if j == i:
                continue
            if size + estimate_tokens(members[j]) > UNIT_CAP:
                break
            keep.add(j)
            size += estimate_tokens(members[j])
        if out and total + size > CONTEXT_CAP:
            break
        out += [Hit(members[j]["chunk_id"], h.score, members[j]) for j in sorted(keep)]
        total += size
    return out


def articles_first(hits) -> list:
    """Articles and annexes in their retrieval order, then recitals in theirs (the context order of prompt v3)."""
    return sorted(hits, key=lambda h: h.payload.get("unit_type") == "recital")


def prompt(question: str, hits) -> str:
    context = "\n\n".join(f"[{h.chunk_id}] {h.payload['text']}" for h in hits)
    return f"Context:\n{context}\n\nQuestion: {question}"


def refused_inline(text: str, version: str) -> bool:
    """v1 refuses when NOT_COVERED appears anywhere; v2 only when the reply starts with it, so a partial answer that
    mentions it later stays an answer."""
    return NOT_COVERED in text if version == "v1" else text.strip().lstrip("*`\"' ").startswith(NOT_COVERED)


def sufficiency(question: str, hits, s: dict) -> tuple[str, dict]:
    """YES, PARTIAL or NO from one short LLM call (anything else counts as YES: the answer prompt still decides).
    REFUSAL_DESIGN=check asks the answer model; cascade asks Gemini CASCADE_MODEL (needs GEMINI_API_KEY)."""
    if s["refusal"] == "cascade":
        out = call_gemini(CHECK_SYSTEM, prompt(question, hits), {"model": s["cascade_model"]})
    else:
        out = PROVIDERS[s["provider"]](CHECK_SYSTEM, prompt(question, hits), s, options=CHECK_OPTIONS)
    word = re.sub(r"[^A-Z]", "", out["text"].upper())
    label = next((w for w in ("PARTIAL", "YES", "NO") if word.startswith(w)), "YES")
    return label, out


def call_ollama(system: str, user: str, s: dict, options: dict | None = None) -> dict:
    r = httpx.post(f"{os.environ.get('OLLAMA_URL', 'http://localhost:11434')}/api/chat", timeout=600, json={
        "model": s["model"], "stream": False, "options": OLLAMA_OPTIONS | (options or {}),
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


def call_gemini(system: str, user: str, s: dict, schema: dict | None = None, options: dict | None = None) -> dict:
    """Gemini API (google-genai). No temperature, except for models in GEMINI_TEMPERATURE_0: from Gemini 3.6 Flash /
    3.5 Flash-Lite on, Google deprecates it, the API ignores it, and later models reject it. With `schema` (a JSON
    Schema) the reply is JSON of that shape."""
    from google import genai
    from google.genai import errors, types
    if not s["model"]:
        raise SystemExit("set GEMINI_MODEL in .env")
    extra = {"response_mime_type": "application/json", "response_json_schema": schema} if schema else {}
    if s["model"] in GEMINI_TEMPERATURE_0:
        extra["temperature"] = 0
    # Key from GEMINI_API_KEY; the SDK itself does not retry. Without a timeout a stuck request waits forever
    # (gemini-3.8-flash hung 18 min); after 180 s it fails instead.
    client = genai.Client(http_options=types.HttpOptions(timeout=GEMINI_TIMEOUT_MS))
    for attempt in range(len(GEMINI_RETRY_WAITS_S) + 1):
        wait = GEMINI_MIN_INTERVAL_S.get(s["model"], 0) - (time.monotonic() - _last_gemini_call.get(s["model"], -1e9))
        if wait > 0:
            time.sleep(wait)
        _last_gemini_call[s["model"]] = time.monotonic()
        GEMINI_CALLS[s["model"]] += 1
        try:
            r = client.models.generate_content(model=s["model"], contents=user,
                                               config=types.GenerateContentConfig(system_instruction=system, **extra))
            break
        except errors.ClientError as e:
            if e.code == 429 and daily_quota(e.details):  # retrying within a minute cannot help
                raise RuntimeError(f"Gemini {s['model']}: daily free-tier quota used up, retry after midnight "
                                   "Pacific (09:00 Rome)") from e
            if e.code != 429 or attempt == len(GEMINI_RETRY_WAITS_S):
                raise
            GEMINI_429[s["model"]] += 1
            logging.getLogger(__name__).warning("Gemini 429 (rate limit), retry %d in %d s",
                                                attempt + 1, GEMINI_RETRY_WAITS_S[attempt])
            time.sleep(GEMINI_RETRY_WAITS_S[attempt])
        except errors.ServerError as e:  # 503 "high demand" (seen 10 Dec): temporary, retried like a per-minute 429
            if e.code != 503:
                raise
            if attempt == len(GEMINI_RETRY_WAITS_S):
                raise GeminiBusy(f"Gemini {s['model']}: overloaded (503) after {attempt + 1} tries, run again "
                                 "later") from e
            logging.getLogger(__name__).warning("Gemini 503 (overloaded), retry %d in %d s",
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
    top = top_score(hits)
    out = {"text": "", "tokens_in": 0, "tokens_out": 0, "stop_reason": None}
    if s["prompt"] == "v3":
        hits = articles_first(hits)
    citations, invalid, reason, label, retried = [], [], None, None, False
    tokens = [0, 0]

    def call(system: str, user: str) -> dict:
        r = PROVIDERS[s["provider"]](system, user, s)
        tokens[0] += r["tokens_in"]
        tokens[1] += r["tokens_out"]
        return r

    if top < float(s["threshold"]):
        reason = "below_threshold"  # no LLM call
    else:
        if s["expand"] == "unit":  # after the floor: the floor uses the best cosine of the retrieved hits
            hits = expand_units(hits, units(store(s)), s["expand_top"])
        if s["refusal"] == "check" or (s["refusal"] == "cascade" and top < s["grey_high"]):
            t = time.perf_counter()
            label, check = sufficiency(question, hits, s)
            ms["check"] = 1000 * (time.perf_counter() - t)
            if s["refusal"] == "check":  # Gemini's tokens are not the answer model's
                tokens[0] += check["tokens_in"]
                tokens[1] += check["tokens_out"]
            if label == "NO":
                reason = "check_no"
    if reason is None and top >= float(s["threshold"]):
        allowed, user = {h.chunk_id for h in hits}, prompt(question, hits)
        t = time.perf_counter()
        out = call(SYSTEMS[s["prompt"]], user)
        if refused_inline(out["text"], s["prompt"]):
            reason = "llm_not_covered"
        elif out["stop_reason"] == "refusal":
            reason = "llm_refusal"
        else:
            citations, invalid = parse_citations(out["text"], allowed)
            if not citations and s["prompt"] in ("v2", "v4"):  # one retry with a reminder; a second miss stays a failure
                retried, out = True, call(SYSTEMS[s["prompt"]], user + CITE_REMINDER)
                if refused_inline(out["text"], s["prompt"]):
                    reason = "llm_not_covered"
                else:
                    citations, invalid = parse_citations(out["text"], allowed)
        ms["generate"] = 1000 * (time.perf_counter() - t)
        if reason is None and s["citation"] == "posthoc":
            t = time.perf_counter()
            draft = out["text"]
            cited = call(POSTHOC_SYSTEM, f"{user}\n\nAnswer to cite:\n{BRACKETS.sub('', draft).strip()}")
            ms["posthoc"] = 1000 * (time.perf_counter() - t)
            new, bad = parse_citations(cited["text"], allowed)
            if new:  # keep the inline version when the second pass cites nothing
                out, citations, invalid = cited, new, bad
    ms["total"] = 1000 * (time.perf_counter() - start)
    timings = {k: (round(ms[k], 1) if k in ms else None)
               for k in ("embed", "search", "keyword", "rerank", "check", "generate", "posthoc", "total")}
    result = {"answer": REFUSAL if reason else out["text"].strip(), "citations": citations,
              "invalid_citations": invalid, "refused": reason is not None, "refusal_reason": reason,
              "partial": reason is None and bool(PARTIAL.search(out["text"])), "sufficiency": label,
              "citation_retry": retried, "top_score": round(top, 4), "context": [h.chunk_id for h in hits],
              "timings_ms": timings, "tokens_in": tokens[0], "tokens_out": tokens[1],
              "cost_usd": cost(s["provider"], tokens[0], tokens[1])}
    log_query({"ts": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"), "question_80": question[:80],
               **{k: s[k] for k in ("provider", "model", "store", "index", "strategy", "mode", "k", "prompt", "refusal", "citation", "grey_high", "expand", "expand_top")},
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
