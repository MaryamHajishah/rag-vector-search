"""Subplan 15b: whole-article context on dev, blind correctness labels, and the choice (no API calls).

    python eval/s15b.py export   # Part 2a: dev tables, eval/correctness_v2_dev.csv and eval/results/correctness_key.json
    python eval/s15b.py choose   # Part 2b: after Claude (chat) has labelled the file; writes eval/results/s15b_choice.json
    python eval/s15b.py resume   # Part 3 (make s15b-resume): the chosen setup on v2 test once, Subplan 15's judge to
                                 # its end, then the judge on the chosen setup's test answers and eval/labels_v2b.csv

Setups (dev answers, gemini-3.1-flash-lite, k 10, floor 0.6185, inline refusal):
A Subplan 15 (one chunk per article, prompt v2); B CONTEXT_EXPAND=unit, prompt v2; C unit, prompt v4;
D unit with CONTEXT_EXPAND_TOP=5, prompt v4.

The correctness file is blind: every answered dev answer of A to D, identical answer texts for the same id merged into
one row, shuffled with a fixed seed, without the setup. The row -> setups mapping is in the key file, which Claude
does not read before labelling. Labels against the question's note: correct, partly, wrong.

Choice: among the setups that meet both refusal targets on dev (correct >= 0.95, wrong <= 0.05): fewest `wrong`
labels, fewest missing-figure claims, most `correct` labels, highest citation correctness (within one question of the
best is a tie), lower median latency; a full tie goes to fewer median tokens_in. If none of B, C and D meets both
refusal targets, A stays.

resume is over (docs/decisions/0019): the test split is validation now, and answer_eval.py and judge.py stop on it without a
logged look.
"""
import argparse
import csv
import json
import random
import statistics
import subprocess
import sys
from pathlib import Path

EVAL = Path(__file__).parent
RESULTS = EVAL / "results"
QUESTIONS = EVAL / "questions_v2.jsonl"
CHOICE = RESULTS / "s15b_choice.json"
CSV_OUT = EVAL / "correctness_v2_dev.csv"
KEY = RESULTS / "correctness_key.json"
SEED = 15
SETUPS = {"A": "answers_v2_dev_gemini.jsonl", "B": "answers_v2_dev_gemini_unit_v2.jsonl",
          "C": "answers_v2_dev_gemini_unit_v4.jsonl", "D": "answers_v2_dev_gemini_unit5_v4.jsonl"}
WATCH = ["q03", "q07", "q09", "q25", "q43", "q57", "q69", "q71", "q77"]   # the dev ids Claude's check named
LABELS = ("correct", "partly", "wrong")
ROOT = EVAL.parent
SPOT = EVAL / "labels_v2b.csv"
N_SPOT = 10
QUOTA_EXIT, BUSY_EXIT = 75, 76
# answer_eval options per setup, and its v2 test answers file (A's test run is Subplan 15's)
RUN_ARGS = {"A": ["--prompt", "v2", "--expand", "off"], "B": ["--prompt", "v2", "--expand", "unit", "--expand-top", "10"],
            "C": ["--prompt", "v4", "--expand", "unit", "--expand-top", "10"],
            "D": ["--prompt", "v4", "--expand", "unit", "--expand-top", "5"]}
TEST_FILES = {"A": "answers_v2_test_gemini.jsonl", "B": "answers_v2_test_gemini_unit_v2.jsonl",
              "C": "answers_v2_test_gemini_unit_v4.jsonl", "D": "answers_v2_test_gemini_unit5_v4.jsonl"}
TARGET_CORRECT, TARGET_WRONG = 0.95, 0.05


def load(name: str) -> list[dict]:
    path = RESULTS / name
    return [r for r in map(json.loads, path.open()) if r["split"] == "dev"] if path.exists() else []


def all_runs(questions: dict) -> dict[str, list[dict]]:
    n = sum(q["split"] == "dev" and q["verified"] for q in questions.values())
    runs = {k: load(f) for k, f in SETUPS.items()}
    for k, rows in runs.items():
        if len(rows) < n:
            raise SystemExit(f"{SETUPS[k]}: {len(rows)} of {n} dev rows; finish run {k} first")
    return runs


