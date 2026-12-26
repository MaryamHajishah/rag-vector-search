"""The judge: a model of another family labels responses with the typology of docs/EVAL.md, section 4 (record 0028).

    python eval/judge_v3.py --calibration --dry-run      # estimated prompt sizes, no request
    python eval/judge_v3.py --calibration --longest 3    # smoke test on the 3 longest rows
    python eval/judge_v3.py --calibration                # rows of the 30 calibration questions, against the reference
    python eval/judge_v3.py --test                       # rows of the 80 test questions, once, with the fixed prompt
    python eval/judge_v3.py --responses PATH             # a file of eval/respond.py; validation needs --look N, final --final-exam

One request per response. The judge sees the question, the key facts, the gold units, the passages the response cites and
the response, never the setup. It answers small questions (is this fact covered, does this passage support this sentence);
derive() turns the answers into correctness and groundedness, for the reference labels in the same way. With the marked key
facts of dataset v3.1 it gives the correctness of protocol v3.1 (record 0033), without them the strict one of v3.0.

Each row is saved as soon as it is made, and the same command continues after the saved rows. When a daily quota is reached
or the provider stays overloaded, the run exits with code 75 or 76. Every row keeps the hash of its request, so rows made
from another prompt or other texts stop the script. Rows and disagreements are printed for dev only. (eval/judge.py is
the judge of protocol v2.)

--test also reports the kappa of the response type, both kappas per setup, and the gate metrics of docs/EVAL.md, section 5,
per setup from the judge's labels next to the reference. It reads which setup wrote a row (eval/results/label_key.json) only
when every row is judged. "mixed" is the second set of labels of the gate rule (record 0033): correctness from the
reference and groundedness from the judge's statements, whatever the judge says about correctness. An answer whose reply is
invalid twice is misgrounded there, and the number of such replies is printed and recorded.

--calibration and --test stay on dataset v3.0, on which the judge was validated (record 0029). --responses also takes --dataset
v3.1; the request is the same, because the judge does not see the marks, and the judge's own correctness stays the strict one.

When the saved rows have no run record with these figures, the script writes one and sends nothing.
"""
import argparse
import collections
import json
import logging
import re
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))  # the eval scripts are siblings, not a package
import stats  # noqa: E402
from answer_eval import load_chunks  # noqa: E402
from label_sheet import KEY, LABELS, sheet  # noqa: E402
from respond import DATASET, EVAL, RESULTS, add_dataset_option, gold  # noqa: E402

from rvs.eval.runs import dataset, load, record, rows_file, sha256  # noqa: E402
from rvs.eval.splits import current, require_allowed  # noqa: E402
from rvs.llm import client  # noqa: E402

PROMPTS = EVAL / "prompts"
PROVIDER, MODEL = "groq", "openai/gpt-oss-120b"   # record 0021
SEED, SECOND_SEED = 20261223, 20261224            # the second only after an unusable reply
# Record 0028 asks for "high", and for "medium" if a reply is cut off in the smoke test. On 23 Dec 2026 "high" gave no
# usable reply on the 3 longest calibration rows. Checked on one of them: the reasoning alone reached 3,072 output
# tokens, where Groq stopped it.
EFFORT = "medium"
RESAMPLES = 2_000          # bootstrap resamples of the kappas, fixed in record 0028
MAX_PROMPT_TOKENS = 5_000  # above this the run stops before the first request (record 0028)
CHARS_PER_TOKEN = 4        # rough estimate for English; the reply has the real count
CORRECTNESS = ("refusal", "correct", "partly_correct", "incorrect")
GROUNDEDNESS = ("grounded", "ungrounded", "misgrounded")
SETUP_NAMES = ("B", "v1")
TYPE_KAPPA = "kappa response type"   # its presence marks a run record that has the figures per setup
VALUES = {"response_type": ("refusal", "answer"), "status": ("covered", "missing", "contradicted"),
          "support": ("supported", "not_supported", "no_citation")}


