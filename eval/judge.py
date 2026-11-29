"""LLM judge: Gemini JUDGE_MODEL rates each answer in eval/labels.csv as faithful (1) or not (0), blind to the label.

    python eval/judge.py

The judge gets only the question, the context passages and the answer, never the `faithful` column. The reference
labels were made by Claude (claude.ai chat), not by a person, so agreement and Cohen's kappa here measure
Claude-Gemini agreement, not the judge's accuracy against a human. One call per item, free tier (cost 0);
results go to eval/results/judge.jsonl (overwritten each run).
"""
import collections
import csv
import json
import logging
import os
from pathlib import Path

from rvs.generate.answer import call_gemini, cost

EVAL = Path(__file__).parent
LABELS = EVAL / "labels.csv"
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


def judge(question: str, context: str, answer: str, s: dict) -> dict:
    """One judge call. Takes the three texts only, so the reference label cannot reach the prompt."""
    out = call_gemini(RUBRIC, f"Question: {question}\n\nContext:\n{context}\n\nAnswer:\n{answer}", s, schema=SCHEMA)
    try:
        verdict = json.loads(out["text"])
        assert verdict["faithful"] in (0, 1) and isinstance(verdict["reason"], str)
    except (ValueError, KeyError, TypeError, AssertionError):
        raise SystemExit(f"judge output is not the expected JSON (stop reason {out['stop_reason']}): {out['text'][:300]!r}")
    return {**verdict, "tokens_in": out["tokens_in"], "tokens_out": out["tokens_out"]}


def paid_cost_line(model: str, tokens_in: int, tokens_out: int) -> str:
    if model not in PAID_PER_1M:
        return f"cost at paid prices: no price on file for {model}"
    p_in, p_out = PAID_PER_1M[model]
    return (f"cost at paid prices: ${(tokens_in * p_in + tokens_out * p_out) / 1e6:.4f} "
            f"({model} ${p_in} / ${p_out} per 1M in / out, price of 29 Nov 2026)")


def main() -> None:
    logging.basicConfig(level=logging.WARNING, format="%(message)s")  # shows the 429 retry warnings
    if not os.environ.get("GEMINI_API_KEY"):
        raise SystemExit("GEMINI_API_KEY is empty: add it to .env yourself (never paste it in a chat)")
    s = {"model": os.environ.get("JUDGE_MODEL", "")}
    if not s["model"]:
        raise SystemExit("set JUDGE_MODEL in .env")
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
