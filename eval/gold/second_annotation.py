"""The second annotation of the gold by a model of another family (docs/EVAL.md section 10, record 0024).

    python eval/gold/second_annotation.py candidates             # 14 shuffled candidate passages per question, all splits
    python eval/gold/second_annotation.py annotate --split dev   # one request per question; run again to resume
    python eval/gold/second_annotation.py annotate --split dev --ids q23 q91   # some dev questions, replies printed
    python eval/gold/second_annotation.py agree                  # both kappas per split and pooled, the gate, a run record
    python eval/gold/second_annotation.py disagreements          # one file per split for the adjudication
    python eval/gold/second_annotation.py spotcheck              # 30 dev questions for the project owner
    python eval/gold/second_annotation.py apply                  # both annotations and the adjudication into the v3 files

candidates (needs `make up`) takes every gold and acceptable unit of a question, fills up to CANDIDATES with the best
units of the fused chunk ranking (the lists and weights of the article mode, without its recital factor and without one
result per article) and shuffles them with a seed per question. The number is the same for every question, so it does not
show how many units are gold.

annotate shows the model the question and the passages P1 to P14, nothing of the primary annotation. A reply that is not
the asked JSON, or does not name every passage exactly once, is asked once more and then stored as `invalid`. A reply
whose answerability and marks contradict each other is stored as given, as `inconsistent`. Every row keeps the hash of
its request, so rows made from other candidates, another question text or another prompt stop the script.

apply adds `annotations.secondary` to every question (null for an invalid reply, which has no labels) and, for every
question with a block in <split>_adjudication.answers.jsonl, `annotations.adjudicated` and the block's replacement
fields. The primary annotation stays as it was. It counts the searches of every unanswerable question again, validates
every question, checks the strata of docs/EVAL.md section 3 and the near duplicates, and writes nothing if a check
fails. Run again, it gives the same files.

Files in eval/gold/review/: <split>_candidates.jsonl, <split>_second.jsonl, <split>_second_disagreements.md,
<split>_adjudication.answers.jsonl, dev_spotcheck.md and dev_spotcheck_notes.md. Only counts and agreement numbers are printed for validation and final, and
an unexpected error is reported without its message, because it could quote a question.
"""
import argparse
import collections
import datetime as dt
import json
import random
import re
import sys
from collections.abc import Callable
from pathlib import Path

from rvs.eval.runs import record, sha256
from rvs.eval.schema import CHUNKS, SPLITS, UNANSWERABLE_ONLY, load_questions, problems
from rvs.llm import client
from rvs.retrieve import article, bm25

sys.path[:0] = [str(Path(__file__).parent), str(Path(__file__).parents[1])]   # sibling scripts, not packages
import stats  # noqa: E402
from migrate import grep_check  # noqa: E402
from new_questions import DUPLICATE_COSINE, apportion, embedder, near_duplicates, read, strata  # noqa: E402

GOLD = Path(__file__).resolve().parent
REVIEW = GOLD / "review"
V3 = GOLD / "v3"
PROMPT = GOLD / "prompts" / "second_annotation.txt"
SPOTCHECK_PROMPT = GOLD / "prompts" / "spotcheck.txt"
SEED = 20261221
CANDIDATES = 14        # the largest set of gold and acceptable units has 12
RESAMPLES = 2_000      # bootstrap resamples of the kappas, fixed in record 0024
GATE = 0.6             # both pooled kappas (docs/EVAL.md section 10)
CALL_BUDGET = 400      # of the 1,000 calls a month of the trial key: one full repeat still fits
PROVIDER, MODEL = "cohere", "command-a-03-2025"   # record 0021
SCHEMA = {"type": "object", "required": ["reason", "passages", "answerable"], "properties": {
    "reason": {"type": "string"},   # first, so the model writes its reason before its decision
    "passages": {"type": "array", "items": {"type": "object", "required": ["id", "states_answer"], "properties": {
        "id": {"type": "string"}, "states_answer": {"type": "boolean"}}}},
    "answerable": {"type": "boolean"}}}
PARAMS = {"temperature": 0, "max_tokens": 1000, "schema": SCHEMA}
SPOTCHECK = {True: 20, False: 10}   # answerable and unanswerable dev questions
PART_SIZE = 10                      # spot-check items per part, one paste each
KINDS = ("answerability", "units", "invalid")


# ---------- files ----------

def dataset() -> dict:
    return json.loads((V3 / "MANIFEST.json").read_text())


