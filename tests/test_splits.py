"""Which split an eval script scores: dev by default, validation only as a logged look, final only with --final-exam."""
import importlib
import json
import sys

import pytest

from rvs.eval import runs, splits

LOG = """# Validation looks
## Looks
| Look | Date | Setups | Purpose |
|---|---|---|---|
{rows}
## Incidents
| 2 | not | a | look |
"""
ROWS = [{"id": f"q0{n}", "split": s, "question": f"QUESTION {n}", "expected_articles": ["AIA:art:5"], "verified": True,
         "category": "direct"} for n, s in enumerate(("dev", "test", "test"), 1)]


@pytest.fixture
def log(tmp_path, monkeypatch):
    """A looks log in the temporary folder; call it with the table rows."""
    path = tmp_path / "LOOKS.md"
    monkeypatch.setattr(splits, "LOOKS", path)

    def write(*rows):
        path.write_text(LOG.format(rows="\n".join(rows)))
    write()
    return write


def test_dev_is_the_default():
    assert splits.choose(None, None, False) == splits.choose("dev", None, False) == "dev"


def test_validation_needs_a_look_that_is_logged(log):
    for split, look, text in (("validation", None, "only as a look"), (None, 1, "look 1 is not logged"),
                              ("validation", 2, "look 2 is not logged"), (None, 4, "looks 1 to 3"), (None, 0, "looks 1 to 3")):
        with pytest.raises(SystemExit, match=text):
            splits.choose(split, look, False)
    log("| 1 | 2026-12-20 | A, B | |")
    with pytest.raises(SystemExit, match="not logged"):   # the purpose is missing
        splits.choose(None, 1, False)
    log("| 1 | 2026-12-20 | A, B | baseline |")
    assert splits.choose(None, 1, False) == splits.choose("validation", 1, False) == "validation"


def test_final_needs_its_flag(log):
    log("| 1 | 2026-12-20 | A, B | baseline |")
    with pytest.raises(SystemExit, match="sealed"):
        splits.choose("final", None, False)
    assert splits.choose(None, None, True) == splits.choose("final", None, True) == "final"
    for split, look in (("dev", None), ("validation", 1), (None, 1)):
        with pytest.raises(SystemExit, match="final split only"):
            splits.choose(split, look, True)
    with pytest.raises(SystemExit, match="not for dev"):
        splits.choose("dev", 1, False)


def test_rows_follow_the_same_rules(log):
    splits.require_allowed({"dev"}, None, False)
    with pytest.raises(SystemExit, match="only as a look"):
        splits.require_allowed({"dev", "test"}, None, False)
    with pytest.raises(SystemExit, match="sealed"):
        splits.require_allowed({"final"}, None, False)
    log("| 1 | 2026-12-20 | A | baseline |")
    splits.require_allowed({"test"}, 1, False)


def test_the_real_log_parses():
    assert all(1 <= n <= splits.MAX_LOOKS for n in splits.logged_looks())


def test_an_empty_choice_is_an_error(tmp_path):
    assert [q["id"] for q in splits.pick(ROWS, "validation", tmp_path)] == ["q02", "q03"]   # v2 calls it test
    with pytest.raises(SystemExit, match="no final questions"):
        splits.pick(ROWS, "final", tmp_path)


@pytest.fixture
def answer_eval(tmp_path, monkeypatch):
    """answer_eval with a fake model; run(*options) gives the ids it asked about."""
    AE, asked = importlib.import_module("answer_eval"), []
    reply = {"answer": "A [AIA:art:5:1]", "citations": ["AIA:art:5:1"], "invalid_citations": [], "refused": False,
             "refusal_reason": None, "partial": False, "sufficiency": None, "citation_retry": False, "cached": False,
             "top_score": 0.9, "context": ["AIA:art:5:1"], "tokens_in": 5, "tokens_out": 1, "cost_usd": 0.0,
             "timings_ms": {"generate": 9.0, "total": 10.0, "pause": 0.0}}
    monkeypatch.setenv("RETRIEVAL_MODE", "article")
    monkeypatch.setattr(AE, "answer", lambda q: asked.append(q) or reply)
    monkeypatch.setattr(AE, "load_chunks", lambda s: {"AIA:art:5:1": {"articles": ["AIA:art:5"], "text": "t"}})
    questions = tmp_path / "q.jsonl"
    questions.write_text("".join(json.dumps(r) + "\n" for r in ROWS))

    def run(*options):
        asked.clear()
        monkeypatch.setattr(sys, "argv", ["answer_eval", "--questions", str(questions), "--out",
                                          str(tmp_path / f"out{len(options)}.jsonl"), *options])
        AE.main()
        return list(asked)
    run.asked = asked
    return run


def test_answer_eval_scores_dev_unless_a_look_is_logged(answer_eval, log, capsys):
    assert answer_eval() == ["QUESTION 1"]
    assert "q01" in capsys.readouterr().out
    with pytest.raises(SystemExit, match="look 1 is not logged"):
        answer_eval("--look", "1")
    assert answer_eval.asked == [] and len(runs.load()) == 1             # nothing was asked, no second record
    log("| 1 | 2026-12-20 | A | baseline |")
    assert answer_eval("--look", "1") == ["QUESTION 2", "QUESTION 3"]
    out = capsys.readouterr().out
    assert "validation split: 2 questions" in out and "q02" not in out and "q03" not in out   # aggregates only
    r = next(r for r in runs.load() if r["look"])
    assert r["look"] == 1 and r["dataset"]["split"] == "validation"


def test_judge_needs_a_look_for_validation_answers(log, tmp_path, monkeypatch):
    JG = importlib.import_module("judge")
    monkeypatch.setattr(JG, "judge_answers_file", lambda *a: pytest.fail("judged without a look"))
    answers = tmp_path / "a.jsonl"
    answers.write_text(json.dumps({"id": "q02", "split": "test"}) + "\n")
    for argv in (["--answers", str(answers), "--out", "x"], []):          # labels.csv has validation answers too
        monkeypatch.setattr(sys, "argv", ["judge", *argv])
        with pytest.raises(SystemExit, match="only as a look"):
            JG.main()
