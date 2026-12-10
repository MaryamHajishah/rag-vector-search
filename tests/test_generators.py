"""Generator comparison table, its RESULTS.md markers, and the judge's answers mode. Fake clients, no API calls."""
import csv
import importlib.util
import json
import sys
from pathlib import Path

import pytest

EVAL = Path(__file__).parents[1] / "eval"
sys.path.insert(0, str(EVAL))  # the eval scripts import each other by module name


def load(name: str):
    spec = importlib.util.spec_from_file_location(name, EVAL / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


CG, JG, AE = load("compare_generators"), load("judge"), load("answer_eval")
CHUNKS = {"GDPR:art:45:1": {"articles": ["GDPR:art:45"], "text": "Transfers on the basis of an adequacy decision."},
          "GDPR:rct:101": {"articles": ["GDPR:rct:101"], "text": "Flows of personal data to third countries."}}


def answer_row(i, split, expected, refused=False, cited=(), ms=1000.0, reason=None):
    return {"id": i, "split": split, "question": f"question {i}", "expected_articles": expected, "provider": "gemini",
            "model": "m", "strategy": "legal_unit", "refused": refused,
            "refusal_reason": reason if refused else None, "answer": "Not covered." if refused else "Yes " + " ".join(f"[{c}]" for c in cited) + ".",
            "citations": list(cited), "invalid_citations": [], "context": ["GDPR:art:45:1", "GDPR:rct:101"],
            "timings_ms": {"generate": None if refused else ms}}


ANSWERS = [answer_row("q1", "test", ["GDPR:art:45"], cited=["GDPR:art:45:1"], ms=1000),          # correct citation
           answer_row("q2", "test", ["GDPR:art:45"], cited=["GDPR:rct:101"], ms=3000),            # wrong citation
           answer_row("q3", "test", ["GDPR:art:45"], refused=True, reason="llm_not_covered"),   # false refusal
           answer_row("q4", "test", [], refused=True, reason="below_threshold"),                # right refusal
           answer_row("q9", "dev", ["GDPR:art:45"], cited=["GDPR:art:45:1"], ms=9000)]          # dev: never counted


def write(path: Path, rows: list[dict]) -> None:
    path.write_text("".join(json.dumps(r) + "\n" for r in rows))


def test_table_rows_and_pending(tmp_path):
    write(tmp_path / "a.jsonl", ANSWERS)
    write(tmp_path / "j.jsonl", [{"id": "q1", "judge_faithful": 1}, {"id": "q2", "judge_faithful": 0},
                                 {"id": "q9", "judge_faithful": 1}])      # the dev verdict is ignored
    generators = [("qwen", "a.jsonl", "j.jsonl"), ("gemini", "a.jsonl", "missing.jsonl"), ("new", "missing.jsonl", "j.jsonl")]
    lines = CG.table(generators, tmp_path, CHUNKS).splitlines()
    assert len(lines) == 5 and lines[0].startswith("| Generator |")
    qwen, gemini, new = (line.strip("| ").split(" | ") for line in lines[2:])
    assert qwen == ["qwen", "2/4", "0.500 (1/2)", "1.000 (1/1)", "0.333 (1/3)", "0.500 (1/2)", "2000"]
    assert gemini[:5] == ["gemini"] + qwen[1:5] and gemini[5] == CG.NO_JUDGE and gemini[6] == "2000"
    assert new == ["new"] + [CG.NO_ANSWERS] * 6


def test_write_results_replaces_only_the_text_between_the_markers(tmp_path):
    path = tmp_path / "RESULTS.md"
    path.write_text(f"before\n{CG.START}\nold\n{CG.END}\nafter\n")
    CG.write_results("| new |", path)
    assert path.read_text() == f"before\n{CG.START}\n| new |\n{CG.END}\nafter\n"
    path.write_text("no markers")
    with pytest.raises(SystemExit):
        CG.write_results("| new |", path)
    assert path.read_text() == "no markers"


def test_judge_answers_mode_skips_refused_and_resumes(tmp_path, monkeypatch):
    prompts, outcomes = [], []

    def fake(system, user, s, schema=None):
        prompts.append(user)
        outcome = outcomes.pop(0)
        if isinstance(outcome, Exception):
            raise outcome
        return {"text": json.dumps(outcome), "tokens_in": 100, "tokens_out": 10, "stop_reason": "stop"}
    monkeypatch.setattr(JG, "call_gemini", fake)
    out = tmp_path / "v.jsonl"
    answered = [r for r in ANSWERS if not r["refused"]]  # q1, q2, q9
    outcomes[:] = [{"faithful": 1, "reason": "ok"}, RuntimeError("daily free-tier quota used up")]
    with pytest.raises(SystemExit):
        JG.judge_answers(ANSWERS, CHUNKS, {"model": "judge"}, out)
    assert len(prompts) == 2 and [json.loads(l)["id"] for l in out.read_text().splitlines()] == ["q1"]

    outcomes[:] = [{"faithful": 0, "reason": "unsupported"}, {"faithful": 1, "reason": "ok"}]
    verdicts = JG.judge_answers(ANSWERS, CHUNKS, {"model": "judge"}, out)
    assert len(prompts) == 4                             # q1 is not judged again; the refused items never are
    assert [(v["id"], v["judge_faithful"]) for v in verdicts] == [("q1", 1), ("q2", 0), ("q9", 1)]
    assert "[GDPR:art:45:1] Transfers on the basis of an adequacy decision." in prompts[0]
    assert "Yes [GDPR:art:45:1]." in prompts[0] and prompts[0].startswith("Question: question q1")
    assert JG.judge_answers(ANSWERS, CHUNKS, {"model": "judge"}, out) == verdicts and len(prompts) == 4
    assert len(answered) == 3


def test_answer_eval_saves_each_row_and_resumes(tmp_path, monkeypatch):
    s = {"provider": "ollama", "model": "m", "store": "pgvector", "index": "hnsw", "strategy": "legal_unit",
         "mode": "vector", "threshold": "0.7", "k": 5, "prompt": "v2",
         "refusal": "inline", "citation": "inline", "grey_high": 0.67, "expand": "off", "expand_top": 10}
    calls, out = [], tmp_path / "a.jsonl"

    def fake(q, s):
        calls.append(q["id"])
        if q["id"] == "q2" and len(calls) == 2:
            raise RuntimeError("500")
        return {"id": q["id"], **s}
    monkeypatch.setattr(AE, "run", fake)
    questions = [{"id": i} for i in ("q1", "q2", "q3")]
    with pytest.raises(RuntimeError):
        AE.run_saved(questions, s, out)
    assert [r["id"] for r in AE.run_saved(questions, s, out)] == ["q1", "q2", "q3"]
    assert calls == ["q1", "q2", "q2", "q3"]             # q1 is not answered again
    with pytest.raises(SystemExit):
        AE.run_saved(questions, s | {"threshold": "0.8"}, out)


def test_answer_eval_stops_on_the_gemini_daily_quota_and_resumes(tmp_path, monkeypatch):
    s = {"provider": "ollama", "model": "m", "store": "pgvector", "index": "hnsw", "strategy": "legal_unit",
         "mode": "article", "threshold": "0.6185", "k": 10, "prompt": "v2", "refusal": "cascade", "citation": "inline",
         "grey_high": 0.67, "expand": "off", "expand_top": 10}
    out = tmp_path / "a.jsonl"

    def run(q, s):
        if q["id"] == "q2":
            raise RuntimeError("Gemini x: daily free-tier quota used up, retry after midnight Pacific (09:00 Rome)")
        return {"id": q["id"], **s}
    monkeypatch.setattr(AE, "run", run)
    questions = [{"id": "q1"}, {"id": "q2"}, {"id": "q3"}]
    with pytest.raises(SystemExit) as stop:
        AE.run_saved(questions, s, out)
    assert stop.value.code == AE.QUOTA_EXIT
    assert [json.loads(line)["id"] for line in out.open()] == ["q1"]   # no call after the quota error
    monkeypatch.setattr(AE, "run", lambda q, s: {"id": q["id"], **s})   # after the reset: q2 and q3 are answered
    assert [r["id"] for r in AE.run_saved(questions, s, out)] == ["q1", "q2", "q3"]


S15 = load("s15")


def test_s15_choice_follows_the_refusal_preference():
    m = lambda c, w, cit, ms=1000: {"correct_refusals": c, "unanswerable": 10, "wrong_refusals": w, "answerable": 40,   # noqa: E731
                                    "correct_refusal_rate": c / 10, "wrong_refusal_rate": w / 40,
                                    "citation_correctness": cit, "median_total_ms": ms}
    # nobody meets both targets: more correct refusals wins, even with more wrong refusals and worse citations
    assert S15.pick({"a": m(5, 1, 0.64), "b": m(10, 6, 0.62)})[0] == "b"
    # equal correct refusals: fewer wrong refusals
    assert S15.pick({"a": m(10, 6, 0.70), "b": m(10, 3, 0.60)})[0] == "b"
    # both targets met by two setups: citations, then latency; a setup missing a target cannot win
    assert S15.pick({"a": m(10, 2, 0.80, 9000), "b": m(10, 1, 0.80, 2000), "c": m(10, 6, 0.99)})[0] == "b"


def test_judge_stops_on_the_daily_quota(tmp_path, monkeypatch):
    out = tmp_path / "v.jsonl"

    def quota(*a, **k):
        raise RuntimeError("Gemini j: daily free-tier quota used up, retry after midnight Pacific (09:00 Rome)")
    monkeypatch.setattr(JG, "judge", quota)
    with pytest.raises(SystemExit) as stop:
        JG.judge_answers(ANSWERS, CHUNKS, {"model": "judge"}, out)
    assert stop.value.code == JG.QUOTA_EXIT and out.read_text() == ""


def test_gemini_busy_pauses_answers_and_judge(tmp_path, monkeypatch):
    from rvs.generate.answer import BUSY_EXIT, GeminiBusy
    s = {"provider": "gemini", "model": "m", "store": "pgvector", "index": "hnsw", "strategy": "legal_unit",
         "mode": "article", "threshold": "0.6185", "k": 10, "prompt": "v2", "refusal": "inline", "citation": "inline",
         "grey_high": 0.67, "expand": "off", "expand_top": 10}
    out = tmp_path / "a.jsonl"

    def run(q, s):
        if q["id"] == "q2":
            raise GeminiBusy("Gemini m: overloaded (503) after 4 tries, run again later")
        return {"id": q["id"], **s}
    monkeypatch.setattr(AE, "run", run)
    with pytest.raises(SystemExit) as stop:
        AE.run_saved([{"id": "q1"}, {"id": "q2"}, {"id": "q3"}], s, out)
    assert stop.value.code == BUSY_EXIT and [json.loads(line)["id"] for line in out.open()] == ["q1"]

    def busy(*a, **k):
        raise GeminiBusy("Gemini j: overloaded (503) after 4 tries, run again later")
    monkeypatch.setattr(JG, "judge", busy)
    with pytest.raises(SystemExit) as stop:
        JG.judge_answers(ANSWERS, CHUNKS, {"model": "judge"}, tmp_path / "v.jsonl")
    assert stop.value.code == BUSY_EXIT


def test_s15_pause_messages(capsys):
    for code, text in ((S15.QUOTA_EXIT, "S15 PAUSED: quota"), (S15.BUSY_EXIT, "S15 PAUSED: Gemini overloaded (503)")):
        with pytest.raises(SystemExit) as stop:
            S15.paused(code)
        assert stop.value.code == code and text in capsys.readouterr().out


S15B = load("s15b")


def test_s15b_choice():
    def m(correct_ref, wrong_ref, wrong=0, figure=0, correct=30, cited=34, ms=4000, tin=5000):
        return {"correct_refusals": correct_ref, "unanswerable": 10, "wrong_refusals": wrong_ref, "answerable": 40,
                "wrong": wrong, "missing_figure": figure, "correct": correct, "citation_correctness": cited / 39,
                "cited_answers": 39, "total_ms_median": ms, "tokens_in_median": tin}
    # none of B, C, D meets both refusal targets: A stays, whatever their labels
    assert S15B.pick({"A": m(10, 1, wrong=5), "B": m(9, 1), "C": m(10, 3), "D": m(8, 0)})[0] == "A"
    # fewest wrong labels first, even against fewer missing figures and more correct labels
    assert S15B.pick({"A": m(10, 1, wrong=3), "B": m(10, 1, wrong=1, figure=2), "C": m(10, 1, wrong=2, correct=38),
                      "D": m(10, 1, wrong=2)})[0] == "B"
    # then fewest missing-figure claims, then most correct labels
    assert S15B.pick({"A": m(10, 1, figure=4), "B": m(10, 1, figure=1, correct=30), "C": m(10, 1, figure=1, correct=33),
                      "D": m(10, 1, figure=2, correct=36)})[0] == "C"
    # citations within one question tie; equal latency; a full tie goes to fewer tokens_in
    assert S15B.pick({"A": m(10, 1, cited=33), "B": m(10, 1, cited=34, tin=9000), "C": m(10, 1, cited=34, tin=7000),
                      "D": m(10, 1, cited=34, tin=6000)})[0] == "D"


def test_s15b_blind_file_and_labels(tmp_path, monkeypatch):
    questions = {"q1": {"question": "Q1?", "note": "n1"}, "q2": {"question": "Q2?", "note": "n2"}}
    row = lambda i, text, refused=False: {"id": i, "answer": text, "refused": refused, "split": "dev"}   # noqa: E731
    runs = {"A": [row("q1", "x"), row("q2", "y")], "B": [row("q1", "x "), row("q2", "z")],
            "C": [row("q1", "w"), row("q2", "", refused=True)], "D": [row("q1", "x"), row("q2", "y")]}
    rows, key = S15B.blind_rows(runs, questions)
    assert len(rows) == 4                                  # x (A, B, D), w (C), y (A, D), z (B); refused rows left out
    assert sorted(tuple(v["setups"]) for v in key.values()) == [("A", "B", "D"), ("A", "D"), ("B",), ("C",)]
    assert all(r[5] == "" and r[6] == "" and len(r) == 7 for r in rows)                 # empty label and comment
    assert rows == S15B.blind_rows(runs, questions)[0]                                  # fixed seed
    monkeypatch.setattr(S15B, "CSV_OUT", tmp_path / "c.csv")
    monkeypatch.setattr(S15B, "KEY", tmp_path / "k.json")
    S15B.KEY.write_text(json.dumps(key))

    def write(labels):
        with S15B.CSV_OUT.open("w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["row", "id", "question", "note", "answer", "label", "comment"])
            w.writerows(r[:5] + [labels.get(r[4], ""), ""] for r in rows)
    write({})
    with pytest.raises(SystemExit, match="no labels yet"):
        S15B.label_counts(runs)
    write({"x": "correct", "w": "wrong", "y": "partly", "z": "Correct"})
    assert S15B.label_counts(runs) == {"A": {"correct": 1, "partly": 1, "wrong": 0},
                                       "B": {"correct": 2, "partly": 0, "wrong": 0},
                                       "C": {"correct": 0, "partly": 0, "wrong": 1},
                                       "D": {"correct": 1, "partly": 1, "wrong": 0}}


def test_s15b_pause_codes(capsys):
    S15B.check(0, "x")
    for code, text in ((S15B.QUOTA_EXIT, "S15B PAUSED: quota"), (S15B.BUSY_EXIT, "S15B PAUSED: Gemini overloaded")):
        with pytest.raises(SystemExit) as stop:
            S15B.check(code, "x")
        assert stop.value.code == code and text in capsys.readouterr().out
    with pytest.raises(SystemExit, match="x failed"):
        S15B.check(1, "x")
