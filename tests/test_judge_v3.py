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
