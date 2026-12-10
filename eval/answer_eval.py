"""Answer the test questions and score citations and refusals; write the 20 items for Mari's blind labels.

    python eval/answer_eval.py
    python eval/answer_eval.py --provider gemini --model gemini-3.1-flash-lite --out PATH --no-labels

Runs answer() with the settings in .env (default generator: Ollama) on every verified test question and writes
eval/results/answers.jsonl (overwritten each run). --provider and --model override LLM_PROVIDER and the model in .env;
--questions scores another question file (needs --out and --no-labels, so the v1 answers and labels stay);
With --questions each row is saved as it is made, and a rerun with the same --out continues after the saved rows.
When a Gemini call hits the daily quota, no row is saved for that question, no further calls are made, and the run exits
with code 75 without metrics; the same command, run after the reset, answers only the missing questions.
--out changes the output file; --no-labels writes no labels and runs no dev questions.
--split dev scores the dev questions of --questions instead of the test ones (Subplan 14 tunes on dev).
--k, --prompt, --refusal, --floor and --citation override ANSWER_K, PROMPT_VERSION, REFUSAL_DESIGN, REFUSAL_THRESHOLD
and CITATION_PASS.
- partial-answer rate: share of answered questions whose answer ends with a "Not covered:" line (prompt v2);
- answered without citation: share of answered questions with no valid cited id (after the one retry);
- context recall@k: share of expected articles among the k articles passed to the LLM, over answerable questions;
- missing-figure claims (dev ids printed): answered answers, on questions without answer_type no_fixed_value, that say
  the passages or the regulation do not set, state, specify or fix a figure, limit or deadline (MISSING_FIGURE).
--expand overrides CONTEXT_EXPAND (unit: whole articles, recitals and annex sections as context, Gemini only);
--expand-top overrides CONTEXT_EXPAND_TOP (only the first N hits are expanded).
- citation correctness, over answerable questions that were answered: share with at least one cited chunk
  covering an expected article and no cited id outside the context. Citations are parsed again from the answer text:
  "resolved" (the default) counts a context chunk id plus a point ([MDR:art:7:a]) as that chunk (Mari, 10 Dec),
  "strict" counts it as an id outside the context;
- refusal accuracy: share of unanswerable questions refused; false refusal rate: share of answerable ones refused.
Then writes eval/labels.csv: 20 answered items with an empty `faithful` column, no judge output. The test split
has 20 questions, so when fewer than 20 are answered, dev questions (in id order) fill the rest; their answers
are stored with split "dev" and never enter the metrics.
"""
import argparse
import collections
import csv
import json
import os
import re
import statistics
from pathlib import Path

from rvs.generate.answer import BUSY_EXIT, GEMINI_429, GEMINI_CALLS, ROOT, GeminiBusy, answer, parse_citations, settings
from rvs.sealed import refuse_final

EVAL = Path(__file__).parent
QUESTIONS = EVAL / "questions.jsonl"
ANSWERS = EVAL / "results" / "answers.jsonl"
LABELS = EVAL / "labels.csv"
N_LABELS = 20
QUOTA_EXIT = 75   # exit code when Gemini's daily quota stops a run (EX_TEMPFAIL); make s15-resume reads it
SETTINGS = ("provider", "model", "store", "index", "strategy", "mode", "threshold", "k", "prompt", "refusal", "citation",
            "grey_high", "expand", "expand_top")
# A claim that a figure, limit or deadline is not set. Checked on the Subplan 15 dev rows (gemini-3.1-flash-lite,
# prompt v2): it finds q03, q09, q43 and q71, and among no_fixed_value questions only q91 and q97, which the metric
# leaves out because "no fixed figure" is their correct answer.
MISSING_FIGURE = re.compile(
    r"(?i)\b(?:(?:do|does|did)\s+not\s+(?:set|state|specify|fix|provide|contain|mention|define|establish|include)"
    r"|(?:sets?|states?|specif(?:y|ies)|fix(?:es)?|provides?|establish(?:es)?)\s+no)\b"
    r"[^.\[]{0,60}?\b(?:figures?|limits?|deadlines?|maximum|minimum|amounts?|fines?|dates?|numbers?|periods?"
    r"|percentages?|thresholds?|costs?)\b")


