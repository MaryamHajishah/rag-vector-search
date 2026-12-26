"""eval/judge_v3.py with fake replies: the derivation, unusable replies, resume, what the judge is told, the kappas."""
import json
import sys

import judge_v3 as J
import pytest

from rvs.llm import client, providers

CHUNKS = {u: {"text": f"TEXT {u}"} for u in ("AIA:art:5:1", "AIA:art:6:1", "AIA:art:7:1")}


def row(n: int = 1, answerable: bool = True, facts: int = 2) -> dict:
    return {"row": f"row-{n:03}", "id": f"q{n}", "question": f"QUESTION {n}", "answerable": answerable, "type": "direct_fact",
            "key_facts": [{"fact": f"FACT {i}", "unit": "AIA:art:5:1"} for i in range(1, facts + 1)] if answerable else [],
            "reference_answer": "REFERENCE", "unanswerable_reason": None if answerable else "NIS2 is not indexed.",
            "response": "Yes [AIA:art:5:1].", "cited": [{"id": u, "text": f"TEXT {u}"} for u in ("AIA:art:5:1", "AIA:art:6:1")],
            "invalid_ids": ["AIA:art:99:9"]}


def labels(facts=("covered", "covered"), support=("supported",), false=(), kind="answer") -> dict:
    return {"reason": "Because.", "response_type": kind, "key_facts": [{"id": f"K{n}", "status": s} for n, s in enumerate(facts, 1)],
            "false_statements": list(false), "statements": [{"quote": "A quote.", "support": s} for s in support]}


@pytest.fixture
def groq(monkeypatch):
    """Answers with the texts put in `texts` (the last one repeats) and keeps the parameters of every request."""
    texts, seen = [], []

    def send(model, system, user, params):
        seen.append(params)
        text = texts.pop(0) if len(texts) > 1 else texts[0]
        if isinstance(text, Exception):
            raise text
        return {"text": text, "tokens_in": 100, "tokens_out": 10, "stop_reason": "stop"}
    monkeypatch.setitem(providers.SEND, "groq", send)
    monkeypatch.setattr(client, "MIN_INTERVAL_S", {f"{J.PROVIDER} {J.MODEL}": 0})
    return texts, seen


@pytest.mark.parametrize("answerable, given, expected", [
    (True, labels(kind="refusal", facts=("missing", "missing"), support=()), ("refusal", None)),
    (False, labels(kind="refusal", facts=(), support=()), ("refusal", None)),
    (False, labels(facts=()), ("incorrect", None)),
    (True, labels(facts=("covered", "contradicted")), ("incorrect", None)),
    (True, labels(false=["No figure is set."]), ("incorrect", None)),
    (True, labels(), ("correct", "grounded")),
    (True, labels(facts=("covered", "missing")), ("partly_correct", "grounded")),
    (True, labels(facts=("missing", "missing"), support=()), ("partly_correct", "ungrounded")),
    (True, labels(support=("supported", "no_citation")), ("correct", "ungrounded")),
    (True, labels(support=("no_citation", "not_supported")), ("correct", "misgrounded")),
])
def test_the_labels_are_derived_in_code(answerable, given, expected):
    assert J.derive(answerable, given) == expected


NEEDED, EXTRA, PARTLY = {"mark": "needed"}, {"mark": "extra"}, {"mark": "partly", "core": "C"}


@pytest.mark.parametrize("facts, marks, core, expected", [
    (("covered", "missing"), (NEEDED, EXTRA), None, "correct"),              # a missing extra fact changes nothing
    (("missing", "covered"), (NEEDED, EXTRA), None, "partly_correct"),
    (("covered", "contradicted"), (NEEDED, EXTRA), None, "incorrect"),       # a false one does
    (("covered", "covered"), (NEEDED, PARTLY), None, "correct"),
    (("covered", "missing"), (NEEDED, PARTLY), "covered", "correct"),
    (("covered", "missing"), (NEEDED, PARTLY), "missing", "partly_correct"),
    (("covered", "contradicted"), (NEEDED, PARTLY), "covered", "incorrect")])
