"""The labels of the cores (docs/EVAL.md, section 4): is the needed part of a `partly` key fact there when the whole fact is not?

    python eval/core_labels.py      # writes the sheet; no model call; running it again gives the same file

Reads the dev reference labels and the key facts of dataset v3.1, and writes eval/labels/dev_core_sheet.jsonl: one row per
key fact with the mark `partly` and the status `missing`, in responses whose strict label is `partly_correct`. Only these need
one more label for protocol v3.1: a fact marked `needed` keeps its status, and a response that is incorrect in the strict
sense stays incorrect. A row has the question, the core and the response, in shuffled order, and nothing that names the setup.
Its id is made of the row of the label sheet and the number of the key fact, for example row-014-K2.

The annotator writes eval/labels/dev_core_reference.jsonl: `row`, `core` (`covered` or `missing`) and `reason`. with_cores()
adds these labels to the reference labels, and stops when one is missing.
"""
import collections
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))  # the eval scripts are siblings, not a package
from judge_v3 import derive, read  # noqa: E402
from label_sheet import LABELS  # noqa: E402
from respond import gold  # noqa: E402

SHEET, CORES = LABELS / "dev_core_sheet.jsonl", LABELS / "dev_core_reference.jsonl"
SHEET_SEED = "20261225-cores"
VALUES = ("covered", "missing")


def core_rows(questions: list[dict], sheet: dict[str, dict], reference: dict[str, dict]) -> list[dict]:
    """The sheet. `questions` have marked key facts; `sheet` and `reference` are by row of the label sheet."""
    facts, out = {q["id"]: q["key_facts"] for q in questions}, []
    for row, labels in sorted(reference.items()):
        r, marked = sheet[row], facts[labels["id"]]
        if [f["fact"] for f in r["key_facts"]] != [f["fact"] for f in marked]:
            raise SystemExit(f"{row}: the labels were made for other key facts than those of the dataset")
        if derive(r["answerable"], labels)[0] == "partly_correct":
            out += [{"row": f"{row}-{label['id']}", "question": r["question"], "core": fact["core"], "response": r["response"]}
                    for label, fact in zip(labels["key_facts"], marked, strict=True)
                    if fact["mark"] == "partly" and label["status"] == "missing"]
    random.Random(SHEET_SEED).shuffle(out)
    return out


def with_cores(reference: dict[str, dict], expected: list[dict], cores: list[dict]) -> dict[str, dict]:
    """The reference labels with `core` in each key fact of the sheet, as derive() needs them for protocol v3.1.
    `expected` are the rows of the sheet, `cores` the labels."""
    wanted, given = {r["row"] for r in expected}, collections.Counter(r["row"] for r in cores)
    if missing := sorted(wanted - set(given)):
        raise SystemExit(f"{len(missing)} of {len(wanted)} cores have no label: {missing[:5]}")
    if wrong := sorted({i for i, n in given.items() if n > 1 or i not in wanted}
                       | {r["row"] for r in cores if r["core"] not in VALUES}):
        raise SystemExit(f"core labels that are repeated, not in the sheet or not one of {VALUES}: {wrong[:5]}")
    value = {r["row"]: r["core"] for r in cores}
    return {row: labels | {"key_facts": [f | ({"core": value[key]} if (key := f"{row}-{f['id']}") in value else {})
                                         for f in labels["key_facts"]]} for row, labels in reference.items()}


def main() -> None:
    _, questions, version = gold("dev", version="v3.1")
    sheet, reference = ({r["row"]: r for r in read(LABELS / f)} for f in ("dev_sheet.jsonl", "dev_reference.jsonl"))
    if set(sheet) != set(reference):
        raise SystemExit("the sheet and the reference labels do not have the same rows")
    rows = core_rows(questions, sheet, reference)
    SHEET.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    responses = {r["row"].rsplit("-", 1)[0] for r in rows}
    print(f"{SHEET.name}: {len(rows)} cores to label, in {len(responses)} responses, dataset {version}")


if __name__ == "__main__":
    main()
