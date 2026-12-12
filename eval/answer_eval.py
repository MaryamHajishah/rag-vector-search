"""Answer the dev questions and score citations and refusals.

    python eval/answer_eval.py --out eval/results/answers_dev.jsonl
    python eval/answer_eval.py --out PATH --provider gemini --model gemini-3.1-flash-lite
    python eval/answer_eval.py --out PATH --look 1       # validation, after look 1 was logged in docs/LOOKS.md

Runs answer() with the settings in .env on every verified question of one split: dev by default, validation only as a
logged look, final only with --final-exam (rvs.eval.splits). Lines per question, with ids, are printed for dev only.
--questions scores another question file. --provider and --model override LLM_PROVIDER and the model in .env.
Each row is saved to --out as it is made, and a rerun with the same --out continues after the saved rows.
When a daily quota is reached or the provider stays overloaded, no row is saved for that question, no further calls are
made, and the run exits with code 75 or 76 without metrics; the same command, run later, answers only the missing ones.
Model replies come from cache/llm/ when the same request was made before; --no-cache asks the model again.
Each run writes a run record (runs/<run_id>.json) with its settings and metrics. Rates are printed with their count and
95 % Wilson interval, context recall with a bootstrap interval (eval/stats.py).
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
"""
import argparse
import collections
import json
import os
import re
import statistics
from pathlib import Path

import stats
from rvs.eval.runs import dataset, record, rows_file
from rvs.eval.schema import load_questions
from rvs.eval.splits import add_options, choose, current, pick
from rvs.generate.answer import ROOT, answer, parse_citations, settings
from rvs.ingest.embed import MODELS
from rvs.llm.client import Paused, usage, use_cache
from rvs.retrieve.hybrid import store_model
from rvs.retrieve.rerank import MODEL as RERANKER

EVAL = Path(__file__).parent
QUESTIONS = EVAL / "questions_v2.jsonl"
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


def with_intervals(rows: list[dict], chunks: dict) -> dict:
    """scores() as reports and run records show them, each with count and 95 % interval."""
    out = {name: stats.rate(k, n) for name, (k, n) in scores(rows, chunks).items() if name != "context_recall"}
    out["context_recall"] = stats.bootstrap([context_recall(r, chunks) for r in rows if r["expected_articles"]])
    return out


def latency(rows: list[dict]) -> dict | None:
    """Question to complete response, as docs/EVAL.md defines it: live replies only, without the spacing pauses. Rows
    from before the pause was recorded cannot be used."""
    live = [r["timings_ms"]["total"] - r["timings_ms"]["pause"] for r in rows
            if not r.get("cached") and r["timings_ms"].get("pause") is not None]
    return {"n": len(live), "p50": round(stats.nearest_rank(live, 50), 1),
            "p95": round(stats.nearest_rank(live, 95), 1)} if live else None


def setup(s: dict) -> str:
    """The setup in one line, for the tables built from run records."""
    return f"{s['model']}, {s['mode']}, k {s['k']}, prompt {s['prompt']}, refusal {s['refusal']}, context {s['expand']}"


def models(s: dict) -> dict:
    out = {"generator": f"{s['provider']} {s['model']}", "embedding": MODELS[store_model(s["mode"])]}
    out |= {"reranker": RERANKER} if s["mode"] == "hybrid_rerank" else {}
    return out | ({"sufficiency check": f"gemini {s['cascade_model']}"} if s["refusal"] == "cascade" else {})