def test_the_label_of_protocol_v3_1(facts, marks, core, expected):
    given = labels(facts=facts, support=("not_supported",))
    if core:
        given["key_facts"][1]["core"] = core
    assert J.derive(True, given, list(marks)) == (expected, None if expected == "incorrect" else "misgrounded")
    strict = J.derive(True, given)[0]
    assert strict == expected or (strict, expected) == ("partly_correct", "correct")
    assert J.derive(False, labels(facts=()), []) == ("incorrect", None)


def test_a_missing_partly_fact_needs_a_label_for_its_core():
    with pytest.raises(ValueError, match="K2 is marked partly"):
        J.derive(True, labels(facts=("missing", "missing")), [NEEDED, PARTLY])
    with pytest.raises(ValueError):   # the marks of another question
        J.derive(True, labels(), [NEEDED])


@pytest.mark.parametrize("text", [
    "not JSON", "[]", json.dumps({"reason": "x"}),
    json.dumps(labels(facts=("covered",))),                                          # K2 is not named
    json.dumps(labels(facts=("covered", "covered", "covered"))),                     # K3 does not exist
    json.dumps(labels() | {"key_facts": [{"id": "K1", "status": "covered"}] * 2}),   # K1 twice
    json.dumps(labels(facts=("covered", "perhaps"))), json.dumps(labels() | {"extra": 1})])
def test_an_unusable_reply_is_not_accepted(text):
    assert J.parse(text, ["K1", "K2"]) is None


def test_a_missing_key_fact_is_asked_once_more_with_the_second_seed(groq):
    texts, seen = groq
    texts += [json.dumps(labels(facts=("covered",))), json.dumps(labels())]
    out = J.judge_one(row(), "SYSTEM", "USER", "high")
    assert (out["status"], out["correctness"], out["groundedness"]) == ("valid", "correct", "grounded")
    assert [p["seed"] for p in seen] == [J.SEED, J.SECOND_SEED]
    assert all(p["temperature"] == 0 and p["reasoning_effort"] == "high" for p in seen)


def test_two_unusable_replies_are_stored_as_invalid(groq):
    texts, seen = groq
    texts += [RuntimeError("groq: HTTP 400: json_validate_failed"), "cut off {"]
    out = J.judge_one(row(), "SYSTEM", "USER", "high")
    assert out["status"] == "invalid" and "correctness" not in out and len(seen) == 2


def test_any_other_error_stops_the_run(groq):
    groq[0].append(RuntimeError("groq: HTTP 413: Request too large"))
    with pytest.raises(RuntimeError, match="413"):
        J.judge_one(row(), "SYSTEM", "USER", "high")


def test_the_run_continues_after_the_saved_rows(groq, tmp_path):
    texts, seen = groq
    rows, out = [row(1), row(2)], tmp_path / "out.jsonl"
    users = {r["row"]: J.message(r, CHUNKS) for r in rows}
    texts += [json.dumps(labels()), client.DailyQuota("quota")]
    with pytest.raises(client.DailyQuota):
        J.judge(rows, users, "SYSTEM", "high", out)
    assert len(J.read(out)) == 1
    texts[:] = [json.dumps(labels())]
    first = J.judge(rows, users, "SYSTEM", "high", out)
    assert len(seen) == 3 and set(first) == {"row-001", "row-002"}
    before = out.read_bytes()
    assert J.judge(rows, users, "SYSTEM", "high", out) == first and len(seen) == 3 and out.read_bytes() == before
    with pytest.raises(SystemExit, match="another request"):
        J.judge(rows, users, "OTHER PROMPT", "high", out)


def test_what_the_judge_is_told():
    text = J.message(row(), CHUNKS)
    assert text.startswith("Question: QUESTION 1\n\nThe acts answer this question: yes\n\nKey facts:\nK1: FACT 1\nK2: FACT 2")
    assert text.count("TEXT AIA:art:5:1") == 1 and "[AIA:art:6:1] TEXT AIA:art:6:1" in text   # a gold unit is shown once
    assert "[AIA:art:99:9] NOT IN THE CONTEXT" in text and text.endswith("Response:\nYes [AIA:art:5:1].")
    assert "REFERENCE" not in text and "row-001" not in text
    assert "The acts answer this question: no, because NIS2 is not indexed." in J.message(row(answerable=False), CHUNKS)


