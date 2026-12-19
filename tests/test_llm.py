"""rvs.llm with fake providers: request format, error sorting, spacing, retries, pauses and the reply cache. No network."""
import json

import httpx
import pytest

from rvs.llm import client, providers

REPLY = {"text": "ok", "tokens_in": 10, "tokens_out": 2, "stop_reason": "stop"}
SCHEMA = {"type": "object"}


@pytest.fixture
def fake(monkeypatch):
    """Provider "groq" returns or raises the next outcome; sleeps move a fake clock instead of waiting."""
    state = {"outcomes": [], "sent": [], "sleeps": [], "now": 100.0}

    def send(*request):
        state["sent"].append(request)
        outcome = state["outcomes"].pop(0)
        if isinstance(outcome, Exception):
            raise outcome
        return outcome

    def sleep(seconds):
        state["sleeps"].append(seconds)
        state["now"] += seconds
    monkeypatch.setitem(providers.SEND, "groq", send)
    monkeypatch.setattr(client.time, "sleep", sleep)
    monkeypatch.setattr(client.time, "monotonic", lambda: state["now"])
    monkeypatch.setattr(client, "MIN_INTERVAL_S", {"groq m": 3})
    return state


def test_reply_and_request(fake):
    fake["outcomes"] = [REPLY]
    assert client.complete("groq", "m", "sys", "user", {"temperature": 0}) == REPLY | {"cached": False, "pause_ms": 0}
    assert fake["sent"] == [("m", "sys", "user", {"temperature": 0})]


def test_calls_to_one_model_are_spaced(fake):
    fake["outcomes"] = [REPLY] * 3
    client.complete("groq", "m", "s", "u")
    fake["now"] += 1                                             # the next call starts 1 s later: 2 s are left to wait
    assert client.complete("groq", "m", "s", "u")["pause_ms"] == 2000
    assert client.complete("groq", "other", "s", "u")["pause_ms"] == 0   # each model has its own spacing


def test_short_failures_are_retried(fake):
    fake["outcomes"] = [providers.Retryable("minute"), providers.Retryable("busy"), REPLY]
    r = client.complete("groq", "m", "s", "u")
    assert r["text"] == "ok" and fake["sleeps"] == [20, 40] and r["pause_ms"] == 0   # retry waits are part of the latency


def test_daily_quota_pauses_at_once(fake):
    fake["outcomes"] = [providers.Retryable("quota")]
    with pytest.raises(client.DailyQuota) as e:
        client.complete("groq", "m", "s", "u")
    assert e.value.code == 75 and fake["sleeps"] == [] and len(fake["sent"]) == 1


@pytest.mark.parametrize("kind, text", [("busy", "overloaded"), ("minute", "rate limit")])
def test_a_provider_that_stays_busy_pauses_the_run(fake, kind, text):
    fake["outcomes"] = [providers.Retryable(kind)] * 4
    with pytest.raises(client.ProviderBusy, match=text) as e:
        client.complete("groq", "m", "s", "u")
    assert e.value.code == 76 and fake["sleeps"] == [20, 40, 60] and len(fake["sent"]) == 4


def test_other_errors_are_not_retried(fake):
    fake["outcomes"] = [RuntimeError("groq m: HTTP 400: bad")]
    with pytest.raises(RuntimeError, match="HTTP 400"):
        client.complete("groq", "m", "s", "u")
    assert len(fake["sent"]) == 1


def test_cache_is_off_by_default_and_answers_the_same_request(fake):
    fake["outcomes"] = [REPLY, REPLY | {"text": "second"}]
    client.complete("groq", "m", "s", "u")
    assert not client.CACHE_DIR.exists()
    client.use_cache(True)
    first = client.complete("groq", "m", "s", "u", {"temperature": 0})
    again = client.complete("groq", "m", "s", "u", {"temperature": 0})
    assert first["text"] == again["text"] == "second" and (first["cached"], again["cached"]) == (False, True)
    assert len(fake["sent"]) == 2                                # the second request was never sent
    entry = json.loads(next(client.CACHE_DIR.iterdir()).read_text())
    assert entry["reply"] == REPLY | {"text": "second"} and entry["model"] == "m" and "user" not in entry   # no prompt kept


