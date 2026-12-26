"""The baseline on dev: setups v1 and B from their stored responses and the reference labels. No generator or judge is called.

    make up                                  # Postgres is needed for the ranked lists
    python eval/baseline.py                  # print the tables
    python eval/baseline.py --write-records  # also save the per-question rows, the failure sheet of B and a run record
    python eval/baseline.py --dataset v3.1   # needed key facts only, with the strict rate of v3.0 next to it

Outcomes: a response with a row in the label sheet gets the labels of eval/labels/dev_reference.jsonl, which come from
Claude and were made without the setup in view. A response without a row is a refusal that code recognised. The script
stops unless each setup has exactly one outcome for each dev question.

With dataset v3.1 the correctness is that of protocol v3.1 (record 0033), and the strict fully correct rate, in which every key
fact counts, is printed next to the fully correct rate. This needs the labels of the cores (eval/core_labels.py); the script
stops when one is missing.

Diagnostics (docs/EVAL.md, section 5): each setup with its own retrieval, k and context. The questions are searched again
(this embeds them on the CPU), because the stored context of v1 ends at rank 5 and B's has no ranks. The script stops when
a rebuilt context differs from the stored one. Retrieval is scored before the refusal floor, as if every question went on
to the generator. Context recall is taken at the setup's k (5 for v1, 10 for B), MRR and nDCG over the first 10 results.

Files in eval/results/ (not in the repository): baseline_dev_rows.jsonl, one row per question and setup; and
failures_dev_B.jsonl, one row per question that B did not answer correctly and grounded, or did not refuse when
unanswerable. With dataset v3.1 their names end in _v3.1. The run record has aggregates only.
"""
import argparse
import collections
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))  # the eval scripts are siblings, not a package
import stats  # noqa: E402
from answer_eval import SETTINGS, load_chunks, models, setup  # noqa: E402
from core_labels import CORES, core_rows, with_cores  # noqa: E402
from diagnostics import (MAX_RANK, METRICS, citation_precision, first_ranks, ndcg, recall, rr, unit_chunks,  # noqa: E402
                         whole_unit_results)
from judge_v3 import derive  # noqa: E402
from label_sheet import KEY, LABELS  # noqa: E402
from respond import RESULTS, add_dataset_option, gold, responses_path  # noqa: E402

from rvs.eval.runs import dataset, load, record, rows_file, sha256  # noqa: E402
from rvs.generate.answer import unit_key  # noqa: E402

NAMES = ("B", "v1")   # the order of every paired comparison: B against v1
CAUSES = {"below_threshold": "below_floor", "llm_not_covered": "not_covered"}   # refusals that code recognises
IN_WORDS = "in_words"   # an answer to the code, a refusal to the reader (docs/EVAL.md, section 4)
ANSWERED = ("correct", "partly_correct")   # the answers that have a groundedness label
STRICT = "Strict fully correct rate"   # only with dataset v3.1; reported, not a gate
# docs/EVAL.md section 7: which questions a paired comparison uses, and what counts as 1
PAIRED = {"Hallucination rate": (lambda o: True, lambda o: hallucinated(o)),
          "Correct refusal rate": (lambda o: not o["answerable"], lambda o: o["correctness"] == "refusal"),
          "Wrong refusal rate": (lambda o: o["answerable"], lambda o: o["correctness"] == "refusal"),
          "Fully correct rate": (lambda o: o["answerable"], lambda o: o["correctness"] == "correct"),
          STRICT: (lambda o: o["answerable"], lambda o: o["strict_correctness"] == "correct"),
          "Grounded rate": (lambda o: o["correctness"] in ANSWERED, lambda o: o["groundedness"] == "grounded")}


def read(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.open(encoding="utf-8")]


# ---------- outcomes ----------

def author(q: dict) -> str:
    """Who drafted the question: the 65 from before 19 Dec 2026, and the new ones by Qwen and by Claude."""
    if q["source"]["drafted_by"].startswith("qwen"):
        return "Qwen drafts"
    return "Claude, new" if q["source"]["date"] >= "2026-12-19" else "older questions"


def hallucinated(o: dict) -> bool:
    return o["correctness"] == "incorrect" or o["groundedness"] == "misgrounded"


