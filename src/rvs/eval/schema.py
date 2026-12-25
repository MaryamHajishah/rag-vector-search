"""Question files: schema v3 (docs/EVAL.md, section 2), its validator, and the loader every eval script uses.

    python -m rvs.eval.schema eval/questions_v2.jsonl     # load, validate and count; prints no question

load_questions() refuses a file with questions of the sealed `final` split unless final_exam is true. A file of the older
schema v2 (gold = expected articles) is converted on the fly: it keeps its own fields and gets the v3 ones, with
`gold_units` empty and `schema` set to "v2", so no reader can take it for paragraph gold.
Key facts may have a mark (protocol v3.1: needed, partly, extra); `core`, the needed part, goes only with `partly`.
Two rules of docs/ANNOTATION.md are left to the annotator, because code cannot decide them: the reference answer has at
most 3 sentences and contains every key fact.
"""
import argparse
import collections
import json
import re
from pathlib import Path
from typing import TypedDict

from rvs.sealed import refuse_final

ROOT = Path(__file__).resolve().parents[3]
CHUNKS = ROOT / "data" / "chunks" / "legal_unit.jsonl"
SPLITS = ("dev", "validation", "final")
ACTS = ("AIA", "GDPR", "MDR")
ANSWERABLE_TYPES = ("cross_regulation", "no_fixed_value", "number_deadline_amount", "condition_or_exception",
                    "who_must_do_what", "direct_fact")
UNANSWERABLE_TYPES = ("unanswerable_act_not_indexed", "unanswerable_national_law", "unanswerable_case_or_guidance",
                      "unanswerable_near_miss")
NOT_COVERED = "NOT_COVERED"
MARKS = ("needed", "partly", "extra")   # of a key fact, from dataset v3.1 on; every fact of a question has one or none has
UNIT = re.compile(r"(AIA|GDPR|MDR):(art|rct|anx|fx):[A-Za-z0-9:]+")   # a chunk id of the legal_unit strategy


class KeyFact(TypedDict, total=False):
    fact: str
    unit: str          # the one gold unit that states it
    mark: str          # one of MARKS; absent in dataset v3.0
    core: str          # only with `partly`: the needed part of the fact in one sentence


class AcceptableUnit(TypedDict):
    unit: str
    instead_of: str    # the gold unit it can replace


class Question(TypedDict, total=False):
    """One question. `schema` is added by the loader ("v2" or "v3"); the other fields are those of docs/EVAL.md."""
    schema: str
    id: str
    split: str
    question: str
    answerable: bool
    type: str
    regulations: list[str]
    gold_units: list[str]
    acceptable_units: list[AcceptableUnit]
    key_facts: list[KeyFact]
    reference_answer: str
    no_fixed_value: bool
    source: dict                # drafted_by, verified_by, date
    annotations: dict           # primary, secondary, adjudicated
    unanswerable_reason: str    # unanswerable questions only
    grep_check: list[dict]      # unanswerable questions only: pattern, hits


TYPES = {"id": str, "split": str, "question": str, "answerable": bool, "type": str, "regulations": list,
         "gold_units": list, "acceptable_units": list, "key_facts": list, "reference_answer": str,
         "no_fixed_value": bool, "source": dict, "annotations": dict}
UNANSWERABLE_ONLY = {"unanswerable_reason": str, "grep_check": list}
V2_FIELDS = ("id", "split", "question", "expected_articles", "verified")   # what the v2 scripts read


def has_fields(item, fields: dict) -> bool:
    """`item` is an object with exactly these fields, each of the given type and not an empty string."""
    return (isinstance(item, dict) and set(item) == set(fields)
            and all(type(item[f]) is t and item[f] != "" for f, t in fields.items()))