def load_chunks(strategy: str) -> dict:
    """chunk_id -> chunk (text, articles), from the chunk file the store was built from."""
    return {c["chunk_id"]: c for c in map(json.loads, (ROOT / "data" / "chunks" / f"{strategy}.jsonl").open())}


def context_text(ids: list[str], chunks: dict) -> str:
    """The context as the judge and the labels file show it: "[chunk id] text", passages separated by blank lines."""
    return "\n\n".join(f"[{cid}] {chunks[cid]['text']}" for cid in ids)


def citation_correct(row: dict, chunks: dict) -> bool:
    cited_articles = {a for cid in row["citations"] for a in chunks[cid]["articles"]}
    return bool(cited_articles & set(row["expected_articles"])) and not row["invalid_citations"]


def recite(row: dict, resolve: bool) -> dict:
    """The row with its citations parsed again from the answer text against its context, resolved or strict. Rows
    without answer text or context (hand-made test rows) and refused rows stay as they are."""
    if row["refused"] or "answer" not in row or "context" not in row:
        return row
    valid, invalid = parse_citations(row["answer"], set(row["context"]), resolve)
    return row | {"citations": valid, "invalid_citations": invalid}


def context_recall(row: dict, chunks: dict) -> float:
    return len({a for cid in row["context"] for a in chunks[cid]["articles"]} & set(row["expected_articles"])) \
        / len(row["expected_articles"])


def missing_figure_ids(rows: list[dict], questions: dict[str, dict]) -> list[str]:
    """Ids of answered rows that claim a figure is not set, leaving out no_fixed_value questions."""
    return [r["id"] for r in rows if not r["refused"] and MISSING_FIGURE.search(r["answer"])
            and questions[r["id"]].get("answer_type") != "no_fixed_value"]


def scores(rows: list[dict], chunks: dict) -> dict:
    """(hits, total) per metric, on one split's rows. Context recall is a sum of shares, not a count."""
    answerable = [r for r in rows if r["expected_articles"]]
    unanswerable = [r for r in rows if not r["expected_articles"]]
    answered = [r for r in answerable if not r["refused"]]
    resolved = [recite(r, True) for r in answered]
    return {"citation_correctness": (sum(citation_correct(r, chunks) for r in resolved), len(answered)),
            "citation_correctness_strict": (sum(citation_correct(recite(r, False), chunks) for r in answered),
                                            len(answered)),
            "refusal_accuracy": (sum(r["refused"] for r in unanswerable), len(unanswerable)),
            "false_refusal_rate": (len(answerable) - len(answered), len(answerable)),
            "partial_answer_rate": (sum(r.get("partial", False) for r in answered), len(answered)),
            "answered_without_citation": (sum(not r["citations"] for r in resolved), len(answered)),
            "context_recall": (round(sum(context_recall(r, chunks) for r in answerable), 4), len(answerable))}


def run(q: dict, s: dict) -> dict:
    r = answer(q["question"])
    row = {"id": q["id"], "split": q["split"], "question": q["question"], "expected_articles": q["expected_articles"],
           **{k: s[k] for k in SETTINGS}, **r}
    print(f"{q['id']} {q['split']:4} {'refused (' + r['refusal_reason'] + ')' if r['refused'] else 'answered'} "
          f"| top {r['top_score']} | cited {r['citations']} invalid {r['invalid_citations']} "
          f"| partial {r['partial']} check {r['sufficiency']} retry {r['citation_retry']} "
          f"| generate ms {r['timings_ms']['generate']}", flush=True)
    return row


