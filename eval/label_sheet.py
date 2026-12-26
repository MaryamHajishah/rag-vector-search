"""The blind sheet for labelling the dev responses, and the split of the dev questions for the judge (record 0028).

    python eval/label_sheet.py      # no model call; running it again gives the same files

Reads the dev responses of the setups v1 and B (eval/respond.py) and writes:
- eval/labels/dev_sheet.jsonl: one row per response that needs a label, shuffled. Nothing in it names the setup, the
  model, the prompt or the size of the context. Identical responses to one question are one row.
- eval/results/label_key.json: row id -> setups. Not in the repository, and not to be opened before the labels are done.
- eval/labels/dev_split.json: 30 calibration and 80 test questions, so both responses to a question are on one side.

The sheet is made from dataset v3.0 and stays as it was labelled. What dataset v3.1 adds has its own sheet (eval/core_labels.py).

Left out of the sheet: responses that code recognises as refusals (below the floor, or the model's NOT_COVERED). The user
sees the same fixed sentence for all of them. Their counts are printed.
"""
import collections
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))  # the eval scripts are siblings, not a package
from answer_eval import load_chunks  # noqa: E402
from respond import EVAL, RESULTS, SETUPS, gold, outcomes, responses_path  # noqa: E402

LABELS = EVAL / "labels"
KEY = RESULTS / "label_key.json"
SHEET_SEED = "20261223"
SPLIT_SEED = "20261223-split"
CALIBRATION = {True: 20, False: 10}   # answerable, unanswerable; the other 80 questions are the test side


def sheet(questions: list[dict], responses: dict[str, list[dict]], chunks: dict) -> tuple[list[dict], dict[str, list[str]]]:
    """(rows, key). Responses are merged when text and resolved citations are the same: an id can be in the context of
    one setup and not of the other, and then the two need their own labels."""
    by_id, setups = {q["id"]: q for q in questions}, collections.defaultdict(list)
    for name, rows in responses.items():
        if collections.Counter(r["id"] for r in rows) != collections.Counter(list(by_id)):
            raise SystemExit(f"setup {name} does not have exactly one response to each dev question; finish eval/respond.py first")
        for r in rows:
            if r["question"] != by_id[r["id"]]["question"]:
                raise SystemExit(f"setup {name} answered another wording of {r['id']}")
            if not r["refused"]:
                setups[r["id"], r["answer"], tuple(r["citations"]), tuple(r["invalid_citations"])].append(name)
    order = sorted(setups)
    random.Random(SHEET_SEED).shuffle(order)
    out, key = [], {}
    for n, response in enumerate(order, 1):
        qid, text, cited, invalid = response
        q, row_id = by_id[qid], f"row-{n:03}"
        out.append({"row": row_id, "id": qid, "question": q["question"], "answerable": q["answerable"], "type": q["type"],
                    "key_facts": q["key_facts"], "reference_answer": q["reference_answer"],
                    "unanswerable_reason": q.get("unanswerable_reason"), "response": text,
                    "cited": [{"id": c, "text": chunks[c]["text"]} for c in cited], "invalid_ids": list(invalid)})
        key[row_id] = sorted(setups[response])
    return out, key


def quotas(sizes: dict[str, int], total: int) -> dict[str, int]:
    """`total` shared out in proportion to the sizes; the places left after rounding down go to the largest remainders."""
    exact = {t: total * n / sum(sizes.values()) for t, n in sizes.items()}
    out = {t: int(x) for t, x in exact.items()}
    for t in sorted(sizes, key=lambda t: (out[t] - exact[t], t))[:total - sum(out.values())]:
        out[t] += 1
    return out


def split_questions(questions: list[dict]) -> dict[str, list[str]]:
    """Calibration and test ids: a random draw from each type, as many as its share of the questions."""
    rng, chosen = random.Random(SPLIT_SEED), set()
    for answerable, total in CALIBRATION.items():
        ids = collections.defaultdict(list)
        for q in questions:
            if q["answerable"] == answerable:
                ids[q["type"]].append(q["id"])
        for t, n in sorted(quotas({t: len(i) for t, i in ids.items()}, total).items()):
            chosen |= set(rng.sample(sorted(ids[t]), n))
    return {"calibration": sorted(chosen), "test": sorted(q["id"] for q in questions if q["id"] not in chosen)}


def main() -> None:
    _, questions, version = gold("dev", version="v3.0")
    missing = [name for name in SETUPS if not responses_path("dev", name).exists()]
    if missing:
        raise SystemExit(f"no dev responses of {missing}; run eval/respond.py first")
    responses = {name: [json.loads(line) for line in responses_path("dev", name).open()] for name in SETUPS}
    rows, key = sheet(questions, responses, load_chunks("legal_unit"))
    split = split_questions(questions)
    LABELS.mkdir(exist_ok=True)
    (LABELS / "dev_sheet.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
    KEY.write_text(json.dumps(key, indent=1) + "\n")
    (LABELS / "dev_split.json").write_text(json.dumps({"dataset": version, "seed": SPLIT_SEED, **split}, indent=1) + "\n")

    for name, r in responses.items():
        print(f"setup {name}: {len(r)} responses | {outcomes(r)} | rows in the sheet {sum(name in s for s in key.values())}")
    side = {i: s for s, ids in split.items() for i in ids}
    print(f"sheet: {len(rows)} rows, {sum(len(s) > 1 for s in key.values())} of them shared by both setups | "
          f"by side {dict(sorted(collections.Counter(side[r['id']] for r in rows).items()))}")
    for s, ids in split.items():
        types = collections.Counter(q["type"] for q in questions if q["id"] in set(ids))
        print(f"{s}: {len(ids)} questions | {dict(sorted(types.items()))}")


if __name__ == "__main__":
    main()
