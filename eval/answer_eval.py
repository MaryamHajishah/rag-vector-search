"""Answer the test questions and score citations and refusals; write the 20 items for Mari's blind labels.

    python eval/answer_eval.py

Runs answer() with the settings in .env (default generator: Ollama) on every verified test question and
writes eval/results/answers.jsonl (overwritten each run).
- citation correctness, over answerable questions that were answered: share with at least one cited chunk
  covering an expected article and no cited id outside the context;
- refusal accuracy: share of unanswerable questions refused; false refusal rate: share of answerable ones refused.
Then writes eval/labels.csv: 20 answered items with an empty `faithful` column, no judge output. The test split
has 20 questions, so when fewer than 20 are answered, dev questions (in id order) fill the rest; their answers
are stored with split "dev" and never enter the metrics.
"""
import collections
import csv
import json
from pathlib import Path

from rvs.generate.answer import ROOT, answer, settings

EVAL = Path(__file__).parent
QUESTIONS = EVAL / "questions.jsonl"
ANSWERS = EVAL / "results" / "answers.jsonl"
LABELS = EVAL / "labels.csv"
N_LABELS = 20


def load_chunks(strategy: str) -> dict:
    """chunk_id -> chunk (text, articles), from the chunk file the store was built from."""
    return {c["chunk_id"]: c for c in map(json.loads, (ROOT / "data" / "chunks" / f"{strategy}.jsonl").open())}


def citation_correct(row: dict, chunks: dict) -> bool:
    cited_articles = {a for cid in row["citations"] for a in chunks[cid]["articles"]}
    return bool(cited_articles & set(row["expected_articles"])) and not row["invalid_citations"]


def scores(rows: list[dict], chunks: dict) -> dict:
    """(hits, total) per metric, on one split's rows."""
    answerable = [r for r in rows if r["expected_articles"]]
    unanswerable = [r for r in rows if not r["expected_articles"]]
    answered = [r for r in answerable if not r["refused"]]
    return {"citation_correctness": (sum(citation_correct(r, chunks) for r in answered), len(answered)),
            "refusal_accuracy": (sum(r["refused"] for r in unanswerable), len(unanswerable)),
            "false_refusal_rate": (len(answerable) - len(answered), len(answerable))}


def run(q: dict, s: dict) -> dict:
    r = answer(q["question"])
    row = {"id": q["id"], "split": q["split"], "question": q["question"], "expected_articles": q["expected_articles"],
           **{k: s[k] for k in ("provider", "model", "store", "index", "strategy", "mode", "threshold")}, **r}
    print(f"{q['id']} {q['split']:4} {'refused (' + r['refusal_reason'] + ')' if r['refused'] else 'answered'} "
          f"| top {r['top_score']} | cited {r['citations']} invalid {r['invalid_citations']} "
          f"| generate ms {r['timings_ms']['generate']}", flush=True)
    return row


def write_labels(items: list[dict], chunks: dict) -> None:
    if LABELS.exists() and any(r["faithful"].strip() for r in csv.DictReader(LABELS.open())):
        raise SystemExit(f"{LABELS} already has labels; not overwriting them")
    with LABELS.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "question", "context", "answer", "faithful"])
        for r in items:
            context = "\n\n".join(f"[{cid}] {chunks[cid]['text']}" for cid in r["context"])
            w.writerow([r["id"], r["question"], context, r["answer"], ""])


def main() -> None:
    s = settings()
    qs = [q for q in map(json.loads, QUESTIONS.open()) if q["verified"]]
    chunks = load_chunks(s["strategy"])
    rows = [run(q, s) for q in qs if q["split"] == "test"]
    answered = [r for r in rows if not r["refused"]]
    for q in (q for q in qs if q["split"] == "dev"):
        if len(answered) >= N_LABELS:
            break
        rows.append(run(q, s))
        if not rows[-1]["refused"]:
            answered.append(rows[-1])
    ANSWERS.parent.mkdir(exist_ok=True)
    with ANSWERS.open("w") as f:
        f.writelines(json.dumps(r) + "\n" for r in rows)

    test = [r for r in rows if r["split"] == "test"]
    n_ans = sum(bool(r["expected_articles"]) for r in test)
    print(f"\ntest split: {len(test)} questions ({n_ans} answerable, {len(test) - n_ans} unanswerable) | "
          f"{s['provider']} {s['model']} | {s['strategy']} {s['store']} {s['index']} {s['mode']} | "
          f"threshold {s['threshold']}")
    for name, (hits, total) in scores(test, chunks).items():
        print(f"{name}: {hits / total:.3f} ({hits}/{total})" if total else f"{name}: n/a (0)")
    wrong = [r["id"] for r in test if r["expected_articles"] and not r["refused"] and not citation_correct(r, chunks)]
    print(f"citation not correct: {wrong}")
    print(f"refusal reasons (test): {dict(collections.Counter(r['refusal_reason'] for r in test if r['refused']))}")
    print(f"wrote {len(rows)} answers to {ANSWERS}")

    items = answered[:N_LABELS]
    write_labels(items, chunks)
    n_dev = sum(r["split"] == "dev" for r in items)
    print(f"wrote {len(items)} items to {LABELS} ({len(items) - n_dev} test, {n_dev} dev): "
          f"{[r['id'] for r in items]}")


if __name__ == "__main__":
    main()
