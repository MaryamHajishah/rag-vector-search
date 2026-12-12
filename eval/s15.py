"""Subplan 15: generator choice on dev, the test run of the chosen setup, and the faithfulness judge, resumable.

    python eval/s15.py resume        # make s15-resume: does whatever is left, in order, within today's Gemini quota
    python eval/s15.py choose        # only the choice on dev (no API calls); writes eval/results/s15_choice.json
    python eval/s15.py spot-score    # agreement and Cohen's kappa once eval/labels_v2.csv has Claude's labels

resume runs, skipping finished ids: (1) dev answers with gemini-3.1-flash-lite, (2) the choice, (3) the v2 test
answers of the chosen setup, (4) the judge (gemini-3.6-flash) on its answered test answers, (5) the spot-check file
eval/labels_v2.csv (20 judged answers, without the judge's verdicts). It prints "S15 DONE" when all is finished, or
"S15 PAUSED: quota, run again after 09:00 Rome" when a daily quota stops a step (exit code 75 from that step), or
"S15 PAUSED: Gemini overloaded (503), run again later" when Google keeps answering 503 (exit code 76).
Test runs are read as aggregates only (rules 11.1). These runs are over (docs/decisions/0019): the test split is validation
now, and answer_eval.py and judge.py stop on it without a logged look.
"""
import argparse
import csv
import json
import statistics
import subprocess
import sys
from pathlib import Path

EVAL = Path(__file__).parent
ROOT = EVAL.parent
RESULTS = EVAL / "results"
QUESTIONS = EVAL / "questions_v2.jsonl"
CHOICE = RESULTS / "s15_choice.json"
LABELS_V2 = EVAL / "labels_v2.csv"
N_SPOT = 20
QUOTA_EXIT = 75
BUSY_EXIT = 76
COMMON = ["--questions", str(QUESTIONS), "--k", "10", "--prompt", "v2", "--floor", "0.6185",
          "--citation", "inline"]
# The three candidate setups: dev answers already made (qwen, Subplans 14 and 14b) or made here (Gemini), the test
# answers file, and the answer_eval options that produce it.
SETUPS = {
    "qwen_inline": {"dev": "answers_v2_dev_v2_k10.jsonl", "test": "answers_v2_test_qwen_inline.jsonl",
                    "args": ["--provider", "ollama", "--model", "qwen2.5:3b", "--refusal", "inline"]},
    "qwen_cascade": {"dev": "answers_v2_dev_v2_k10_cascade.jsonl", "test": "answers_v2_test_cascade.jsonl",
                     "args": ["--provider", "ollama", "--model", "qwen2.5:3b", "--refusal", "cascade"]},
    "gemini_inline": {"dev": "answers_v2_dev_gemini.jsonl", "test": "answers_v2_test_gemini.jsonl",
                      "args": ["--provider", "gemini", "--model", "gemini-3.1-flash-lite", "--refusal", "inline"]},
}
TARGET_CORRECT, TARGET_WRONG = 0.95, 0.05


def rows(name: str) -> list[dict]:
    path = RESULTS / name
    return [json.loads(line) for line in path.open()] if path.exists() else []


def n_questions(split: str) -> int:
    return sum(q["split"] == split and q["verified"] for q in map(json.loads, QUESTIONS.open()))


def metrics(rs: list[dict], chunks: dict) -> dict:
    from answer_eval import scores
    s = scores(rs, chunks)
    unans, ans = s["refusal_accuracy"][1], s["false_refusal_rate"][1]
    return {"correct_refusals": s["refusal_accuracy"][0], "unanswerable": unans,
            "wrong_refusals": s["false_refusal_rate"][0], "answerable": ans,
            "correct_refusal_rate": s["refusal_accuracy"][0] / unans, "wrong_refusal_rate": s["false_refusal_rate"][0] / ans,
            "citation_correctness": s["citation_correctness"][0] / max(s["citation_correctness"][1], 1),
            "median_total_ms": statistics.median(r["timings_ms"]["total"] for r in rs)}


def pick(table: dict[str, dict]) -> tuple[str, str]:
    """Mari's refusal preference (9 Dec): answering wrongly is worse than refusing wrongly. Setups meeting both
    refusal targets win, then higher citation correctness, then lower latency. If none meets both: more correct
    refusals; equal counts go to fewer wrong refusals, then citations, then latency."""
    both = {k: m for k, m in table.items()
            if m["correct_refusal_rate"] >= TARGET_CORRECT and m["wrong_refusal_rate"] <= TARGET_WRONG}
    if both:
        best = max(both, key=lambda k: (both[k]["citation_correctness"], -both[k]["median_total_ms"]))
        return best, "meets both refusal targets; then citation correctness, then latency"
    best = min(table, key=lambda k: (-table[k]["correct_refusals"], table[k]["wrong_refusals"],
                                     -table[k]["citation_correctness"], table[k]["median_total_ms"]))
    return best, "no setup meets both refusal targets: most correct refusals, then fewest wrong refusals"


def choose() -> dict:
    from answer_eval import load_chunks
    chunks = load_chunks("legal_unit")
    need = n_questions("dev")
    table = {}
    for name, setup in SETUPS.items():
        rs = [r for r in rows(setup["dev"]) if r["split"] == "dev"]
        if len(rs) < need:
            raise SystemExit(f"{setup['dev']}: {len(rs)} of {need} dev rows; finish the dev answers first")
        table[name] = metrics(rs, chunks)
    best, why = pick(table)
    out = {"chosen": best, "rule": why, "dev": table}
    CHOICE.write_text(json.dumps(out, indent=1) + "\n")
    print("| setup | correct refusals | wrong refusals | citation correctness | median total ms |\n|---|---|---|---|---|")
    for name, m in table.items():
        print(f"| {name} | {m['correct_refusals']}/{m['unanswerable']} | {m['wrong_refusals']}/{m['answerable']} | "
              f"{m['citation_correctness']:.3f} | {m['median_total_ms']:.0f} |")
    print(f"chosen: {best} ({why}); written to {CHOICE}")
    return out


