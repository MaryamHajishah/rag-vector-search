"""Schema v3: the validator, the loader's guard for sealed questions, and v2 files converted on the fly."""
import copy
import json
from pathlib import Path

import pytest

from rvs.eval import schema as S

EVAL = Path(__file__).parents[1] / "eval"
SOURCE = {"drafted_by": "a", "verified_by": "b", "date": "2026-12-12"}
PRIMARY = {"by": "a", "date": "2026-12-12", "answerable": True, "units": ["AIA:art:25:1"]}
# The two examples of docs/ANNOTATION.md, with the fields the guide leaves out.
ANSWERABLE = {
    "id": "q45", "split": "dev", "question": "Are we now treated as its provider?", "answerable": True,
    "type": "condition_or_exception", "regulations": ["AIA"], "gold_units": ["AIA:art:25:1"],
    "acceptable_units": [{"unit": "AIA:rct:84", "instead_of": "AIA:art:25:1"}],
    "key_facts": [{"fact": "Whoever puts its name on it is the provider.", "unit": "AIA:art:25:1"},
                  {"fact": "A contract may allocate the obligations differently.", "unit": "AIA:art:25:1"}],
    "reference_answer": "Yes.", "no_fixed_value": False, "source": SOURCE, "annotations": {"primary": PRIMARY}}
UNANSWERABLE = {
    "id": "r02", "split": "dev", "question": "How soon must an entity send an early warning?", "answerable": False,
    "type": "unanswerable_act_not_indexed", "regulations": ["GDPR"], "gold_units": [], "acceptable_units": [],
    "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": False, "source": SOURCE,
    "annotations": {"primary": PRIMARY | {"answerable": False, "units": []}},
    "unanswerable_reason": "Another directive.", "grep_check": [{"pattern": "2022/2555", "hits": 0}]}
V2 = {"id": "q01", "split": "dev", "question": "Q?", "expected_articles": ["GDPR:art:45", "AIA:art:5", "GDPR:art:46"],
      "verified": True, "category": "multi_article"}


def changed(q: dict, **fields) -> dict:
    return copy.deepcopy(q) | fields


def write(path: Path, *rows: dict) -> Path:
    path.write_text("".join(json.dumps(r) + "\n" for r in rows))
    return path


def test_valid_questions():
    assert S.problems(ANSWERABLE) == [] and S.problems(UNANSWERABLE) == []
    assert S.problems(ANSWERABLE, {"AIA:art:25:1", "AIA:rct:84"}) == []
    both = {"primary": PRIMARY, "secondary": PRIMARY, "adjudicated": PRIMARY | {"reason": "r"}}
    assert S.problems(changed(ANSWERABLE, annotations=both)) == []


@pytest.mark.parametrize("q, text", [
    ({k: v for k, v in ANSWERABLE.items() if k != "gold_units"}, "missing field gold_units"),
    (changed(ANSWERABLE, expected_articles=[]), "unknown field expected_articles"),
    (changed(ANSWERABLE, answerable="yes"), "answerable is not bool"),
    (changed(ANSWERABLE, split="test"), "split 'test'"),
    (changed(ANSWERABLE, type="unanswerable_near_miss"), "does not fit answerable True"),
    (changed(ANSWERABLE, regulations=["GDPR"]), "are not the acts of the gold units"),
    (changed(ANSWERABLE, gold_units=["AIA:art:25:1", "AIA:art:26:1"]), "not exactly the units of key_facts"),
    (changed(ANSWERABLE, acceptable_units=[{"unit": "AIA:rct:84", "instead_of": "AIA:art:1"}]), "instead_of"),
    (changed(ANSWERABLE, acceptable_units=[{"unit": "AIA:art:25:1", "instead_of": "AIA:art:25:1"}]), "both gold and acceptable"),
    (changed(ANSWERABLE, key_facts=[{"fact": "", "unit": "AIA:art:25:1"}]), "each key fact needs"),
    (changed(ANSWERABLE, type="cross_regulation"), "two or more acts"),
    (changed(ANSWERABLE, type="no_fixed_value"), "no_fixed_value is true for"),
    (changed(ANSWERABLE, no_fixed_value=True), "no_fixed_value is true for"),
    (changed(ANSWERABLE, reference_answer="NOT_COVERED"), "reference_answer is missing"),
    (changed(ANSWERABLE, source={"drafted_by": "a"}), "source needs"),
    (changed(ANSWERABLE, annotations={}), "annotations.primary is missing"),
    (changed(ANSWERABLE, annotations={"primary": PRIMARY, "adjudicated": PRIMARY}), "annotations.adjudicated needs"),
    (changed(UNANSWERABLE, gold_units=["GDPR:art:33:1"]), "has no units"),
    (changed(UNANSWERABLE, reference_answer="No."), "must be NOT_COVERED"),
    (changed(UNANSWERABLE, grep_check=[]), "at least one search"),
    ({k: v for k, v in UNANSWERABLE.items() if k != "unanswerable_reason"}, "missing field unanswerable_reason")])