def metrics(rows: list[dict], chunks: dict, questions: dict) -> dict:
    from answer_eval import missing_figure_ids, scores
    s = scores(rows, chunks)
    answered = [r for r in rows if not r["refused"]]
    tin = [r["tokens_in"] for r in answered if r["tokens_in"]]
    figure = missing_figure_ids(rows, questions)
    return {"correct_refusals": s["refusal_accuracy"][0], "unanswerable": s["refusal_accuracy"][1],
            "wrong_refusals": s["false_refusal_rate"][0], "answerable": s["false_refusal_rate"][1],
            "citation_correct": s["citation_correctness"][0], "cited_answers": s["citation_correctness"][1],
            "citation_correctness": s["citation_correctness"][0] / s["citation_correctness"][1],
            "citation_correct_strict": s["citation_correctness_strict"][0],
            "missing_figure": len(figure), "missing_figure_ids": figure,
            "partial_rate": s["partial_answer_rate"][0] / s["partial_answer_rate"][1],
            "no_citation_rate": s["answered_without_citation"][0] / s["answered_without_citation"][1],
            "context_recall": s["context_recall"][0] / s["context_recall"][1],
            "tokens_in_median": statistics.median(tin), "tokens_in_max": max(tin),
            "generate_s_median": statistics.median(r["timings_ms"]["generate"] for r in answered) / 1000,
            "total_ms_median": statistics.median(r["timings_ms"]["total"] for r in rows)}


def status(row: dict, chunks: dict, questions: dict) -> str:
    from answer_eval import citation_correct, missing_figure_ids, recite
    if row["refused"]:
        return "refused"
    parts = []
    if row["expected_articles"]:
        parts.append("cite ok" if citation_correct(recite(row, True), chunks) else "cite wrong")
    parts += ["partial"] if row.get("partial") else []
    parts += ["missing-figure"] if missing_figure_ids([row], questions) else []
    return ", ".join(parts) or "answered"


def tables(runs: dict, table: dict, chunks: dict, questions: dict) -> None:
    print("| Setup | Correct refusals | Wrong refusals | Citation correctness (resolved; strict) | Missing-figure claims | Partial answers | "
          "Answered without citation | Context recall@10 | tokens_in median / max | Generate s (median) |")
    print("|---|---|---|---|---|---|---|---|---|---|")
    for k, m in table.items():
        print(f"| {k} | {m['correct_refusals']}/{m['unanswerable']} | {m['wrong_refusals']}/{m['answerable']} | "
              f"{m['citation_correctness']:.3f} ({m['citation_correct']}/{m['cited_answers']}; strict "
              f"{m['citation_correct_strict']}/{m['cited_answers']}) | {m['missing_figure']} "
              f"{m['missing_figure_ids']} | {m['partial_rate']:.3f} | {m['no_citation_rate']:.3f} | "
              f"{m['context_recall']:.3f} | {m['tokens_in_median']:.0f} / {m['tokens_in_max']} | "
              f"{m['generate_s_median']:.1f} |")
    by_id = {k: {r["id"]: r for r in rows} for k, rows in runs.items()}
    states = {i: {k: status(by_id[k][i], chunks, questions) for k in runs} for i in by_id["A"]}
    changed = [i for i, st in states.items() if len(set(st.values())) > 1 and i not in WATCH]
    print("\n| id | " + " | ".join(runs) + " |\n|---|" + "---|" * len(runs))
    for i in WATCH + sorted(changed, key=lambda i: int(i[1:])):
        print(f"| {i}{'' if i in WATCH else ' (changed)'} | " + " | ".join(states[i][k] for k in runs) + " |")


def blind_rows(runs: dict[str, list[dict]], questions: dict) -> tuple[list[list], dict[str, dict]]:
    """Answered answers of every setup; the same text for the same id once; shuffled with SEED; setups in the key."""
    merged: dict[tuple[str, str], list[str]] = {}
    for k, rows in runs.items():
        for r in rows:
            if not r["refused"]:
                merged.setdefault((r["id"], r["answer"].strip()), []).append(k)
    items = sorted(merged.items(), key=lambda item: (int(item[0][0][1:]), item[1]))   # deterministic before shuffling
    random.Random(SEED).shuffle(items)
    out, key = [], {}
    for n, ((qid, text), setups) in enumerate(items, 1):
        out.append([n, qid, questions[qid]["question"], questions[qid].get("note", ""), text, "", ""])
        key[str(n)] = {"id": qid, "setups": setups}
    return out, key


