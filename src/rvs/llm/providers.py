"""One function per model provider: send one request, return the reply in a common form, sort the errors.

Each takes (model, system, user, params) and returns {"text", "tokens_in", "tokens_out", "stop_reason"}; stop_reason is
"refusal" when the provider blocked the answer. A limit or an overload raises Retryable, which rvs.llm.client handles;
every other error stops the run. `params` holds only what a provider supports (ALLOWED); an unknown name is an error,
because it would silently have no effect. Limits and sources: docs/PROVIDERS.md. Keys: GEMINI_API_KEY, GROQ_API_KEY,
COHERE_API_KEY, MISTRAL_API_KEY in .env.
"""
import os
import re

import httpx

TIMEOUT_S = 180   # without a timeout a stuck request waits forever (a Gemini model once hung for 18 minutes)
OPENAI_COMPATIBLE = {  # the same chat format; only the address, the key and the name of the seed differ
    "mistral": {"url": "https://api.mistral.ai/v1/chat/completions", "key": "MISTRAL_API_KEY", "seed": "random_seed"},
    "groq": {"url": "https://api.groq.com/openai/v1/chat/completions", "key": "GROQ_API_KEY", "seed": "seed"},
}
COHERE_URL = "https://api.cohere.com/v2/chat"
ALLOWED = {"gemini": {"temperature", "schema"}, "ollama": {"options"},
           "cohere": {"temperature", "seed", "max_tokens", "schema"},
           "mistral": {"temperature", "seed", "max_tokens", "schema"},
           "groq": {"temperature", "seed", "max_tokens", "schema", "reasoning_effort"}}
GEMINI_BLOCKED = {"SAFETY", "BLOCKLIST", "PROHIBITED_CONTENT", "SPII", "BLOCKED"}   # finish reasons: the API refused
LONG_LIMIT = re.compile(r"(?i)per day|(/|per) ?month|monthly")   # words for a limit of a day or longer
ORGANISATION = re.compile(r"org_\w+")   # Groq names the account in its error texts


class Retryable(Exception):
    """The request may work later. kind: "minute" (a per-minute limit), "quota" (a limit of a day or longer), "busy" (503)."""

    def __init__(self, kind: str):
        super().__init__(kind)
        self.kind = kind


def api_key(name: str) -> str:
    if not os.environ.get(name):
        raise SystemExit(f"{name} is empty: add it to .env")
    return os.environ[name]


def gemini_daily(error_json) -> bool:
    """True when a Gemini 429 names a per-day quota (quotaId like GenerateRequestsPerDayPerProjectPerModel-FreeTier)."""
    details = error_json.get("error", {}).get("details", []) if isinstance(error_json, dict) else []
    return any("PerDay" in v.get("quotaId", "") for d in details for v in d.get("violations", []))


def gemini(model: str, system: str, user: str, params: dict) -> dict:
    """Gemini API (google-genai, which does not retry here). With `schema` (a JSON Schema) the reply is JSON of that shape."""
    from google import genai
    from google.genai import errors, types
    api_key("GEMINI_API_KEY")   # the SDK reads it from the environment itself
    config = {"system_instruction": system}
    if "temperature" in params:
        config["temperature"] = params["temperature"]
    if "schema" in params:
        config |= {"response_mime_type": "application/json", "response_json_schema": params["schema"]}
    client = genai.Client(http_options=types.HttpOptions(timeout=TIMEOUT_S * 1000))
    try:
        r = client.models.generate_content(model=model, contents=user, config=types.GenerateContentConfig(**config))
    except errors.APIError as e:
        if e.code == 429:
            raise Retryable("quota" if gemini_daily(e.details) else "minute") from e
        if e.code == 503:
            raise Retryable("busy") from e
        raise
    finish = r.candidates[0].finish_reason if r.candidates else None
    finish = finish.value if finish else "BLOCKED"   # no candidate: the prompt itself was blocked
    u = r.usage_metadata
    return {"text": r.text or "", "tokens_in": u.prompt_token_count or 0,
            "tokens_out": (u.candidates_token_count or 0) + (u.thoughts_token_count or 0),   # thinking counts as output
            "stop_reason": "refusal" if finish in GEMINI_BLOCKED else finish.lower()}