def strict(**fields) -> dict:
    """A JSON schema object with exactly these fields, all required."""
    return {"type": "object", "properties": fields, "required": list(fields), "additionalProperties": False}


def one_of(field: str) -> dict:
    return {"type": "string", "enum": list(VALUES[field])}


TEXT = {"type": "string"}
SCHEMA = strict(reason=TEXT, response_type=one_of("response_type"),   # reason first: it is written before the labels
                key_facts={"type": "array", "items": strict(id=TEXT, status=one_of("status"))},
                false_statements={"type": "array", "items": TEXT},
                statements={"type": "array", "items": strict(quote=TEXT, support=one_of("support"))})


# ---------- the request ----------

def params(effort: str, seed: int = SEED) -> dict:
    return {"temperature": 0, "seed": seed, "schema": SCHEMA, "reasoning_effort": effort}


def fact_ids(row: dict) -> list[str]:
    return [f"K{n}" for n in range(1, len(row["key_facts"]) + 1)]


def message(row: dict, chunks: dict) -> str:
    """What the judge reads about one row of the label sheet. The response comes last."""
    units = list(dict.fromkeys(f["unit"] for f in row["key_facts"]))   # exactly the gold units (docs/EVAL.md, section 2)
    cited = [f"[{c['id']}] (shown above)" if c["id"] in units else f"[{c['id']}] {c['text']}" for c in row["cited"]]
    cited += [f"[{i}] NOT IN THE CONTEXT" for i in row["invalid_ids"]]
    parts = [f"Question: {row['question']}",
             "The acts answer this question: " + ("yes" if row["answerable"] else f"no, because {row['unanswerable_reason']}"),
             "\n".join(["Key facts:"] + ([f"{k}: {f['fact']}" for k, f in zip(fact_ids(row), row["key_facts"])] or ["none"])),
             "\n\n".join(["Passages with the correct answer:"] + ([f"[{u}] {chunks[u]['text']}" for u in units] or ["none"])),
             "\n\n".join(["Passages the response cites:"] + (cited or ["none"])),
             f"Response:\n{row['response']}"]
    return "\n\n".join(parts)


def estimated_tokens(system: str, user: str) -> int:
    return round((len(system) + len(user)) / CHARS_PER_TOKEN)


# ---------- the reply ----------

def parse(text: str, ids: list[str]) -> dict | None:
    """The reply with its key facts in the order of the question. None when it is not the asked JSON or does not name
    every key fact exactly once."""
    try:
        d = json.loads(text)
        ok = (set(d) == set(SCHEMA["properties"]) and isinstance(d["reason"], str)
              and d["response_type"] in VALUES["response_type"]
              and all(set(f) == {"id", "status"} and f["status"] in VALUES["status"] for f in d["key_facts"])
              and all(isinstance(s, str) for s in d["false_statements"])
              and all(set(s) == {"quote", "support"} and s["support"] in VALUES["support"] for s in d["statements"])
              and sorted(f["id"] for f in d["key_facts"]) == sorted(ids))
    except (ValueError, KeyError, TypeError):
        return None
    return d | {"key_facts": sorted(d["key_facts"], key=lambda f: ids.index(f["id"]))} if ok else None


def groundedness(statements: list[dict]) -> str:
    """The groundedness of an answer from the support of its key statements; without any statement it is ungrounded."""
    support = {s["support"] for s in statements}
    if "not_supported" in support:
        return "misgrounded"
    return "grounded" if support == {"supported"} else "ungrounded"


def stated(label: dict, fact: dict) -> bool:
    """Protocol v3.1: nothing that the question needs is missing from this key fact. `label` has the status of the whole
    fact and, for a `partly` fact that is not covered, `core`: covered or missing."""
    if fact["mark"] == "extra" or label["status"] == "covered":
        return True
    if fact["mark"] == "needed":
        return False
    if label.get("core") not in ("covered", "missing"):
        raise ValueError(f"{label['id']} is marked partly and not covered, but has no label for its core")
    return label["core"] == "covered"


