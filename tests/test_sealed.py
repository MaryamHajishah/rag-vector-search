"""The sealed final questions: every eval script that takes questions or answers refuses them without --final-exam."""
import importlib.util
import json
import sys
from pathlib import Path

import pytest

from rvs.sealed import refuse_final

EVAL = Path(__file__).parents[1] / "eval"
sys.path.insert(0, str(EVAL))
ROWS = [{"id": "q01", "split": "dev", "verified": True, "question": "a", "expected_articles": ["AIA:art:5"]},
        {"id": "f01", "split": "final", "verified": False, "question": "b", "expected_articles": []}]
# script, its arguments besides the file, and the step that must not be reached without the flag
SCRIPTS = [("run_eval", ["--store", "pgvector", "--strategy", "legal_unit", "--questions"], "open_store"),
           ("answer_eval", ["--out", "unused.jsonl", "--questions"], "load_chunks"),
           ("judge", ["--out", "unused.jsonl", "--answers"], "judge_answers_file")]


class Reached(Exception):
    pass


def load(name):
    spec = importlib.util.spec_from_file_location(name, EVAL / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_refuse_final():
    refuse_final(ROWS[:1], False)
    refuse_final(ROWS, True)
    with pytest.raises(SystemExit):
        refuse_final(ROWS, False)   # one unverified final row is enough


@pytest.mark.parametrize("name, argv, step", SCRIPTS)
def test_scripts_refuse_final_questions_unless_asked(name, argv, step, tmp_path, monkeypatch):
    def reached(*args, **kwargs):
        raise Reached
    for key, value in {"GEMINI_API_KEY": "x", "JUDGE_MODEL": "m", "RETRIEVAL_MODE": "vector",
                       "LLM_PROVIDER": "ollama"}.items():
        monkeypatch.setenv(key, value)
    module = load(name)
    monkeypatch.setattr(module, step, reached)
    sealed, normal = tmp_path / "sealed.jsonl", tmp_path / "normal.jsonl"
    sealed.write_text("".join(json.dumps(r | {"verified": True}) + "\n" for r in ROWS))
    normal.write_text(json.dumps(ROWS[0]) + "\n")
    for path, flag, expected in ((sealed, [], SystemExit), (sealed, ["--final-exam"], Reached), (normal, [], Reached)):
        monkeypatch.setattr(sys, "argv", [name, *argv, str(path), *flag])
        with pytest.raises(expected) as e:
            module.main()
        if expected is SystemExit:
            assert "sealed" in str(e.value)


def test_calibration_refuses_final_questions_even_with_the_flag(tmp_path, monkeypatch):
    module = load("calibrate_refusal")
    monkeypatch.setattr(module, "search", lambda *a, **k: (_ for _ in ()).throw(Reached()))
    monkeypatch.setenv("RETRIEVAL_MODE", "vector")
    sealed, normal = tmp_path / "sealed.jsonl", tmp_path / "normal.jsonl"
    sealed.write_text("".join(json.dumps(r) + "\n" for r in ROWS))
    normal.write_text(json.dumps(ROWS[0]) + "\n")
    for path, flag, expected in ((sealed, [], SystemExit), (sealed, ["--final-exam"], SystemExit), (normal, [], Reached)):
        monkeypatch.setattr(sys, "argv", ["calibrate_refusal", "--questions", str(path), *flag])
        with pytest.raises(expected):
            module.main()