def run_saved(questions: list[dict], s: dict, out: Path) -> list[dict]:
    """Answer the questions not yet in `out`, appending each row as soon as it is made; stop if `out` has other settings."""
    done = {r["id"]: r for r in map(json.loads, out.open())} if out.exists() else {}
    for r in done.values():
        if any(r.get(k) != s[k] for k in SETTINGS):
            raise SystemExit(f"{out} holds rows made with other settings; use another --out")
    out.parent.mkdir(exist_ok=True)
    waiting, busy = 0, None
    with out.open("a") as f:
        for q in questions:
            if q["id"] not in done:
                try:
                    done[q["id"]] = run(q, s)
                except GeminiBusy as e:  # 503 after all retries: no row saved, stop, resume later
                    busy = e
                    waiting = sum(q["id"] not in done for q in questions)
                    break
                except RuntimeError as e:  # Gemini's daily quota: no row saved and no more calls (rules 10.3, 11.4)
                    if "daily free-tier quota" not in str(e):
                        raise
                    waiting = sum(q["id"] not in done for q in questions)
                    break
                f.write(json.dumps(done[q["id"]]) + "\n")
                f.flush()
    if busy:  # no metrics on a partial set; the same command resumes when Gemini is less busy
        print(f"{busy}\n{waiting} questions left; {len(done)} saved in {out}. Rerun the same command later: it "
              f"answers only the missing questions.")
        print(f"Gemini calls this run: {dict(GEMINI_CALLS)}")
        raise SystemExit(BUSY_EXIT)
    if waiting:  # no metrics on a partial set; the same command resumes after the quota reset
        print(f"{waiting} questions wait for the Gemini daily quota (reset 09:00 Rome); {len(done)} saved in {out}. "
              f"Rerun the same command after the reset: it answers only the missing questions.")
        print(f"Gemini calls this run: {dict(GEMINI_CALLS)}")
        raise SystemExit(QUOTA_EXIT)
    return [done[q["id"]] for q in questions]


