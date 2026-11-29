"""Print a Markdown table from eval/results/runs.jsonl (the latest run of each setting). Writes no file.

overlap@10 vs exact: share of the exact run's top 10 (same strategy, mode and filter) that a run also
returns, averaged over its questions; 1.0 for exact. It judges the index; recall@5 is label-based
and can rise by chance when an index returns less similar chunks.
"""
import argparse
import json
from pathlib import Path

RUNS = Path(__file__).parent / "results" / "runs.jsonl"
STORES = {("pgvector", "exact"): 0, ("pgvector", "hnsw"): 1, ("pgvector", "ivfflat"): 2, ("qdrant", "hnsw"): 3}
MODES = {"vector": 0, "hybrid": 1, "hybrid_rerank": 2}


def key(r: dict) -> tuple:
    return r["strategy"], r["store"], r["index"], r["settings"].get("probes"), r["mode"], r.get("regulation_filter")


def overlap(run: dict, exact: dict | None) -> float | None:
    if exact is None:
        return None
    ref = {p["id"]: set(p["top"][:10]) for p in exact["per_question"]}
    shares = [len(set(p["top"][:10]) & ref[p["id"]]) / len(ref[p["id"]])
              for p in run["per_question"] if ref.get(p["id"])]
    return sum(shares) / len(shares) if shares else None


def ms(lat: dict, name: str) -> str:
    return f"{lat[name + '_p50']:.1f} / {lat[name + '_p95']:.1f}" if name + "_p50" in lat else "–"


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--runs", type=Path, default=RUNS)
    args = ap.parse_args()
    runs = [json.loads(line) for line in args.runs.open()]
    latest = {key(r): r for r in runs}  # later lines win
    exact = {(r["strategy"], r["mode"], r.get("regulation_filter")): r for r in latest.values() if r["index"] == "exact"}
    rows = sorted(latest.values(), key=lambda r: (r["strategy"] != "legal_unit", r.get("regulation_filter") or "",
                                                  STORES[(r["store"], r["index"])], r["settings"].get("probes") or 0,
                                                  MODES[r["mode"]]))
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

    # What the oracle regulation filter adds, on the same questions as the unfiltered run of that setting.
    for r in rows:
        if not r.get("regulation_filter"):
            continue
        base = latest.get(key(r)[:5] + (None,))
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