def questions(split: str) -> list[dict]:
    """The questions of one split. The file must be the one the manifest names."""
    path = V3 / f"{split}.jsonl"
    if sha256(path) != dataset()["files"][path.name]["sha256"]:
        raise SystemExit(f"{path.name} is not the file of the manifest")
    return read(path)


def write_rows(path: Path, rows: list[dict]) -> None:
    """Through a temporary name, so an interrupted run leaves no half-written file."""
    part = path.with_suffix(".part")
    part.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
    part.replace(path)


def primary_units(q: dict) -> list[str]:
    """The gold and acceptable units of the primary annotation, each once (a unit can replace two gold units)."""
    return list(dict.fromkeys(q["annotations"]["primary"]["units"]))


# ---------- candidates ----------

def pick(q: dict, ranked: list[str]) -> list[str]:
    """The candidates of one question in the order they are shown."""
    units = primary_units(q)
    chosen = (units + [u for u in dict.fromkeys(ranked) if u not in set(units)])[:CANDIDATES]
    if len(units) > CANDIDATES or len(chosen) < CANDIDATES:
        raise SystemExit(f"{len(units)} gold and acceptable units and {len(ranked)} ranked ones do not give {CANDIDATES} candidates")
    random.Random(f"{SEED}:{q['id']}").shuffle(chosen)
    return chosen


def ranker() -> Callable[[str], list[str]]:
    """question -> chunk ids, best first: the fused list of the article mode (rvs.retrieve.article.select) before recitals
    are weighed down and articles are collapsed."""
    from rvs.generate.answer import settings, store
    from rvs.ingest.embed import MODELS, embed_query
    s = settings()
    if (s["mode"], s["strategy"]) != ("article", "legal_unit"):
        raise SystemExit("the ranking needs RETRIEVAL_MODE=article and RETRIEVAL_STRATEGY=legal_unit (the bge-base store)")
    st = store(s)
    print(f"ranking: {s['store']}, index {s['index']}, {article.MODEL} top {article.LIST} (weight 1) + BM25 top {article.LIST} "
          f"(weight {article.BM25_WEIGHT}), RRF k {article.RRF_K}")

    def rank(question: str) -> list[str]:
        dense = [h.chunk_id for h in st.search(embed_query(question, MODELS[article.MODEL]), article.LIST)]
        words = [h.chunk_id for h in bm25.index(st).search(question, article.LIST)]
        return [cid for cid, _ in article.weighted_rrf([(dense, 1.0), (words, article.BM25_WEIGHT)])]
    return rank


def candidates(chunk_ids: set[str], rank: Callable[[str], list[str]]) -> None:
    for split in SPLITS:
        qs = questions(split)
        ranked = {q["id"]: rank(q["question"]) for q in qs}
        rows = [{"id": q["id"], "candidates": pick(q, ranked[q["id"]])} for q in qs]
        if any(set(r["candidates"]) - chunk_ids for r in rows):
            raise SystemExit(f"{split}: a candidate is not in {CHUNKS.name}")
        path = REVIEW / f"{split}_candidates.jsonl"
        if (REVIEW / f"{split}_second.jsonl").exists() and read(path) != rows:
            raise SystemExit(f"{split}: the candidates changed after the annotation began; the old file is kept")
        write_rows(path, rows)
        sizes = collections.Counter(len(set(r["candidates"])) for r in rows)
        with_units = [q for q in qs if primary_units(q)]
        inside = sum(set(primary_units(q)) <= set(ranked[q["id"]][:CANDIDATES]) for q in with_units)
        print(f"{split}: {len(rows)} questions | different candidates per question: "
              + ", ".join(f"{n} ({k} questions)" for n, k in sorted(sizes.items()))
              + f" | most gold and acceptable units: {max(len(primary_units(q)) for q in qs)}"
              + f" | all gold and acceptable units in the plain top {CANDIDATES}: {inside} of {len(with_units)} answerable"
              + f" | sha256 {sha256(path)}")


# ---------- annotate ----------

def instructions() -> tuple[str, str]:
    """(system prompt, SHA-256 of the prompt file)."""
    return PROMPT.read_text(encoding="utf-8").strip(), sha256(PROMPT)


def user_prompt(question: str, shown: list[str], texts: dict[str, str]) -> str:
    return "\n\n".join([f"Question: {question}", "Passages:"] + [f"[P{n}] {texts[u]}" for n, u in enumerate(shown, 1)])