def join(name: str, questions: list[dict], responses: list[dict], key: dict[str, list[str]], sheet: dict[str, dict],
         reference: dict[str, dict], marked: bool = False) -> dict[str, dict]:
    """Question id -> outcome of one setup. `key` is sheet row -> setups, `sheet` and `reference` are by sheet row. With
    `marked` key facts (dataset v3.1) the correctness is that of protocol v3.1, and each outcome also has the strict one."""
    ids = [q["id"] for q in questions]
    if collections.Counter(r["id"] for r in responses) != collections.Counter(ids):
        raise SystemExit(f"setup {name} does not have exactly one response to each question")
    labelled = [row for row, setups in key.items() if name in setups]
    by_id = {sheet[row]["id"]: row for row in labelled}
    if len(by_id) != len(labelled):
        raise SystemExit(f"setup {name} has two sheet rows for one question")
    by_question, out = {r["id"]: r for r in responses}, {}
    for q in questions:
        r, row = by_question[q["id"]], by_id.pop(q["id"], None)
        if r["question"] != q["question"]:
            raise SystemExit(f"setup {name} answered another wording of {q['id']}")
        if r["refused"] != (row is None):
            raise SystemExit(f"setup {name}, {q['id']}: refused by code {r['refused']}, but sheet row {row}")
        if row is None:
            labels, cause = None, CAUSES[r["refusal_reason"]]
            correctness = strict = "refusal"
            groundedness = None
        else:
            labels = reference[row]
            if labels["id"] != q["id"] or sheet[row]["response"] != r["answer"]:
                raise SystemExit(f"setup {name}, {q['id']}: {row} labels another response")
            strict, groundedness = derive(q["answerable"], labels)
            correctness = derive(q["answerable"], labels, q["key_facts"])[0] if marked else strict
            cause = IN_WORDS if correctness == "refusal" else None
        out[q["id"]] = {"id": q["id"], "setup": name, "answerable": q["answerable"], "type": q["type"], "author": author(q),
                        "response_type": "refusal" if correctness == "refusal" else "answer", "refusal_cause": cause,
                        "correctness": correctness, "groundedness": groundedness,
                        "key_facts": len(q["key_facts"]),
                        "key_facts_covered": sum(f["status"] == "covered" for f in labels["key_facts"]) if labels else 0,
                        "latency_ms": round(r["timings_ms"]["total"] - r["timings_ms"]["pause"], 1), "sheet_row": row}
        if marked:
            out[q["id"]]["strict_correctness"] = strict
    if by_id:
        raise SystemExit(f"setup {name}: sheet rows of unknown questions {sorted(by_id)}")
    return out


def has_strict(outcomes: list[dict]) -> bool:
    return any("strict_correctness" in o for o in outcomes)


def gate_counts(outcomes: list[dict]) -> dict[str, tuple[int, int]]:
    """(numerator, denominator) of the five gate metrics (docs/EVAL.md, section 5), and of the strict fully correct rate when
    the outcomes have the strict label."""
    answers = [o for o in outcomes if o["response_type"] == "answer"]
    yes, no = [o for o in outcomes if o["answerable"]], [o for o in outcomes if not o["answerable"]]
    graded = [o for o in answers if o["correctness"] in ANSWERED]
    return {"Hallucination rate": (sum(map(hallucinated, answers)), len(answers)),
            "Correct refusal rate": (sum(o["response_type"] == "refusal" for o in no), len(no)),
            "Wrong refusal rate": (sum(o["response_type"] == "refusal" for o in yes), len(yes)),
            "Fully correct rate": (sum(o["correctness"] == "correct" for o in yes), len(yes)),
            **({STRICT: (sum(o["strict_correctness"] == "correct" for o in yes), len(yes))} if has_strict(outcomes) else {}),
            "Grounded rate": (sum(o["groundedness"] == "grounded" for o in graded), len(graded))}


def gates(outcomes: list[dict]) -> dict[str, dict]:
    """Each metric with its interval and whether it would pass; the strict rate is not a gate, so it has no `passed`. Gates
    are decided on the final split only."""
    return {m: ({} if m == STRICT else stats.gate(m, k, n) if n else {"passed": None}) | stats.rate(k, n)
            for m, (k, n) in gate_counts(outcomes).items()}