def longer_than_a_minute(r: httpx.Response) -> bool:
    """True when a 429 comes from a limit that does not reset within a minute, so that retrying now cannot help. Groq's
    x-ratelimit-remaining-requests counts requests per day; its tokens per day have no header, only the error text and
    a long retry-after (seconds). Cohere documents no header, so its monthly limit can only be read from the text."""
    try:
        wait = float(r.headers.get("retry-after", 0))
    except ValueError:
        wait = 0.0
    return wait > 60 or r.headers.get("x-ratelimit-remaining-requests") == "0" or bool(LONG_LIMIT.search(r.text))


def checked(provider: str, model: str, r: httpx.Response) -> dict:
    """The JSON of a good reply; a limit or an overload as Retryable; any other status as an error with its reason."""
    if r.status_code == 429:
        raise Retryable("quota" if longer_than_a_minute(r) else "minute")
    if r.status_code == 503:
        raise Retryable("busy")
    if r.status_code != 200:
        raise RuntimeError(f"{provider} {model}: HTTP {r.status_code}: {ORGANISATION.sub('org_...', r.text)[:400]}")
    return r.json()


def openai_compatible(provider: str, model: str, system: str, user: str, params: dict) -> dict:
    p = OPENAI_COMPATIBLE[provider]
    body = {"model": model, "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
    body |= {name: params[name] for name in ("temperature", "max_tokens", "reasoning_effort") if name in params}
    if "seed" in params:
        body[p["seed"]] = params["seed"]
    if "schema" in params:
        body["response_format"] = {"type": "json_schema",
                                   "json_schema": {"name": "reply", "schema": params["schema"], "strict": True}}
    r = httpx.post(p["url"], headers={"Authorization": f"Bearer {api_key(p['key'])}"}, json=body, timeout=TIMEOUT_S)
    d = checked(provider, model, r)
    choice, usage = d["choices"][0], d["usage"]
    finish = choice["finish_reason"]
    return {"text": choice["message"]["content"] or "", "tokens_in": usage["prompt_tokens"],
            "tokens_out": usage["completion_tokens"],   # reasoning tokens are part of it
            "stop_reason": "refusal" if finish == "content_filter" else finish}


def mistral(model: str, system: str, user: str, params: dict) -> dict:
    return openai_compatible("mistral", model, system, user, params)


def groq(model: str, system: str, user: str, params: dict) -> dict:
    return openai_compatible("groq", model, system, user, params)


def cohere(model: str, system: str, user: str, params: dict) -> dict:
    """Cohere chat API v2. With `schema`, the top level must be an object and every object needs a required field."""
    body = {"model": model, "stream": False,
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
    body |= {name: params[name] for name in ("temperature", "seed", "max_tokens") if name in params}
    if "schema" in params:
        body["response_format"] = {"type": "json_object", "json_schema": params["schema"]}
    r = httpx.post(COHERE_URL, headers={"Authorization": f"Bearer {api_key('COHERE_API_KEY')}"}, json=body, timeout=TIMEOUT_S)
    d = checked("cohere", model, r)
    if d["finish_reason"] in ("ERROR", "TIMEOUT"):
        raise RuntimeError(f"cohere {model}: the reply ended with {d['finish_reason']}")
    used = d["usage"]["tokens"]   # everything the model read and wrote; billed_units leaves Cohere's own prompt out
    return {"text": "".join(part["text"] for part in d["message"].get("content") or [] if part["type"] == "text"),
            "tokens_in": int(used["input_tokens"]), "tokens_out": int(used["output_tokens"]),
            "stop_reason": d["finish_reason"].lower()}


def ollama(model: str, system: str, user: str, params: dict) -> dict:
    r = httpx.post(f"{os.environ.get('OLLAMA_URL', 'http://localhost:11434')}/api/chat", timeout=600, json={
        "model": model, "stream": False, "options": params.get("options", {}),
        "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]})
    r.raise_for_status()
    d = r.json()
    return {"text": d["message"]["content"], "tokens_in": d.get("prompt_eval_count", 0),
            "tokens_out": d.get("eval_count", 0), "stop_reason": d.get("done_reason")}


SEND = {"gemini": gemini, "mistral": mistral, "groq": groq, "cohere": cohere, "ollama": ollama}
