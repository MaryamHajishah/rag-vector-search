"""Which key facts does the question need? The marks of two annotators, their agreement, and the dataset with the marks
(protocol v3.1, record 0033).

    python eval/gold/marks.py compare FIRST SECOND --out FILE                   # kappa and counts; FILE gets what to decide
    python eval/gold/marks.py apply FIRST SECOND --decisions FILE [--out DIR]   # the marks into a new dataset folder

A mark file has one JSON object per key fact of the 250 answerable questions: split, id, fact (its number, from 1), mark
(needed, partly or extra) and core (the needed part, only with partly). Other fields are ignored.

compare checks both files, prints Cohen's kappa over the facts (three values) per split and in total, and writes to FILE
one row per fact that needs a decision: the marks differ, or both say partly with another core. It also lists the cores
that are not made by leaving words out of the fact. When a file has problems, FILE lists these and no kappa is computed.
FILE has the marks and cores as the annotators wrote them, so it belongs next to the mark files and not in the repository.

apply needs one decision per listed difference, in the form of a mark row with a `reason`. It reads the frozen v3.0 files,
which stay as they are, and writes the three split files and MANIFEST.json (status "draft") to a new folder.

Only counts are printed for validation and final. An unexpected error is reported without its message, because it could
quote a question.
"""
import argparse
import collections
import datetime as dt
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))   # the eval scripts are siblings, not a package
import stats  # noqa: E402
from respond import GOLD as V3  # noqa: E402
from respond import gold  # noqa: E402

from rvs.eval.runs import sha256  # noqa: E402
from rvs.eval.schema import MARKS, SPLITS, load_questions, mark_problems  # noqa: E402

OUT = V3.parent / "v3.1"
DATASET, STATUS = "v3.1-draft", "draft"
GATE = 0.6              # kappa over all facts in total (record 0033)
RESAMPLES = 2_000       # bootstrap resamples over questions, as for the kappas of record 0024
SEED = 20261225
Key = tuple[str, str, int]   # split, question id, number of the fact


