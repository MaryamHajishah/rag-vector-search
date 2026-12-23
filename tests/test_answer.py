"""Citation parsing and the refusal paths of answer(), with retrieval and the LLM replaced by fakes."""
import pytest

from rvs.generate import answer as A
from rvs.llm import client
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
        state.update(kwargs)   # model, contents, config
        outcome = state["outcomes"].pop(0)
        if isinstance(outcome, Exception):
            raise outcome
        return outcome
    monkeypatch.setattr("google.genai.Client", lambda **kw: SimpleNamespace(models=SimpleNamespace(
        generate_content=generate_content)))
    monkeypatch.setenv("GEMINI_API_KEY", "test")
    monkeypatch.setattr(client.time, "sleep", state["sleeps"].append)
    monkeypatch.setattr(client, "MIN_INTERVAL_S", {})   # no pacing sleeps in these tests
    monkeypatch.setattr(client, "DEFAULT_INTERVAL_S", 0)
    state["ok"] = SimpleNamespace(text="ok", candidates=[SimpleNamespace(finish_reason=SimpleNamespace(value="STOP"))],
                                  usage_metadata=SimpleNamespace(prompt_token_count=10, candidates_token_count=2,
                                                                 thoughts_token_count=None))
    return state


def test_gemini_daily_quota_fails_at_once(gemini):
    gemini["outcomes"] = [quota_429("GenerateRequestsPerDayPerProjectPerModel-FreeTier")]
    with pytest.raises(client.DailyQuota, match="daily free-tier quota used up, run again after midnight Pacific"):
        A.call_gemini("system", "user", {"model": "gemini-3.6-flash"})
    assert gemini["calls"] == 1 and gemini["sleeps"] == []


def test_gemini_per_minute_quota_waits_and_retries(gemini):
    gemini["outcomes"] = [quota_429("GenerateRequestsPerMinutePerProjectPerModel-FreeTier"), gemini["ok"]]
    out = A.call_gemini("system", "user", {"model": "gemini-3.6-flash"})
    assert gemini["calls"] == 2 and gemini["sleeps"] == [client.RETRY_WAITS_S[0]]
    assert out == {"text": "ok", "tokens_in": 10, "tokens_out": 2, "stop_reason": "stop", "cached": False, "pause_ms": 0}


def test_gemini_temperature_0_only_for_models_that_honor_it(gemini):
    for model, temperature in (("gemini-3.1-flash-lite", 0), ("gemini-3.6-flash", None)):
        gemini["outcomes"] = [gemini["ok"]]
        A.call_gemini("system", "user", {"model": model})
        assert gemini["config"].temperature == temperature


def test_gemini_gets_the_prompts_and_parameters_unchanged(gemini):
    import judge
    gemini["outcomes"] = [gemini["ok"]]
    A.call_gemini("system", "user", {"model": "gemini-3.1-flash-lite"})
    assert (gemini["model"], gemini["contents"]) == ("gemini-3.1-flash-lite", "user")
    assert gemini["config"].model_dump(exclude_none=True) == {"system_instruction": "system", "temperature": 0}
    gemini["ok"].text = '{"faithful": 1, "reason": "r"}'
    gemini["outcomes"] = [gemini["ok"]]
    judge.judge("Q", "C", "A", {"model": "gemini-3.6-flash"})
    assert gemini["contents"] == "Question: Q\n\nContext:\nC\n\nAnswer:\nA"
    assert gemini["config"].model_dump(exclude_none=True) == {
        "system_instruction": judge.RUBRIC, "response_mime_type": "application/json", "response_json_schema": judge.SCHEMA}


def test_answer_row_says_whether_it_is_cached_and_how_long_it_paused(fake):
    reply = {"text": "It is [AIA:art:6:1].", "tokens_in": 1, "tokens_out": 1, "stop_reason": "stop"}
    fake(score=0.9, llm=lambda *a: reply | {"cached": True, "pause_ms": 0.0})
    r = A.answer("q")
    assert r["cached"] and r["timings_ms"]["pause"] == 0
    fake(score=0.9, llm=lambda *a: reply | {"cached": False, "pause_ms": 1500.0})
    r = A.answer("q")
    assert not r["cached"] and r["timings_ms"]["pause"] == 1500
    fake(score=0.1)   # below the floor: no model call
    r = A.answer("q")
    assert not r["cached"] and r["timings_ms"]["pause"] == 0