def derive(answerable: bool, labels: dict, facts: list[dict] | None = None) -> tuple[str, str | None]:
    """(correctness, groundedness) from the fields of a reply or of a reference row. Groundedness is None unless the
    answer is correct or partly correct. Without `facts` the label is the strict one: every key fact counts. With `facts`,
    the marked key facts of the question in their order, it is the one of protocol v3.1. The marks can only turn partly
    correct into correct: anything false, also in an extra part, is incorrect in both."""
    status = {f["status"] for f in labels["key_facts"]}
    if labels["response_type"] == "refusal":
        return "refusal", None
    if not answerable or "contradicted" in status or labels["false_statements"]:
        return "incorrect", None
    if facts is None:
        complete = status == {"covered"}
    else:
        complete = all([stated(label, fact) for label, fact in zip(labels["key_facts"], facts, strict=True)])
    return "correct" if complete else "partly_correct", groundedness(labels["statements"])


def ask(system: str, user: str, effort: str, seed: int) -> dict:
    """One reply. Output that breaks the schema comes from Groq as HTTP 400; it counts as an unusable reply."""
    try:
        return client.complete(PROVIDER, MODEL, system, user, params(effort, seed))
    except client.Paused:
        raise
    except RuntimeError as e:
        if "json_validate_failed" not in str(e):
            raise
        return {"text": "", "tokens_in": 0, "tokens_out": 0, "stop_reason": "json_validate_failed"}


def judge_one(row: dict, system: str, user: str, effort: str) -> dict:
    replies, labels = [], None
    for seed in (SEED, SECOND_SEED):
        replies.append(ask(system, user, effort, seed))
        labels = parse(replies[-1]["text"], fact_ids(row))
        if labels:
            break
    out = {"row": row["row"], "id": row["id"], "status": "valid" if labels else "invalid"}
    if labels:
        correctness, groundedness = derive(row["answerable"], labels)
        out |= labels | {"correctness": correctness, "groundedness": groundedness}
    return out | {"model": f"{PROVIDER}/{MODEL}", "effort": effort,
                  "request_sha256": client.cache_key(PROVIDER, MODEL, system, user, params(effort)),
                  "stop_reasons": [r["stop_reason"] for r in replies], "tokens_in": sum(r["tokens_in"] for r in replies),
                  "tokens_out": sum(r["tokens_out"] for r in replies)}


# ---------- the run ----------

def read(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.open(encoding="utf-8")] if path.exists() else []


def judge(rows: list[dict], users: dict[str, str], system: str, effort: str, out: Path) -> dict[str, dict]:
    """Judge the rows that have no saved label yet. Returns every saved label by row id. A pause leaves as client.Paused."""
    done = {r["row"]: r for r in read(out)}
    now = {i: client.cache_key(PROVIDER, MODEL, system, u, params(effort)) for i, u in users.items()}
    if stale := sum(r["request_sha256"] != now.get(i) for i, r in done.items()):
        raise SystemExit(f"{out.name}: {stale} saved rows come from another request (prompt, texts or settings)")
    out.parent.mkdir(exist_ok=True)
    with out.open("a", encoding="utf-8") as f:
        for n, row in enumerate(rows, 1):
            if row["row"] not in done:
                done[row["row"]] = judge_one(row, system, users[row["row"]], effort)
                f.write(json.dumps(done[row["row"]], ensure_ascii=False) + "\n")
                f.flush()
                print(f"judged {n} of {len(rows)}", flush=True)
    return done