def paired_tests(first: dict[str, dict], second: dict[str, dict]) -> dict[str, dict]:
    """Exact McNemar per metric, on the questions where `use` holds for both setups."""
    out = {}
    for m, (use, hit) in PAIRED.items():
        if m == STRICT and not has_strict(list(first.values())):
            continue
        ids = [i for i in first if use(first[i]) and use(second[i])]
        out[m] = stats.mcnemar([hit(first[i]) for i in ids], [hit(second[i]) for i in ids])
    return out


def breakdown(outcomes: list[dict], field: str) -> dict[str, dict[str, int]]:
    """Counts of each outcome per value of `field`. Counts only: the groups are too small for rates."""
    out = collections.defaultdict(collections.Counter)
    for o in outcomes:
        kind = o["correctness"] + (f", {o['groundedness']}" if o["groundedness"] else "")
        out[o[field]][("answerable: " if o["answerable"] else "unanswerable: ") + kind] += 1
    return {k: dict(sorted(v.items())) for k, v in sorted(out.items())}


# ---------- retrieval ----------

def search_all(questions: list[dict], s: dict) -> dict[str, list[str]]:
    """Question id -> the chunk ids of the first 10 results of the setup's own retrieval."""
    from rvs.retrieve.hybrid import retrieve, store_model
    from rvs.stores.build import open_store
    store = open_store(s["store"], s["index"], s["strategy"], model=store_model(s["mode"]))
    try:
        return {q["id"]: [h.chunk_id for h in retrieve(q["question"], store, s["strategy"], s["mode"], k=MAX_RANK)[0]]
                for q in questions}
    finally:
        store.conn.close()


def carried(ranked: list[str], s: dict, chunks: dict, units: dict) -> list[list[str]]:
    """For each result, the chunks it adds to the context (docs/EVAL.md, section 5)."""
    return whole_unit_results(ranked, chunks, units, s["expand_top"]) if s["expand"] == "unit" else [[c] for c in ranked]


def rebuilt_context(row: dict, ranked: list[str], results: list[list[str]]) -> list[str]:
    """What the pipeline saves as context: below the floor it stops before units are expanded."""
    k = row["k"]
    return ranked[:k] if row["refusal_reason"] == "below_threshold" else [c for ids in results[:k] for c in ids]


def diagnose(q: dict, row: dict, outcome: dict, results: list[list[str]], group) -> dict:
    """The five diagnostics of one question; None where docs/EVAL.md does not count the question. Citation precision is
    for answers, so a refusal in words has none, even when it cites a passage."""
    if not q["answerable"]:
        return dict.fromkeys(METRICS)
    ranks, answer = first_ranks(q, results), outcome["response_type"] == "answer"
    return {"context_recall": recall(q, ranks, row["k"]), "recall_at_5": recall(q, ranks, 5), "mrr": rr(ranks),
            "ndcg_at_10": ndcg(q, ranks, group),
            "citation_precision": citation_precision(q, row["citations"], row["invalid_citations"]) if answer else None}


def means(outcomes: list[dict]) -> dict[str, dict]:
    return {m: stats.bootstrap([o[m] for o in outcomes if o[m] is not None]) for m in METRICS}


def mean_differences(first: dict[str, dict], second: dict[str, dict]) -> dict[str, dict]:
    """The interval of first - second per diagnostic, on the questions where both setups have a value."""
    out = {}
    for m in METRICS:
        ids = [i for i in first if first[i][m] is not None and second[i][m] is not None]
        out[m] = stats.paired_bootstrap([first[i][m] for i in ids], [second[i][m] for i in ids])
    return out


# ---------- the failure sheet ----------

def failed(o: dict) -> bool:
    return (o["correctness"], o["groundedness"]) != ("correct", "grounded") if o["answerable"] else o["correctness"] != "refusal"


def place(unit: str, ranked: list[str], results: list[list[str]], group) -> dict:
    """The rank of the result that the unit belongs to, and whether its text is in the context built from the results. A
    unit with a rank whose text is missing was cut by a length cap."""
    rank = next((n for n, c in enumerate(ranked, 1) if group(c) == group(unit)), None)
    inside = any(unit in ids for ids in results)
    return {"unit": unit, "rank": rank, "in_context": inside, "cut_by_cap": rank is not None and not inside}


