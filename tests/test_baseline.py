"""eval/baseline.py on made-up rows: the join, the refusal causes, each denominator, a missing response, the failure sheet."""
import copy

import baseline as B
import pytest

G1, G2, R1 = "AIA:art:5:1", "AIA:art:5:2", "AIA:rct:9"


def question(qid, answerable=True, by="claude-code", date="2026-11-28"):
    return {"id": qid, "question": f"QUESTION {qid}", "answerable": answerable, "type": "direct_fact" if answerable else
            "unanswerable_near_miss", "gold_units": [G1] if answerable else [], "acceptable_units": [],
            "key_facts": [{"fact": "F1", "unit": G1}, {"fact": "F2", "unit": G1}] if answerable else [],
            "source": {"drafted_by": by, "verified_by": "claude", "date": date}}


def response(qid, reason=None):
    return {"id": qid, "question": f"QUESTION {qid}", "answer": f"TEXT {qid}", "citations": [G1], "invalid_citations": [],
            "refused": reason is not None, "refusal_reason": reason, "k": 10, "threshold": "0.6", "top_score": 0.7,
            "timings_ms": {"total": 100.0, "pause": 40.0}}


def label(qid, statuses=("covered", "covered"), support="supported", kind="answer", false=()):
    return {"id": qid, "reason": f"REASON {qid}", "response_type": kind, "false_statements": list(false),
            "key_facts": [{"id": f"K{n}", "status": s} for n, s in enumerate(statuses, 1)],
            "statements": [{"quote": "Q", "support": support}]}


# answerable: correct, partly correct and misgrounded, incorrect, one refusal of each cause; unanswerable: refused, answered
QUESTIONS = [question(f"a{n}") for n in range(1, 7)] + [question("u1", False), question("u2", False)]
RESPONSES = [response("a1"), response("a2"), response("a3"), response("a4", "below_threshold"), response("a5", "llm_not_covered"),
             response("a6"), response("u1", "below_threshold"), response("u2")]
LABELS = {"row-1": label("a1"), "row-2": label("a2", ("covered", "missing"), "not_supported"),
          "row-3": label("a3", ("covered", "contradicted")), "row-6": label("a6", ("missing", "missing"), kind="refusal"),
          "row-8": label("u2", ())}
SHEET = {row: {"id": r["id"], "response": f"TEXT {r['id']}"} for row, r in LABELS.items()}
KEY = {row: ["B"] for row in LABELS}


def joined(responses=RESPONSES, key=KEY, sheet=SHEET, labels=LABELS):
    return B.join("B", QUESTIONS, responses, key, sheet, labels)


def test_the_join_gives_every_question_one_outcome():
    out = joined()
    assert {i: (o["correctness"], o["groundedness"], o["refusal_cause"]) for i, o in out.items()} == {
        "a1": ("correct", "grounded", None), "a2": ("partly_correct", "misgrounded", None), "a3": ("incorrect", None, None),
        "a4": ("refusal", None, "below_floor"), "a5": ("refusal", None, "not_covered"), "a6": ("refusal", None, "in_words"),
        "u1": ("refusal", None, "below_floor"), "u2": ("incorrect", None, None)}
    assert (out["a2"]["key_facts_covered"], out["a2"]["key_facts"], out["a4"]["key_facts_covered"]) == (1, 2, 0)
    assert out["a1"]["latency_ms"] == 60.0   # the spacing pause is left out


def test_a_missing_or_repeated_response_stops():
    for responses in (RESPONSES[1:], RESPONSES + RESPONSES[:1]):
        with pytest.raises(SystemExit, match="exactly one response"):
            joined(responses)


def test_labels_that_do_not_fit_the_responses_stop():
    with pytest.raises(SystemExit, match="but sheet row None"):   # an answer without a label
        joined(key={k: v for k, v in KEY.items() if k != "row-1"})
    refused = [response("a1", "llm_not_covered"), *RESPONSES[1:]]
    with pytest.raises(SystemExit, match="refused by code True"):   # a label for a refusal by code
        joined(refused)
    with pytest.raises(SystemExit, match="labels another response"):
        joined(sheet=SHEET | {"row-1": {"id": "a1", "response": "OTHER"}})
    with pytest.raises(SystemExit, match="two sheet rows"):
        joined(key=KEY | {"row-9": ["B"]}, sheet=SHEET | {"row-9": SHEET["row-1"]})


def test_the_denominator_of_each_gate_metric():
    counts = B.gate_counts(list(joined().values()))
    assert counts == {"Hallucination rate": (3, 4),     # a2, a3, u2 of the four answers; a refusal in words is none
                      "Correct refusal rate": (1, 2), "Wrong refusal rate": (3, 6),
                      "Fully correct rate": (1, 6),     # refusals stay in the denominator
                      "Grounded rate": (1, 2)}          # a1 of the correct and partly correct answers
    assert B.gates([joined()["a4"]])["Grounded rate"]["passed"] is None


def test_paired_tests_use_the_questions_of_the_protocol():
    first = joined()
    second = copy.deepcopy(first)
    second["a1"] |= {"correctness": "incorrect", "groundedness": None}
    tests = B.paired_tests(first, second)
    assert {m: (t["n"], t["only_first"], t["only_second"]) for m, t in tests.items()} == {
        "Hallucination rate": (8, 0, 1), "Correct refusal rate": (2, 0, 0), "Wrong refusal rate": (6, 0, 0),
        "Fully correct rate": (6, 1, 0), "Grounded rate": (1, 0, 0)}   # only a2 is graded in both