def parse(text: str, shown: list[str]) -> dict | None:
    """The reply with its marks by unit id, in the order shown. None when it is not the asked JSON or does not name every
    passage exactly once."""
    try:
        d = json.loads(text)
        marks = [(p["id"], p["states_answer"]) for p in d["passages"]]
        reason, answerable = d["reason"], d["answerable"]
    except (ValueError, KeyError, TypeError):
        return None
    if (not isinstance(reason, str) or type(answerable) is not bool
            or any(not isinstance(name, str) or type(mark) is not bool for name, mark in marks)):
        return None
    names = [f"P{n}" for n in range(1, len(shown) + 1)]
    if sorted(name for name, _ in marks) != sorted(names):
        return None
    by_name = dict(marks)
    return {"answerable": answerable, "labels": {u: by_name[n] for n, u in zip(names, shown)}, "reason": reason}


def annotate_one(q: dict, shown: list[str], texts: dict[str, str], system: str, prompt_sha: str) -> dict:
    user = user_prompt(q["question"], shown, texts)
    before = client.CALLS.total()
    replies = [client.complete(PROVIDER, MODEL, system, user, PARAMS)]
    parsed = parse(replies[0]["text"], shown)
    if parsed is None:   # once more, past the cache, which would only repeat the same reply
        client.use_cache(False)
        try:
            replies.append(client.complete(PROVIDER, MODEL, system, user, PARAMS))
        finally:
            client.use_cache(True)
        parsed = parse(replies[1]["text"], shown)
    row = {"id": q["id"], "model": f"{PROVIDER}/{MODEL}", "prompt_sha256": prompt_sha, "date": f"{dt.date.today()}",
           "request_sha256": client.cache_key(PROVIDER, MODEL, system, user, PARAMS)}
    if parsed is None:
        row |= {"answerable": None, "units": [], "labels": {}, "reason": "", "status": "invalid", "reply": replies[-1]["text"]}
    else:
        units = [u for u, yes in parsed["labels"].items() if yes]
        row |= {"answerable": parsed["answerable"], "units": units, "labels": parsed["labels"], "reason": parsed["reason"],
                "status": "valid" if parsed["answerable"] == bool(units) else "inconsistent"}
    return row | {"tokens_in": sum(r["tokens_in"] for r in replies), "tokens_out": sum(r["tokens_out"] for r in replies),
                  "calls": client.CALLS.total() - before}


def shown_candidates(split: str, qs: list[dict]) -> dict[str, list[str]]:
    shown = {r["id"]: r["candidates"] for r in read(REVIEW / f"{split}_candidates.jsonl")}
    if list(shown) != [q["id"] for q in qs]:
        raise SystemExit(f"{split}: the candidate file does not fit the questions; run candidates first")
    return shown


def second_rows(split: str, qs: list[dict], shown: dict[str, list[str]], texts: dict[str, str]) -> dict[str, dict]:
    """The stored rows by question id. Each must come from the request that would be sent now."""
    system, _ = instructions()
    rows = {r["id"]: r for r in read(REVIEW / f"{split}_second.jsonl")}
    now = {q["id"]: client.cache_key(PROVIDER, MODEL, system, user_prompt(q["question"], shown[q["id"]], texts), PARAMS)
           for q in qs if q["id"] in rows}
    if stale := sum(r["request_sha256"] != now.get(i) for i, r in rows.items()):
        raise SystemExit(f"{split}: {stale} stored rows are from another request (question, candidates, prompt or settings)")
    return rows


def annotate(split: str, texts: dict[str, str], ids: list[str] | None = None) -> int:
    """Annotate the questions that have no row yet. Returns the exit code: 0, or that of a pause."""
    qs = questions(split)
    shown = shown_candidates(split, qs)
    rows = second_rows(split, qs, shown, texts)
    if unknown := set(ids or []) - {q["id"] for q in qs}:
        raise SystemExit(f"not in {split}: {sorted(unknown)}")
    system, prompt_sha = instructions()
    used = sum(r["calls"] for s in SPLITS for r in read(REVIEW / f"{s}_second.jsonl"))
    before, code = client.CALLS.total(), 0
    client.use_cache(True)
    for q in qs:
        if q["id"] in rows or (ids and q["id"] not in ids):
            continue
        if used + client.CALLS.total() - before >= CALL_BUDGET:
            raise SystemExit(f"{split}: the budget of {CALL_BUDGET} calls is used up")
        try:
            rows[q["id"]] = annotate_one(q, shown[q["id"]], texts, system, prompt_sha)
        except client.Paused as e:
            print(f"paused: {e}")
            code = e.code
            break
        write_rows(REVIEW / f"{split}_second.jsonl", [rows[x["id"]] for x in qs if x["id"] in rows])
    if split == "dev" and ids:
        print("\n".join(detail(q, shown[q["id"]], rows[q["id"]]) for q in qs if q["id"] in ids and q["id"] in rows))
    status = collections.Counter(r["status"] for r in rows.values())
    print(f"{split}: {len(rows)} of {len(qs)} done | invalid {status['invalid']}, inconsistent {status['inconsistent']} | "
          f"calls now {client.CALLS.total() - before}, in all stored rows {sum(r['calls'] for r in rows.values())} | "
          f"tokens in/out {sum(r['tokens_in'] for r in rows.values())} / {sum(r['tokens_out'] for r in rows.values())} | "
          f"prompt sha256 {prompt_sha}")
    return code