def mark_problems(facts: list[dict]) -> list[str]:
    """The rules for the marks of one question's key facts; without any mark (dataset v3.0) there is nothing to check."""
    if not any("mark" in f or "core" in f for f in facts):
        return []
    out = []
    for n, f in enumerate(facts, 1):
        if f.get("mark") not in MARKS:
            out.append(f"key fact {n} has no mark of {MARKS}")
        elif (f["mark"] == "partly") != ("core" in f):
            out.append(f"key fact {n}: core goes with the mark partly, and only with it")
    if not any(f.get("mark") in ("needed", "partly") for f in facts):
        out.append("no key fact is needed or has a core")
    return out


def problems(q: dict, chunk_ids: set[str] | None = None) -> list[str]:
    """What is wrong with one v3 question; an empty list when it is valid. The texts name fields and unit ids, never the
    question, so they can be printed for a validation file. With `chunk_ids`, every unit must exist in the corpus."""
    fields = TYPES | ({} if q.get("answerable") else UNANSWERABLE_ONLY)
    out = [f"missing field {f}" for f in fields if f not in q]
    out += [f"unknown field {f}" for f in q if f not in fields]
    out += [f"{f} is not {t.__name__}" for f, t in fields.items() if f in q and type(q[f]) is not t]
    if out:
        return out   # the rules below need every field with its type

    def need(ok: bool, text: str) -> None:
        if not ok:
            out.append(text)
    need(bool(q["id"]) and bool(q["question"].strip()), "id or question is empty")
    need(q["split"] in SPLITS, f"split {q['split']!r} is not one of {SPLITS}")
    need(q["type"] in (ANSWERABLE_TYPES if q["answerable"] else UNANSWERABLE_TYPES),
         f"type {q['type']!r} does not fit answerable {q['answerable']}")
    regs = q["regulations"]
    need(bool(regs) and len(set(regs)) == len(regs) and set(regs) <= set(ACTS), f"regulations {regs}")
    need(has_fields(q["source"], {"drafted_by": str, "verified_by": str, "date": str}),
         "source needs drafted_by, verified_by and date")
    out += annotation_problems(q["annotations"])
    facts_ok = all(isinstance(f, dict) and has_fields(f, {"fact": str, "unit": str} | {k: str for k in ("mark", "core") if k in f})
                   for f in q["key_facts"])
    acceptable_ok = all(has_fields(a, {"unit": str, "instead_of": str}) for a in q["acceptable_units"])
    need(facts_ok, "each key fact needs fact and unit, and may have mark and core")
    need(acceptable_ok, "each acceptable unit needs unit and instead_of")
    if not facts_ok or not acceptable_ok:
        return out
    out += mark_problems(q["key_facts"])

    gold, acceptable = q["gold_units"], [a["unit"] for a in q["acceptable_units"]]
    if q["answerable"]:
        need(bool(gold) and len(set(gold)) == len(gold), "gold_units is empty or repeats a unit")
        need(set(gold) == {f["unit"] for f in q["key_facts"]}, "gold_units are not exactly the units of key_facts")
        need(all(a["instead_of"] in gold for a in q["acceptable_units"]), "instead_of names a unit that is not gold")
        need(not set(acceptable) & set(gold), "a unit is both gold and acceptable")
        bad = [u for u in gold + acceptable if not UNIT.fullmatch(u) or (chunk_ids is not None and u not in chunk_ids)]
        need(not bad, f"units that are not chunk ids: {bad}")
        acts = {u.split(":")[0] for u in gold}
        need(set(regs) == acts, f"regulations {regs} are not the acts of the gold units {sorted(acts)}")
        # the types are tried in the order of docs/EVAL.md section 3, so these two are decided by other fields
        need((q["type"] == "cross_regulation") == (len(acts) > 1), "cross_regulation means gold units from two or more acts")
        need(q["no_fixed_value"] == (q["type"] == "no_fixed_value") or q["type"] == "cross_regulation",
             "no_fixed_value is true for type no_fixed_value, and otherwise only for cross_regulation")
        need(q["reference_answer"].strip() not in ("", NOT_COVERED), "reference_answer is missing")
    else:
        need(not gold and not acceptable and not q["key_facts"], "an unanswerable question has no units and no key facts")
        need(q["reference_answer"] == NOT_COVERED, f"reference_answer must be {NOT_COVERED}")
        need(not q["no_fixed_value"], "no_fixed_value is for answerable questions")
        need(bool(q["unanswerable_reason"].strip()), "unanswerable_reason is empty")
        need(bool(q["grep_check"]) and all(has_fields(g, {"pattern": str, "hits": int}) for g in q["grep_check"]),
             "grep_check needs at least one search, each with pattern and hits")
    return out