def read(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def write_rows(path: Path, rows: list[dict]) -> None:
    path.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")


def gold_facts() -> dict[Key, str]:
    """The text of every key fact of v3.0. final_exam only lets the loader read the sealed file; nothing is scored."""
    return {(split, q["id"], n): f["fact"] for split in SPLITS for q in gold(split, final_exam=split == "final")[1]
            for n, f in enumerate(q["key_facts"], 1)}


def words(text: str) -> list[str]:
    return re.findall(r"\w+", text.lower())


def shortened(core: str, fact: str) -> bool:
    """The core has only words of the fact, in the order of the fact."""
    left = iter(words(fact))
    return all(w in left for w in words(core))


# ---------- the mark files ----------

def load_marks(rows: list[dict], facts: dict[Key, str], every: bool = True) -> tuple[dict[Key, dict], list[tuple[Key, str]]]:
    """(marks by fact, problems). With `every`, each fact of the gold needs a mark and each question a needed part."""
    out, wrong = {}, []
    for r in rows:
        key = (r.get("split"), r.get("id"), r.get("fact"))
        if key not in facts:
            wrong.append((key, "no such key fact in the gold"))
        elif key in out:
            wrong.append((key, "more than one mark"))
        else:
            core = str(r.get("core") or "").strip()
            out[key] = {"mark": r.get("mark")} | ({"core": core} if core else {})
            if r.get("mark") not in MARKS:
                wrong.append((key, "unknown mark"))
            elif (r["mark"] == "partly") != bool(core):
                wrong.append((key, "core goes with the mark partly, and only with it"))
    if every:
        wrong += [(key, "no mark") for key in facts if key not in out]
        if not wrong:
            questions = collections.defaultdict(list)
            for key in facts:
                questions[key[:2]].append(out[key])
            wrong = [((*q, 0), text) for q, marks in questions.items() for text in mark_problems(marks)]
    return out, wrong


def report_problems(name: str, wrong: list[tuple[Key, str]]) -> None:
    """Counts per split and kind; question ids for dev only."""
    print(f"{name}: {len(wrong)} problems")
    kinds = collections.defaultdict(list)
    for (split, qid, n), text in wrong:
        kinds[split if split in SPLITS else "unknown split", text].append(f"{qid} fact {n}")
    for (split, text), where in kinds.items():
        print(f"  {split}: {len(where)} x {text}" + (f" ({', '.join(where)})" if split == "dev" else ""))


# ---------- agreement ----------

def differences(first: dict[Key, dict], second: dict[Key, dict]) -> dict[Key, str]:
    """The facts that need a decision, and whether the mark or only the core differs."""
    out = {}
    for key, a in first.items():
        b = second[key]
        if a["mark"] != b["mark"]:
            out[key] = "mark"
        elif words(a.get("core", "")) != words(b.get("core", "")):
            out[key] = "core"
    return out


def agreement(first: dict[Key, dict], second: dict[Key, dict]) -> dict:
    """Kappa of the marks, resampled over questions. The table has the first annotator in rows, the second in columns."""
    tables = collections.defaultdict(lambda: [0] * len(MARKS) ** 2)
    for key, a in first.items():
        tables[key[:2]][len(MARKS) * MARKS.index(a["mark"]) + MARKS.index(second[key]["mark"])] += 1
    return stats.kappa_report([tables[q] for q in sorted(tables)], RESAMPLES, SEED)


def print_table(table: list[int]) -> None:
    size = len(MARKS)
    print(f"  {'first / second':<16}" + "".join(f"{v:>8}" for v in (*MARKS, "total")))
    for n, v in enumerate(MARKS):
        counts = table[n * size:(n + 1) * size]
        print(f"  {v:<16}" + "".join(f"{c:>8}" for c in (*counts, sum(counts))))
    columns = [sum(table[n::size]) for n in range(size)]
    print(f"  {'total':<16}" + "".join(f"{c:>8}" for c in (*columns, sum(columns))))


def row(key: Key, kind: str, **more) -> dict:
    return dict(zip(("split", "id", "fact"), key)) | {"kind": kind} | more


def compare(first_path: Path, second_path: Path, out: Path) -> int:
    """Print the agreement and write what needs a decision. Returns the number of problems in the files."""
    facts, marks, wrong = gold_facts(), {}, {}
    for name, path in (("first", first_path), ("second", second_path)):
        marks[name], wrong[name] = load_marks(read(path), facts)
    if any(wrong.values()):
        for name, found in wrong.items():
            report_problems(name, found)
        write_rows(out, [row(key, "problem", file=name, text=text) for name, found in wrong.items() for key, text in found])
        return sum(map(len, wrong.values()))
    first, second = marks["first"], marks["second"]
    different = differences(first, second)
    for split in (*SPLITS, "total"):
        a, b = ({k: m for k, m in side.items() if split in (k[0], "total")} for side in (first, second))
        k, kinds = agreement(a, b), collections.Counter(different[key] for key in a if key in different)
        print(f"\n{split}: kappa {k['text']}, {k['questions']} questions | raw agreement {k['agreement']['text']}"
              f" | to decide: {kinds['mark']} marks, {kinds['core']} cores")
        print_table(k["table"])
    met = k["kappa"] is not None and k["kappa"] >= GATE   # of the total, the last one
    print(f"\ngate, kappa in total at least {GATE}: {'met' if met else 'not met'}")
    new = [(key, name) for name, side in marks.items() for key, m in side.items()
           if "core" in m and not shortened(m["core"], facts[key])]
    print(f"cores with words that the fact does not have in this order: {len(new)}")
    write_rows(out, [row(key, kind, first=first[key], second=second[key]) for key, kind in different.items()]
               + [row(key, "new words in the core", file=name) for key, name in new])
    return 0


# ---------- the dataset ----------

def merge(first: dict[Key, dict], second: dict[Key, dict], decisions: list[dict],
          facts: dict[Key, str]) -> tuple[dict[Key, dict], list[tuple[Key, str]]]:
    """(final marks, problems): the common mark, or the decision where the annotators differ."""
    decided, wrong = load_marks(decisions, facts, every=False)
    different = differences(first, second)
    wrong += [((d.get("split"), d.get("id"), d.get("fact")), "the decision has no reason") for d in decisions
              if not str(d.get("reason") or "").strip()]
    wrong += [(key, "no decision") for key in different if key not in decided]
    wrong += [(key, "a decision, but the annotators agree") for key in decided if key not in different]
    final = first | decided
    if not wrong:   # a decision can take the last needed part of a question
        wrong = load_marks([dict(zip(("split", "id", "fact"), key)) | m for key, m in final.items()], facts)[1]
    return final, wrong


def apply(first_path: Path, second_path: Path, decisions_path: Path, out: Path) -> int:
    """Write the dataset with the marks. Returns the number of problems; nothing is written when there is one."""
    if out.resolve() == V3.resolve():
        raise SystemExit("dataset v3.0 is frozen (record 0027); the marks go to a new folder")
    manifest_path = out / "MANIFEST.json"
    if manifest_path.exists() and json.loads(manifest_path.read_text())["status"] == "frozen":
        raise SystemExit(f"{out.name} is frozen; a change is a new dataset version with its own record")
    facts, sides, bad = gold_facts(), [], 0
    for name, path in (("first", first_path), ("second", second_path)):
        marks, wrong = load_marks(read(path), facts)
        sides.append(marks)
        if wrong:
            report_problems(name, wrong)
            bad += len(wrong)
    if bad:
        return bad
    final, wrong = merge(*sides, read(decisions_path), facts)
    if wrong:
        report_problems("decisions", wrong)
        return len(wrong)

    out.mkdir(parents=True, exist_ok=True)
    manifest = {"dataset": DATASET, "status": STATUS, "date": dt.date.today().isoformat(), "from": gold("dev")[2],
                "marks_sha256": {"first": sha256(first_path), "second": sha256(second_path), "decisions": sha256(decisions_path)},
                "files": {}}
    for split in SPLITS:
        questions = [{k: v for k, v in q.items() if k != "schema"} for q in gold(split, final_exam=split == "final")[1]]
        for q in questions:
            q["key_facts"] = [f | final[split, q["id"], n] for n, f in enumerate(q["key_facts"], 1)]
        path = out / f"{split}.jsonl"
        write_rows(path, questions)
        load_questions(path, final_exam=split == "final", schema="v3")   # the schema check, with the rules for the marks
        marks = collections.Counter(f["mark"] for q in questions for f in q["key_facts"])
        answerable = sum(q["answerable"] for q in questions)
        manifest["files"][path.name] = {"sha256": sha256(path), "questions": len(questions), "answerable": answerable,
                                        "unanswerable": len(questions) - answerable, "marks": {m: marks[m] for m in MARKS}}
        print(f"{split}: {len(questions)} questions, {marks.total()} key facts | " + ", ".join(f"{m} {marks[m]}" for m in MARKS))
    manifest_path.write_text(json.dumps(manifest, indent=1) + "\n", encoding="utf-8")
    return 0


# ---------- command line ----------

def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = ap.add_subparsers(dest="command", required=True)
    for name in ("compare", "apply"):
        p = commands.add_parser(name)
        p.add_argument("first", type=Path)
        p.add_argument("second", type=Path)
        if name == "compare":
            p.add_argument("--out", type=Path, required=True, help="gets what needs a decision")
        else:
            p.add_argument("--decisions", type=Path, required=True)
            p.add_argument("--out", type=Path, default=OUT, help="folder of the new dataset")
    args = ap.parse_args()
    try:
        bad = (compare(args.first, args.second, args.out) if args.command == "compare"
               else apply(args.first, args.second, args.decisions, args.out))
    except Exception as e:   # its message could quote a validation or final question
        tb = e.__traceback__
        while tb.tb_next:
            tb = tb.tb_next
        raise SystemExit(f"{type(e).__name__} in {tb.tb_frame.f_code.co_name}, line {tb.tb_lineno} (message withheld)") from None
    if bad:
        raise SystemExit(f"{bad} problems: " + ("no kappa computed" if args.command == "compare" else "nothing written"))


if __name__ == "__main__":
    main()