def step(cmd: list[str], log: Path) -> int:
    """Run one step with its output in `log` (test lines stay out of this terminal); print only its summary lines."""
    log.parent.mkdir(parents=True, exist_ok=True)
    start = log.stat().st_size if log.exists() else 0
    with log.open("a") as f:
        code = subprocess.run(cmd, cwd=ROOT, stdout=f, stderr=subprocess.STDOUT).returncode
    with log.open() as f:  # only this run's lines, not those of earlier runs in the same log
        f.seek(start)
        new = f.read().splitlines()
    tail = [line for line in new[-25:] if not line.startswith(("q", "Loading", "Warning"))]
    print("\n".join(tail[-14:]))
    return code


def paused(code: int = QUOTA_EXIT) -> None:
    print("S15 PAUSED: Gemini overloaded (503), run again later" if code == BUSY_EXIT
          else "S15 PAUSED: quota, run again after 09:00 Rome")
    sys.exit(code)


def spot_export(answers: list[dict], verdicts: list[dict]) -> None:
    """20 judged answers (first by id) for Claude (chat) to label, with the same columns as eval/labels.csv."""
    from answer_eval import context_text, load_chunks
    chunks = load_chunks("legal_unit")
    judged = {v["id"] for v in verdicts}
    items = sorted((r for r in answers if r["id"] in judged), key=lambda r: int(r["id"][1:]))[:N_SPOT]
    with LABELS_V2.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "question", "context", "answer", "faithful"])
        for r in items:
            w.writerow([r["id"], r["question"], context_text(r["context"], chunks), r["answer"], ""])
    print(f"wrote {len(items)} items to {LABELS_V2} for Claude (chat) to label")


def spot_score() -> None:
    from judge import cohen_kappa
    choice = json.loads(CHOICE.read_text())
    verdicts = {v["id"]: v["judge_faithful"] for v in rows(f"judge_v2_{choice['chosen']}.jsonl")}
    labels = [r for r in csv.DictReader(LABELS_V2.open()) if r["faithful"].strip() in ("0", "1")]
    if len(labels) < N_SPOT:
        raise SystemExit(f"{LABELS_V2}: {len(labels)} of {N_SPOT} items labelled")
    ref, jud = [int(r["faithful"]) for r in labels], [verdicts[r["id"]] for r in labels]
    agree = sum(a == b for a, b in zip(ref, jud))
    print(f"spot check, {len(ref)} items, reference labels by Claude (chat), judge {choice['chosen']}'s judge: "
          f"agreement {agree / len(ref):.3f} ({agree}/{len(ref)}), cohen kappa {cohen_kappa(ref, jud):.3f}")


def resume() -> None:
    py = [sys.executable]
    gem = SETUPS["gemini_inline"]
    if len([r for r in rows(gem["dev"]) if r["split"] == "dev"]) < n_questions("dev"):
        print("== step 1: dev answers, gemini-3.1-flash-lite")
        code = step(py + ["eval/answer_eval.py", *COMMON, *gem["args"], "--split", "dev", "--out",
                          str(RESULTS / gem["dev"])], ROOT / "logs" / "s15" / "dev_gemini.log")
        if code in (QUOTA_EXIT, BUSY_EXIT):
            paused(code)
        if code:
            raise SystemExit(f"step 1 failed (exit {code})")
    print("== step 2: choice on dev")
    chosen = choose()["chosen"]
    setup = SETUPS[chosen]
    if len(rows(setup["test"])) < n_questions("test"):
        print(f"== step 3: v2 test answers, {chosen} (aggregates only)")
        if setup["args"][1] == "ollama":
            subprocess.run(["make", "llm-up"], cwd=ROOT, check=True)
        code = step(py + ["eval/answer_eval.py", *COMMON, *setup["args"], "--split", "validation", "--out",
                          str(RESULTS / setup["test"])],
                    ROOT / "logs" / "s15" / f"test_{chosen}.log")
        if code in (QUOTA_EXIT, BUSY_EXIT):
            paused(code)
        if code:
            raise SystemExit(f"step 3 failed (exit {code})")
    answers = rows(setup["test"])
    answered = [r for r in answers if not r["refused"]]
    verdicts_file = RESULTS / f"judge_v2_{chosen}.jsonl"
    if len(rows(verdicts_file.name)) < len(answered):
        print(f"== step 4: judge (gemini-3.6-flash) on {len(answered)} answered test answers of {chosen}")
        code = step(py + ["eval/judge.py", "--answers", str(RESULTS / setup["test"]), "--out", str(verdicts_file)],
                    ROOT / "logs" / "s15" / f"judge_{chosen}.log")
        if code in (QUOTA_EXIT, BUSY_EXIT):
            paused(code)
        if code:
            raise SystemExit(f"step 4 failed (exit {code})")
    verdicts = rows(verdicts_file.name)
    if not LABELS_V2.exists():
        print("== step 5: spot-check file")
        spot_export(answers, verdicts)
    k = sum(v["judge_faithful"] for v in verdicts)
    print(f"judged faithful ({chosen}, test): {k / len(verdicts):.3f} ({k}/{len(verdicts)})")
    print("S15 DONE (spot check: label eval/labels_v2.csv, then python eval/s15.py spot-score)")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=("resume", "choose", "spot-score"))
    args = ap.parse_args()
    sys.path.insert(0, str(EVAL))
    {"resume": resume, "choose": choose, "spot-score": spot_score}[args.command]()


if __name__ == "__main__":
    main()