def dev_rows(side: str) -> tuple[list[dict], dict[str, dict]]:
    """(sheet rows, reference labels by row id) of one side of the dev split."""
    rows, reference = read(LABELS / "dev_sheet.jsonl"), {r["row"]: r for r in read(LABELS / "dev_reference.jsonl")}
    if {r["row"]: r["id"] for r in rows} != {i: r["id"] for i, r in reference.items()}:
        raise SystemExit("the reference labels do not fit the sheet")
    ids = set(json.loads((LABELS / "dev_split.json").read_text())[side])
    return [r for r in rows if r["id"] in ids], reference


def side_questions(side: str) -> list[dict]:
    """Every dev question of one side, also those that have no row because code recognised each response as a refusal. The
    validation of the judge stays on dataset v3.0."""
    ids = set(json.loads((LABELS / "dev_split.json").read_text())[side])
    return [q for q in gold("dev", version="v3.0")[1] if q["id"] in ids]


def response_rows(path: Path, chunks: dict, look: int | None, final_exam: bool, version: str = DATASET) -> tuple[list[dict], str]:
    """(rows in the form of the sheet, split) of one response file. Refusals recognised by code are left out."""
    responses = read(path)
    splits = {current(r["split"]) for r in responses}
    if len(splits) != 1:
        raise SystemExit(f"{path.name}: {len(splits)} splits in the file, expected one")
    require_allowed(splits, look, final_exam)
    split = splits.pop()
    _, questions, _ = gold(split, final_exam, version)
    if {r["id"]: r["question"] for r in responses} != {q["id"]: q["question"] for q in questions}:
        raise SystemExit(f"{path.name} does not fit the {split} questions")   # no id in the message: it may be validation
    return sheet(questions, {path.stem: responses}, chunks)[0], split


# ---------- agreement with the reference ----------

def agreement(rows: list[dict], judged: dict[str, dict], reference: dict[str, dict]) -> dict:
    """Both kappas over questions, invalid replies left out. The table has the reference in rows, the judge in columns."""
    tables = {d: collections.defaultdict(lambda size=len(v): [0] * size ** 2)
              for d, v in (("correctness", CORRECTNESS), ("groundedness", GROUNDEDNESS))}
    for row in rows:
        c_table, g_table = tables["correctness"][row["id"]], tables["groundedness"][row["id"]]
        j = judged[row["row"]]
        if j["status"] == "invalid":
            continue
        (c, g), (jc, jg) = derive(row["answerable"], reference[row["row"]]), (j["correctness"], j["groundedness"])
        c_table[len(CORRECTNESS) * CORRECTNESS.index(c) + CORRECTNESS.index(jc)] += 1
        if g and jg:   # both call it correct or partly correct
            g_table[len(GROUNDEDNESS) * GROUNDEDNESS.index(g) + GROUNDEDNESS.index(jg)] += 1
    return {d: stats.kappa_report([t[i] for i in sorted(t)], RESAMPLES, SEED) for d, t in tables.items()}


def type_agreement(rows: list[dict], judged: dict[str, dict], reference: dict[str, dict]) -> dict:
    """Kappa of refusal against answer, over questions, invalid replies left out. Not part of the gate (record 0028)."""
    tables = collections.defaultdict(lambda: [0] * 4)
    for row in rows:
        j = judged[row["row"]]
        if j["status"] == "valid":
            ours, theirs = (c != "refusal" for c in (derive(row["answerable"], reference[row["row"]])[0], j["correctness"]))
            tables[row["id"]][2 * ours + theirs] += 1
    return stats.kappa_report([tables[i] for i in sorted(tables)], RESAMPLES, SEED)