def test_parse_citations_accepts_a_label_before_the_id():
    assert A.parse_citations("Up to EUR 35 000 000 [AI Act:AIA:art:6:1].", CONTEXT) == (["AIA:art:6:1"], [])


def replies(*texts):
    """An LLM fake that returns the given texts in order and records the user prompts it saw."""
    seen = []

    def llm(system, user, s, options=None):
        seen.append((system, user, options))
        return {"text": texts[len(seen) - 1], "tokens_in": 100, "tokens_out": 10, "stop_reason": "stop"}
    return llm, seen


def test_floor_from_env_and_v1_v2_refusal_rules(fake, monkeypatch):
    monkeypatch.setenv("REFUSAL_THRESHOLD", "0.95")
    fake(score=0.9)                                  # below the floor: forbidden LLM is not called
    assert A.answer("q")["refusal_reason"] == "below_threshold"
    assert A.refused_inline("Partly [AIA:art:6:1].\nNot covered: NOT_COVERED for fines.", "v1")
    assert not A.refused_inline("Partly [AIA:art:6:1].\nNot covered: NOT_COVERED for fines.", "v2")
    assert A.refused_inline("**NOT_COVERED**", "v2")


def test_partial_answer_counts_as_answered(fake):
    llm, _ = replies("High-risk if listed [AIA:art:6:1].\nNot covered: the fines.")
    fake(score=0.9, llm=llm)
    r = A.answer("q")
    assert not r["refused"] and r["partial"] and r["citations"] == ["AIA:art:6:1"] and not r["citation_retry"]


def test_citation_retry_once_then_keep_the_answer(fake):
    llm, seen = replies("High-risk if listed.", "Still no ids.")
    fake(score=0.9, llm=llm)
    r = A.answer("q")
    assert r["citation_retry"] and not r["refused"] and r["citations"] == [] and len(seen) == 2
    assert seen[1][1].endswith(A.CITE_REMINDER) and r["tokens_in"] == 200
    llm, seen = replies("No ids.", "High-risk [AIA:art:6:1].")
    fake(score=0.9, llm=llm)
    assert A.answer("q")["citations"] == ["AIA:art:6:1"]


def test_sufficiency_check(fake, monkeypatch):
    monkeypatch.setenv("REFUSAL_DESIGN", "check")
    llm, seen = replies("NO.")
    fake(score=0.9, llm=llm)
    r = A.answer("q")
    assert r["refused"] and r["refusal_reason"] == "check_no" and r["sufficiency"] == "NO" and len(seen) == 1
    assert seen[0][0] == A.CHECK_SYSTEM and seen[0][2] == A.CHECK_OPTIONS and r["timings_ms"]["check"] is not None
    llm, seen = replies("Partial", "Listed systems [AIA:art:6:1].")
    fake(score=0.9, llm=llm)
    r = A.answer("q")
    assert not r["refused"] and r["sufficiency"] == "PARTIAL" and len(seen) == 2 and seen[1][0] == A.SYSTEM_V2
    llm, _ = replies("Maybe", "Listed [AIA:art:6:1].")   # an unclear reply lets the answer prompt decide
    fake(score=0.9, llm=llm)
    assert A.answer("q")["sufficiency"] == "YES"


def test_posthoc_citation_pass(fake, monkeypatch):
    monkeypatch.setenv("CITATION_PASS", "posthoc")
    llm, seen = replies("High-risk if listed [AIA:art:6:1].", "High-risk [AIA:art:6:1] if listed [AIA:art:9:9].")
    fake(score=0.9, llm=llm)
    r = A.answer("q")
    assert seen[1][0] == A.POSTHOC_SYSTEM and seen[1][1].endswith("Answer to cite:\nHigh-risk if listed .")
    assert r["citations"] == ["AIA:art:6:1"] and r["invalid_citations"] == ["AIA:art:9:9"]
    assert r["answer"].endswith("[AIA:art:9:9].") and r["timings_ms"]["posthoc"] is not None
    llm, _ = replies("Listed [AIA:art:6:1].", "Listed.")   # the second pass cites nothing: keep the inline answer
    fake(score=0.9, llm=llm)
    assert A.answer("q")["citations"] == ["AIA:art:6:1"]


