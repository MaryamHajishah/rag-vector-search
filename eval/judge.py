"""LLM judge: Gemini JUDGE_MODEL rates each answer in eval/labels.csv as faithful (1) or not (0), blind to the label.

    python eval/judge.py                                # labels mode: eval/labels.csv against the reference labels
    python eval/judge.py --answers PATH --out PATH      # answers mode: every answered item of an answers file, no labels

The judge gets only the question, the context passages and the answer, never the `faithful` column. The reference
labels were made by Claude (claude.ai chat), not by a person, so agreement and Cohen's kappa here measure
Claude-Gemini agreement, not the judge's accuracy against a human. One call per item, free tier (cost 0);
results go to eval/results/judge.jsonl (overwritten each run).

Answers mode writes each verdict to --out as it is made and skips ids already there, so a retry after a quota error
never judges an item twice (and never spends a second request on it). Prints the judged-faithful share.

Answers to validation questions are judged only as a logged look (--look N), answers to final questions only with
--final-exam (rvs.eval.splits). eval/labels.csv has answers to 10 validation questions, so labels mode needs a look too.
Verdicts are printed one by one for dev only.

Both modes write a run record (runs/<run_id>.json). Replies come from cache/llm/ when the same item was judged before;
--no-cache asks the judge again, for example to see whether its verdicts are stable.
"""
import argparse
import collections
import csv
import hashlib
import json
import logging
import os
from pathlib import Path

import stats
from rvs.eval.runs import record, rows_file
from rvs.generate.answer import call_gemini, cost
from rvs.llm.client import Paused, usage, use_cache
from rvs.eval.schema import load_questions
from rvs.eval.splits import current, require_allowed

EVAL = Path(__file__).parent
LABELS = EVAL / "labels.csv"
QUESTIONS = EVAL / "questions.jsonl"   # the questions behind labels.csv
OUT = EVAL / "results" / "judge.jsonl"

RUBRIC = """You check whether an answer is faithful to the context passages it was written from.
faithful = 1: every claim in the answer is supported by the context.
faithful = 0: at least one claim is not supported by the context (absent from it, contradicting it, or going beyond it).
Judge only against the context, not your own knowledge of the law.
Reply in JSON: faithful (0 or 1) and reason (one or two sentences; for 0, name the unsupported claim)."""
SCHEMA = {"type": "object", "required": ["faithful", "reason"],
          "properties": {"faithful": {"type": "integer", "enum": [0, 1]}, "reason": {"type": "string"}}}
# Paid tier (Standard), USD per 1M tokens (input, output including thinking), for comparison only: the runs use the
# free tier, so cost_usd stays 0. Read on aistudio.google.com/docs/pricing on 29 Nov 2026; valid through
# 31 Dec 2026 (from 1 Jan 2027: 1.50 and 7.50).
PAID_PER_1M = {"gemini-3.6-flash": (0.75, 3.75)}


def cohen_kappa(a: list, b: list) -> float:
    """Agreement of two raters on the same items, corrected for the agreement expected by chance."""
    n = len(a)
    observed = sum(x == y for x, y in zip(a, b)) / n
    chance = sum((a.count(c) / n) * (b.count(c) / n) for c in set(a) | set(b))
    if chance == 1:
        return float("nan")  # both raters gave the same single label to every item: kappa is undefined
    return (observed - chance) / (1 - chance)


def config() -> dict:
    """What decides a verdict besides the model: the rubric and the reply format, as one hash."""
    return {"rubric_sha256": hashlib.sha256((RUBRIC + json.dumps(SCHEMA, sort_keys=True)).encode()).hexdigest()}


def judge(question: str, context: str, answer: str, s: dict) -> dict:
    """One judge call. Takes the three texts only, so the reference label cannot reach the prompt."""
    out = call_gemini(RUBRIC, f"Question: {question}\n\nContext:\n{context}\n\nAnswer:\n{answer}", s, schema=SCHEMA)
    try:
        verdict = json.loads(out["text"])
        assert verdict["faithful"] in (0, 1) and isinstance(verdict["reason"], str)
    except (ValueError, KeyError, TypeError, AssertionError):
        raise SystemExit(f"judge output is not the expected JSON (stop reason {out['stop_reason']}): {out['text'][:300]!r}")
    return {**verdict, "tokens_in": out["tokens_in"], "tokens_out": out["tokens_out"]}