# ---------- agreement ----------

def primary_label(q: dict, unit: str) -> str:
    """gold, "acceptable instead of X", or none."""
    if unit in q["gold_units"]:
        return "gold"
    replaced = [a["instead_of"] for a in q["acceptable_units"] if a["unit"] == unit]
    return "acceptable instead of " + ", ".join(replaced) if replaced else "none"


def cell(first: bool, second: bool) -> int:
    """Position in the 2x2 table: yes-yes, yes-no, no-yes, no-no (primary, then second)."""
    return 2 * (not first) + (not second)


def tables(q: dict, row: dict) -> tuple[list[int], list[int]]:
    """The 2x2 counts of one question: answerability (one item) and candidates (none unless both say answerable)."""
    answerable, units = [0] * 4, [0] * 4
    says = q["annotations"]["primary"]["answerable"]
    answerable[cell(says, row["answerable"])] = 1
    if says and row["answerable"]:
        positive = set(primary_units(q))
        for unit, yes in row["labels"].items():
            units[cell(unit in positive, yes)] += 1
    return answerable, units


def disagreement(q: dict, row: dict) -> str | None:
    """One of KINDS, or None when the annotators agree."""
    if row["status"] == "invalid":
        return "invalid"
    answerable, units = tables(q, row)
    if answerable[1] + answerable[2]:
        return "answerability"
    return "units" if units[1] + units[2] else None


def complete_split(split: str, texts: dict[str, str]) -> list[tuple[dict, list[str], dict]]:
    """(question, candidates, second annotation) of every question. Nothing is computed on a part of a split."""
    qs = questions(split)
    shown = shown_candidates(split, qs)
    rows = second_rows(split, qs, shown, texts)
    if len(rows) < len(qs):
        raise SystemExit(f"{split}: {len(rows)} of {len(qs)} questions are annotated; run annotate first")
    return [(q, shown[q["id"]], rows[q["id"]]) for q in qs]


def agreement(pairs: list[tuple[dict, dict]]) -> dict:
    """Both kappas over the (question, row) pairs. The same resamples of questions serve both."""
    counted = [tables(q, r) for q, r in pairs if r["status"] != "invalid"]
    return {"questions": len(pairs), "invalid": len(pairs) - len(counted),
            "inconsistent": sum(r["status"] == "inconsistent" for _, r in pairs),
            "answerability": stats.kappa_report([a for a, _ in counted], RESAMPLES, SEED),
            "units": stats.kappa_report([u for _, u in counted], RESAMPLES, SEED)}


def gate_met(pooled: dict) -> bool:
    return all(pooled[k]["kappa"] is not None and pooled[k]["kappa"] >= GATE for k in ("answerability", "units"))


