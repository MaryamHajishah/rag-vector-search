"""Citation parsing and the refusal paths of answer(), with retrieval and the LLM replaced by fakes."""
import pytest

from rvs.generate import answer as A
from rvs.stores.base import Hit

CONTEXT = {"AIA:art:6:1", "AIA:art:6:2", "AIA:anx:III:p1"}


def test_parse_citations_keeps_context_ids_and_flags_others():
    text = ("A system is high-risk under [AIA:art:6:1] or when listed [AIA:anx:III:p1, AIA:art:6:2]; "
            "see also [AIA:art:7:1] and [AIA:art:6:1]. Points [a] and [1] are not ids.")
    valid, invalid = A.parse_citations(text, CONTEXT)
    assert valid == ["AIA:art:6:1", "AIA:anx:III:p1", "AIA:art:6:2"]   # order of first use, no repeats
    assert invalid == ["AIA:art:7:1"]                                   # cited but not in the context


def test_parse_citations_without_brackets_finds_nothing():
    assert A.parse_citations("AIA:art:6:1 says so.", CONTEXT) == ([], [])


@pytest.fixture
def fake(monkeypatch):
    """Retrieval returns one AIA chunk with the given score; the provider is replaced by `llm` (or forbidden)."""
    monkeypatch.setenv("REFUSAL_THRESHOLD", "0.7")
    monkeypatch.setenv("RETRIEVAL_MODE", "vector")
    monkeypatch.setenv("LLM_PROVIDER", "ollama")
    logged = []
    monkeypatch.setattr(A, "log_query", logged.append)

    def setup(score, llm=None):
        hit = Hit("AIA:art:6:1", score, {"text": "AIA Article 6 ..., paragraph 1: ..."})
        monkeypatch.setattr(A, "search", lambda question, s, k=5: ([hit], {"embed": 1.0, "search": 2.0, "e2e": 3.0}))
        monkeypatch.setattr(A, "store", lambda s: None)

        def forbidden(*args):
            raise AssertionError("the LLM must not be called")
        monkeypatch.setitem(A.PROVIDERS, "ollama", llm or forbidden)
        return logged
    return setup


def test_refuses_below_threshold_without_calling_the_llm(fake):
    logged = fake(score=0.55)
    r = A.answer("What is the corporate tax rate in Italy?")
    assert r["refused"] and r["refusal_reason"] == "below_threshold"
    assert r["answer"] == A.REFUSAL and r["citations"] == []
    assert r["tokens_in"] == r["tokens_out"] == 0 and r["cost_usd"] == 0.0
    assert r["timings_ms"]["generate"] is None
    assert len(logged) == 1 and logged[0]["refused"] and len(logged[0]["question_80"]) <= 80


def test_refuses_when_the_llm_says_not_covered(fake):
    fake(score=0.9, llm=lambda *a: {"text": "NOT_COVERED", "tokens_in": 300, "tokens_out": 3, "stop_reason": "stop"})
    r = A.answer("q")
    assert r["refused"] and r["refusal_reason"] == "llm_not_covered" and r["answer"] == A.REFUSAL


def test_answer_keeps_valid_and_flags_invented_citations(fake):
    text = "It is high-risk [AIA:art:6:1], see [AIA:art:99:3]."
    logged = fake(score=0.9, llm=lambda *a: {"text": text, "tokens_in": 300, "tokens_out": 20, "stop_reason": "stop"})
    r = A.answer("When is an AI system high-risk?")
    assert not r["refused"] and r["answer"] == text
    assert r["citations"] == ["AIA:art:6:1"] and r["invalid_citations"] == ["AIA:art:99:3"]
    assert r["cost_usd"] == 0.0 and r["timings_ms"]["generate"] is not None
    assert logged[0]["invalid_citations"] == ["AIA:art:99:3"] and "answer" not in logged[0]


def quota_429(quota_id: str):
    from google.genai import errors
    return errors.ClientError(429, {"error": {"code": 429, "status": "RESOURCE_EXHAUSTED", "message": "quota", "details": [
        {"@type": "type.googleapis.com/google.rpc.QuotaFailure", "violations": [{"quotaId": quota_id}]}]}})


@pytest.fixture
def gemini(monkeypatch):
    """Replaces the Gemini client: each call returns or raises the next outcome; sleeps are recorded, not slept."""
    from types import SimpleNamespace
    state = {"outcomes": [], "calls": 0, "sleeps": []}

    def generate_content(**kwargs):
        state["calls"] += 1
        outcome = state["outcomes"].pop(0)
        if isinstance(outcome, Exception):
            raise outcome
        return outcome
    monkeypatch.setattr("google.genai.Client", lambda **kw: SimpleNamespace(models=SimpleNamespace(
        generate_content=generate_content)))
    monkeypatch.setattr(A.time, "sleep", state["sleeps"].append)
    state["ok"] = SimpleNamespace(text="ok", candidates=[SimpleNamespace(finish_reason=SimpleNamespace(value="STOP"))],
                                  usage_metadata=SimpleNamespace(prompt_token_count=10, candidates_token_count=2,
                                                                 thoughts_token_count=None))
    return state


def test_gemini_daily_quota_fails_at_once(gemini):
    gemini["outcomes"] = [quota_429("GenerateRequestsPerDayPerProjectPerModel-FreeTier")]
    with pytest.raises(RuntimeError, match="daily free-tier quota used up, retry after midnight Pacific"):
        A.call_gemini("system", "user", {"model": "gemini-3.6-flash"})
    assert gemini["calls"] == 1 and gemini["sleeps"] == []


def test_gemini_per_minute_quota_waits_and_retries(gemini):
    gemini["outcomes"] = [quota_429("GenerateRequestsPerMinutePerProjectPerModel-FreeTier"), gemini["ok"]]
    out = A.call_gemini("system", "user", {"model": "gemini-3.6-flash"})
    assert gemini["calls"] == 2 and gemini["sleeps"] == [A.GEMINI_RETRY_WAITS_S[0]]
    assert out == {"text": "ok", "tokens_in": 10, "tokens_out": 2, "stop_reason": "stop"}