def judge_answers(rows: list[dict], chunks: dict, s: dict, out: Path) -> list[dict]:
    """Judge every answered row not yet in `out`; append each verdict to `out` as soon as it is made."""
    from answer_eval import context_text  # eval/ is on sys.path when this runs as a script
    done = {}
    if out.exists():
        done = {v["id"]: v for v in map(json.loads, out.open())}
    out.parent.mkdir(exist_ok=True)
    with out.open("a") as f:
        for r in rows:
            if r["refused"] or r["id"] in done:
                continue
            try:
                v = judge(r["question"], context_text(r["context"], chunks), r["answer"], s)
            except Paused as e:   # verdicts so far are saved; no more calls
                print(f"{e}\n{len(done)} verdicts saved in {out}; rerun the same command later. LLM use this run: {usage()}")
                raise SystemExit(e.code)
            done[r["id"]] = {"id": r["id"], "split": r["split"], "generator": f"{r['provider']} {r['model']}",
                             "model": s["model"], "judge_faithful": v["faithful"], "reason": v["reason"],
                             "tokens_in": v["tokens_in"], "tokens_out": v["tokens_out"],
                             "cost_usd": cost("gemini", v["tokens_in"], v["tokens_out"])}
            f.write(json.dumps(done[r["id"]]) + "\n")
            f.flush()
            if current(r["split"]) == "dev":
                print(f"{r['id']} judge {v['faithful']} | tokens {v['tokens_in']} in / {v['tokens_out']} out", flush=True)
    return [done[r["id"]] for r in rows if not r["refused"]]


def judge_answers_file(path: Path, out: Path, s: dict, look: int | None = None) -> None:
    from answer_eval import load_chunks
    rows = [json.loads(line) for line in path.open()]
    chunks = load_chunks(rows[0]["strategy"])
    generator = f"{rows[0]['provider']} {rows[0]['model']}"
    with record("judge", f"{s['model']} on {path.name}", {"judge": f"gemini {s['model']}", "generator": generator},
                config() | {"answers": rows_file(path), "splits": sorted({current(r["split"]) for r in rows})},
                look=look) as run:
        verdicts = judge_answers(rows, chunks, s, out)
        k, n = sum(v["judge_faithful"] for v in verdicts), len(verdicts)
        run |= {"metrics": {"judged_faithful": stats.rate(k, n)}, "outcomes": rows_file(out)}
    tin, tout = sum(v["tokens_in"] for v in verdicts), sum(v["tokens_out"] for v in verdicts)
    print(f"\n{path}: {len(rows)} answers, {n} not refused | judge {s['model']} | no reference labels")
    print(f"judged faithful: {run['metrics']['judged_faithful']['text']}")
    for v in verdicts:
        if not v["judge_faithful"] and current(v["split"]) == "dev":
            print(f"  {v['id']} judged not faithful: {v['reason']}")
    print(f"judge cost: {tin} tokens in, {tout} out (thinking included) | cost_usd {sum(v['cost_usd'] for v in verdicts)} "
          "(free tier)")
    print(paid_cost_line(s["model"], tin, tout))
    print(f"LLM use this run: {usage()}")
    print(f"verdicts in {out}")


def paid_cost_line(model: str, tokens_in: int, tokens_out: int) -> str:
    if model not in PAID_PER_1M:
        return f"cost at paid prices: no price on file for {model}"
    p_in, p_out = PAID_PER_1M[model]
    return (f"cost at paid prices: ${(tokens_in * p_in + tokens_out * p_out) / 1e6:.4f} "
            f"({model} ${p_in} / ${p_out} per 1M in / out, price of 29 Nov 2026)")