def run(q: dict, s: dict) -> dict:
    r = answer(q["question"])
    row = {"id": q["id"], "split": q["split"], "question": q["question"], "expected_articles": q["expected_articles"],
           **{k: s[k] for k in SETTINGS}, **r}
    if current(q["split"]) != "dev":   # only aggregates of validation and final are shown
        print(".", end="", flush=True)
        return row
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
    paused = None
    with out.open("a") as f:
        for q in questions:
            if q["id"] not in done:
                try:
                    done[q["id"]] = run(q, s)
                except Paused as e:   # no row saved for this question, no more calls
                    paused = e
                    break
                f.write(json.dumps(done[q["id"]]) + "\n")
                f.flush()
    if paused:   # no metrics on a partial set
        print(f"{paused}\n{sum(q['id'] not in done for q in questions)} questions left; {len(done)} saved in {out}. "
              f"Rerun the same command later: it answers only the missing questions.")
        print(f"LLM use this run: {usage()}")
        raise SystemExit(paused.code)
    return [done[q["id"]] for q in questions]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--provider", choices=("ollama", "gemini"), help="override LLM_PROVIDER")
    ap.add_argument("--model", help="override OLLAMA_MODEL or GEMINI_MODEL")
    ap.add_argument("--questions", type=Path, default=QUESTIONS)
    ap.add_argument("--out", type=Path, required=True, help="rows file; an existing one is continued")
    add_options(ap)
    ap.add_argument("--k", type=int, help="override ANSWER_K")
    ap.add_argument("--prompt", choices=("v1", "v2", "v3", "v4"), help="override PROMPT_VERSION")
    ap.add_argument("--expand", choices=("off", "unit"), help="override CONTEXT_EXPAND")
    ap.add_argument("--expand-top", type=int, help="override CONTEXT_EXPAND_TOP")
    ap.add_argument("--refusal", choices=("inline", "check", "cascade"), help="override REFUSAL_DESIGN")
    ap.add_argument("--floor", help="override REFUSAL_THRESHOLD")
    ap.add_argument("--citation", choices=("inline", "posthoc"), help="override CITATION_PASS")
    ap.add_argument("--no-cache", action="store_true", help="ask the model again instead of reading cache/llm/")
    args = ap.parse_args()
    split = choose(args.split, args.look, args.final_exam)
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
    qs = [q for q in load_questions(args.questions, args.final_exam, schema="v2") if q["verified"]]
    qs = pick(qs, split, args.questions)
    chunks = load_chunks(s["strategy"])
    use_cache(not args.no_cache)
    before = sum(1 for _ in args.out.open()) if args.out.exists() else 0
    with record("answer_eval", setup(s), models(s), {k: s[k] for k in SETTINGS}, dataset(args.questions, qs, split),
                look=args.look) as r:
        rows = run_saved(qs, s, args.out)
        metrics = with_intervals(rows, chunks)
        r |= {"metrics": metrics, "latency_ms": latency(rows),
              "outcomes": rows_file(args.out) | {"rows": len(rows), "from_earlier_runs": before}}

    n_ans = sum(bool(r["expected_articles"]) for r in rows)
    print(f"\n{split} split: {len(rows)} questions ({n_ans} answerable, {len(rows) - n_ans} unanswerable) | "
          f"{s['provider']} {s['model']} | {s['strategy']} {s['store']} {s['index']} {s['mode']} | "
          f"floor {s['threshold']} | k {s['k']} | prompt {s['prompt']} | refusal {s['refusal']}")
    for name, m in metrics.items():
        print(f"{name}: {m['text']}")
    if r["latency_ms"]:
        print(f"latency ms over {r['latency_ms']['n']} live responses, without spacing pauses: p50 {r['latency_ms']['p50']} "
              f"p95 {r['latency_ms']['p95']}")
    by_id = {q["id"]: q for q in qs}
    answered_rows = [r for r in rows if not r["refused"]]
    figure = missing_figure_ids(rows, by_id)
    print(f"missing-figure claims: {len(figure)} of {len(answered_rows)} answered")
    if split == "dev":  # question ids only for dev
        wrong = [r["id"] for r in rows if r["expected_articles"] and not r["refused"] and not citation_correct(recite(r, True), chunks)]
        print(f"citation not correct: {wrong}")
        print(f"missing-figure claims (ids): {figure}")
    tin = [r["tokens_in"] for r in answered_rows if r["tokens_in"]]
    if tin:
        print(f"tokens_in over {len(tin)} answered: median {statistics.median(tin):.0f} max {max(tin)}")
    print(f"refusal reasons ({split}): {dict(collections.Counter(r['refusal_reason'] for r in rows if r['refused']))}")
    for part in ("check", "generate", "posthoc"):
        ms = [r["timings_ms"][part] for r in rows if r["timings_ms"].get(part) is not None and not r.get("cached")]
        if ms:
            print(f"{part} ms over {len(ms)} live questions ({split}): min {min(ms):.0f} median {statistics.median(ms):.0f} "
                  f"max {max(ms):.0f}")
    if s["refusal"] == "cascade":
        grey = [r for r in rows if r.get("sufficiency")]
        print(f"cascade: grey zone {len(grey)} of {len(rows)} ({s['cascade_model']} calls in these rows; resumed rows were "
              f"not called again) | labels {dict(collections.Counter(r['sufficiency'] for r in grey))}")
    print(f"LLM use this run: {usage()}")
    print(f"wrote {len(rows)} answers to {args.out}")


if __name__ == "__main__":
    main()
