"""eval/core_labels.py on made-up rows: which key facts get a row, that the sheet is blind, and that no label may be missing."""
import json

import core_labels as C
import pytest
from judge_v3 import derive

MARKED = [{"fact": "F1, by letter", "unit": "AIA:art:5:1", "mark": "partly", "core": "F1"},
          {"fact": "F2", "unit": "AIA:art:5:1", "mark": "needed"}, {"fact": "F3", "unit": "AIA:art:5:1", "mark": "extra"}]
QUESTIONS = [{"id": f"q{n}", "answerable": True, "key_facts": MARKED} for n in range(1, 5)]
STATUS = {"row-1": ("missing", "covered", "missing"),        # partly correct, partly fact missing: the only kind with a row
          "row-2": ("covered", "missing", "missing"),        # the partly fact is covered
          "row-3": ("missing", "contradicted", "covered"),   # incorrect
          "row-4": ("missing", "missing", "missing"),        # a refusal in words
          "row-5": ("missing", "missing", "covered")}
IDS = {"row-1": "q1", "row-2": "q2", "row-3": "q3", "row-4": "q4", "row-5": "q1"}
SHEET = {row: {"row": row, "id": i, "question": f"QUESTION {i}", "answerable": True, "response": f"TEXT {row}",
               "key_facts": [{"fact": f["fact"], "unit": f["unit"]} for f in MARKED]} for row, i in IDS.items()}
REFERENCE = {row: {"row": row, "id": IDS[row], "response_type": "refusal" if row == "row-4" else "answer", "false_statements": [],
                   "key_facts": [{"id": f"K{n}", "status": s} for n, s in enumerate(status, 1)],
                   "statements": [{"quote": "Q", "support": "supported"}]} for row, status in STATUS.items()}


def rows():
    return C.core_rows(QUESTIONS, SHEET, REFERENCE)


def cores(**change):
    return [{"row": r["row"], "core": "covered", "reason": "R"} | change for r in rows()]


def test_only_missing_partly_facts_of_partly_correct_answers_get_a_row():
    assert sorted(r["row"] for r in rows()) == ["row-1-K1", "row-5-K1"]
    assert next(r for r in rows() if r["row"] == "row-1-K1") == {
        "row": "row-1-K1", "question": "QUESTION q1", "core": "F1", "response": "TEXT row-1"}   # no setup and no other label
    assert rows() == C.core_rows(QUESTIONS[::-1], SHEET, dict(reversed(REFERENCE.items())))     # the same file every time


def test_labels_for_other_key_facts_stop():
    other = [q | {"key_facts": [f | {"fact": f["fact"] + "!"} for f in MARKED]} for q in QUESTIONS]
    with pytest.raises(SystemExit, match="other key facts"):
        C.core_rows(other, SHEET, REFERENCE)


def test_the_core_labels_decide_the_label_of_v3_1():
    merged = C.with_cores(REFERENCE, rows(), cores())
    label = {row: derive(True, merged[row], MARKED)[0] for row in merged}
    assert label == {"row-1": "correct", "row-2": "partly_correct", "row-3": "incorrect", "row-4": "refusal", "row-5": "partly_correct"}
    assert derive(True, C.with_cores(REFERENCE, rows(), cores(core="missing"))["row-1"], MARKED)[0] == "partly_correct"
    assert "core" not in json.dumps(REFERENCE)   # the labels of v3.0 are not changed


@pytest.mark.parametrize("given, message", [
    ([], "2 of 2 cores have no label"), (cores()[:1], "1 of 2 cores have no label"), (cores() + cores()[:1], "repeated"),
    (cores() + [{"row": "row-2-K1", "core": "covered"}], "not in the sheet"), (cores(core="perhaps"), "not one of")])
def test_a_missing_or_wrong_core_label_stops(given, message):
    with pytest.raises(SystemExit, match=message):
        C.with_cores(REFERENCE, rows(), given)


def test_the_script_writes_the_sheet_and_prints_counts(tmp_path, monkeypatch, capsys):
    for name, given in (("dev_sheet", SHEET), ("dev_reference", REFERENCE)):
        (tmp_path / f"{name}.jsonl").write_text("".join(json.dumps(r) + "\n" for r in given.values()))
    monkeypatch.setattr(C, "LABELS", tmp_path)
    monkeypatch.setattr(C, "SHEET", tmp_path / "dev_core_sheet.jsonl")
    monkeypatch.setattr(C, "gold", lambda split, version: (None, QUESTIONS, version))
    C.main()
    assert C.read(C.SHEET) == rows()
    assert capsys.readouterr().out == "dev_core_sheet.jsonl: 2 cores to label, in 2 responses, dataset v3.1\n"
