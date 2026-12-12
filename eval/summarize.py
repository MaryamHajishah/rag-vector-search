"""Print a Markdown table from eval/results/runs.jsonl (the latest run of each setting). Writes no file.

overlap@10 vs exact: share of the exact run's top 10 (same strategy, mode and filter) that a run also
returns, averaged over its questions; 1.0 for exact. It judges the index; recall@5 is label-based
and can rise by chance when an index returns less similar chunks.

--split chooses the runs: dev (default), validation (runs made as a logged look), or all: the runs of 28 Nov to 1 Dec
2026, which scored every split together and are the source of the tables in RESULTS.md.
--questions PATH shows the runs of that question file only (default: the v1 file). For another file it also prints the
scores per split, with --split all the test split once more without the v1 questions, the share of recitals in the top 5, and the
recall ceilings of runs made with --top-k 50 (the recall a perfect reordering of the top k could reach).
"""
import argparse
import json
from pathlib import Path

RUNS = Path(__file__).parent / "results" / "runs.jsonl"
QUESTIONS = Path(__file__).parent / "questions.jsonl"
CHUNKS = Path(__file__).parents[1] / "data" / "chunks"
CEILINGS = (10, 20, 50)
STORES = {("pgvector", "exact"): 0, ("pgvector", "hnsw"): 1, ("pgvector", "ivfflat"): 2, ("qdrant", "hnsw"): 3}
MODES = {"vector": 0, "hybrid": 1, "hybrid_rerank": 2, "article": 3}


def key(r: dict) -> tuple:
    return r["strategy"], r["store"], r["index"], r["settings"].get("probes"), r["mode"], r.get("regulation_filter"), r["top_k"]


def overlap(run: dict, exact: dict | None) -> float | None:
    if exact is None:
        return None
    ref = {p["id"]: set(p["top"][:10]) for p in exact["per_question"]}
    shares = [len(set(p["top"][:10]) & ref[p["id"]]) / len(ref[p["id"]])
              for p in run["per_question"] if ref.get(p["id"])]
    return sum(shares) / len(shares) if shares else None


def ms(lat: dict, name: str) -> str:
    return f"{lat[name + '_p50']:.1f} / {lat[name + '_p95']:.1f}" if name + "_p50" in lat else "–"


def recall_at(k: int, expected: list[str], top: list[str], articles: dict[str, list[str]]) -> float:
    return len({a for c in top[:k] for a in articles[c]} & set(expected)) / len(expected)


def groups(questions: list[dict], v1_ids: set[str]) -> dict[str, list[dict]]:
    """Answerable questions per reported group; "test (new)" leaves out the v1 test questions."""
    q = [x for x in questions if x["verified"] and x["expected_articles"]]
    test = [x for x in q if x["split"] == "test"]
    return {"dev": [x for x in q if x["split"] == "dev"], "test": test,
            "test (new)": [x for x in test if x["id"] not in v1_ids]}


def split_table(rows: list[dict], questions: list[dict], v1_ids: set[str]) -> str:
    lines = ["| store / index | mode | split | answerable | recall@5 | MRR | recitals in top 5 | "
             + " | ".join(f"recall@{k}" for k in CEILINGS) + " |", "|---" * (7 + len(CEILINGS)) + "|"]
    for r in rows:
        articles = {}
        for line in (CHUNKS / f"{r['strategy']}.jsonl").open():
            c = json.loads(line)
            articles[c["chunk_id"]] = c["articles"]
        by_id = {p["id"]: p for p in r["per_question"]}
        for name, qs in groups(questions, v1_ids).items():
            if not qs or not all(q["id"] in by_id for q in qs):   # the run scored another split
                continue
            ps = [(q["expected_articles"], by_id[q["id"]]) for q in qs]
            n = len(ps)
            cells = [f"{r['store']} {r['index']}", f"{r['mode']} (top {r['top_k']})", name, str(n),
                     f"{sum(p['recall_at_5'] for _, p in ps) / n:.3f}", f"{sum(p['rr'] for _, p in ps) / n:.3f}",
                     f"{sum(':rct:' in c for _, p in ps for c in p['top'][:5]) / sum(len(p['top'][:5]) for _, p in ps):.3f}"]
            cells += [f"{sum(recall_at(k, e, p['top'], articles) for e, p in ps) / n:.3f}" if r["top_k"] >= k else "–"
                      for k in CEILINGS]
            lines.append("| " + " | ".join(cells) + " |")
    return "\n".join(lines)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--runs", type=Path, default=RUNS)
    ap.add_argument("--questions", type=Path, default=QUESTIONS)
    ap.add_argument("--split", choices=("dev", "validation", "all"), default="dev")
    args = ap.parse_args()
    runs = [r for r in map(json.loads, args.runs.open())
            if r.get("questions_file", QUESTIONS.name) == args.questions.name and r.get("split", "all") == args.split]
    if not runs:
        raise SystemExit(f"no {args.split} runs of {args.questions.name} in {args.runs}")
    latest = {key(r): r for r in runs}  # later lines win
    exact = {(r["strategy"], r["mode"], r.get("regulation_filter")): r for r in latest.values() if r["index"] == "exact"}
    rows = sorted(latest.values(), key=lambda r: (r["strategy"] != "legal_unit", r.get("regulation_filter") or "",
                                                  STORES[(r["store"], r["index"])], r["settings"].get("probes") or 0,
                                                  MODES[r["mode"]], r["top_k"]))
    print(f"{len(runs)} runs in {args.runs}, latest of each setting shown. Latency in ms, p50 / p95.\n")
    print("| strategy | store / index | mode | filter | questions | recall@5 | MRR | overlap@10 vs exact "
          "| search | keyword | rerank | end-to-end |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for r in rows:
        probes = r["settings"].get("probes")
        index = f"{r['store']} {r['index']}" + (f" (probes {probes})" if probes else "")
        ov = overlap(r, exact.get((r["strategy"], r["mode"], r.get("regulation_filter"))))
        lat = r["latency_ms"]
        print(f"| {r['strategy']} | {index} | {r['mode']} | {r.get('regulation_filter') or '–'} | {r['answerable']} "
              f"| {r['recall_at_5']:.3f} | {r['mrr']:.3f} | {'–' if ov is None else f'{ov:.3f}'} "
              f"| {ms(lat, 'search')} | {ms(lat, 'keyword')} | {ms(lat, 'rerank')} | {ms(lat, 'e2e')} |")

    if args.questions.name != QUESTIONS.name:
        load = lambda path: [json.loads(line) for line in path.open()]  # noqa: E731
        print("\n" + split_table(rows, load(args.questions), {q["id"] for q in load(QUESTIONS)}))

    # What the oracle regulation filter adds, on the same questions as the unfiltered run of that setting.
    for r in rows:
        if not r.get("regulation_filter"):
            continue
        base = latest.get(key(r)[:5] + (None, r["top_k"]))
        if base is None:
            continue
        ids = {p["id"] for p in r["per_question"] if p["recall_at_5"] is not None}
        same = [p for p in base["per_question"] if p["id"] in ids]
        b_rec = sum(p["recall_at_5"] for p in same) / len(same)
        b_mrr = sum(p["rr"] for p in same) / len(same)
        print(f"\nFilter effect ({r['strategy']}, {r['store']} {r['index']}, {r['mode']}), same {len(same)} "
              f"single-regulation questions: recall@5 {b_rec:.3f} -> {r['recall_at_5']:.3f}, "
              f"MRR {b_mrr:.3f} -> {r['mrr']:.3f}")


if __name__ == "__main__":
    main()