def test_diagnostics_follow_the_k_of_the_setup_and_skip_what_does_not_count():
    q, row = question("a1"), response("a1")
    answer, results = {"response_type": "answer"}, [["x"]] * 5 + [[G1]]   # the gold unit is at rank 6
    d = B.diagnose(q, row, answer, results, lambda c: c)
    assert (d["context_recall"], d["recall_at_5"], d["mrr"], d["citation_precision"]) == (1, 0, pytest.approx(1 / 6), 1)
    assert B.diagnose(q, row | {"k": 5}, answer, results, lambda c: c)["context_recall"] == 0
    assert B.diagnose(q, row, {"response_type": "refusal"}, results, lambda c: c)["citation_precision"] is None
    assert set(B.diagnose(question("u1", False), row, answer, results, lambda c: c).values()) == {None}


def test_the_rebuilt_context_below_the_floor_is_not_expanded():
    ranked, results = [G1, R1], [[G1, G2], [R1]]
    assert B.rebuilt_context(response("a1"), ranked, results) == [G1, G2, R1]
    assert B.rebuilt_context(response("a1", "below_threshold"), ranked, results) == [G1, R1]
    assert B.rebuilt_context(response("a1") | {"k": 1}, ranked, results) == [G1, G2]


def test_the_failure_sheet_has_the_failures_and_where_their_units_were():
    out = joined()
    assert [i for i, o in out.items() if B.failed(o)] == ["a2", "a3", "a4", "a5", "a6", "u2"]
    q = question("a2") | {"gold_units": [G1, G2, "MDR:art:1"], "acceptable_units": [{"unit": R1, "instead_of": G2}]}
    f = B.failure(q, response("a2"), out["a2"], LABELS["row-2"], [R1, G1], [[R1], [G1]], lambda c: c.rsplit(":", 1)[0])
    places = [(u["unit"], u["rank"], u["in_context"], u["cut_by_cap"]) for u in f["units"]]
    assert places == [(G1, 2, True, False), (G2, 2, False, True), ("MDR:art:1", None, False, False)]
    assert [(r["unit"], r["rank"], r["in_context"]) for r in f["units"][1]["replacements"]] == [(R1, 1, True)]
    assert [k["status"] for k in f["key_facts"]] == ["covered", "missing"] and f["reference_reason"] == "REASON a2"
    refused = B.failure(question("a4"), response("a4", "below_threshold"), out["a4"], None, [G1], [[G1]], lambda c: c)
    assert refused["refusal_cause"] == "below_floor" and refused["key_facts"][0]["status"].startswith("not labelled")


def test_authors_and_counts():
    assert [B.author(question("x", by=b, date=d)) for b, d in (("claude", "2026-12-10"), ("claude", "2026-12-19"),
                                                            ("qwen/qwen3.8-27b", "2026-12-19"))] == [
        "older questions", "Claude, new", "Qwen drafts"]
    table = B.breakdown(list(joined().values()), "type")
    assert table["direct_fact"] == {"answerable: correct, grounded": 1, "answerable: incorrect": 1,
                                    "answerable: partly_correct, misgrounded": 1, "answerable: refusal": 3}


def marked_outcomes(core="covered"):
    """The questions with F1 needed and F2 partly needed; a2 misses F2, so its core has a label."""
    marks = ({"mark": "needed"}, {"mark": "partly", "core": "C2"})
    questions = [q | {"key_facts": [f | m for f, m in zip(q["key_facts"], marks)]} for q in QUESTIONS]
    labels = copy.deepcopy(LABELS)
    labels["row-2"]["key_facts"][1]["core"] = core
    return B.join("B", questions, RESPONSES, KEY, SHEET, labels, marked=True)


def test_v3_1_has_the_needed_and_the_strict_rate():
    old, new = B.gates(list(joined().values())), B.gates(list(marked_outcomes().values()))
    assert (new["Fully correct rate"]["k"], new[B.STRICT]["k"], new[B.STRICT]["n"]) == (2, 1, 6)
    assert new[B.STRICT]["text"] == old["Fully correct rate"]["text"] and "passed" not in new[B.STRICT]
    assert B.STRICT not in old and B.STRICT not in B.paired_tests(joined(), joined())
    assert all(new[m] == old[m] for m in old if m != "Fully correct rate")   # the marks change nothing else
    assert B.gates(list(marked_outcomes("missing").values()))["Fully correct rate"]["k"] == 1


def test_v3_1_tests_both_rates():
    first, second = marked_outcomes(), marked_outcomes("missing")
    tests = B.paired_tests(first, second)
    assert {m: (tests[m]["n"], tests[m]["only_first"]) for m in ("Fully correct rate", B.STRICT)} == {
        "Fully correct rate": (6, 1), B.STRICT: (6, 0)}


def test_a_core_without_a_label_stops_the_join():
    with pytest.raises(ValueError, match="no label for its core"):
        marked_outcomes(core=None)


def test_the_failure_sheet_shows_the_label_of_a_core():
    labels = label("a2", ("covered", "missing"))
    labels["key_facts"][1]["core"] = "missing"
    q = question("a2")
    q["key_facts"][1] |= {"mark": "partly", "core": "C2"}
    f = B.failure(q, response("a2"), marked_outcomes("missing")["a2"], labels, [G1], [[G1]], lambda c: c)
    assert [(k.get("core"), k["status"], k.get("core_status")) for k in f["key_facts"]] == [
        (None, "covered", None), ("C2", "missing", "missing")]