def setup_outcomes(name: str, questions: list[dict], rows: list[dict], key: dict[str, list[str]], judged: dict[str, dict],
                   reference: dict[str, dict]) -> tuple[dict[str, list[dict]], int]:
    """(outcomes by source of the labels, invalid replies) of one setup, one outcome per question. The sources: `judge`,
    `reference`, and `mixed`, which has the correctness of the reference and, for every answer that is correct or partly
    correct there, the groundedness of the judge's statements. A question without a sheet row is a refusal that code
    recognised, in all three. A reply that was invalid twice has no labels: `judge` leaves the question out, and in `mixed` the
    answer is misgrounded, the strictest reading (record 0033). So `reference` and `mixed`, the two sets of the gate rule, always
    have every question."""
    own = [r for r in rows if name in key[r["row"]]]
    by_id = {r["id"]: r for r in own}
    if len(by_id) != len(own) or not set(by_id) <= {q["id"] for q in questions}:
        raise SystemExit(f"setup {name}: the sheet rows do not fit the questions")
    out, invalid = {"judge": [], "reference": [], "mixed": []}, 0
    for q in questions:
        row = by_id.get(q["id"])
        if row is None:
            labels = dict.fromkeys(out, ("refusal", None))
        else:
            j = judged[row["row"]]
            c, g = derive(q["answerable"], reference[row["row"]])
            labels = {"reference": (c, g)}
            if j["status"] == "invalid":
                invalid += 1
                labels["mixed"] = (c, "misgrounded" if g else None)
            else:
                labels |= {"judge": (j["correctness"], j["groundedness"]),
                           "mixed": (c, groundedness(j["statements"]) if g else None)}
        for source, (correctness, grounded) in labels.items():
            out[source].append({"answerable": q["answerable"], "correctness": correctness, "groundedness": grounded,
                                "response_type": "refusal" if correctness == "refusal" else "answer"})
    return out, invalid


def print_per_setup(questions: list[dict], rows: list[dict], key: dict[str, list[str]], judged: dict[str, dict],
                    reference: dict[str, dict]) -> dict[str, dict]:
    """Both kappas and the five gate metrics of each setup, printed and returned for the run record. Whether a gate passes
    is not shown: gates are decided on the final split."""
    from baseline import gate_counts   # here, because baseline.py imports derive() from this file
    out = {}
    for name in SETUP_NAMES:
        kappas = agreement([r for r in rows if name in key[r["row"]]], judged, reference)
        print_agreement({f"{name} {d}": k for d, k in kappas.items()}, (CORRECTNESS, GROUNDEDNESS))
        out |= {f"{name} kappa {d}": k for d, k in kappas.items()}
        outcomes, invalid = setup_outcomes(name, questions, rows, key, judged, reference)
        replies = stats.rate(invalid, sum(name in key[r["row"]] for r in rows))
        print(f"\nsetup {name}, {len(questions)} questions | invalid replies {replies['text']}: "
              "left out of judge, misgrounded in mixed")
        out[f"{name} invalid replies"] = replies
        counts = {source: gate_counts(o) for source, o in outcomes.items()}
        for metric in counts["judge"]:
            rates = {source: stats.rate(*c[metric]) for source, c in counts.items()}
            print(f"  {metric:<22}" + "".join(f" {source} {r['text']:<30}" for source, r in rates.items()).rstrip())
            out |= {f"{name} {metric}, {source}": r for source, r in rates.items()}
    return out


def print_agreement(result: dict, labels: tuple) -> None:
    """One table per kappa, so that a label which one side never gave can be seen; `labels` has the values of each."""
    for (dimension, k), values in zip(result.items(), labels):
        print(f"\n{dimension}: kappa {k['text']}, {k['questions']} questions | raw agreement {k['agreement']['text']}"
              + (f" | kappa undefined in {k['undefined_resamples']} resamples" if k["undefined_resamples"] else ""))
        size = len(values)
        print(f"  {'reference / judge':<20}" + "".join(f"{v:>16}" for v in (*values, "total")))
        for n, v in enumerate(values):
            counts = k["table"][n * size:(n + 1) * size]
            print(f"  {v:<20}" + "".join(f"{c:>16}" for c in (*counts, sum(counts))))
        columns = [sum(k["table"][n::size]) for n in range(size)]
        print(f"  {'total':<20}" + "".join(f"{c:>16}" for c in (*columns, sum(columns))))