def test_v3_lists_articles_before_recitals(fake, monkeypatch):
    monkeypatch.setenv("PROMPT_VERSION", "v3")
    hits = [Hit("AIA:rct:9", 0.9, {"text": "recital", "unit_type": "recital"}),
            Hit("AIA:art:6:1", 0.8, {"text": "article", "unit_type": "article"}),
            Hit("AIA:rct:3", 0.7, {"text": "recital 3", "unit_type": "recital"}),
            Hit("AIA:anx:III:p1", 0.6, {"text": "annex", "unit_type": "annex"})]
    assert [h.chunk_id for h in A.articles_first(hits)] == ["AIA:art:6:1", "AIA:anx:III:p1", "AIA:rct:9", "AIA:rct:3"]
    llm, seen = replies("Listed [AIA:art:6:1].")
    fake(score=0.9, llm=llm)
    monkeypatch.setattr(A, "search", lambda question, s, k=None: (hits, {"embed": 1.0, "search": 2.0, "e2e": 3.0}))
    r = A.answer("q")
    assert seen[0][0] == A.SYSTEM_V3 and "Cite a recital only when" in A.SYSTEM_V3
    assert seen[0][1].index("[AIA:anx:III:p1]") < seen[0][1].index("[AIA:rct:9]")
    assert r["context"] == ["AIA:art:6:1", "AIA:anx:III:p1", "AIA:rct:9", "AIA:rct:3"]


def test_cascade_asks_gemini_only_in_the_grey_zone(fake, monkeypatch):
    monkeypatch.setenv("REFUSAL_DESIGN", "cascade")
    monkeypatch.setenv("REFUSAL_THRESHOLD", "0.6185")
    asked = []

    def gemini(system, user, s, schema=None, options=None):
        asked.append(s["model"])
        return {"text": gemini.reply, "tokens_in": 500, "tokens_out": 1, "stop_reason": "stop"}
    monkeypatch.setattr(A, "call_gemini", gemini)
    llm, seen = replies("Listed [AIA:art:6:1].", "Listed [AIA:art:6:1].")
    fake(score=0.70, llm=llm)                     # above GREY_HIGH: qwen answers, Gemini is not asked
    r = A.answer("q")
    assert not r["refused"] and r["sufficiency"] is None and asked == []
    gemini.reply = "NO"
    fake(score=0.64, llm=llm)                     # grey zone, NO: refused without qwen
    r = A.answer("q")
    assert r["refused"] and r["refusal_reason"] == "check_no" and asked == [A.CASCADE_MODEL] and len(seen) == 1
    assert r["tokens_in"] == 0                    # Gemini's tokens are not counted as qwen's
    gemini.reply = "PARTIAL"
    fake(score=0.64, llm=llm)                     # grey zone, PARTIAL: qwen answers
    r = A.answer("q")
    assert not r["refused"] and r["sufficiency"] == "PARTIAL" and len(seen) == 2 and r["timings_ms"]["check"] is not None
    fake(score=0.60)                              # below the floor: nobody is asked
    assert A.answer("q")["refusal_reason"] == "below_threshold" and len(asked) == 2


def test_gemini_calls_are_paced_and_counted(gemini, monkeypatch):
    monkeypatch.setattr(client, "MIN_INTERVAL_S", {"gemini m": 5})
    clock = iter([100.0, 100.0, 101.0, 106.0])   # (check, mark) for two calls: the second comes 1 s after the first
    monkeypatch.setattr(client.time, "monotonic", lambda: next(clock))
    before = client.CALLS["gemini m"]
    gemini["outcomes"] = [gemini["ok"], gemini["ok"]]
    assert A.call_gemini("s", "u", {"model": "m"})["pause_ms"] == 0
    assert A.call_gemini("s", "u", {"model": "m"})["pause_ms"] == 4000   # reported, so the latency can leave it out
    assert gemini["sleeps"] == [4.0] and client.CALLS["gemini m"] - before == 2


def test_gemini_503_is_retried(gemini):
    from google.genai import errors
    busy = errors.ServerError(503, {"error": {"code": 503, "status": "UNAVAILABLE", "message": "high demand"}})
    gemini["outcomes"] = [busy, gemini["ok"]]
    assert A.call_gemini("s", "u", {"model": "gemini-3.6-flash"})["text"] == "ok"
    assert gemini["sleeps"] == [20] and gemini["calls"] == 2