def test_every_part_of_the_request_is_in_the_cache_key():
    base = ("groq", "m", "s", "u", {"temperature": 0, "seed": 1})
    keys = {client.cache_key(*base)} | {client.cache_key(*(base[:i] + (other,) + base[i + 1:])) for i, other in
                                        enumerate(("mistral", "m2", "s2", "u2", {"temperature": 1, "seed": 1}))}
    assert len(keys) == 6
    assert client.cache_key(*base) == client.cache_key("groq", "m", "s", "u", {"seed": 1, "temperature": 0})


def test_failures_and_broken_json_are_not_cached(fake):
    client.use_cache(True)
    fake["outcomes"] = [RuntimeError("x"), REPLY | {"text": "{broken"}, REPLY | {"text": "{}"}]
    with pytest.raises(RuntimeError):
        client.complete("groq", "m", "s", "u", {"schema": SCHEMA})
    assert client.complete("groq", "m", "s", "u", {"schema": SCHEMA})["text"] == "{broken"
    assert client.complete("groq", "m", "s", "u", {"schema": SCHEMA})["text"] == "{}"   # asked again
    assert client.complete("groq", "m", "s", "u", {"schema": SCHEMA})["cached"]


def test_unknown_parameters_and_missing_ids_stop_before_the_call(fake):
    with pytest.raises(ValueError, match="top_p"):
        client.complete("groq", "m", "s", "u", {"top_p": 1})
    with pytest.raises(SystemExit, match="no model id"):
        client.complete("groq", "", "s", "u")
    assert fake["sent"] == []


@pytest.fixture
def http(monkeypatch):
    """The next HTTP response, and the request that was sent."""
    state = {}

    def post(url, **kwargs):
        state["request"] = {"url": url, **kwargs}
        return state["response"]
    monkeypatch.setattr(providers.httpx, "post", post)
    monkeypatch.setenv("MISTRAL_API_KEY", "key-m")
    monkeypatch.setenv("GROQ_API_KEY", "key-g")
    monkeypatch.setenv("COHERE_API_KEY", "key-c")
    return state


def chat(content="ok", finish="stop"):
    return httpx.Response(200, json={"choices": [{"message": {"content": content}, "finish_reason": finish}],
                                     "usage": {"prompt_tokens": 10, "completion_tokens": 2}})


@pytest.mark.parametrize("provider, host, key, seed", [("mistral", "api.mistral.ai", "key-m", "random_seed"),
                                                       ("groq", "api.groq.com", "key-g", "seed")])
def test_chat_request(http, provider, host, key, seed):
    http["response"] = chat()
    r = providers.SEND[provider]("m", "sys", "user", {"temperature": 0, "seed": 7, "max_tokens": 50, "schema": SCHEMA})
    assert r == REPLY
    request, body = http["request"], http["request"]["json"]
    assert host in request["url"] and request["headers"] == {"Authorization": f"Bearer {key}"}
    assert body["messages"] == [{"role": "system", "content": "sys"}, {"role": "user", "content": "user"}]
    assert (body["model"], body["temperature"], body[seed], body["max_tokens"]) == ("m", 0, 7, 50)
    assert body["response_format"]["json_schema"] == {"name": "reply", "schema": SCHEMA, "strict": True}
    http["response"] = chat(None, "content_filter")
    r = providers.SEND[provider]("m", "sys", "user", {})
    assert (r["text"], r["stop_reason"]) == ("", "refusal")
    assert set(http["request"]["json"]) == {"model", "messages"}   # nothing is sent that was not asked for


def test_thinking_can_be_turned_off_on_groq_only(http):
    http["response"] = chat()
    providers.groq("m", "sys", "user", {"reasoning_effort": "none"})
    assert http["request"]["json"]["reasoning_effort"] == "none"
    assert "reasoning_effort" not in providers.ALLOWED["mistral"] | providers.ALLOWED["cohere"]