def agree(texts: dict[str, str]) -> None:
    data = {s: [(q, r) for q, _, r in complete_split(s, texts)] for s in SPLITS}
    results = {s: agreement(pairs) for s, pairs in data.items()}
    results["pooled"] = agreement([p for pairs in data.values() for p in pairs])
    for name, a in results.items():
        print(f"{name}: {a['questions']} questions, {a['invalid']} invalid (left out), {a['inconsistent']} inconsistent")
        for kind in ("answerability", "units"):
            k = a[kind]
            yy, yn, ny, nn = k["table"]
            print(f"  {kind}: kappa {k['text']}, {k['questions']} questions | raw agreement {k['agreement']['text']}\n"
                  f"    primary yes: second yes {yy}, second no {yn} | primary no: second yes {ny}, second no {nn}"
                  + (f" | kappa undefined in {k['undefined_resamples']} resamples" if k["undefined_resamples"] else ""))
    met = gate_met(results["pooled"])
    manifest = dataset()
    config = {"dataset": manifest["dataset"], "dataset_files": {n: f["sha256"] for n, f in manifest["files"].items()},
              "prompt_sha256": instructions()[1], "temperature": PARAMS["temperature"], "max_tokens": PARAMS["max_tokens"],
              "candidates_per_question": CANDIDATES, "resamples": RESAMPLES, "seed": SEED,
              "candidate_files": {s: sha256(REVIEW / f"{s}_candidates.jsonl") for s in SPLITS},
              "second_files": {s: sha256(REVIEW / f"{s}_second.jsonl") for s in SPLITS}}
    with record("second-annotation", "second annotator against the primary annotation",
                {"second_annotator": f"{PROVIDER} {MODEL}"}, config, protocol="v3.0") as r:
        r["metrics"] = {f"{kind}_kappa": results["pooled"][kind] | {"splits": {s: results[s][kind] for s in SPLITS}}
                        for kind in ("answerability", "units")}
        r["counts"] = {name: {f: a[f] for f in ("questions", "invalid", "inconsistent")} for name, a in results.items()}
        r["gate"] = {"rule": f"both pooled kappas >= {GATE}", "met": met}
    print(f"gate (both pooled kappas >= {GATE}): {'met' if met else 'MISSED'}")


# ---------- disagreements ----------

def quoted(text: str) -> str:
    return "> " + text.replace("\n", "\n> ")


def candidate_lines(q: dict, shown: list[str], row: dict) -> list[str]:
    second = {True: "yes", False: "no", None: "-"}
    return ["| Passage | Unit | Primary | Second |", "|---|---|---|---|"] + [
        f"| P{n} | `{u}` | {primary_label(q, u)} | {second[row['labels'].get(u)]} |" for n, u in enumerate(shown, 1)]


def detail(q: dict, shown: list[str], row: dict) -> str:
    """One annotated question as `annotate --ids` prints it (dev only)."""
    return "\n".join([f"## {q['id']} ({q['type']})", q["question"],
                      f"answerable: primary {q['annotations']['primary']['answerable']}, second {row['answerable']} | status "
                      f"{row['status']} | tokens {row['tokens_in']} in, {row['tokens_out']} out",
                      *candidate_lines(q, shown, row), f"reason: {row['reason']}", ""])


def section(q: dict, shown: list[str], row: dict, kind: str, texts: dict[str, str]) -> str:
    lines = [f"## {q['id']}: {kind}", "", f"**Question:** {q['question']}", "", f"- type: `{q['type']}`",
             f"- answerable: primary {q['annotations']['primary']['answerable']}, second {row['answerable']} ({row['status']})"]
    if q["answerable"]:
        lines += ["- key facts:", *(f"  - {f['fact']} (`{f['unit']}`)" for f in q["key_facts"]),
                  f"- reference answer: {q['reference_answer']}"]
    else:
        lines += [f"- unanswerable reason: {q['unanswerable_reason']}"]
    lines += [f"- second annotator's reason: {row['reason'] or '(invalid reply)'}", "", *candidate_lines(q, shown, row)]
    positive = set(primary_units(q))
    for n, u in enumerate(shown, 1):
        if u in positive or row["labels"].get(u):
            lines += ["", f"P{n} `{u}`", "", quoted(texts[u])]
    return "\n".join([*lines, ""])


def disagreements(texts: dict[str, str]) -> None:
    for split in SPLITS:
        found = [(q, shown, r, kind) for q, shown, r in complete_split(split, texts) if (kind := disagreement(q, r))]
        kinds = collections.Counter(kind for *_, kind in found)
        cells = [sum(c) for c in zip(*(tables(q, r)[1] for q, _, r, kind in found if kind != "invalid"))] or [0] * 4
        (REVIEW / f"{split}_second_disagreements.md").write_text(
            f"# Second annotation, {split}: {len(found)} disagreements\n\nWritten by `python eval/gold/second_annotation.py "
            f"disagreements`. Primary: claude. Second: {PROVIDER}/{MODEL}. Rules: `docs/ANNOTATION.md`, part 1.\nAnswers: "
            f"`{split}_adjudication.answers.jsonl`, one JSON object per line.\n\n"
            + "\n".join(section(q, shown, r, kind, texts) for q, shown, r, kind in found), encoding="utf-8")
        print(f"{split}: {len(found)} disagreements | " + ", ".join(f"{k} {kinds[k]}" for k in KINDS)
              + f" | candidate pairs: primary yes, second no {cells[1]}; primary no, second yes {cells[2]}")