def test_gemini_503_on_every_try_raises_provider_busy(gemini):
    from google.genai import errors
    busy = errors.ServerError(503, {"error": {"code": 503, "status": "UNAVAILABLE", "message": "high demand"}})
    gemini["outcomes"] = [busy] * 4
    with pytest.raises(client.ProviderBusy, match="overloaded"):
        A.call_gemini("s", "u", {"model": "gemini-3.6-flash"})
    assert gemini["calls"] == 4 and gemini["sleeps"] == [20, 40, 60]


def unit_chunk(cid, words=10, unit_type="article", paragraph=None):
    reg, kind, num = cid.split(":")[:3]
    return {"chunk_id": cid, "article_key": f"{reg}:{kind}:{num}", "unit_type": unit_type, "paragraph": paragraph,
            "regulation": reg, "articles": [f"{reg}:{kind}:{num}"], "text": " ".join(["w"] * words)}


def unit_map(*chunks):
    grouped = {}
    for c in chunks:
        grouped.setdefault(A.unit_key(c), []).append(c)
    return {k: sorted(v, key=lambda c: A.doc_order(c["chunk_id"])) for k, v in grouped.items()}


def test_doc_order_compares_numbers():
    ids = ["AIA:art:99:10", "AIA:art:99:2", "AIA:art:99:1", "AIA:art:26:10:p2", "AIA:art:26:10:p1", "AIA:art:26:9"]
    assert sorted(ids, key=A.doc_order) == ["AIA:art:26:9", "AIA:art:26:10:p1", "AIA:art:26:10:p2", "AIA:art:99:1",
                                            "AIA:art:99:2", "AIA:art:99:10"]


def test_expand_units_article_recital_and_annex_section():
    art = [unit_chunk(f"AIA:art:99:{n}", paragraph=str(n)) for n in (10, 1, 3, 2)]
    rct = [unit_chunk("AIA:rct:12:p2", unit_type="recital"), unit_chunk("AIA:rct:12:p1", unit_type="recital")]
    anx = [unit_chunk("MDR:anx:I:s23", unit_type="annex", paragraph="s23"),
           unit_chunk("MDR:anx:I:s24:p1", unit_type="annex", paragraph="s24"),
           unit_chunk("MDR:anx:I:s24:p2", unit_type="annex", paragraph="s24")]
    units = unit_map(*art, *rct, *anx)
    hits = [Hit("AIA:art:99:3", 0.7, art[2]), Hit("MDR:anx:I:s24:p2", 0.6, anx[2]), Hit("AIA:rct:12:p2", 0.5, rct[0])]
    out = A.expand_units(hits, units)
    assert [h.chunk_id for h in out] == ["AIA:art:99:1", "AIA:art:99:2", "AIA:art:99:3", "AIA:art:99:10",   # whole article
                                         "MDR:anx:I:s24:p1", "MDR:anx:I:s24:p2",                          # its section only
                                         "AIA:rct:12:p1", "AIA:rct:12:p2"]                                # all recital parts
    assert {h.score for h in out[:4]} == {0.7}


def test_expand_units_caps(monkeypatch):
    # unit cap: 10 paragraphs of 200 words (270 tokens each); the cap of 1000 tokens keeps the hit and its 2 nearest
    # neighbours on each side would be 5 x 270 = 1350, so 3 chunks: the hit, the earlier and the later neighbour
    monkeypatch.setattr(A, "UNIT_CAP", 1000)
    art = [unit_chunk(f"GDPR:art:83:{n}", words=200, paragraph=str(n)) for n in range(1, 11)]
    out = A.expand_units([Hit("GDPR:art:83:5", 0.7, art[4])], unit_map(*art))
    assert [h.chunk_id for h in out] == ["GDPR:art:83:4", "GDPR:art:83:5", "GDPR:art:83:6"]
    # context cap: units are added in retrieval order and the first one that does not fit stops the list
    monkeypatch.setattr(A, "UNIT_CAP", 2500)
    monkeypatch.setattr(A, "CONTEXT_CAP", 700)
    small = [unit_chunk(f"AIA:art:{n}", words=200) for n in (1, 2, 3)]   # 270 tokens each
    out = A.expand_units([Hit(c["chunk_id"], 0.6, c) for c in small], unit_map(*small))
    assert [h.chunk_id for h in out] == ["AIA:art:1", "AIA:art:2"]


