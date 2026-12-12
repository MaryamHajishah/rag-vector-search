"""The run registry: what a record holds, how a run can end, and the table built from the records."""
import json
import subprocess
import sys

import pytest

import answer_eval as AE
import stats
from rvs.eval import runs as R
from rvs.llm.client import DailyQuota

QUESTION = {"id": "q01", "split": "dev", "question": "SECRET QUESTION", "expected_articles": ["AIA:art:5"], "verified": True}


def saved() -> list[dict]:
    return [r for status in ("complete", "paused", "failed") for r in R.load(status=status)]


def test_a_complete_run(tmp_path):
    path = tmp_path / "questions_v2.jsonl"
    path.write_text(json.dumps(QUESTION) + "\n")
    data = R.dataset(path, [QUESTION | {"schema": "v2", "answerable": True}], "dev")
    with R.record("demo", "setup A", {"generator": "g"}, {"k": 10}, data) as r:
        r |= {"metrics": {"refusals": stats.rate(1, 4)}, "outcomes": R.rows_file(path)}
    (r,) = saved()
    assert r["status"] == "complete" and r["run_id"].endswith("-demo-dev") and r["started_utc"] <= r["ended_utc"]
    assert set(r["git"]) == {"sha", "dirty"} and r["protocol"] == "v2" and r["config"] == {"k": 10}
    assert r["dataset"] == {"file": "questions_v2.jsonl", "version": "v2", "schema": "v2", "sha256": R.sha256(path),
                            "split": "dev", "answerable": 1, "unanswerable": 0}
    assert r["outcomes"]["sha256"] == R.sha256(path) and str(tmp_path) not in json.dumps(r)   # no local path
    assert set(r["llm"]) == {"calls", "cache_hits", "rate_limited"}


@pytest.mark.parametrize("error, raised, status", [
    (DailyQuota("quota"), SystemExit, "paused"), (SystemExit(76), SystemExit, "paused"),
    (SystemExit("wrong file"), SystemExit, "failed"), (KeyError("x"), KeyError, "failed")])
def test_a_run_that_stops_is_recorded_without_metrics(error, raised, status):
    with pytest.raises(raised) as e:
        with R.record("demo", "s", {}, {}):
            raise error
    (r,) = saved()
    assert r["status"] == status and r["metrics"] == {}
    if isinstance(error, DailyQuota):
        assert e.value.code == r["exit_code"] == 75


def test_two_runs_in_one_second_do_not_overwrite_each_other(monkeypatch):
    start = R.now()
    monkeypatch.setattr(R, "now", lambda: start)
    for _ in range(3):
        with R.record("demo", "s", {}, {}):
            pass
    ids = [r["run_id"] for r in saved()]
    assert len(set(ids)) == 3 and {i[-2:] for i in ids} == {"mo", "-2", "-3"}


def test_git_state_ignores_the_records_themselves(tmp_path, monkeypatch):
    def git(*args):
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *args], cwd=tmp_path, check=True, capture_output=True)
    (tmp_path / "code.py").write_text("1")
    git("init")
    git("add", ".")
    git("commit", "-m", "x")
    monkeypatch.setattr(R, "ROOT", tmp_path)
    (tmp_path / "runs").mkdir()
    (tmp_path / "runs" / "a.json").write_text("{}")
    state = R.git_state()
    assert len(state["sha"]) == 40 and state["dirty"] is False
    (tmp_path / "code.py").write_text("2")
    assert R.git_state()["dirty"] is True
    monkeypatch.setattr(R, "ROOT", tmp_path / "missing")
    assert R.git_state() == {"sha": None, "dirty": None}


def test_table_from_records():
    with R.record("a", "setup A", {}, {}) as r:
        r["metrics"] = {"x": stats.rate(11, 12)}
    with R.record("b", "setup B", {}, {}) as r:
        r["metrics"] = {"x": stats.rate(1, 2), "y": stats.bootstrap([1.0, 1.0])}
    with pytest.raises(SystemExit):
        with R.record("b", "paused", {}, {}):
            raise SystemExit(75)
    lines = R.table(R.load()).splitlines()
    assert lines[0] == "| Run | Setup | Dataset | Protocol | Commit | x | y |" and len(lines) == 4   # the paused run is left out
    assert "| setup A |" in lines[2] and lines[2].endswith("| 0.917 (11/12) [0.65, 0.99] | - |")
    assert lines[3].endswith("| 0.500 (1/2) [0.09, 0.91] | 1.000 (n 2) [1.00, 1.00] |")
    assert len(R.load(script="b")) == 1 and len(R.load(status="paused")) == 1


def test_answer_eval_writes_a_record_without_questions(tmp_path, monkeypatch, capsys):
    questions, out = tmp_path / "q.jsonl", tmp_path / "a.jsonl"
    questions.write_text(json.dumps(QUESTION) + "\n" + json.dumps(QUESTION | {"id": "q02", "expected_articles": []}) + "\n")
    reply = {"answer": "SECRET ANSWER [AIA:art:5:1]", "citations": ["AIA:art:5:1"], "invalid_citations": [], "refused": False,
             "refusal_reason": None, "partial": False, "sufficiency": None, "citation_retry": False, "cached": False,
             "top_score": 0.9, "context": ["AIA:art:5:1"], "tokens_in": 5, "tokens_out": 1, "cost_usd": 0.0,
             "timings_ms": {"generate": 900.0, "total": 1000.0, "pause": 400.0}}
    monkeypatch.setenv("RETRIEVAL_MODE", "article")
    monkeypatch.setattr(AE, "answer", lambda q: reply)
    monkeypatch.setattr(AE, "load_chunks", lambda s: {"AIA:art:5:1": {"articles": ["AIA:art:5"], "text": "t"}})
    monkeypatch.setattr(sys, "argv", ["answer_eval", "--questions", str(questions), "--out", str(out), "--provider", "gemini", "--model", "m"])
    AE.main()
    (r,) = saved()
    assert r["status"] == "complete" and r["dataset"]["answerable"] == r["dataset"]["unanswerable"] == 1
    assert r["metrics"]["citation_correctness"]["text"].startswith("1.000 (1/1)")
    assert r["metrics"]["refusal_accuracy"]["text"].startswith("0.000 (0/1)")
    assert r["latency_ms"] == {"n": 2, "p50": 600.0, "p95": 600.0}          # without the 400 ms pause
    assert r["models"]["generator"] == "gemini m" and r["outcomes"]["rows"] == 2
    assert "SECRET" not in json.dumps(r) and "q01" not in json.dumps(r)     # aggregates only: the records are committed
    assert "1.000 (1/1) [0.21, 1.00]" in capsys.readouterr().out
    out.write_text("".join(json.dumps(json.loads(line) | {"cached": True}) + "\n" for line in out.open()))
    AE.main()
    assert saved()[-1]["latency_ms"] is None                                # cached replies have no latency
