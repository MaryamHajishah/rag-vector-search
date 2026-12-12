"""Score the stored dev answers of setups A and B again and compare with the numbers recorded when B was chosen.

    python eval/regression.py                  # make regression: exit 1 if any number differs; no model call
    python eval/regression.py --write-records  # also write one run record per setup (runs/)

A and B are the setups of docs/decisions/0006 (one chunk per article; whole units). The questions come through the
loader, the rows from eval/results/ (not in the repository, so this runs only where the answers were made), the labels
from eval/correctness_v2_dev.csv, and the recorded numbers from eval/results/s15b_choice.json. Every field is compared
exactly: counts, rates, context recall, tokens, times and correctness labels.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))  # the eval scripts are siblings, not a package
import stats  # noqa: E402
from answer_eval import SETTINGS, load_chunks, models, setup, with_intervals  # noqa: E402
from s15b import CHOICE, QUESTIONS, RESULTS, SETUPS, all_runs, label_counts, metrics  # noqa: E402

from rvs.eval.runs import dataset, record, rows_file  # noqa: E402
from rvs.eval.schema import load_questions  # noqa: E402

COMPARED = ("A", "B")


def row_settings(row: dict) -> dict:
    """The settings saved in a row. Setup A was answered before whole-unit context existed, so it has no `expand`."""
    return {"expand": "off", "expand_top": 10} | {k: row[k] for k in SETTINGS if k in row}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write-records", action="store_true", help="write a run record for each setup")
    args = ap.parse_args()
    questions = {q["id"]: q for q in load_questions(QUESTIONS, schema="v2")}
    dev = [q for q in questions.values() if q["split"] == "dev" and q["verified"]]
    chunks, runs, recorded = load_chunks("legal_unit"), all_runs(questions), json.loads(CHOICE.read_text())["dev"]
    labels = label_counts(runs)
    different = 0
    for name in COMPARED:
        rows = runs[name]
        new = metrics(rows, chunks, questions) | labels[name]
        wrong = {k: (recorded[name].get(k), new.get(k)) for k in recorded[name] | new if recorded[name].get(k) != new.get(k)}
        different += len(wrong)
        print(f"setup {name}, {len(rows)} dev rows: {len(new)} numbers, {len(wrong)} different from the record {wrong or ''}")
        reported = with_intervals(rows, chunks) | {"fully_correct": stats.rate(labels[name]["correct"], new["answerable"])}
        for metric, m in reported.items():
            print(f"  {metric}: {m['text']}")
        if args.write_records:
            s = row_settings(rows[0])
            with record("regression", f"{name}: {setup(s)}", models(s), {k: s[k] for k in SETTINGS} | {"model_calls": "none, stored rows"},
                        dataset(QUESTIONS, dev, "dev")) as r:
                r |= {"metrics": reported, "outcomes": rows_file(RESULTS / SETUPS[name]) | {"rows": len(rows)}}
    print("identical" if not different else f"DIFFERENT: {different} numbers")
    raise SystemExit(1 if different else 0)


if __name__ == "__main__":
    main()
