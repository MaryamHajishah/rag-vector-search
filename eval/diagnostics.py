"""The diagnostics of docs/EVAL.md, section 5, on paragraph-level gold (schema v3): context recall@k, recall@5, MRR, nDCG@10
and citation precision.

    python eval/diagnostics.py                   # setups A and B on dev, from their stored answers; no model call
    python eval/diagnostics.py --write-records   # also save the per-question rows and one run record per setup
    python eval/diagnostics.py --dataset v3.1    # the same numbers: the diagnostics do not use the marks of the key facts

A and B are the setups of docs/decisions/0006 (one chunk per article; whole units). Both used the same retrieval, and the
context of A is its ranked list. The results of B are the units of that list, built with the function that built its
context, so the questions below the refusal floor are scored too, as the protocol asks. The script stops if this does not
reproduce the stored context of B. The stored answers (eval/results/) are not in the repository.
Every metric is printed next to the article-level value of protocol v2. Those measure something easier: any paragraph of an
expected article counts as found.

Questions without a stored answer of both setups (those added after the setups ran) are skipped, and their number is
printed. A question is scored from `results`: for each rank, the list of chunk ids that the result adds to the context.
"""
import argparse
import collections
import json
import sys
from collections.abc import Callable
from math import log2
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))  # the eval scripts are siblings, not a package
import stats  # noqa: E402
from answer_eval import SETTINGS, context_recall, load_chunks, models, scores, setup  # noqa: E402
from regression import row_settings  # noqa: E402
from respond import add_dataset_option, gold  # noqa: E402
from run_eval import recall_at_5, reciprocal_rank  # noqa: E402
from s15b import RESULTS, SETUPS  # noqa: E402

from rvs.eval.runs import dataset, record, rows_file  # noqa: E402
from rvs.generate.answer import doc_order, expand_units, parse_citations, unit_key  # noqa: E402
from rvs.stores.base import Hit  # noqa: E402

MAX_RANK = 10   # the retriever returns at most 10 results
METRICS = ("context_recall", "recall_at_5", "mrr", "ndcg_at_10", "citation_precision")
SAME_RETRIEVAL = ("store", "index", "strategy", "mode", "k")


def stands_for(q: dict) -> dict[str, set[str]]:
    """Gold unit -> the chunks that count as finding it: itself and the acceptable units listed as its replacement."""
    return {g: {g} | {a["unit"] for a in q["acceptable_units"] if a["instead_of"] == g} for g in q["gold_units"]}


def first_ranks(q: dict, results: list[list[str]]) -> dict[str, int]:
    """Gold unit -> rank of the first result that carries it or its replacement. A unit that is not found is left out."""
    return {g: rank for g, ok in stands_for(q).items()
            if (rank := next((r for r, carried in enumerate(results[:MAX_RANK], 1) if ok & set(carried)), None))}


def recall(q: dict, ranks: dict[str, int], k: int) -> float:
    return sum(r <= k for r in ranks.values()) / len(q["gold_units"])


def rr(ranks: dict[str, int]) -> float:
    return 1 / min(ranks.values()) if ranks else 0.0


def ndcg(q: dict, ranks: dict[str, int], group: Callable[[str], object]) -> float:
    """`group` names the result a gold unit can come in: the chunk itself, or its article, recital or annex section. The
    ideal list has one result per group, the group with most gold units first. Capped at 1, because one acceptable unit
    can replace gold units of several results."""
    dcg = sum(1 / log2(r + 1) for r in ranks.values())
    sizes = sorted(collections.Counter(group(g) for g in q["gold_units"]).values(), reverse=True)
    return min(1.0, dcg / sum(n / log2(r + 1) for r, n in enumerate(sizes[:MAX_RANK], 1)))


def citation_precision(q: dict, valid: list[str], invalid: list[str]) -> float | None:
    """Cited passages that are gold or acceptable / cited passages. `invalid` are cited ids outside the context, which
    count as wrong. None when nothing is cited."""
    good = set().union(*stands_for(q).values())
    cited = set(valid) | set(invalid)
    return len(set(valid) & good) / len(cited) if cited else None


def unit_chunks(chunks: dict[str, dict]) -> dict[tuple, list[dict]]:
    """Every article, recital and annex section with its chunks in document order, as rvs.generate.answer.units builds it
    from a store."""
    grouped = collections.defaultdict(list)
    for c in chunks.values():
        grouped[unit_key(c)].append(c)
    return {key: sorted(members, key=lambda c: doc_order(c["chunk_id"])) for key, members in grouped.items()}


def whole_unit_results(ranked: list[str], chunks: dict[str, dict], units: dict[tuple, list[dict]], top: int) -> list[list[str]]:
    """The chunks that each result of a ranked chunk list adds when units are expanded, after the length caps. A result
    that the context cap leaves out adds none."""
    context = expand_units([Hit(cid, 0.0, chunks[cid]) for cid in ranked], units, top)
    return [[h.chunk_id for h in context if unit_key(h.payload) == unit_key(chunks[cid])] for cid in ranked]


def score(q: dict, row: dict, results: list[list[str]], group: Callable[[str], object]) -> dict:
    """One question: the four retrieval metrics, and citation precision when the row is an answer with a citation."""
    ranks = first_ranks(q, results)
    valid, invalid = ([], []) if row["refused"] else parse_citations(row["answer"], set(row["context"]))
    return {"id": q["id"], "context_recall": recall(q, ranks, MAX_RANK), "recall_at_5": recall(q, ranks, 5), "mrr": rr(ranks),
            "ndcg_at_10": ndcg(q, ranks, group), "citation_precision": citation_precision(q, valid, invalid),
            "answered": not row["refused"], "missed": [g for g in q["gold_units"] if g not in ranks]}