def failure(q: dict, row: dict, o: dict, labels: dict | None, ranked: list[str], results: list[list[str]], group) -> dict:
    """What a reader needs to type the failure. `units` describes the context before the refusal floor; for a refusal below
    the floor the generator never saw it."""
    status = {f["id"]: f["status"] for f in labels["key_facts"]} if labels else {}
    core = {f["id"]: {"core_status": f["core"]} for f in labels["key_facts"] if "core" in f} if labels else {}
    return {"id": q["id"], "question": q["question"], "type": q["type"], "answerable": q["answerable"], "author": o["author"],
            "unanswerable_reason": q.get("unanswerable_reason"), "gold_units": q["gold_units"],
            "acceptable_units": q["acceptable_units"],
            "units": [place(g, ranked, results, group)
                      | {"replacements": [place(a["unit"], ranked, results, group) for a in q["acceptable_units"]
                                          if a["instead_of"] == g]} for g in q["gold_units"]],
            "top_score": row["top_score"], "floor": float(row["threshold"]), "refusal_cause": o["refusal_cause"],
            "response": row["answer"], "valid_citations": row["citations"], "invalid_citations": row["invalid_citations"],
            "key_facts": [{"id": f"K{n}", **f, "status": status.get(f"K{n}", "not labelled: refused by code")}
                          | core.get(f"K{n}", {})
                          for n, f in enumerate(q["key_facts"], 1)],
            "correctness": o["correctness"], "groundedness": o["groundedness"],
            "false_statements": labels["false_statements"] if labels else [], "statements": labels["statements"] if labels else [],
            "reference_reason": labels["reason"] if labels else None}


# ---------- command line ----------