def print_disagreements(rows: list[dict], judged: dict[str, dict], reference: dict[str, dict]) -> None:
    """Dev only: both labels, what they rest on, and both reasons."""
    def basis(labels: dict) -> str:
        facts = " ".join(f"{f['id']} {f['status']}" for f in labels["key_facts"]) or "no key facts"
        weak = [f"{s['support']}: {s['quote']}" for s in labels["statements"] if s["support"] != "supported"]
        return "\n".join([f"    {facts} | {len(labels['statements'])} statements"]
                         + [f"    false: {s}" for s in labels["false_statements"]] + [f"    {s}" for s in weak])
    for row in rows:
        j, r = judged[row["row"]], reference[row["row"]]
        ours = derive(row["answerable"], r)
        if j["status"] == "invalid":
            print(f"\n{row['row']} {row['id']}: invalid reply, reference {ours}")
        elif ours != (j["correctness"], j["groundedness"]):
            print(f"\n{row['row']} {row['id']} ({row['type']}): {row['question']}\n  reference {ours}: {r['reason']}\n{basis(r)}\n"
                  f"  judge {(j['correctness'], j['groundedness'])}: {j['reason']}\n{basis(j)}")


# ---------- command line ----------

def run(args: argparse.Namespace) -> None:
    chunks, reference = load_chunks("legal_unit"), None
    if args.responses:
        rows, split = response_rows(args.responses, chunks, args.look, args.final_exam, args.dataset)
        name = args.responses.stem
    else:
        side, split = "calibration" if args.calibration else "test", "dev"
        rows, reference = dev_rows(side)
        name = f"dev_{side}"
    prompt = PROMPTS / f"{args.prompt}.txt"
    system = prompt.read_text(encoding="utf-8").strip()
    users = {r["row"]: message(r, chunks) for r in rows}
    sizes = {i: estimated_tokens(system, u) for i, u in users.items()}
    print(f"{name}: {len(rows)} rows, {len({r['id'] for r in rows})} questions | estimated prompt tokens: "
          f"median {statistics.median(sizes.values()):.0f}, max {max(sizes.values())}")
    if max(sizes.values()) > MAX_PROMPT_TOKENS:
        raise SystemExit(f"a prompt is above {MAX_PROMPT_TOKENS} tokens; nothing was sent")
    if args.dry_run:
        return
    client.use_cache(True)
    out = RESULTS / f"judge_v3_{name}_{args.prompt}_{args.effort}.jsonl"
    if args.longest:   # a check of size and format: no kappa and no run record
        some = sorted(rows, key=lambda r: -sizes[r["row"]])[:args.longest]
        try:
            judged = judge(some, users, system, args.effort, out)
        except client.Paused as e:
            print(e)
            raise SystemExit(e.code) from e
        for r in some:
            j = judged[r["row"]]
            print(f"{r['row'] if split == 'dev' else 'row'}: {j['status']} | estimated {sizes[r['row']]}, in {j['tokens_in']}, "
                  f"out {j['tokens_out']} | stop {j['stop_reasons']}")
        print(f"LLM use this run: {client.usage()}")
        return

    def finish() -> dict:
        judged = judge(rows, users, system, args.effort, out)
        used = [judged[r["row"]] for r in rows]
        print(f"\n{len(used)} rows judged, {sum(j['status'] == 'invalid' for j in used)} invalid | "
              f"tokens in: median {statistics.median(j['tokens_in'] for j in used):.0f}, max {max(j['tokens_in'] for j in used)} | "
              f"tokens out: median {statistics.median(j['tokens_out'] for j in used):.0f}, max {max(j['tokens_out'] for j in used)}, "
              f"in and out together {sum(j['tokens_in'] + j['tokens_out'] for j in used)}")
        if reference is None:
            print(f"correctness {dict(collections.Counter(j.get('correctness') for j in used))} | "
                  f"groundedness {dict(collections.Counter(j.get('groundedness') for j in used))}")
            return {}
        print_disagreements(rows, judged, reference)
        result = agreement(rows, judged, reference)
        print_agreement(result, (CORRECTNESS, GROUNDEDNESS))
        metrics = {f"kappa {d}": k for d, k in result.items()}
        if args.test:   # every row is judged here: judge() leaves by an exception when a run pauses
            of_type = type_agreement(rows, judged, reference)
            print_agreement({"response type": of_type}, (VALUES["response_type"],))
            key = json.loads(KEY.read_text())
            metrics |= {TYPE_KAPPA: of_type} | print_per_setup(side_questions(side), rows, key, judged, reference)
        return metrics

    saved = {r["row"] for r in read(out)}
    if saved >= set(users) and any((r["outcomes"] or {}).get("sha256") == sha256(out)
                                   and (not args.test or TYPE_KAPPA in r["metrics"]) for r in load("judge_v3", split)):
        finish()   # everything is saved and recorded: only print it again
    else:
        path, questions, version = gold(split, args.final_exam, args.dataset)
        ids = {r["id"] for r in rows}
        config = {"rows": name, "prompt": prompt.name, "prompt_sha256": sha256(prompt), "reasoning_effort": args.effort,
                  "temperature": 0, "seeds": [SEED, SECOND_SEED]}
        if reference is not None:
            config |= {f: sha256(LABELS / f) for f in ("dev_sheet.jsonl", "dev_split.json", "dev_reference.jsonl")}
        if args.test:   # `data` below counts the questions that have a row; the gate metrics use the whole side
            config |= {KEY.name: sha256(KEY), "gate_metric_questions": len(side_questions(side))}
        data = dataset(path, [q for q in questions if q["id"] in ids], split) | {"version": version}
        with record("judge_v3", f"judge {name}, {args.prompt}, effort {args.effort}", {"judge": f"{PROVIDER}/{MODEL}"},
                    config, data, protocol=version, look=args.look) as r:
            r["metrics"] = finish()
            r["outcomes"] = rows_file(out) | {"rows": len(rows), "from_earlier_runs": len(saved)}
    print(f"LLM use this run: {client.usage()}")