# ---------- spot check ----------

def allocation(qs: list[dict], sizes: dict[bool, int]) -> dict[str, int]:
    """Items per type: each group spread over its types in proportion to the split (largest remainder)."""
    out = {}
    for answerable, n in sizes.items():
        types = collections.Counter(q["type"] for q in qs if q["answerable"] == answerable)
        out |= apportion(n, dict(sorted(types.items())))
    return out


def draw_spotcheck(qs: list[dict], sizes: dict[bool, int]) -> list[dict]:
    """The seeded sample, shuffled, so every part mixes the types."""
    rng = random.Random(SEED)
    chosen = [q for t, n in allocation(qs, sizes).items() for q in rng.sample([q for q in qs if q["type"] == t], n)]
    rng.shuffle(chosen)
    return chosen


def spotcheck_item(q: dict, texts: dict[str, str]) -> str:
    lines = [f"## {q['id']}", "", f"Question: {q['question']}", ""]
    if not q["answerable"]:
        return "\n".join([*lines, "NOT COVERED", "", f"Reason: {q['unanswerable_reason']}", ""])
    lines += ["Passages:", ""]
    for u in q["gold_units"]:
        lines += [texts[u], ""]
    return "\n".join([*lines, "Key facts:", "", *(f"- {f['fact']}" for f in q["key_facts"]), "",
                      f"Reference answer: {q['reference_answer']}", ""])


def spotcheck(texts: dict[str, str]) -> None:
    qs = questions("dev")
    chosen = draw_spotcheck(qs, SPOTCHECK)
    head = SPOTCHECK_PROMPT.read_text(encoding="utf-8").strip()
    parts = [chosen[i:i + PART_SIZE] for i in range(0, len(chosen), PART_SIZE)]
    (REVIEW / "dev_spotcheck.md").write_text("\n".join(
        f"# Part {n} of {len(parts)}\n\n{head}\n\n" + "\n".join(spotcheck_item(q, texts) for q in part)
        for n, part in enumerate(parts, 1)), encoding="utf-8")
    notes = REVIEW / "dev_spotcheck_notes.md"
    if notes.exists():
        print(f"{notes.name} exists and is kept, because it may hold notes")
    else:
        notes.write_text("| id | Gemini | Mari | note |\n|---|---|---|---|\n"
                         + "".join(f"| {q['id']} |  |  |  |\n" for q in chosen), encoding="utf-8")
    print(f"spot check: {len(chosen)} dev questions in {len(parts)} parts | "
          + ", ".join(f"{t} {n}" for t, n in allocation(qs, SPOTCHECK).items()))
    for n, part in enumerate(parts, 1):
        print(f"  part {n}: {', '.join(q['id'] for q in part)}")


# ---------- apply ----------

BEFORE, AFTER = "v3.0-draft.3", "v3.0-rc.1"     # the dataset this reads, the one it writes
STATUS = "adjudicated, before freeze"
ADJUDICATED_ON = "2026-12-22"   # the day the adjudication files were last changed (ChatGPT checks, record 0026)
SOURCES = ("second_annotation", "spotcheck", "condition_sweep", "gemini_check", "chatgpt_check")
BLOCK_FIELDS = {"id", "source", "answerable", "units", "reason"}
GOLD_FIELDS = {"gold_units", "acceptable_units", "key_facts", "reference_answer", "type", "regulations", "no_fixed_value"}


def block_problems(block: dict, q: dict | None) -> list[str]:
    """What is wrong with one adjudication block before it is applied. The texts name fields, never the question."""
    if q is None:
        return ["the block names no question of this split"]
    out = [f"unknown field {f}" for f in sorted(set(block) - BLOCK_FIELDS - {"gold"})]
    out += [f"missing field {f}" for f in sorted(BLOCK_FIELDS - set(block))]
    if out:
        return out
    if block["source"] not in SOURCES:
        out.append(f"source {block['source']!r} is not one of {SOURCES}")
    if type(block["answerable"]) is not bool or type(block["units"]) is not list:
        out.append("answerable must be true or false and units a list")
    if not isinstance(block["reason"], str) or not block["reason"].strip():
        out.append("the reason is empty")
    if "gold" in block:
        gold = block["gold"]
        need = GOLD_FIELDS | (set() if block["answerable"] else set(UNANSWERABLE_ONLY))
        allowed = need | {"question"} | set(UNANSWERABLE_ONLY)
        if not isinstance(gold, dict) or need - set(gold) or set(gold) - allowed:
            out.append(f"gold needs exactly {sorted(need)}, and may add question")
        elif "question" in gold and (not isinstance(gold["question"], str) or not gold["question"].strip()):
            out.append("a reworded question is empty")
    elif block["answerable"] != q["answerable"]:
        out.append("the answerability changes, but the block has no gold")
    return out