@pytest.mark.parametrize("status, headers, text, kind", [
    (429, {"retry-after": "7"}, "Limit reached on tokens per minute (TPM)", "minute"),
    (429, {}, "Requests rate limit exceeded", "minute"),
    (429, {"retry-after": "432"}, "Limit reached", "quota"),
    (429, {"x-ratelimit-remaining-requests": "0"}, "Limit reached", "quota"),
    (429, {"retry-after": "20"}, "Limit reached on tokens per day (TPD)", "quota"),
    (503, {}, "Service unavailable", "busy")])
def test_limits_and_overload_are_told_apart(http, status, headers, text, kind):
    http["response"] = httpx.Response(status, headers=headers, text=text)
    with pytest.raises(providers.Retryable) as e:
        providers.groq("m", "s", "u", {})
    assert e.value.kind == kind


def cohere_reply(finish="COMPLETE"):
    content = [{"type": "thinking", "thinking": "hm"}, {"type": "text", "text": "ok"}]
    return httpx.Response(200, json={"finish_reason": finish, "message": {"role": "assistant", "content": content}, "usage": {
        "billed_units": {"input_tokens": 4, "output_tokens": 2}, "tokens": {"input_tokens": 10.0, "output_tokens": 2.0}}})


def test_chat_request_of_cohere(http):
    http["response"] = cohere_reply()
    r = providers.cohere("m", "sys", "user", {"temperature": 0, "seed": 7, "max_tokens": 50, "schema": SCHEMA})
    assert r == REPLY | {"stop_reason": "complete"}                   # the text only, all tokens and not the billed ones
    request, body = http["request"], http["request"]["json"]
    assert request["url"] == "https://api.cohere.com/v2/chat" and request["headers"] == {"Authorization": "Bearer key-c"}
    assert body["messages"] == [{"role": "system", "content": "sys"}, {"role": "user", "content": "user"}]
    assert (body["model"], body["temperature"], body["seed"], body["max_tokens"]) == ("m", 0, 7, 50)
    assert body["response_format"] == {"type": "json_object", "json_schema": SCHEMA}
    http["response"] = cohere_reply("ERROR")
    with pytest.raises(RuntimeError, match="ended with ERROR"):
        providers.cohere("m", "sys", "user", {})


@pytest.mark.parametrize("text, kind", [
    ("You are past the per minute request limit, please wait and try again later.", "minute"),             # from its docs
    ("You are using a Trial key, which is limited to 40 API calls / minute.", "minute"),                   # from its docs
    ("You are using a Trial key, which is limited to 1000 API calls / month.", "quota")])                  # assumed wording
def test_cohere_limits(http, text, kind):
    http["response"] = httpx.Response(429, json={"message": text})
    with pytest.raises(providers.Retryable) as e:
        providers.cohere("m", "s", "u", {})
    assert e.value.kind == kind


def test_a_monthly_quota_says_so(fake, monkeypatch):
    monkeypatch.setitem(providers.SEND, "cohere", providers.SEND["groq"])
    fake["outcomes"] = [providers.Retryable("quota")]
    with pytest.raises(client.DailyQuota, match="monthly free-tier quota used up, run again next month"):
        client.complete("cohere", "m", "s", "u")


def test_other_http_errors_show_the_reason_without_the_account(http):
    http["response"] = httpx.Response(413, text="Request too large in organization org_01abcDEF on tokens per minute")
    with pytest.raises(RuntimeError, match="HTTP 413: Request too large") as e:
        providers.groq("m", "s", "u", {})
    assert "org_01abcDEF" not in str(e.value) and not isinstance(e.value, client.Paused)


def test_missing_key(http, monkeypatch):
    monkeypatch.setenv("GROQ_API_KEY", "")
    with pytest.raises(SystemExit, match="GROQ_API_KEY is empty"):
        providers.groq("m", "s", "u", {})