def main() -> None:
    logging.basicConfig(level=logging.WARNING, format="%(message)s")   # shows the retries of rvs.llm.client
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    what = ap.add_mutually_exclusive_group(required=True)
    what.add_argument("--calibration", action="store_true")
    what.add_argument("--test", action="store_true")
    what.add_argument("--responses", type=Path, metavar="PATH")
    ap.add_argument("--prompt", choices=("judge_v1", "judge_v2"), default="judge_v1")
    ap.add_argument("--effort", choices=("high", "medium"), default=EFFORT, help=f"default {EFFORT}; see EFFORT")
    ap.add_argument("--dry-run", action="store_true", help="print the estimated prompt tokens and stop")
    ap.add_argument("--longest", type=int, metavar="N", help="judge only the N longest prompts")
    ap.add_argument("--look", type=int, metavar="N", help="validation responses, as look N of docs/LOOKS.md")
    ap.add_argument("--final-exam", action="store_true", help="responses to the sealed final questions (once, at release)")
    add_dataset_option(ap)
    args = ap.parse_args()
    if args.responses is None and args.dataset != "v3.0":
        ap.error("--calibration and --test are the validation of the judge on dataset v3.0 (record 0029)")
    if args.responses is None and (args.look is not None or args.final_exam):
        ap.error("--look and --final-exam go with --responses")
    if args.responses is None or not (args.look is not None or args.final_exam):
        run(args)
        return
    try:
        run(args)
    except Exception as e:   # a validation or final item could be quoted in the message
        status = re.search(r"HTTP \d+", str(e))
        raise SystemExit(f"{type(e).__name__}{' ' + status[0] if status else ''} (message withheld: not a dev file)") from None


if __name__ == "__main__":
    main()