def recorded_latency(path: Path) -> dict:
    """p50 and p95 from the run record that made this response file."""
    found = [r for r in load("respond", "dev") if r["outcomes"]["sha256"] == sha256(path)]
    if not found:
        raise SystemExit(f"no run record for {path.name} as it is now")
    return found[-1]["latency_ms"] | {"run_id": found[-1]["run_id"]}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--write-records", action="store_true", help="save the rows, the failure sheet of B and a run record")
    add_dataset_option(ap)
    args = ap.parse_args()
    path, questions, version = gold("dev", version=args.dataset)
    marked = version != "v3.0"
    chunks = load_chunks("legal_unit")
    units, key = unit_chunks(chunks), json.loads(KEY.read_text())
    sheet, reference = ({r["row"]: r for r in read(LABELS / f)} for f in ("dev_sheet.jsonl", "dev_reference.jsonl"))
    if not set(key) == set(sheet) == set(reference):
        raise SystemExit("the key, the sheet and the reference labels do not have the same rows")
    if marked:
        reference = with_cores(reference, core_rows(questions, sheet, reference), read(CORES) if CORES.exists() else [])

    responses = {name: {r["id"]: r for r in read(responses_path("dev", name))} for name in NAMES}
    outcomes = {name: join(name, questions, read(responses_path("dev", name)), key, sheet, reference, marked)
                for name in NAMES}
    groups = {"B": lambda c: unit_key(chunks[c]), "v1": lambda c: c}   # what one result is: a whole unit, or a chunk
    settings, ranked, results = {}, {}, {}
    for name in NAMES:
        rows = responses[name]
        s = settings[name] = {k: rows[questions[0]["id"]][k] for k in SETTINGS}
        ranked[name] = search_all(questions, s)
        results[name] = {i: carried(ids, s, chunks, units) for i, ids in ranked[name].items()}
        differs = [i for i, r in rows.items() if rebuilt_context(r, ranked[name][i], results[name][i]) != r["context"]]
        if differs:
            raise SystemExit(f"setup {name}: the rebuilt context differs from the stored one for {differs}")
        print(f"setup {name}: {len(rows)} rebuilt contexts equal the stored ones")
        for q in questions:
            o = outcomes[name][q["id"]]
            o |= diagnose(q, rows[q["id"]], o, results[name][q["id"]], groups[name])

    per_setup = {name: {"gates": gates(list(o.values())), "diagnostics": means(list(o.values()))} for name, o in outcomes.items()}
    tests = paired_tests(outcomes["B"], outcomes["v1"])
    differences = mean_differences(outcomes["B"], outcomes["v1"])
    counts, latency = {}, {name: recorded_latency(responses_path("dev", name)) for name in NAMES}
    print(f"\ndev, {len(questions)} questions, dataset {version}; labels: Claude, blind to the setup")
    for name in NAMES:
        rows = list(outcomes[name].values())
        refusals = {kind: dict(sorted(collections.Counter(o["refusal_cause"] for o in rows if o["refusal_cause"]
                                                          and o["answerable"] == want).items()))
                    for kind, want in (("answerable", True), ("unanswerable", False))}
        uncited = sum(o["answerable"] and o["response_type"] == "answer" and o["citation_precision"] is None for o in rows)
        counts[name] = {"refusal_causes": refusals, "answers_without_a_citation": uncited,
                        "by_author": breakdown(rows, "author"), "by_type": breakdown(rows, "type")}
        print(f"\nsetup {name}: {setup(settings[name])}")
        for m, g in per_setup[name]["gates"].items():
            print(f"  {m}: {g['text']} | " + (f"would pass: {g['passed']}" if "passed" in g else "not a gate"))
        for m, d in per_setup[name]["diagnostics"].items():
            print(f"  {m}{'@' + str(settings[name]['k']) if m == 'context_recall' else ''}: {d['text']}")
        print(f"  answers to answerable questions without a citation: {uncited}")
        print(f"  refusals by cause: {refusals}")
        print(f"  latency ms: {latency[name]}")
        for field in ("by_author", "by_type"):
            print(f"  {field}:")
            for value, c in counts[name][field].items():
                print(f"    {value}: {c}")
    print("\nB against v1, exact McNemar")
    for m, t in tests.items():
        print(f"  {m}: n {t['n']}, 1 only in B {t['only_first']}, 1 only in v1 {t['only_second']}, p {t['p']:.4g}")
    print("\nB minus v1, paired bootstrap")
    for m, d in differences.items():
        print(f"  {m}: {d['text']}")

    labels = {i: reference.get(o["sheet_row"]) for i, o in outcomes["B"].items()}
    failures = [failure(q, responses["B"][q["id"]], outcomes["B"][q["id"]], labels[q["id"]], ranked["B"][q["id"]],
                        results["B"][q["id"]], groups["B"]) for q in questions if failed(outcomes["B"][q["id"]])]
    kinds = collections.Counter(("answerable" if f["answerable"] else "unanswerable", f["correctness"], f["groundedness"]
                                 or f["refusal_cause"]) for f in failures)
    print(f"\nfailure sheet of B: {len(failures)} rows")
    for kind, n in sorted(kinds.items(), key=str):
        print(f"  {', '.join(k for k in kind if k)}: {n}")
    if not args.write_records:
        return
    suffix = f"_{version}" if marked else ""   # the files of v3.0 stay as their run record names them
    rows_path, failures_path = RESULTS / f"baseline_dev_rows{suffix}.jsonl", RESULTS / f"failures_dev_B{suffix}.jsonl"
    rows_path.write_text("".join(json.dumps(o) + "\n" for name in NAMES for o in outcomes[name].values()))
    failures_path.write_text("".join(json.dumps(f, ensure_ascii=False) + "\n" for f in failures), encoding="utf-8")
    inputs = {p.name: sha256(p) for p in (LABELS / "dev_reference.jsonl", LABELS / "dev_sheet.jsonl", KEY,
                                         *([CORES] if marked else []), *(responses_path("dev", name) for name in NAMES))}
    config = {"setups": settings, "labels": "reference, Claude, blind to the setup", "model_calls": "none, stored responses",
              "inputs_sha256": inputs}
    used = {f"{name} {role}": m for name in NAMES for role, m in models(settings[name]).items()}
    with record("baseline", "B against v1", used, config, dataset(path, questions, "dev") | {"version": version},
                protocol=version) as r:
        r |= {"metrics": {f"{name} {m}": v for name in NAMES for part in per_setup[name].values() for m, v in part.items()},
              "paired_mcnemar_B_v1": tests, "paired_difference_B_minus_v1": differences, "counts": counts, "latency_ms": latency,
              "failures_B": {", ".join(k for k in kind if k): n for kind, n in sorted(kinds.items(), key=str)},
              "outcomes": rows_file(rows_path) | {"rows": len(NAMES) * len(questions)}}


if __name__ == "__main__":
    main()
