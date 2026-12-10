"""LLM judge: Gemini JUDGE_MODEL rates each answer in eval/labels.csv as faithful (1) or not (0), blind to the label.

    python eval/judge.py                                # labels mode: eval/labels.csv against the reference labels
    python eval/judge.py --answers PATH --out PATH      # answers mode: every answered item of an answers file, no labels

The judge gets only the question, the context passages and the answer, never the `faithful` column. The reference
labels were made by Claude (claude.ai chat), not by a person, so agreement and Cohen's kappa here measure
Claude-Gemini agreement, not the judge's accuracy against a human. One call per item, free tier (cost 0);
results go to eval/results/judge.jsonl (overwritten each run).

Answers mode writes each verdict to --out as it is made and skips ids already there, so a retry after a quota error
never judges an item twice (and never spends a second request on it). Prints the judged-faithful share.
"""
import argparse
import collections
import csv
import json
import logging
import os
from pathlib import Path

from rvs.generate.answer import BUSY_EXIT, GEMINI_CALLS, GeminiBusy, call_gemini, cost
from rvs.sealed import refuse_final

EVAL = Path(__file__).parent
LABELS = EVAL / "labels.csv"
OUT = EVAL / "results" / "judge.jsonl"
QUOTA_EXIT = 75   # exit code when the daily quota stops the answers mode (make s15-resume reads it)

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
            except GeminiBusy as e:  # 503 after all retries: verdicts so far are saved; resume later
                print(f"{e}\n{len(done)} verdicts saved in {out}; rerun the same command later. "
                      f"Gemini calls this run: {dict(GEMINI_CALLS)}")
                raise SystemExit(BUSY_EXIT)
            except RuntimeError as e:  # daily quota: verdicts so far are saved; no more calls (rules 10.3, 11.4)
                if "daily free-tier quota" not in str(e):
                    raise
                print(f"{e}\n{len(done)} verdicts saved in {out}; rerun the same command after the reset. "
                      f"Gemini calls this run: {dict(GEMINI_CALLS)}")
                raise SystemExit(QUOTA_EXIT)
            done[r["id"]] = {"id": r["id"], "split": r["split"], "generator": f"{r['provider']} {r['model']}",
                             "model": s["model"], "judge_faithful": v["faithful"], "reason": v["reason"],
                             "tokens_in": v["tokens_in"], "tokens_out": v["tokens_out"],
                             "cost_usd": cost("gemini", v["tokens_in"], v["tokens_out"])}
            f.write(json.dumps(done[r["id"]]) + "\n")
            f.flush()
            print(f"{r['id']} judge {v['faithful']} | tokens {v['tokens_in']} in / {v['tokens_out']} out", flush=True)
    return [done[r["id"]] for r in rows if not r["refused"]]


def judge_answers_file(path: Path, out: Path, s: dict) -> None:
    from answer_eval import load_chunks
    rows = [json.loads(line) for line in path.open()]
    verdicts = judge_answers(rows, load_chunks(rows[0]["strategy"]), s, out)
    k, n = sum(v["judge_faithful"] for v in verdicts), len(verdicts)
    tin, tout = sum(v["tokens_in"] for v in verdicts), sum(v["tokens_out"] for v in verdicts)
    print(f"\n{path}: {len(rows)} answers, {n} not refused | judge {s['model']} | no reference labels")
    print(f"judged faithful: {k / n:.3f} ({k}/{n})" if n else "judged faithful: n/a (no answered items)")
    for v in verdicts:
        if not v["judge_faithful"]:
            print(f"  {v['id']} judged not faithful: {v['reason']}")
    print(f"judge cost: {tin} tokens in, {tout} out (thinking included) | cost_usd {sum(v['cost_usd'] for v in verdicts)} "
          "(free tier)")
    print(paid_cost_line(s["model"], tin, tout))
    print(f"Gemini calls this run: {dict(GEMINI_CALLS)}")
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
    ap.add_argument("--final-exam", action="store_true", help="allow the sealed final questions (Subplan 16 only)")
    args = ap.parse_args()
    if bool(args.answers) != bool(args.out):
        ap.error("--answers and --out go together")
    if args.answers:  # the judge reads no questions file; its answers file carries the split of each question
        refuse_final([json.loads(line) for line in args.answers.open()], args.final_exam)
    if not os.environ.get("GEMINI_API_KEY"):
        raise SystemExit("GEMINI_API_KEY is empty: add it to .env yourself (never paste it in a chat)")
    s = {"model": os.environ.get("JUDGE_MODEL", "")}
    if not s["model"]:
        raise SystemExit("set JUDGE_MODEL in .env")
    if args.answers:
        judge_answers_file(args.answers, args.out, s)
        return
    items = list(csv.DictReader(LABELS.open()))
    if any(r["faithful"].strip() not in ("0", "1") for r in items):
        raise SystemExit(f"{LABELS}: every `faithful` must be 0 or 1 before the judge runs")

    rows = []
    for r in items:
        v = judge(r["question"], r["context"], r["answer"], s)
        rows.append({"id": r["id"], "model": s["model"], "ref_faithful": int(r["faithful"]),
                     "judge_faithful": v["faithful"], "reason": v["reason"], "tokens_in": v["tokens_in"],
                     "tokens_out": v["tokens_out"], "cost_usd": cost("gemini", v["tokens_in"], v["tokens_out"])})
        print(f"{r['id']} ref {r['faithful']} judge {v['faithful']} "
              f"{'agree' if rows[-1]['ref_faithful'] == v['faithful'] else 'DISAGREE'} "
              f"| tokens {v['tokens_in']} in / {v['tokens_out']} out", flush=True)
    OUT.parent.mkdir(exist_ok=True)
    with OUT.open("w") as f:
        f.writelines(json.dumps(r) + "\n" for r in rows)

    ref, jud = [r["ref_faithful"] for r in rows], [r["judge_faithful"] for r in rows]
    agree = sum(a == b for a, b in zip(ref, jud))
    print(f"\n{len(rows)} items | judge {s['model']} | reference labels by Claude (chat), not a human: "
          f"Claude-Gemini agreement")
    print(f"labels: reference {dict(sorted(collections.Counter(ref).items()))} | "
          f"judge {dict(sorted(collections.Counter(jud).items()))}")
    print(f"(reference, judge) counts: {dict(sorted(collections.Counter(zip(ref, jud)).items()))}")
    print(f"agreement: {agree / len(rows):.3f} ({agree}/{len(rows)})")
    print(f"cohen kappa: {cohen_kappa(ref, jud):.3f}")
    print("disagreements:")
    for r in rows:
        if r["ref_faithful"] != r["judge_faithful"]:
            print(f"  {r['id']} ref {r['ref_faithful']} judge {r['judge_faithful']}: {r['reason']}")
    tokens_in, tokens_out = sum(r["tokens_in"] for r in rows), sum(r["tokens_out"] for r in rows)
    print(f"judge cost: {tokens_in} tokens in, {tokens_out} out "
          f"(thinking included) | cost_usd {sum(r['cost_usd'] for r in rows)} (free tier, PRICES['gemini'] = (0, 0))")
    print(paid_cost_line(s["model"], tokens_in, tokens_out))
    print(f"wrote {len(rows)} verdicts to {OUT}")


if __name__ == "__main__":
    main()