def test_the_kappas_leave_out_invalid_replies_and_answers_one_side_calls_wrong():
    rows = [row(n) for n in range(1, 6)]
    given = [labels(), labels(facts=("covered", "missing")), labels(false=["x"]), labels(), labels()]
    reference = {r["row"]: g for r, g in zip(rows, given)}
    judged = {i: {"status": "valid"} | dict(zip(("correctness", "groundedness"), J.derive(True, g))) for i, g in reference.items()}
    judged["row-004"] = {"status": "valid", "correctness": "incorrect", "groundedness": None}
    judged["row-005"] = {"status": "invalid"}
    result = J.agreement(rows, judged, reference)
    c, g = result["correctness"], result["groundedness"]
    assert (c["items"], c["agreement"]["k"]) == (4, 3)
    assert c["kappa"] == pytest.approx((3 / 4 - 5 / 16) / (1 - 5 / 16))   # reference 2, 1, 1; judge 1, 1, 2
    assert (g["items"], g["kappa"]) == (2, None)                          # both grounded: kappa is undefined


def verdict(correctness: str, groundedness: str | None = None, support=("supported",)) -> dict:
    return {"status": "valid", "correctness": correctness, "groundedness": groundedness,
            "statements": [{"quote": "A quote.", "support": s} for s in support]}


def test_the_response_type_kappa_counts_refusals_against_answers():
    rows = [row(n) for n in range(1, 6)]
    refusal = labels(kind="refusal", facts=("missing", "missing"), support=())
    reference = {r["row"]: g for r, g in zip(rows, [refusal, refusal, labels(), labels(), labels()])}
    judged = {r["row"]: v for r, v in zip(rows, [verdict("refusal"), verdict("incorrect"), verdict("correct", "grounded"),
                                                 verdict("refusal"), {"status": "invalid"}])}
    k = J.type_agreement(rows, judged, reference)
    assert (k["table"], k["items"], k["kappa"]) == ([1, 1, 1, 1], 4, 0.0)   # refusal-refusal, refusal-answer, ...


def test_the_figures_per_setup(capsys):
    """Six questions. B has a row for 1 to 4 and is refused by code on 5 and 6; v1 has a row for 1 and an invalid reply on 5."""
    questions = [{"id": f"q{n}", "answerable": n < 5} for n in range(1, 7)]
    rows = [row(n) for n in range(1, 5)] + [row(1) | {"row": "row-005"}, row(5, answerable=False) | {"row": "row-006"}]
    key = {f"row-{n:03}": ["B"] for n in range(1, 5)} | {"row-005": ["v1"], "row-006": ["v1"]}
    reference = {f"row-{n:03}": labels() for n in range(1, 6)} | {"row-006": labels(facts=())}
    judged = {"row-001": verdict("correct", "grounded"), "row-002": verdict("partly_correct", "misgrounded", ("not_supported",)),
              "row-003": verdict("incorrect"), "row-004": verdict("refusal", support=()), "row-005": verdict("correct", "grounded"),
              "row-006": {"status": "invalid"}}
    out = J.print_per_setup(questions, rows, key, judged, reference)
    names = ("Hallucination rate", "Correct refusal rate", "Wrong refusal rate", "Fully correct rate", "Grounded rate")

    def counts(name: str, side: str) -> list[tuple[int, int]]:
        return [(out[f"{name} {m}, {side}"]["k"], out[f"{name} {m}, {side}"]["n"]) for m in names]
    assert counts("B", "judge") == [(2, 3), (2, 2), (1, 4), (1, 4), (1, 2)]
    assert counts("B", "reference") == [(0, 4), (2, 2), (0, 4), (4, 4), (4, 4)]
    # the reference's correctness with the judge's statements: q3 is grounded, q4 without a statement is ungrounded
    assert counts("B", "mixed") == [(1, 4), (2, 2), (0, 4), (4, 4), (2, 4)]
    assert counts("v1", "judge") == [(0, 1), (1, 1), (3, 4), (1, 4), (1, 1)]   # q5 is left out
    assert counts("v1", "mixed") == counts("v1", "reference") == [(1, 2), (1, 2), (3, 4), (1, 4), (1, 1)]   # q5 is incorrect
    assert (out["B invalid replies"]["k"], out["v1 invalid replies"]["k"], out["v1 invalid replies"]["n"]) == (0, 1, 2)
    grounded = out["B kappa groundedness"]   # the reference calls both grounded, so kappa is 0 whatever the judge says
    assert (grounded["kappa"], grounded["table"]) == (0.0, [1, 0, 1, 0, 0, 0, 0, 0, 0])
    assert out["v1 kappa groundedness"]["kappa"] is None
    printed = capsys.readouterr().out
    assert "B groundedness: kappa 0.000 (2 items)" in printed and "v1 groundedness: kappa n/a (1 items)" in printed
    assert "setup v1, 6 questions | invalid replies 0.500 (1/2)" in printed