def adjudicated(q: dict, block: dict, chunks: dict[str, dict]) -> dict:
    """The question with the block's replacement fields and `annotations.adjudicated`. An answerable question loses the
    fields of unanswerable ones; an unanswerable one gets its searches from the block, counted again later."""
    out = dict(q)
    if gold := block.get("gold"):
        out |= gold | {"answerable": block["answerable"]}
        if block["answerable"]:
            out = {k: v for k, v in out.items() if k not in UNANSWERABLE_ONLY}
    out["annotations"] = out["annotations"] | {"adjudicated": {
        "by": "claude", "date": ADJUDICATED_ON, "answerable": block["answerable"], "units": block["units"],
        "reason": block["reason"]}}
    return out


def secondary(row: dict) -> dict | None:
    """The second annotation as the schema keeps it; None for an invalid reply, which labelled nothing."""
    if row["status"] == "invalid":
        return None
    return {"by": row["model"], "date": row["date"], "answerable": row["answerable"], "units": row["units"]}


def apply_split(split: str, chunks: dict[str, dict], review: Path) -> tuple[list[dict], dict, list[tuple[str, str]]]:
    """(questions after the adjudication, counts, problems as (id, text)) of one split."""
    qs = questions(split)
    rows = read(review / f"{split}_second.jsonl")
    blocks = read(review / f"{split}_adjudication.answers.jsonl")
    wrong = []
    if [r["id"] for r in rows] != [q["id"] for q in qs]:
        wrong.append(("-", "the second annotation is not one row per question in file order"))
    ids = collections.Counter(b.get("id") for b in blocks)
    wrong += [(i, "more than one block") for i, n in ids.items() if n > 1]
    by_id = {q["id"]: q for q in qs}
    for b in blocks:
        wrong += [(str(b.get("id")), t) for t in block_problems(b, by_id.get(b.get("id")))]
    if wrong:
        return qs, {}, wrong
    second = {r["id"]: r for r in rows}
    block_of = {b["id"]: b for b in blocks}
    out, recounted = [], 0
    for q in qs:
        base = q | {"annotations": {"primary": q["annotations"]["primary"], "secondary": secondary(second[q["id"]])}}
        new = adjudicated(base, block_of[q["id"]], chunks) if q["id"] in block_of else base
        if not new["answerable"]:
            searches = grep_check([g["pattern"] for g in new["grep_check"]], chunks)
            recounted += searches != new["grep_check"]
            new["grep_check"] = searches
        if q["id"] in block_of:
            units = new["gold_units"] + [a["unit"] for a in new["acceptable_units"]]
            if block_of[q["id"]]["units"] != units:
                wrong.append((q["id"], "the block's units are not the gold and acceptable units after the decision"))
        wrong += [(q["id"], t) for t in problems(new, set(chunks))]
        out.append(new)
    primary = {q["id"]: q["annotations"]["primary"]["answerable"] for q in qs}
    counts = {"questions": len(out), "secondary": sum(q["annotations"]["secondary"] is not None for q in out),
              "adjudicated": len(blocks), "gold kept": sum("gold" not in b for b in blocks),
              "gold changed": sum("gold" in b for b in blocks),
              "question reworded": sum("question" in b.get("gold", {}) for b in blocks),
              "answerability changed": sum(b["answerable"] != primary[b["id"]] for b in blocks),
              "searches recounted with another result": recounted,
              "by source": dict(collections.Counter(b["source"] for b in blocks))}
    return out, counts, wrong


def report_split(split: str, counts: dict, wrong: list[tuple[str, str]]) -> None:
    """Counts; ids only for dev (the problem texts name fields and unit ids, never a question)."""
    if counts:
        print(f"{split}: " + ", ".join(f"{k} {v}" for k, v in counts.items() if k != "by source")
              + " | by source: " + ", ".join(f"{s} {counts['by source'].get(s, 0)}" for s in SOURCES))
    kinds = [f"{i}: {t}" for i, t in wrong] if split == "dev" else [
        f"{n} x {t}" for t, n in collections.Counter(t for _, t in wrong).most_common()]
    print(f"  problems: {len(wrong)}" + "".join(f"\n    {k}" for k in kinds))