def export() -> None:
    from answer_eval import load_chunks
    chunks = load_chunks("legal_unit")
    questions = {q["id"]: q for q in map(json.loads, QUESTIONS.open())}
    runs = all_runs(questions)
    table = {k: metrics(rows, chunks, questions) for k, rows in runs.items()}
    tables(runs, table, chunks, questions)
    if CSV_OUT.exists() and any(r["label"].strip() for r in csv.DictReader(CSV_OUT.open())):
        raise SystemExit(f"{CSV_OUT} already has labels; not overwriting them")
    rows, key = blind_rows(runs, questions)
    with CSV_OUT.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["row", "id", "question", "note", "answer", "label", "comment"])
        w.writerows(rows)
    KEY.write_text(json.dumps(key, indent=1) + "\n")
    answered = sum(not r["refused"] for rs in runs.values() for r in rs)
    print(f"\nwrote {len(rows)} rows to {CSV_OUT} ({answered} answered answers of {', '.join(runs)}; identical texts "
          f"merged), key in {KEY} (not for the labeller); labels: {', '.join(LABELS)}")


def label_counts(runs: dict[str, list[dict]]) -> dict[str, dict]:
    """correct / partly / wrong per setup, from the labelled file and the key. Every answered answer needs a label."""
    key = json.loads(KEY.read_text())
    labels = {r["row"]: r["label"].strip().lower() for r in csv.DictReader(CSV_OUT.open())}
    if not any(labels.values()):
        raise SystemExit(f"{CSV_OUT} has no labels yet: Claude (chat) labels it first (Part 2b)")
    bad = [row for row, lab in labels.items() if lab not in LABELS]
    if bad:
        raise SystemExit(f"{CSV_OUT}: rows without a valid label ({', '.join(LABELS)}): {bad[:10]}")
    per_answer = {(entry["id"], k): labels[row] for row, entry in key.items() for k in entry["setups"]}
    counts = {}
    for k, rows in runs.items():
        got = [per_answer[(r["id"], k)] for r in rows if not r["refused"]]
        counts[k] = {lab: got.count(lab) for lab in LABELS}
    return counts


def pick(table: dict[str, dict]) -> tuple[str, str]:
    ok = [k for k, m in table.items() if m["correct_refusals"] / m["unanswerable"] >= TARGET_CORRECT
          and m["wrong_refusals"] / m["answerable"] <= TARGET_WRONG]
    if not {"B", "C", "D"} & set(ok):
        return "A", "none of B, C and D meets both refusal targets on dev"
    for field, best in (("wrong", min), ("missing_figure", min), ("correct", max)):
        top = best(table[k][field] for k in ok)
        ok = [k for k in ok if table[k][field] == top]
    best_cit = max(table[k]["citation_correctness"] for k in ok)
    ok = [k for k in ok if best_cit - table[k]["citation_correctness"] < 1 / table[k]["cited_answers"]]
    fast = min(table[k]["total_ms_median"] for k in ok)
    ok = [k for k in ok if table[k]["total_ms_median"] == fast]
    chosen = min(ok, key=lambda k: table[k]["tokens_in_median"])
    return chosen, ("meets both refusal targets; then fewest wrong labels, fewest missing-figure claims, most correct "
                    "labels, citation correctness (one question is a tie), latency, tokens_in")


def choose() -> None:
    from answer_eval import load_chunks
    chunks = load_chunks("legal_unit")
    questions = {q["id"]: q for q in map(json.loads, QUESTIONS.open())}
    runs = all_runs(questions)
    counts = label_counts(runs)
    table = {k: metrics(rows, chunks, questions) | counts[k] for k, rows in runs.items()}
    print("| Setup | Correct refusals | Wrong refusals | correct | partly | wrong | Missing-figure claims | "
          "Citation correctness (resolved; strict) | Median total ms | tokens_in median |\n|---|---|---|---|---|---|---|---|---|---|")
    for k, m in table.items():
        print(f"| {k} | {m['correct_refusals']}/{m['unanswerable']} | {m['wrong_refusals']}/{m['answerable']} | "
              f"{m['correct']} | {m['partly']} | {m['wrong']} | {m['missing_figure']} | {m['citation_correctness']:.3f} "
              f"({m['citation_correct']}/{m['cited_answers']}; strict {m['citation_correct_strict']}) | "
              f"{m['total_ms_median']:.0f} | {m['tokens_in_median']:.0f} |")
    best, why = pick(table)
    CHOICE.write_text(json.dumps({"chosen": best, "file": SETUPS[best], "rule": why, "dev": table}, indent=1) + "\n")
    print(f"chosen: {best} ({why}); written to {CHOICE}")


