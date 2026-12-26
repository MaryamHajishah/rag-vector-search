"""eval/respond.py: fixed setups, resume without a second request, no quality metrics, nothing printed off dev."""
import json

import answer_eval
import pytest
import respond

from rvs.eval import runs
from rvs.llm.client import DailyQuota

QUESTIONS = [{"id": f"q{n}", "question": f"QUESTION {n}", "answerable": n < 3, "schema": "v3",
              "gold_units": ["AIA:art:5:1"] if n < 3 else []} for n in range(1, 4)]
CHUNKS = {"AIA:art:5:1": {"articles": ["AIA:art:5"], "text": "TEXT"}}
REPLY = {"answer": "Yes [AIA:art:5:1].", "citations": ["AIA:art:5:1"], "invalid_citations": [], "refused": False,
         "refusal_reason": None, "partial": False, "sufficiency": None, "citation_retry": False, "cached": False,
         "top_score": 0.8, "context": ["AIA:art:5:1"], "timings_ms": {"generate": 90.0, "total": 100.0, "pause": 0.0}}


@pytest.fixture
def asked(monkeypatch, tmp_path):
    """A small gold file and a fake answer(); returns the questions that were asked."""
    for name in {k for s in respond.SETUPS.values() for k in s}:
        monkeypatch.setenv(name, "")   # so that monkeypatch restores what respond() sets
    path, calls = tmp_path / "dev.jsonl", []
    path.write_text("gold")
    monkeypatch.setattr(respond, "gold", lambda split, final_exam=False, version="v3.0": (
        path, [q | {"split": split} for q in QUESTIONS], version))
    monkeypatch.setattr(respond, "load_chunks", lambda strategy: CHUNKS)
    monkeypatch.setattr(respond, "RESULTS", tmp_path)

    def answer(question):
        calls.append(question)
        return REPLY
    monkeypatch.setattr(answer_eval, "answer", answer)
    return calls


def test_the_setups_are_those_of_the_records():
    v1, b = respond.SETUPS["v1"], respond.SETUPS["B"]
    assert (v1["OLLAMA_MODEL"], v1["RETRIEVAL_MODE"], v1["REFUSAL_THRESHOLD"], v1["ANSWER_K"], v1["PROMPT_VERSION"],
            v1["CONTEXT_EXPAND"]) == ("qwen2.5:3b", "vector", "0.7229", "5", "v1", "off")
    assert (b["GEMINI_MODEL"], b["RETRIEVAL_MODE"], b["REFUSAL_THRESHOLD"], b["ANSWER_K"], b["PROMPT_VERSION"],
            b["CONTEXT_EXPAND"], b["CONTEXT_EXPAND_TOP"]) == ("gemini-3.1-flash-lite", "article", "0.6185", "10", "v2", "unit", "10")
    assert set(v1) - {"OLLAMA_MODEL"} == set(b) - {"GEMINI_MODEL"}   # nothing is left to .env


def test_a_finished_run_is_recorded_once_and_not_asked_again(asked):
    respond.respond("B", "dev")
    out = respond.responses_path("dev", "B")
    first = out.read_bytes()
    respond.respond("B", "dev")
    assert asked == ["QUESTION 1", "QUESTION 2", "QUESTION 3"] and out.read_bytes() == first
    [r] = [json.loads(p.read_text()) for p in runs.RUNS_DIR.glob("*.json")]
    assert (r["protocol"], r["dataset"]["version"], r["metrics"], r["counts"]["answered"]) == ("v3.0", "v3.0", {}, 3)


def test_the_run_record_names_the_dataset_and_the_protocol(asked):
    respond.respond("B", "dev", version="v3.1")
    [r] = [json.loads(p.read_text()) for p in runs.RUNS_DIR.glob("*.json")]
    assert (r["protocol"], r["dataset"]["version"]) == ("v3.1", "v3.1")


def test_a_paused_run_continues_with_the_missing_questions(asked, monkeypatch):
    good = answer_eval.answer

    def quota_after_one(question):
        if asked:
            raise DailyQuota("quota")
        return good(question)
    monkeypatch.setattr(answer_eval, "answer", quota_after_one)
    with pytest.raises(SystemExit) as stopped:
        respond.respond("B", "dev")
    assert stopped.value.code == 75
    monkeypatch.setattr(answer_eval, "answer", good)
    assert len(respond.respond("B", "dev")) == 3
    assert asked == ["QUESTION 1", "QUESTION 2", "QUESTION 3"]   # question 1 was not asked again


def test_nothing_of_a_validation_question_is_printed(asked, capsys):
    respond.respond("B", "validation", look=1)
    printed = capsys.readouterr().out
    assert "QUESTION" not in printed and "q1" not in printed and "AIA:art" not in printed


def test_gold_refuses_a_file_that_is_not_the_frozen_one(tmp_path, monkeypatch):
    (tmp_path / "dev.jsonl").write_text("{}\n")
    manifest = {"dataset": "v3.0", "status": "frozen", "files": {"dev.jsonl": {"sha256": "0"}}}
    (tmp_path / "MANIFEST.json").write_text(json.dumps(manifest))
    monkeypatch.setattr(respond, "GOLD", tmp_path)
    with pytest.raises(SystemExit, match="not the frozen file"):
        respond.gold("dev")


def test_gold_takes_v3_1_from_its_own_folder_and_only_when_it_is_frozen(tmp_path, monkeypatch):
    path = tmp_path / "dev.jsonl"
    path.write_text("{}\n")
    monkeypatch.setattr(respond, "GOLD_MARKED", tmp_path)
    monkeypatch.setattr(respond, "load_questions", lambda p, final_exam, schema: [p])
    with pytest.raises(SystemExit, match="no dataset v3.1 yet"):
        respond.gold("dev", version="v3.1")
    for name, status, ok in (("v3.1-draft", "draft", False), ("v3.1-draft", "frozen", False), ("v3.1", "frozen", True)):
        manifest = {"dataset": name, "status": status, "files": {"dev.jsonl": {"sha256": runs.sha256(path)}}}
        (tmp_path / "MANIFEST.json").write_text(json.dumps(manifest))
        if ok:
            assert respond.gold("dev", version="v3.1") == (path, [path], "v3.1")
        else:
            with pytest.raises(SystemExit, match="not the frozen file"):
                respond.gold("dev", version="v3.1")
    assert respond.DATASET == "v3.0" and respond.gold("dev")[2] == "v3.0"   # the default until v3.1 is frozen