def test_an_invalid_reply_is_misgrounded_in_the_second_set_only():
    questions, rows = [{"id": f"q{n}", "answerable": True} for n in range(1, 5)], [row(n) for n in range(1, 5)]
    reference = {"row-001": labels(), "row-002": labels(facts=("covered", "missing")), "row-003": labels(false=["x"]),
                 "row-004": labels(kind="refusal", support=())}
    judged = {r["row"]: {"status": "invalid"} for r in rows}
    out, invalid = J.setup_outcomes("B", questions, rows, {r["row"]: ["B"] for r in rows}, judged, reference)
    assert (invalid, out["judge"]) == (4, [])
    assert [(o["correctness"], o["groundedness"]) for o in out["reference"]] == [
        ("correct", "grounded"), ("partly_correct", "grounded"), ("incorrect", None), ("refusal", None)]
    assert [(o["correctness"], o["groundedness"]) for o in out["mixed"]] == [
        ("correct", "misgrounded"), ("partly_correct", "misgrounded"), ("incorrect", None), ("refusal", None)]


def test_the_judge_does_not_see_the_marks():
    marked = row() | {"key_facts": [f | {"mark": "partly", "core": "CORE"} for f in row()["key_facts"]]}
    assert J.message(marked, CHUNKS) == J.message(row(), CHUNKS)   # so the saved replies fit both datasets


def test_the_validation_of_the_judge_stays_on_v3_0(monkeypatch, capsys):
    monkeypatch.setattr(J, "run", lambda args: pytest.fail("the run started"))
    monkeypatch.setattr(sys, "argv", ["judge_v3.py", "--test", "--dataset", "v3.1"])
    with pytest.raises(SystemExit):
        J.main()
    assert "record 0029" in capsys.readouterr().err


def test_two_rows_of_one_setup_for_one_question_stop_the_script():
    rows = [row(1), row(1) | {"row": "row-002"}]
    with pytest.raises(SystemExit, match="do not fit"):
        J.setup_outcomes("B", [{"id": "q1", "answerable": True}], rows, {"row-001": ["B"], "row-002": ["B"]}, {}, {})


def test_validation_and_final_files_need_their_option(tmp_path):
    for split, message in (("validation", "only as a look"), ("final", "sealed")):
        path = tmp_path / f"{split}.jsonl"
        path.write_text(json.dumps({"id": "x1", "split": split, "question": "SECRET"}) + "\n")
        with pytest.raises(SystemExit, match=message):
            J.response_rows(path, CHUNKS, None, False)


def test_an_error_on_a_file_that_is_not_dev_is_printed_without_its_message(monkeypatch):
    def broken(args):
        raise RuntimeError("groq: HTTP 400: SECRET")
    monkeypatch.setattr(J, "run", broken)
    monkeypatch.setattr(sys, "argv", ["judge_v3.py", "--responses", "x.jsonl", "--look", "1"])
    with pytest.raises(SystemExit) as e:
        J.main()
    assert "SECRET" not in str(e.value) and "HTTP 400" in str(e.value)