def step(cmd: list[str], log: Path) -> int:
    """Run one step with its output appended to `log`; print only this run's summary lines (no per-question lines)."""
    log.parent.mkdir(parents=True, exist_ok=True)
    start = log.stat().st_size if log.exists() else 0
    with log.open("a") as f:
        code = subprocess.run(cmd, cwd=ROOT, stdout=f, stderr=subprocess.STDOUT).returncode
    with log.open() as f:
        f.seek(start)
        new = f.read().splitlines()
    print("\n".join([line for line in new if not line.startswith(("q", "Loading", "Warning"))][-30:]))
    return code


def check(code: int, what: str) -> None:
    if code in (QUOTA_EXIT, BUSY_EXIT):
        print("S15B PAUSED: Gemini overloaded (503), run again later" if code == BUSY_EXIT
              else "S15B PAUSED: quota, run again after 09:00 Rome")
        sys.exit(code)
    if code:
        raise SystemExit(f"{what} failed (exit {code})")


def spot_export(answers: list[dict], verdicts: list[dict]) -> None:
    """N_SPOT judged answers (first by id) for Claude (chat), with the same columns as eval/labels_v2.csv."""
    from answer_eval import context_text, load_chunks
    chunks = load_chunks("legal_unit")
    judged = {v["id"] for v in verdicts}
    items = sorted((r for r in answers if r["id"] in judged), key=lambda r: int(r["id"][1:]))[:N_SPOT]
    with SPOT.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "question", "context", "answer", "faithful"])
        for r in items:
            w.writerow([r["id"], r["question"], context_text(r["context"], chunks), r["answer"], ""])
    print(f"wrote {len(items)} items to {SPOT} for Claude (chat) to label")


def resume() -> None:
    if not CHOICE.exists():
        raise SystemExit(f"{CHOICE} is missing: run python eval/s15b.py choose first")
    chosen = json.loads(CHOICE.read_text())["chosen"]
    test_file = RESULTS / TEST_FILES[chosen]
    n_test = sum(q["split"] == "test" and q["verified"] for q in map(json.loads, QUESTIONS.open()))
    py, logs = [sys.executable], ROOT / "logs" / "s15b"
    if len(load_test(test_file)) < n_test:
        print(f"== step 1: v2 test answers, setup {chosen} (aggregates only)")
        check(step(py + ["eval/answer_eval.py", "--questions", str(QUESTIONS), "--split", "validation", "--provider", "gemini",
                         "--model", "gemini-3.1-flash-lite", "--k", "10", "--floor", "0.6185", "--refusal", "inline",
                         "--citation", "inline", *RUN_ARGS[chosen], "--out", str(test_file)],
                   logs / f"test_{chosen}.log"), "step 1")
    print("== step 2: Subplan 15's judge first (make s15-resume)")
    check(step(py + ["eval/s15.py", "resume"], logs / "s15_resume.log"), "step 2")
    answers = load_test(test_file)
    answered = [r for r in answers if not r["refused"]]
    verdicts_file = RESULTS / f"judge_v2b_{chosen}.jsonl"
    done = [json.loads(line) for line in verdicts_file.open()] if verdicts_file.exists() else []
    if len(done) < len(answered):
        print(f"== step 3: judge (gemini-3.6-flash) on {len(answered)} answered test answers of {chosen}")
        check(step(py + ["eval/judge.py", "--answers", str(test_file), "--out", str(verdicts_file)],
                   logs / f"judge_{chosen}.log"), "step 3")
    verdicts = [json.loads(line) for line in verdicts_file.open()]
    if not SPOT.exists():
        print("== step 4: spot-check file")
        spot_export(answers, verdicts)
    k = sum(v["judge_faithful"] for v in verdicts)
    print(f"judged faithful ({chosen}, test): {k / len(verdicts):.3f} ({k}/{len(verdicts)})")
    print("S15B DONE (spot check: Claude (chat) labels eval/labels_v2b.csv)")


def load_test(path: Path) -> list[dict]:
    return [r for r in map(json.loads, path.open()) if r["split"] == "test"] if path.exists() else []


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=("export", "choose", "resume"))
    args = ap.parse_args()
    sys.path.insert(0, str(EVAL))
    {"export": export, "choose": choose, "resume": resume}[args.command]()


if __name__ == "__main__":
    main()