def apply(chunks: dict[str, dict], review: Path, out: Path, embed=embedder) -> int:
    """Apply both annotations and the adjudication, check, and write the three files and the manifest. Returns the number
    of problems; nothing is written when there is one."""
    if dataset().get("status") == "frozen":
        raise SystemExit("eval/gold/v3 is frozen (record 0027); a change is a new dataset version with its own record")
    if (version := dataset()["dataset"]) not in (BEFORE, AFTER):
        raise SystemExit(f"eval/gold/v3 holds dataset {version}; apply reads {BEFORE} (or its own {AFTER})")
    merged, bad = {}, 0
    for split in SPLITS:
        qs, counts, wrong = apply_split(split, chunks, review)
        report_split(split, counts, wrong)
        merged[split] = qs
        bad += len(wrong)
    everything = [q for qs in merged.values() for q in qs]
    *close, (_, _, highest) = near_duplicates(everything, embed)
    dev_ids = {q["id"] for q in merged["dev"]}
    print(f"bge-base cosine over all {len(everything)} questions: highest {highest:.4f}, pairs above {DUPLICATE_COSINE}: "
          f"{len(close)}" + "".join(f"\n  {a} {b} {c:.4f}" for a, b, c in close if {a, b} <= dev_ids))
    bad += len(close)
    for split, qs in merged.items():
        lines = strata(split, qs)
        print(f"{split} strata (docs/EVAL.md section 3): {sum(x.startswith('ok') for x in lines)} of {len(lines)} ok"
              + "".join(f"\n  {x}" for x in lines if x.startswith("FAIL")))
        bad += sum(x.startswith("FAIL") for x in lines)
    if bad:
        return bad
    manifest = {"dataset": AFTER, "status": STATUS, "date": ADJUDICATED_ON, "files": {}}
    for split, qs in merged.items():
        path = out / f"{split}.jsonl"
        write_rows(path, qs)
        answerable = sum(q["answerable"] for q in qs)
        manifest["files"][path.name] = {"sha256": sha256(path), "questions": len(qs), "answerable": answerable,
                                        "unanswerable": len(qs) - answerable}
    (out / "MANIFEST.json").write_text(json.dumps(manifest, indent=1) + "\n", encoding="utf-8")
    for split in SPLITS:   # final_exam only lets the loader read the sealed file back; nothing is scored
        load_questions(out / f"{split}.jsonl", final_exam=split == "final", chunk_ids=set(chunks), schema="v3")
    print(f"MANIFEST.json: {AFTER}, " + ", ".join(f"{n} {f['sha256']}" for n, f in manifest["files"].items()))
    return 0


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=("candidates", "annotate", "agree", "disagreements", "spotcheck", "apply"))
    ap.add_argument("--split", choices=SPLITS, help="annotate only")
    ap.add_argument("--ids", nargs="+", help="annotate only, dev only: these questions, with the replies printed")
    args = ap.parse_args()
    if (args.command == "annotate") != bool(args.split):
        ap.error("--split is for annotate, and annotate needs it")
    if args.ids and args.split != "dev":
        ap.error("--ids prints replies, so it is for dev only")
    try:
        chunks = {c["chunk_id"]: c for c in read(CHUNKS)}
        texts = {cid: c["text"] for cid, c in chunks.items()}
        code = 0
        if args.command == "apply":
            bad = apply(chunks, REVIEW, V3)
            print(f"{bad} problems: nothing written" if bad else f"ok: the three v3 files and MANIFEST.json ({AFTER}) are written")
            code = 1 if bad else 0
        elif args.command == "candidates":
            candidates(set(texts), ranker())
        elif args.command == "annotate":
            code = annotate(args.split, texts, args.ids)
        else:
            {"agree": agree, "disagreements": disagreements, "spotcheck": spotcheck}[args.command](texts)
    except Exception as e:   # its message could quote a validation or final question
        if args.split == "dev" or args.command == "spotcheck":
            raise
        tb = e.__traceback__
        while tb.tb_next:
            tb = tb.tb_next
        status = re.search(r"HTTP \d{3}", str(e))   # a provider error keeps its status, never its text
        raise SystemExit(f"{type(e).__name__} in {tb.tb_frame.f_code.co_name}, line {tb.tb_lineno}"
                         + (f", {status[0]}" if status else "")) from None
    raise SystemExit(code)


if __name__ == "__main__":
    main()
