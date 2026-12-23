"""complete(): the one way to call a model. Spaces the calls, retries short failures, pauses cleanly, caches replies.

    complete("groq", "openai/gpt-oss-20b", system, user, {"temperature": 0})

- Spacing: calls to one model start at least MIN_INTERVAL_S apart, so the per-minute request limit is not hit.
- Retries: a per-minute 429 or a 503 is tried again after 20, 40 and 60 s. No other error is retried.
- Pauses: a limit of a day or longer raises DailyQuota at once; a provider that still answers 429 or 503 after the last retry raises
  ProviderBusy. Both are Paused and carry the exit code of the scripts (75 and 76). Scripts save what they have and
  exit with it; the same command continues later. Nothing waits for a reset.
- Cache: one JSON file per reply in cache/llm/, named by the SHA-256 of provider, model, system prompt, user prompt and
  parameters. Off unless a script calls use_cache(True): the eval scripts do, the API does not, so users get live
  replies. The file keeps the reply and the settings, not the prompts.
"""
import collections
import datetime as dt
import hashlib
import json
import logging
import os
import time
from pathlib import Path

from dotenv import load_dotenv

from rvs.llm import providers

ROOT = Path(__file__).resolve().parents[3]
load_dotenv(ROOT / ".env")
CACHE_DIR = ROOT / "cache" / "llm"
RETRY_WAITS_S = (20, 40, 60)   # per-minute limits reset within 60 s
# Seconds between the starts of two calls to one model, from the free-tier requests per minute (docs/PROVIDERS.md):
# 15 for flash-lite, 5 for 3.6-flash, 30 for the Groq models, 20 for Cohere, each with a margin.
MIN_INTERVAL_S = {"gemini gemini-3.1-flash-lite": 5, "gemini gemini-3.6-flash": 13,
                  "groq openai/gpt-oss-120b": 3, "groq openai/gpt-oss-20b": 3, "groq qwen/qwen3.8-27b": 3,
                  "cohere command-a-03-2025": 4}
DEFAULT_INTERVAL_S = 5         # a hosted model that is not listed
LOCAL = {"ollama"}             # no limits, no spacing
QUOTA = {"gemini": ("daily", "after midnight Pacific (09:00 Rome)"), "cohere": ("monthly", "next month")}   # else daily, later

CALLS = collections.Counter()          # requests sent, per "provider model", in this process
CACHE_HITS = collections.Counter()     # replies taken from the cache
RATE_LIMITED = collections.Counter()   # per-minute 429s
_last_call: dict[str, float] = {}
_cache_on = False
log = logging.getLogger(__name__)


class Paused(RuntimeError):
    """The run has to stop and can continue later with the same command. `code` is the exit code for the script."""
    code = 1


class DailyQuota(Paused):
    code = 75


class ProviderBusy(Paused):
    code = 76


def use_cache(on: bool) -> None:
    global _cache_on
    _cache_on = on


def cache_key(provider: str, model: str, system: str, user: str, params: dict) -> str:
    parts = json.dumps([provider, model, system, user, params], sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(parts.encode()).hexdigest()


def usable(reply: dict, params: dict) -> bool:
    """A reply that was asked for as JSON and is not JSON is not cached: its caller stops, and a rerun must ask again."""
    if "schema" not in params:
        return True
    try:
        json.loads(reply["text"])
        return True
    except ValueError:
        return False


def save(path: Path, entry: dict) -> None:
    """Write to a temporary name first: an interrupted run leaves no half-written reply behind."""
    path.parent.mkdir(parents=True, exist_ok=True)
    part = path.with_suffix(f".{os.getpid()}.part")
    part.write_text(json.dumps(entry, ensure_ascii=False, indent=1) + "\n")
    part.replace(path)


def complete(provider: str, model: str, system: str, user: str, params: dict | None = None) -> dict:
    """The reply: text, tokens_in, tokens_out, stop_reason, plus `cached` and `pause_ms` (the spacing wait before the
    call, which docs/EVAL.md leaves out of the latency; retry waits are part of it)."""
    params = params or {}
    if not model:
        raise SystemExit(f"no model id for {provider}: set it in .env")
    unknown = set(params) - providers.ALLOWED[provider]
    if unknown:
        raise ValueError(f"{provider} has no parameter {sorted(unknown)}")
    name = f"{provider} {model}"
    path = CACHE_DIR / f"{cache_key(provider, model, system, user, params)}.json"
    if _cache_on and path.exists():
        CACHE_HITS[name] += 1
        return json.loads(path.read_text())["reply"] | {"cached": True, "pause_ms": 0.0}

    interval = 0 if provider in LOCAL else MIN_INTERVAL_S.get(name, DEFAULT_INTERVAL_S)
    pause = 0.0
    for attempt in range(len(RETRY_WAITS_S) + 1):
        wait = interval - (time.monotonic() - _last_call.get(name, float("-inf")))
        if wait > 0:
            time.sleep(wait)
            pause += wait if attempt == 0 else 0
        _last_call[name] = time.monotonic()
        CALLS[name] += 1
        try:
            reply = providers.SEND[provider](model, system, user, params)
            break
        except providers.Retryable as e:
            if e.kind == "quota":
                period, when = QUOTA.get(provider, ("daily", "later"))
                raise DailyQuota(f"{name}: {period} free-tier quota used up, run again {when}") from e
            problem = "overloaded (503)" if e.kind == "busy" else "rate limit (429)"
            if e.kind == "minute":
                RATE_LIMITED[name] += 1
            if attempt == len(RETRY_WAITS_S):
                raise ProviderBusy(f"{name}: {problem} after {attempt + 1} tries, run again later") from e
            log.warning("%s: %s, retry %d in %d s", name, problem, attempt + 1, RETRY_WAITS_S[attempt])
            time.sleep(RETRY_WAITS_S[attempt])
    if _cache_on and usable(reply, params):
        save(path, {"provider": provider, "model": model, "params": params, "reply": reply,
                    "system_sha256": hashlib.sha256(system.encode()).hexdigest(),
                    "user_sha256": hashlib.sha256(user.encode()).hexdigest(),
                    "created_utc": dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")})
    return reply | {"cached": False, "pause_ms": 1000 * pause}


def usage() -> dict:
    """What this process sent, for run records and the last line of the eval scripts."""
    return {"calls": dict(CALLS), "cache_hits": dict(CACHE_HITS), "rate_limited": dict(RATE_LIMITED)}
