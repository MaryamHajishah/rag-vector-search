"""eval/label_sheet.py: the sheet is blind, identical responses are one row, the split covers dev and does not move."""
import collections
import json

import label_sheet
import pytest
import respond

CHUNKS = {c: {"text": f"TEXT {c}"} for c in ("AIA:art:5:1", "AIA:art:6:1")}
QUESTIONS = [{"id": f"q{n}", "question": f"QUESTION {n}", "answerable": True, "type": "direct_fact", "reference_answer": "REF",
              "key_facts": [{"fact": "FACT", "unit": "AIA:art:5:1"}]} for n in range(1, 4)]


def row(qid, text, cited=("AIA:art:5:1",), invalid=(), refused=False):
    return {"id": qid, "question": f"QUESTION {qid[1:]}", "answer": text, "citations": list(cited), "invalid_citations": list(invalid),
            "refused": refused, "refusal_reason": "below_threshold" if refused else None, "context": ["AIA:art:6:1"],
            "provider": "gemini", "model": "gemini-3.1-flash-lite", "prompt": "v2", "k": 10, "expand": "unit", "mode": "article"}


RESPONSES = {"v1": [row("q1", "same"), row("q2", "one"), row("q3", "refusal", refused=True)],
             "B": [row("q1", "same"), row("q2", "two"), row("q3", "three")]}


def test_identical_responses_are_one_row_and_refusals_are_left_out():
    rows, key = label_sheet.sheet(QUESTIONS, RESPONSES, CHUNKS)
    assert sorted((r["id"], r["response"], key[r["row"]]) for r in rows) == [
        ("q1", "same", ["B", "v1"]), ("q2", "one", ["v1"]), ("q2", "two", ["B"]), ("q3", "three", ["B"])]


def test_the_same_text_with_an_id_outside_one_context_keeps_two_rows():
    responses = RESPONSES | {"v1": [row("q1", "same", (), ("AIA:art:5:1",)), *RESPONSES["v1"][1:]]}
    rows, _ = label_sheet.sheet(QUESTIONS, responses, CHUNKS)
    assert sum(r["response"] == "same" for r in rows) == 2


def test_the_sheet_does_not_name_the_setup():
    rows, _ = label_sheet.sheet(QUESTIONS, RESPONSES, CHUNKS)
    assert all(set(r) == {"row", "id", "question", "answerable", "type", "key_facts", "reference_answer", "unanswerable_reason",
                          "response", "cited", "invalid_ids"} for r in rows)
    text = json.dumps(rows).lower()
    assert not [w for w in ("gemini", "qwen", "ollama", "setup", "prompt", "expand", "context", "aia:art:6:1") if w in text]


def test_the_sheet_does_not_depend_on_the_order_of_the_setups():
    swapped = {name: RESPONSES[name][::-1] for name in ("B", "v1")}
    assert label_sheet.sheet(QUESTIONS, swapped, CHUNKS) == label_sheet.sheet(QUESTIONS, RESPONSES, CHUNKS)


def test_an_unfinished_setup_stops_the_script():
    with pytest.raises(SystemExit, match="exactly one response"):
        label_sheet.sheet(QUESTIONS, RESPONSES | {"B": RESPONSES["B"][:2]}, CHUNKS)


def test_the_split_of_the_dev_questions():
    _, questions, _ = respond.gold("dev")
    split = label_sheet.split_questions(questions)
    calibration, test = set(split["calibration"]), set(split["test"])
    assert (len(calibration), len(test)) == (30, 80) and not calibration & test
    assert calibration | test == {q["id"] for q in questions}
    assert sum(q["answerable"] for q in questions if q["id"] in calibration) == 20
    assert label_sheet.split_questions(questions[::-1]) == split   # stable, whatever the order of the file
    total = collections.Counter(q["type"] for q in questions)
    drawn = collections.Counter(q["type"] for q in questions if q["id"] in calibration)
    for t, n in total.items():   # each type within one question of its share
        share = 10 / 35 if t.startswith("unanswerable") else 20 / 75
        assert abs(drawn[t] - n * share) < 1


def test_the_saved_split_is_the_one_the_code_draws():
    saved = json.loads((label_sheet.LABELS / "dev_split.json").read_text())
    assert {s: saved[s] for s in ("calibration", "test")} == label_sheet.split_questions(respond.gold("dev")[1])