def test_expand_context_reaches_the_prompt_and_the_row(fake, monkeypatch):
    monkeypatch.setenv("CONTEXT_EXPAND", "unit")
    monkeypatch.setenv("LLM_PROVIDER", "gemini")
    monkeypatch.setenv("PROMPT_VERSION", "v4")
    art = [unit_chunk("AIA:art:6:1", paragraph="1"), unit_chunk("AIA:art:6:2", paragraph="2")]
    llm, seen = replies("High-risk if listed [AIA:art:6:2].")
    fake(score=0.9)
    monkeypatch.setitem(A.PROVIDERS, "gemini", llm)
    monkeypatch.setattr(A, "search", lambda question, s, k=None: ([Hit("AIA:art:6:1", 0.9, art[0])], {"e2e": 1.0}))
    monkeypatch.setattr(A, "units", lambda store: unit_map(*art))
    r = A.answer("q")
    assert r["context"] == ["AIA:art:6:1", "AIA:art:6:2"] and r["citations"] == ["AIA:art:6:2"]
    assert seen[0][0] == A.SYSTEM_V4 and "[AIA:art:6:2]" in seen[0][1]


def test_prompt_v4_and_expand_needs_gemini(monkeypatch):
    assert A.RULE5_V4 in A.SYSTEM_V4 and A.RULE5_V2 not in A.SYSTEM_V4
    assert A.SYSTEM_V4.replace(A.RULE5_V4, A.RULE5_V2) == A.SYSTEM_V2   # only rule 5 differs
    monkeypatch.setenv("CONTEXT_EXPAND", "unit")
    monkeypatch.setenv("LLM_PROVIDER", "ollama")
    with pytest.raises(SystemExit, match="num_ctx"):
        A.settings()


def test_expand_top_expands_only_the_first_hits(fake, monkeypatch):
    a = [unit_chunk("AIA:art:6:1", paragraph="1"), unit_chunk("AIA:art:6:2", paragraph="2")]
    b = [unit_chunk("AIA:art:9:1", paragraph="1"), unit_chunk("AIA:art:9:2", paragraph="2")]
    units = unit_map(*a, *b)
    hits = [Hit("AIA:art:6:1", 0.8, a[0]), Hit("AIA:art:9:2", 0.7, b[1])]
    assert [h.chunk_id for h in A.expand_units(hits, units, top=1)] == ["AIA:art:6:1", "AIA:art:6:2", "AIA:art:9:2"]
    assert [h.chunk_id for h in A.expand_units(hits, units)] == ["AIA:art:6:1", "AIA:art:6:2", "AIA:art:9:1",
                                                                 "AIA:art:9:2"]
    monkeypatch.setenv("CONTEXT_EXPAND", "unit")
    monkeypatch.setenv("CONTEXT_EXPAND_TOP", "1")
    monkeypatch.setenv("LLM_PROVIDER", "gemini")
    llm, _ = replies("Listed [AIA:art:6:2].")
    fake(score=0.9)
    monkeypatch.setitem(A.PROVIDERS, "gemini", llm)
    monkeypatch.setattr(A, "search", lambda question, s, k=None: (hits, {"e2e": 1.0}))
    monkeypatch.setattr(A, "units", lambda store: units)
    assert A.settings()["expand_top"] == 1
    assert A.answer("q")["context"] == ["AIA:art:6:1", "AIA:art:6:2", "AIA:art:9:2"]


def test_point_level_ids_resolve_to_their_context_chunk():
    ctx = {"MDR:art:7", "AIA:art:5:1", "AIA:art:5:1:p1"}
    text = "Misleading claims [MDR:art:7:a, MDR:art:7:b] and [AIA:art:5:1:a:ii]; not [AIA:art:9:a] or [MDR:art:7:p2]."
    assert A.parse_citations(text, ctx) == (["MDR:art:7", "AIA:art:5:1"], ["AIA:art:9:a", "MDR:art:7:p2"])
    assert A.parse_citations(text, ctx, resolve=False) == ([], ["MDR:art:7:a", "MDR:art:7:b", "AIA:art:5:1:a:ii",
                                                                "AIA:art:9:a", "MDR:art:7:p2"])
    assert A.resolve_point("MDR:anx:I:s24:p1", {"MDR:anx:I:s24"}) is None   # "p1" is a chunk part, not a point