def main() -> None:
    logging.basicConfig(level=logging.WARNING, format="%(message)s")  # shows the 429 retry warnings
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--answers", type=Path, help="judge the answered items of this answers file, no labels")
    ap.add_argument("--out", type=Path, help="with --answers: where the verdicts go")
    ap.add_argument("--look", type=int, metavar="N", help="judge validation answers as look N, logged in docs/LOOKS.md")
    ap.add_argument("--final-exam", action="store_true", help="judge answers to the sealed final questions (release only)")
    ap.add_argument("--no-cache", action="store_true", help="ask the judge again instead of reading cache/llm/")
    args = ap.parse_args()
    if bool(args.answers) != bool(args.out):
        ap.error("--answers and --out go together")
    if args.answers:  # the judge reads no questions file; its answers file carries the split of each question
        splits = {json.loads(line)["split"] for line in args.answers.open()}
    else:
        split_of = {q["id"]: q["split"] for q in load_questions(QUESTIONS)}
        splits = {split_of[r["id"]] for r in csv.DictReader(LABELS.open())}
    require_allowed(splits, args.look, args.final_exam)
    if not os.environ.get("GEMINI_API_KEY"):
        raise SystemExit("GEMINI_API_KEY is empty: add it to .env yourself (never paste it in a chat)")
    s = {"model": os.environ.get("JUDGE_MODEL", "")}
    if not s["model"]:
        raise SystemExit("set JUDGE_MODEL in .env")
    use_cache(not args.no_cache)
    if args.answers:
        judge_answers_file(args.answers, args.out, s, args.look)
        return
    items = list(csv.DictReader(LABELS.open()))
    if any(r["faithful"].strip() not in ("0", "1") for r in items):
        raise SystemExit(f"{LABELS}: every `faithful` must be 0 or 1 before the judge runs")

    rows = []
    with record("judge", f"{s['model']} on {LABELS.name}", {"judge": f"gemini {s['model']}"},
                config() | {"labels": rows_file(LABELS)}, look=args.look) as run:
        for r in items:
            v = judge(r["question"], r["context"], r["answer"], s)
            rows.append({"id": r["id"], "model": s["model"], "ref_faithful": int(r["faithful"]),
                         "judge_faithful": v["faithful"], "reason": v["reason"], "tokens_in": v["tokens_in"],
                         "tokens_out": v["tokens_out"], "cost_usd": cost("gemini", v["tokens_in"], v["tokens_out"])})
            if split_of[r["id"]] != "dev":
                continue
            print(f"{r['id']} ref {r['faithful']} judge {v['faithful']} "
                  f"{'agree' if rows[-1]['ref_faithful'] == v['faithful'] else 'DISAGREE'} "
                  f"| tokens {v['tokens_in']} in / {v['tokens_out']} out", flush=True)
        OUT.parent.mkdir(exist_ok=True)
        with OUT.open("w") as f:
            f.writelines(json.dumps(r) + "\n" for r in rows)
        ref, jud = [r["ref_faithful"] for r in rows], [r["judge_faithful"] for r in rows]
        agree, kappa = sum(a == b for a, b in zip(ref, jud)), cohen_kappa(ref, jud)
        run |= {"metrics": {"agreement": stats.rate(agree, len(rows)), "cohen_kappa": {"value": kappa, "text": f"{kappa:.3f}"}},
                "outcomes": rows_file(OUT)}

    print(f"\n{len(rows)} items | judge {s['model']} | reference labels by Claude (chat), not a human: "
          f"Claude-Gemini agreement")
    print(f"labels: reference {dict(sorted(collections.Counter(ref).items()))} | "
          f"judge {dict(sorted(collections.Counter(jud).items()))}")
    print(f"(reference, judge) counts: {dict(sorted(collections.Counter(zip(ref, jud)).items()))}")
    print(f"agreement: {run['metrics']['agreement']['text']}")
    print(f"cohen kappa: {kappa:.3f}")
    print("disagreements on dev:")
    for r in rows:
        if r["ref_faithful"] != r["judge_faithful"] and split_of[r["id"]] == "dev":
            print(f"  {r['id']} ref {r['ref_faithful']} judge {r['judge_faithful']}: {r['reason']}")
    tokens_in, tokens_out = sum(r["tokens_in"] for r in rows), sum(r["tokens_out"] for r in rows)
    print(f"judge cost: {tokens_in} tokens in, {tokens_out} out "
          f"(thinking included) | cost_usd {sum(r['cost_usd'] for r in rows)} (free tier, PRICES['gemini'] = (0, 0))")
    print(paid_cost_line(s["model"], tokens_in, tokens_out))
    print(f"wrote {len(rows)} verdicts to {OUT}")


if __name__ == "__main__":
    main()
