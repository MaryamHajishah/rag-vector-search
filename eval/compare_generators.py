"""Compare the generators on the test questions: same retrieval, prompt and refusal threshold, different LLM.

    python eval/compare_generators.py --look N                  # print the table
    python eval/compare_generators.py --look N --write-results  # and put it between the gen-compare markers in RESULTS.md

The v1 test questions are validation questions now, so the table needs a logged look. Its last result is in RESULTS.md.

Reads the qwen files (answers.jsonl, judge_run1.jsonl) and, when they exist, the Gemini answers file and its judge
file; only test-split rows count (judge_run1 also holds dev items). "Judged faithful" is the judge's verdict, not a
human label. Metric definitions are in eval/answer_eval.py. A missing file shows "pending" in its cells.
"""
import argparse
import json
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))  # answer_eval is a sibling script, not a package
from answer_eval import load_chunks, scores  # noqa: E402

from rvs.eval.splits import require_look  # noqa: E402

EVAL = Path(__file__).parent
RESULTS_MD = EVAL.parent / "RESULTS.md"
RESULTS = EVAL / "results"
START, END = "<!-- gen-compare:start -->", "<!-- gen-compare:end -->"
GENERATORS = [  # label, answers file, judge verdicts file
    ("qwen2.5:3b (Ollama, local)", "answers.jsonl", "judge_run1.jsonl"),
    ("gemini-3.1-flash-lite (API)", "answers_gemini-3.1-flash-lite.jsonl",
     "judge_gemini-3.1-flash-lite_answers.jsonl"),
]
NO_ANSWERS = "pending (answers not generated yet)"
NO_JUDGE = "pending (judge runs after the 09:00 quota reset)"
COLUMNS = ("Generator", "Answered", "Citation correctness", "Refusal accuracy", "False refusal rate",
           "Judged faithful", "Median generation ms")


def read(path: Path) -> list[dict] | None:
    return [json.loads(line) for line in path.open()] if path.exists() else None


def share(hits: int, total: int) -> str:
    return f"{hits / total:.3f} ({hits}/{total})" if total else "n/a"


def row(label: str, answers: list[dict] | None, verdicts: list[dict] | None, chunks: dict) -> list[str]:
    """One table row, cells in COLUMNS order."""
    if answers is None:
        return [label] + [NO_ANSWERS] * (len(COLUMNS) - 1)
    test = [r for r in answers if r["split"] == "test"]
    ids = {r["id"] for r in test}
    s = scores(test, chunks)
    generate = [r["timings_ms"]["generate"] for r in test if r["timings_ms"]["generate"] is not None]
    if verdicts is None:
        faithful = NO_JUDGE
    else:
        mine = [v["judge_faithful"] for v in verdicts if v["id"] in ids]
        faithful = share(sum(mine), len(mine))
    return [label, f"{sum(not r['refused'] for r in test)}/{len(test)}"] + [
        share(*s[k]) for k in ("citation_correctness", "refusal_accuracy", "false_refusal_rate")] + [
        faithful, f"{statistics.median(generate):.0f}" if generate else "n/a"]


def table(generators=GENERATORS, results: Path = RESULTS, chunks: dict | None = None) -> str:
    chunks = chunks if chunks is not None else load_chunks("legal_unit")
    lines = ["| " + " | ".join(COLUMNS) + " |", "|" + "---|" * len(COLUMNS)]
    for label, answers, judge in generators:
        lines.append("| " + " | ".join(row(label, read(results / answers), read(results / judge), chunks)) + " |")
    return "\n".join(lines)


def write_results(text: str, path: Path = RESULTS_MD) -> None:
    """Replace what is between the markers (the markers stay); stop when they are missing."""
    old = path.read_text()
    if START not in old or END not in old:
        raise SystemExit(f"{path}: no {START} ... {END} markers")
    head, tail = old.split(START, 1)[0], old.split(END, 1)[1]
    path.write_text(f"{head}{START}\n{text}\n{END}{tail}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write-results", action="store_true", help="also update RESULTS.md between its markers")
    ap.add_argument("--look", type=int, metavar="N", help="a look logged in docs/LOOKS.md")
    args = ap.parse_args()
    require_look(args.look)
    text = table()
    print(text)
    if args.write_results:
        write_results(text)
        print(f"written to {RESULTS_MD}")


if __name__ == "__main__":
    main()