def test_each_rule_is_checked(q, text):
    assert any(text in p for p in S.problems(q)), S.problems(q)


def with_marks(*marks: dict) -> dict:
    return changed(ANSWERABLE, key_facts=[f | m for f, m in zip(ANSWERABLE["key_facts"], marks)])


def test_marks_are_optional_and_checked_when_there():
    core = {"mark": "partly", "core": "Whoever puts its name on it."}
    for marks in (({"mark": "needed"}, {"mark": "extra"}), (core, {"mark": "extra"})):
        assert S.problems(with_marks(*marks)) == []
    for marks, text in ((({"mark": "needed"}, {}), "key fact 2 has no mark"),
                        (({"mark": "vital"}, {"mark": "needed"}), "key fact 1 has no mark of"),
                        (({"mark": "partly"}, {"mark": "needed"}), "key fact 1: core goes with"),
                        (({"mark": "needed"}, {"mark": "extra", "core": "x"}), "key fact 2: core goes with"),
                        (({"mark": "needed"}, {"mark": "partly", "core": ""}), "may have mark and core"),
                        (({"mark": "extra"}, {"mark": "extra"}), "no key fact is needed")):
        assert any(text in p for p in S.problems(with_marks(*marks))), text


def test_units_must_exist_in_the_corpus():
    assert "not chunk ids: ['AIA:rct:84']" in S.problems(ANSWERABLE, {"AIA:art:25:1"})[0]
    assert "not chunk ids" in S.problems(changed(ANSWERABLE, acceptable_units=[
        {"unit": "AI Act 84", "instead_of": "AIA:art:25:1"}]))[0]


def test_loader_v3(tmp_path):
    qs = S.load_questions(write(tmp_path / "dev.jsonl", ANSWERABLE, UNANSWERABLE))
    assert [(q["id"], q["schema"]) for q in qs] == [("q45", "v3"), ("r02", "v3")]
    for rows, text in (((ANSWERABLE, ANSWERABLE), "q45: id used 2 times"),
                       ((ANSWERABLE, changed(UNANSWERABLE, split="validation")), "more than one split"),
                       ((ANSWERABLE, V2), "v2 and v3 in one file"), ((), "has no questions")):
        with pytest.raises(SystemExit, match=text):
            S.load_questions(write(tmp_path / "bad.jsonl", *rows))
    with pytest.raises(SystemExit, match="scores schema v2"):
        S.load_questions(tmp_path / "dev.jsonl", schema="v2")


def test_error_messages_never_show_the_question(tmp_path):
    with pytest.raises(SystemExit) as e:
        S.load_questions(write(tmp_path / "v.jsonl", changed(ANSWERABLE, split="validation", type="x", question="SECRET TEXT")))
    assert "q45" in str(e.value) and "SECRET" not in str(e.value)


@pytest.mark.parametrize("row", [changed(ANSWERABLE, split="final"), V2 | {"split": "final"}])
def test_loader_refuses_sealed_questions(row, tmp_path):
    path = write(tmp_path / "final.jsonl", row)
    with pytest.raises(SystemExit, match="sealed"):
        S.load_questions(path)
    assert len(S.load_questions(path, final_exam=True)) == 1


def test_v2_rows_are_converted_and_flagged(tmp_path):
    none = V2 | {"id": "q02", "expected_articles": []}
    fixed = V2 | {"id": "q03", "answer_type": "no_fixed_value"}
    a, b, c = S.load_questions(write(tmp_path / "v2.jsonl", V2, none, fixed))
    assert a["schema"] == "v2" and a["gold_units"] == [] and a["key_facts"] == [] and a["type"] is None
    assert a["answerable"] and a["regulations"] == ["GDPR", "AIA"] and not a["no_fixed_value"]
    assert not b["answerable"] and c["no_fixed_value"]
    assert {k: a[k] for k in V2} == V2   # every v2 field stays as it was


@pytest.mark.parametrize("name, n", [("questions.jsonl", 40), ("questions_v2.jsonl", 100),
                                     ("questions_refusal_dev.jsonl", 15), ("ci_questions.jsonl", 23)])
def test_existing_files_still_load(name, n):
    qs = S.load_questions(EVAL / name)
    assert len(qs) == n and {q["schema"] for q in qs} == {"v2"}


def test_ci_questions_are_dev_only():
    assert {q["split"] for q in S.load_questions(EVAL / "ci_questions.jsonl")} == {"dev"}