def annotation_problems(annotations: dict) -> list[str]:
    """`primary` is always there; `secondary` and `adjudicated` come later (absent or null until then)."""
    out = [f"unknown annotation {name}" for name in annotations if name not in ("primary", "secondary", "adjudicated")]
    for name in ("primary", "secondary", "adjudicated"):
        fields = {"by": str, "date": str, "answerable": bool, "units": list} | ({"reason": str} if name == "adjudicated" else {})
        if annotations.get(name) is None:
            out += ["annotations.primary is missing"] if name == "primary" else []
        elif not has_fields(annotations[name], fields):
            out.append(f"annotations.{name} needs {', '.join(fields)}")
    return out


def from_v2(row: dict) -> Question:
    """A v2 row with the v3 fields that can be read off it. Its split stays as it is (`test` became validation)."""
    missing = [f for f in V2_FIELDS if f not in row]
    if missing:
        raise SystemExit(f"{row.get('id')}: schema v2 needs {missing}")
    return {**row, "schema": "v2", "answerable": bool(row["expected_articles"]), "type": None,
            "regulations": list(dict.fromkeys(a.split(":")[0] for a in row["expected_articles"])),
            "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": None,
            "no_fixed_value": row.get("answer_type") == "no_fixed_value"}


def load_questions(path: Path, final_exam: bool = False, chunk_ids: set[str] | None = None,
                   schema: str | None = None) -> list[Question]:
    """The questions of one file. `schema` ("v2" or "v3") stops a script that can only score the other one."""
    rows = [json.loads(line) for line in Path(path).open()]
    if not rows:
        raise SystemExit(f"{path} has no questions")
    refuse_final(rows, final_exam)   # first, so no later message can be about a sealed question
    v2 = [("expected_articles" in r and "gold_units" not in r) for r in rows]
    if any(v2) and not all(v2):
        raise SystemExit(f"{path}: rows of schema v2 and v3 in one file")
    found = "v2" if any(v2) else "v3"
    if schema and found != schema:
        raise SystemExit(f"{path} has schema {found}; this script scores schema {schema}")
    ids = collections.Counter(r.get("id") for r in rows)
    bad = [f"{i}: id used {n} times" for i, n in ids.items() if n > 1]
    if found == "v3":
        bad += [f"{r.get('id')}: {text}" for r in rows for text in problems(r, chunk_ids)]
        if len({r.get("split") for r in rows}) > 1:
            bad.append("more than one split in the file (schema v3 has one file per split)")
    if bad:
        raise SystemExit(f"{path}: {len(bad)} problems\n  " + "\n  ".join(bad[:20]))
    return [from_v2(r) if found == "v2" else {**r, "schema": "v3"} for r in rows]


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", type=Path, nargs="+")
    args = ap.parse_args()
    chunk_ids = {json.loads(line)["chunk_id"] for line in CHUNKS.open()} if CHUNKS.exists() else None
    for path in args.files:
        qs = load_questions(path, chunk_ids=chunk_ids)
        splits = collections.Counter((q["split"], "answerable" if q["answerable"] else "unanswerable") for q in qs)
        print(f"{path}: ok, schema {qs[0]['schema']}, {len(qs)} questions | "
              + ", ".join(f"{split} {n} {kind}" for (split, kind), n in sorted(splits.items())))


if __name__ == "__main__":
    main()