def write_labels(items: list[dict], chunks: dict) -> None:
    if LABELS.exists() and any(r["faithful"].strip() for r in csv.DictReader(LABELS.open())):
        raise SystemExit(f"{LABELS} already has labels; not overwriting them")
    with LABELS.open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "question", "context", "answer", "faithful"])
        for r in items:
            w.writerow([r["id"], r["question"], context_text(r["context"], chunks), r["answer"], ""])


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--provider", choices=("ollama", "gemini"), help="override LLM_PROVIDER")
    ap.add_argument("--model", help="override OLLAMA_MODEL or GEMINI_MODEL")
    ap.add_argument("--questions", type=Path, default=QUESTIONS)
    ap.add_argument("--out", type=Path, default=ANSWERS)
    ap.add_argument("--no-labels", action="store_true", help="test questions only, no eval/labels.csv")
    ap.add_argument("--split", choices=("test", "dev"), default="test", help="with --questions: which split to answer")
    ap.add_argument("--k", type=int, help="override ANSWER_K")
    ap.add_argument("--prompt", choices=("v1", "v2", "v3", "v4"), help="override PROMPT_VERSION")
    ap.add_argument("--expand", choices=("off", "unit"), help="override CONTEXT_EXPAND")
    ap.add_argument("--expand-top", type=int, help="override CONTEXT_EXPAND_TOP")
    ap.add_argument("--refusal", choices=("inline", "check", "cascade"), help="override REFUSAL_DESIGN")
    ap.add_argument("--floor", help="override REFUSAL_THRESHOLD")
    ap.add_argument("--citation", choices=("inline", "posthoc"), help="override CITATION_PASS")
    ap.add_argument("--final-exam", action="store_true", help="allow the sealed final questions (Subplan 16 only)")
    args = ap.parse_args()
    if args.questions.resolve() != QUESTIONS.resolve() and (args.out.resolve() == ANSWERS.resolve() or not args.no_labels):
        ap.error("--questions needs --out and --no-labels: answers.jsonl and labels.csv belong to the v1 questions")
    if args.split == "dev" and args.questions.resolve() == QUESTIONS.resolve():
        ap.error("--split dev needs --questions (the v1 file's dev split fills labels instead)")
    for value, name in ((args.k, "ANSWER_K"), (args.prompt, "PROMPT_VERSION"), (args.refusal, "REFUSAL_DESIGN"),
                        (args.floor, "REFUSAL_THRESHOLD"), (args.citation, "CITATION_PASS"), (args.expand, "CONTEXT_EXPAND"),
                        (args.expand_top, "CONTEXT_EXPAND_TOP")):
        if value is not None:
            os.environ[name] = str(value)
    if args.provider:
        os.environ["LLM_PROVIDER"] = args.provider
    if args.model:
        os.environ["OLLAMA_MODEL" if os.environ.get("LLM_PROVIDER", "ollama") == "ollama" else "GEMINI_MODEL"] = args.model
    s = settings()
    qs = [json.loads(line) for line in args.questions.open()]
    refuse_final(qs, args.final_exam)
    qs = [q for q in qs if q["verified"]]
    chunks = load_chunks(s["strategy"])
    v2 = args.questions.resolve() != QUESTIONS.resolve()
    test_qs = [q for q in qs if q["split"] == args.split]
    rows = run_saved(test_qs, s, args.out) if v2 else [run(q, s) for q in test_qs]
    answered = [r for r in rows if not r["refused"]]
    for q in (q for q in qs if q["split"] == "dev" and not args.no_labels):
        if len(answered) >= N_LABELS:
            break
        rows.append(run(q, s))
        if not rows[-1]["refused"]:
            answered.append(rows[-1])
    args.out.parent.mkdir(exist_ok=True)
    if not v2:
        with args.out.open("w") as f:
            f.writelines(json.dumps(r) + "\n" for r in rows)

    test = [r for r in rows if r["split"] == args.split]
    n_ans = sum(bool(r["expected_articles"]) for r in test)
    print(f"\n{args.split} split: {len(test)} questions ({n_ans} answerable, {len(test) - n_ans} unanswerable) | "
          f"{s['provider']} {s['model']} | {s['strategy']} {s['store']} {s['index']} {s['mode']} | "
          f"floor {s['threshold']} | k {s['k']} | prompt {s['prompt']} | refusal {s['refusal']}")
    for name, (hits, total) in scores(test, chunks).items():
        print(f"{name}: {hits / total:.3f} ({hits}/{total})" if total else f"{name}: n/a (0)")
    if v2 and args.split == "test":
        v1_ids = {q["id"] for q in map(json.loads, QUESTIONS.open())}
        print("without the v1 test questions:")
        for name, (hits, total) in scores([r for r in test if r["id"] not in v1_ids], chunks).items():
            print(f"  {name}: {hits / total:.3f} ({hits}/{total})" if total else f"  {name}: n/a (0)")
    by_id = {q["id"]: q for q in qs}
    answered_rows = [r for r in test if not r["refused"]]
    figure = missing_figure_ids(test, by_id)
    print(f"missing-figure claims: {len(figure)} of {len(answered_rows)} answered")
    if args.split == "dev":  # question ids only for dev: test stays held out (rules 11.1)
        wrong = [r["id"] for r in test if r["expected_articles"] and not r["refused"] and not citation_correct(recite(r, True), chunks)]
        print(f"citation not correct: {wrong}")
        print(f"missing-figure claims (ids): {figure}")
    tin = [r["tokens_in"] for r in answered_rows if r["tokens_in"]]
    if tin:
        print(f"tokens_in over {len(tin)} answered: median {statistics.median(tin):.0f} max {max(tin)} | "
              f"per-minute 429s this run: {dict(GEMINI_429)}")
    print(f"refusal reasons ({args.split}): {dict(collections.Counter(r['refusal_reason'] for r in test if r['refused']))}")
    for part in ("check", "generate", "posthoc"):
        ms = [r["timings_ms"].get(part) for r in test if r["timings_ms"].get(part) is not None]
        if ms:
            print(f"{part} ms over {len(ms)} questions ({args.split}): min {min(ms):.0f} median {statistics.median(ms):.0f} "
                  f"max {max(ms):.0f}")
    if s["refusal"] == "cascade":
        grey = [r for r in test if r.get("sufficiency")]
        print(f"cascade: grey zone {len(grey)} of {len(test)} ({s['cascade_model']} calls in these rows; resumed rows were "
              f"not called again) | labels {dict(collections.Counter(r['sufficiency'] for r in grey))}")
    print(f"Gemini calls this run: {dict(GEMINI_CALLS)}")
    print(f"wrote {len(rows)} answers to {args.out}")
    if args.no_labels:
        return

    items = answered[:N_LABELS]
    write_labels(items, chunks)
    n_dev = sum(r["split"] == "dev" for r in items)
    print(f"wrote {len(items)} items to {LABELS} ({len(items) - n_dev} test, {n_dev} dev): "
          f"{[r['id'] for r in items]}")


if __name__ == "__main__":
    main()