def article_level(rows: list[dict], ranked: dict[str, list[str]], chunks: dict[str, dict]) -> dict[str, str]:
    """The values of protocol v2 for the same rows, as text. v2 has no nDCG, and its citation metric is another one: the
    share of answers with at least one cited chunk of an expected article and no id outside the context."""
    lists = [(r["expected_articles"], [chunks[c]["articles"] for c in ranked[r["id"]]]) for r in rows]
    return {"context_recall": stats.bootstrap([context_recall(r, chunks) for r in rows])["text"],
            "recall_at_5": stats.bootstrap([recall_at_5(e, a) for e, a in lists])["text"],
            "mrr": stats.bootstrap([reciprocal_rank(e, a) for e, a in lists])["text"],
            "ndcg_at_10": "none",
            "citation_precision": "citation correctness " + stats.rate(*scores(rows, chunks)["citation_correctness"])["text"]}


def stored(name: str) -> dict[str, dict]:
    return {r["id"]: r for r in map(json.loads, (RESULTS / SETUPS[name]).open())}


def with_answers(questions: list[dict], answered: list[set[str]]) -> tuple[list[dict], list[str]]:
    """The questions that every setup has a stored answer for, and the ids of the others. Questions added to the gold
    after the setups ran (dataset v3.0-draft.3) have none; they are scored when the setups run again."""
    keep = [q for q in questions if all(q["id"] in ids for ids in answered)]
    return keep, [q["id"] for q in questions if q not in keep]


def stored_rows(name: str, questions: list[dict], rows: dict[str, dict] | None = None) -> dict[str, dict]:
    """The stored answers of a setup to these questions. A metric needs a response to every question."""
    rows = stored(name) if rows is None else rows
    if missing := [q["id"] for q in questions if q["id"] not in rows]:
        raise SystemExit(f"setup {name} has no stored answer for {missing}")
    if changed := [q["id"] for q in questions if rows[q["id"]]["question"] != q["question"]]:
        raise SystemExit(f"setup {name} answered another wording of {changed}")
    return {q["id"]: rows[q["id"]] for q in questions}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write-records", action="store_true", help="save the per-question rows and a run record for each setup")
    add_dataset_option(ap)
    args = ap.parse_args()
    chunks = load_chunks("legal_unit")
    units = unit_chunks(chunks)
    path, all_questions, version = gold("dev", version=args.dataset)
    answerable = [q for q in all_questions if q["answerable"]]
    saved = {name: stored(name) for name in ("A", "B")}
    questions, skipped = with_answers(answerable, [set(r) for r in saved.values()])
    print(f"dev: {len(answerable)} answerable questions, {len(questions)} with stored answers of A and B, "
          f"{len(skipped)} skipped (no stored answer)" + (f": {', '.join(skipped)}" if skipped else ""))
    rows = {name: stored_rows(name, questions, saved[name]) for name in ("A", "B")}
    if any(a[f] != rows["B"][i][f] for i, a in rows["A"].items() for f in SAME_RETRIEVAL):
        raise SystemExit("setups A and B do not have the same retrieval settings")
    ranked = {i: r["context"] for i, r in rows["A"].items()}
    top = rows["B"][questions[0]["id"]]["expand_top"]
    results = {"A": {i: [[c] for c in ids] for i, ids in ranked.items()},
               "B": {i: whole_unit_results(ids, chunks, units, top) for i, ids in ranked.items()}}
    differs = [i for i, r in rows["B"].items() if r["refusal_reason"] != "below_threshold"
               and r["context"] != [c for carried in results["B"][i] for c in carried]]
    if differs:
        raise SystemExit(f"the stored context of setup B is not the expanded list of setup A for {differs}")
    groups = {"A": lambda g: g, "B": lambda g: unit_key(chunks[g])}

    for name in ("A", "B"):
        scored = [score(q, rows[name][q["id"]], results[name][q["id"]], groups[name]) for q in questions]
        metrics = {m: stats.bootstrap([s[m] for s in scored if s[m] is not None]) for m in METRICS}
        old = article_level(list(rows[name].values()), ranked, chunks)
        answers = [s for s in scored if s["answered"]]
        uncited = sum(s["citation_precision"] is None for s in answers)
        print(f"setup {name}, dev, {len(questions)} answerable questions, dataset {version}")
        for m in METRICS:
            print(f"  {m}: {metrics[m]['text']} | article level, v2: {old[m]}")
        print(f"  answers without a citation: {uncited} of {len(answers)}")
        print("  gold units not in the context: " + (", ".join(f"{s['id']} {s['missed']}" for s in scored if s["missed"]) or "none"))
        if args.write_records:
            s = row_settings(rows[name][questions[0]["id"]])
            out = RESULTS / f"diagnostics_v3_dev_{name}.jsonl"
            out.write_text("".join(json.dumps(x) + "\n" for x in scored))
            with record("diagnostics", f"{name}: {setup(s)}", models(s), {k: s[k] for k in SETTINGS} | {"model_calls": "none, stored rows"},
                        dataset(path, questions, "dev") | {"version": version}, protocol=version) as r:
                r |= {"metrics": metrics, "outcomes": rows_file(out) | {"rows": len(scored)}}


if __name__ == "__main__":
    main()
