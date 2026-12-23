"""Move the 145 existing questions (schema v2, gold = articles) to schema v3 (gold = paragraphs, docs/EVAL.md section 2).

    python eval/gold/migrate.py draft   # write the drafts and the review batches, then run check
    python eval/gold/migrate.py check   # compare them with the source files and print counts
    python eval/gold/migrate.py apply   # merge drafts and answers into eval/gold/v3/, or write nothing if any is invalid

draft writes to eval/gold/review/:
- <split>_draft.jsonl: the v3 fields that can be read off the v2 files. Gold units, key facts, reference answer and
  annotations are empty, so the v3 validator rejects a draft until it is annotated.
- <split>_batch_NN.md: the same questions for the annotator, with the text of every candidate unit and an empty answer
  block. The annotator writes the answers to <split>_batch_NN.answers.jsonl, following docs/ANNOTATION.md part 1.

apply writes one file per split and MANIFEST.json (SHA-256 and counts per file) to eval/gold/v3/. Every question is
validated with rvs.eval.schema against the chunk ids first, and the written files are read back through the loader.

The source files mix dev with validation and final questions, so nothing is printed but counts and dev ids, and an
unexpected error is reported without its message.
"""
import argparse
import collections
import hashlib
import json
import re
from pathlib import Path

from rvs.eval.schema import ACTS, CHUNKS, NOT_COVERED, SPLITS, UNANSWERABLE_ONLY, load_questions, problems
from rvs.eval.splits import current

EVAL = Path(__file__).resolve().parents[1]
REVIEW = EVAL / "gold" / "review"
V3 = EVAL / "gold" / "v3"
ANNOTATED = {"by": "claude", "date": "2026-12-16"}   # the day the six answer files were last changed (recital sweep: acceptable units added)
# The drafts have the wrong author for f01 to f30. This is the corrected provenance (docs/EVAL.md section 2, `source`).
FINAL_SOURCE = {"drafted_by": "claude-code", "verified_by": "claude", "date": "2026-12-01"}
ANSWER_FIELDS = {"id", "type", "gold_units", "acceptable_units", "key_facts", "reference_answer", "no_fixed_value",
                 "answerable", "regulations", *UNANSWERABLE_ONLY}
QUESTION_FILES = ("questions_v2.jsonl", "questions_refusal_dev.jsonl", "questions_final.jsonl")
EVIDENCE_FILES = ("questions_v2_evidence.jsonl", "questions_final_evidence.jsonl")
BATCHES = {"dev": (22, 22, 21), "validation": (25, 25), "final": (30,)}   # questions per batch, in file order
MANY = 40   # a longer candidate list is reported, because it is slow to read
ACT_NAMES = {"AIA": r"AIA|AI Act", "GDPR": r"GDPR", "MDR": r"MDR"}

# Suggestions only: the annotator decides the type. The hints are tried in the order of docs/EVAL.md section 3.
ANSWERABLE_HINTS = (
    ("number_deadline_amount", r"\bhow (much|many|long|soon|often|old|quickly|fast)\b|\b(by|from|since|until) (when|what date)\b"
                               r"|\bwhat (date|age|percentage)\b|\bdeadline\b"
                               r"|\b(highest|maximum|minimum) (\w+ )?(fine|penalty|amount)\b"),
    ("condition_or_exception", r"^(do|does|is|are|can|may|must|when|if|should|will)\b|[,.?] (do|does|is|are|can|may|must|when|should) "
                               r"|\b(exempt|exception|allowed|under what conditions?|on what conditions?)\b"),
    ("who_must_do_what", r"^who\b|\b(duties|obligations|responsibilities)\b|\bwhat (must|do|does|should) .*\b(do|have to|need to)\b"),
)
UNANSWERABLE_HINTS = (
    ("unanswerable_case_or_guidance", r"\b(guidance|guidelines?|MDCG|EDPB|proposal|proposed|court|CJEU|judgment|case law|standard"
                                      r"|enforcement decision)\b"),
    ("unanswerable_national_law", r"\b(national law|member state law|treaty|convention|(swiss|italian|german|french|spanish|irish|dutch"
                                  r"|austrian|polish|californian?|us|uk|british|american|chinese) (\w+ )?(law|act|code))\b|\bCCPA\b"),
    ("unanswerable_act_not_indexed", r"\b(19|20)\d\d/\d+|\bnot indexed\b"),
)


def read(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.open(encoding="utf-8")]


def first_match(hints, text: str, default: str) -> str:
    return next((name for name, pattern in hints if re.search(pattern, text, re.IGNORECASE)), default)


def suggest_type(row: dict, note: str) -> str:
    if not row["expected_articles"]:
        return first_match(UNANSWERABLE_HINTS, note, "unanswerable_near_miss")
    if len({a.split(":")[0] for a in row["expected_articles"]}) > 1:
        return "cross_regulation"
    if row.get("answer_type") == "no_fixed_value":
        return "no_fixed_value"
    return first_match(ANSWERABLE_HINTS, row["question"], "direct_fact")


def regulations(row: dict, note: str) -> list[str]:
    """The acts of the expected articles. For an unanswerable question the act named most often in the note, else in the
    question. It is empty when neither decides (no act, or two named equally often); then the annotator fills it in."""
    if row["expected_articles"]:
        return list(dict.fromkeys(a.split(":")[0] for a in row["expected_articles"]))
    for text in (note, row["question"]):
        named = {act: len(re.findall(rf"\b({ACT_NAMES[act]})\b", text)) for act in ACTS}
        most = [act for act in ACTS if named[act] == max(named.values())]
        if len(most) == 1:
            return most
    return []


def grep_check(terms: list[str], chunks: dict[str, dict]) -> list[dict]:
    """Each search term with the number of chunks that have it at the start of a word, ignoring case: "essential entit"
    finds "essential entities", but "VAT" does not find "innovation". Counted again here, not copied from the note."""
    return [{"pattern": t, "hits": sum(bool(re.search(rf"(?<!\w){re.escape(t)}", c["text"], re.IGNORECASE))
                                       for c in chunks.values())} for t in dict.fromkeys(terms)]


def source(row: dict) -> dict:
    """Who drafted and checked the question, and the day it was drafted (README.md "Eval set", records 0011 and 0012)."""
    number = int(row["id"][1:])
    by, date = {"q": ("claude-code", "2026-11-28" if number <= 40 else "2026-11-29"),
                "r": ("claude", "2026-12-10"), "f": ("claude", "2026-12-01")}[row["id"][0]]
    return {"drafted_by": row.get("drafted_by") or by, "verified_by": row.get("verified_by") or "claude", "date": date}


def draft_question(row: dict, evidence: list[dict], chunks: dict[str, dict]) -> dict:
    """One v3 draft. `evidence` holds the evidence rows of this question."""
    answerable = bool(row["expected_articles"])
    note = " ".join(dict.fromkeys(n for n in [row.get("note"), *(e.get("note") for e in evidence)] if n))
    q = {"id": row["id"], "split": current(row["split"]), "question": row["question"], "answerable": answerable,
         "type": suggest_type(row, note), "regulations": regulations(row, note), "gold_units": [], "acceptable_units": [],
         "key_facts": [], "reference_answer": "" if answerable else NOT_COVERED,
         "no_fixed_value": answerable and row.get("answer_type") == "no_fixed_value", "source": source(row),
         "annotations": {}}
    if not answerable:
        terms = [t for e in evidence for t in e.get("grep", [])] + re.findall(r"(?<!\w)'([^']+)'(?!\w)", note)
        q |= {"unanswerable_reason": note, "grep_check": grep_check(terms, chunks)}
    return q


def candidates(row: dict, evidence: list[dict], chunks: dict[str, dict]) -> list[str]:
    """Every chunk of the expected articles, recitals and annexes plus the chunks of the evidence, in document order."""
    named = {e["chunk_id"] for e in evidence if "chunk_id" in e}
    if missing := named - set(chunks):
        raise ValueError(f"{len(missing)} evidence chunks are not in the corpus")
    expected = set(row["expected_articles"])
    return [cid for cid, c in chunks.items() if c["article_key"] in expected or cid in named]


def answer_block(q: dict) -> dict:
    """What the annotator fills in. An unanswerable question also needs its reason, searches and nearest act."""
    block = {"id": q["id"], "type": q["type"], "gold_units": [], "acceptable_units": [], "key_facts": [],
             "reference_answer": q["reference_answer"], "no_fixed_value": q["no_fixed_value"], "answerable": q["answerable"]}
    if not q["answerable"]:
        block |= {f: q[f] for f in ("regulations", "unanswerable_reason", "grep_check")}
    return block


def review_section(q: dict, row: dict, evidence: list[dict], units: list[str], chunks: dict[str, dict]) -> str:
    lines = [f"## {q['id']}", "", f"**Question:** {q['question']}", "", f"- v2 note: {row.get('note') or '(none)'}",
             f"- expected articles (v2): {', '.join(row['expected_articles']) or '(none: unanswerable)'}",
             f"- suggested type: `{q['type']}`", f"- regulations: {', '.join(q['regulations']) or '(to fill in)'}"]
    lines += [f"- evidence `{e['chunk_id']}`: \"{e['quote']}\"" for e in evidence if "quote" in e]
    lines += [f"- evidence note: {e['note']}" for e in evidence if e.get("note") and e["note"] != row.get("note")]
    if q["answerable"]:
        lines += ["", f"**Candidate units ({len(units)})**"]
        for cid in units:
            lines += ["", f"`{cid}`", "", "> " + chunks[cid]["text"].replace("\n", "\n> ")]
    return "\n".join([*lines, "", "**Answer**", "", "```json", json.dumps(answer_block(q), ensure_ascii=False), "```", ""])


def build(rows: list[dict], evidence: list[dict], chunks: dict[str, dict]) -> dict[str, list[tuple[dict, str, int]]]:
    """Per split: the draft, its review section and its number of candidate units, in file order."""
    by_id = collections.defaultdict(list)
    for e in evidence:
        by_id[e["id"]].append(e)
    out = {split: [] for split in BATCHES}
    for row in rows:
        mine = by_id[row["id"]]
        q, units = draft_question(row, mine, chunks), candidates(row, mine, chunks) if row["expected_articles"] else []
        out[q["split"]].append((q, review_section(q, row, mine, units, chunks), len(units)))
    return out


def batch_names(split: str) -> list[str]:
    return [f"{split}_batch_{n:02d}" for n in range(1, len(BATCHES[split]) + 1)]


def write(built: dict[str, list], review: Path) -> None:
    if list(review.glob("*.answers.jsonl")):
        raise SystemExit(f"{review} has annotation answers; draft would change the batches they belong to")
    review.mkdir(parents=True, exist_ok=True)
    for split, items in built.items():
        if len(items) != sum(BATCHES[split]):
            raise SystemExit(f"{split}: {len(items)} questions, expected {sum(BATCHES[split])}")
        (review / f"{split}_draft.jsonl").write_text(
            "".join(json.dumps(q, ensure_ascii=False) + "\n" for q, _, _ in items), encoding="utf-8")
        start = 0
        for name, size in zip(batch_names(split), BATCHES[split]):
            part = items[start:start + size]
            start += size
            head = (f"# Gold review: {name} ({size} questions)\n\nWritten by `python eval/gold/migrate.py draft`. Rules: "
                    f"`docs/ANNOTATION.md`, part 1.\nAnswers: `{name}.answers.jsonl`, one JSON object per line. The candidate "
                    "units are the v2 articles; the gold may also be in other units of the corpus. `grep_check` counts the "
                    "chunks that have\nthe pattern at the start of a word, ignoring case.\n\n")
            (review / f"{name}.md").write_text(head + "\n".join(text for _, text, _ in part), encoding="utf-8")


def check(built: dict[str, list], review: Path) -> list[str]:
    """Compare the files with what the sources give now, and print the counts. Returns the problems, without content."""
    errors = []
    for split, items in built.items():
        if read(review / f"{split}_draft.jsonl") != [q for q, _, _ in items]:
            errors.append(f"{split}: the draft file differs from the source files")
        answerable = [(q["id"], n) for q, _, n in items if q["answerable"]]
        refusals = [q for q, _, _ in items if not q["answerable"]]
        print(f"{split}: {len(items)} questions, {len(answerable)} answerable, {len(refusals)} unanswerable, "
              f"{sum(n for _, n in answerable)} candidate units")
        start = 0
        for name, size in zip(batch_names(split), BATCHES[split]):
            part = items[start:start + size]
            start += size
            text = (review / f"{name}.md").read_text(encoding="utf-8")
            blocks = [json.loads(b) for b in re.findall(r"^```json\n(.*)\n```$", text, re.MULTILINE)]
            if blocks != [answer_block(q) for q, _, _ in part] or not all(section in text for _, section, _ in part):
                errors.append(f"{name}: the batch differs from the source files")
            print(f"  {name}: {len(blocks)} questions, {sum(n for _, _, n in part)} candidate units, {len(text.split())} words")
        for label, ids in (("no candidate unit", [i for i, n in answerable if n == 0]),
                           (f"over {MANY} candidate units", [i for i, n in answerable if n > MANY]),
                           ("unanswerable without a search term", [q["id"] for q in refusals if not q["grep_check"]]),
                           ("unanswerable without a nearest act", [q["id"] for q in refusals if not q["regulations"]])):
            print(f"  {label}: {len(ids)}" + (f" ({', '.join(ids)})" if ids and split == "dev" else ""))
        if split == "dev":
            print("  suggested types: " + ", ".join(
                f"{t} {n}" for t, n in sorted(collections.Counter(q["type"] for q, _, _ in items).items())))
    return errors


def merge(q: dict, a: dict) -> dict:
    """The v3 question: the draft with the annotator's answer over it. The acts of an answerable question are those of its
    gold units. `units` of the annotation holds gold and acceptable units, because both count as "states the answer" when
    the two annotators are compared (docs/EVAL.md, section 10)."""
    out = {k: v for k, v in q.items() if k not in UNANSWERABLE_ONLY} | a
    if a["answerable"]:
        out["regulations"] = [act for act in ACTS if any(u.startswith(f"{act}:") for u in a["gold_units"])]
    if q["split"] == "final":
        out["source"] = FINAL_SOURCE
    units = a["gold_units"] + [u["unit"] for u in a["acceptable_units"]]
    return out | {"annotations": {"primary": ANNOTATED | {"answerable": a["answerable"], "units": units}}}


def show(split: str, label: str, found: list[tuple[str, str]]) -> None:
    """A count, with ids and texts for dev only."""
    print(f"  {label}: {len(found)}" + "".join(f"\n    {i}: {text}" for i, text in found if split == "dev"))


def merge_split(split: str, chunks: dict[str, dict], review: Path) -> tuple[list[dict], int]:
    """The merged questions of one split and the number of problems. Prints counts."""
    drafts, start, merged, wrong, notes = read(review / f"{split}_draft.jsonl"), 0, [], [], []
    for name, size in zip(batch_names(split), BATCHES[split]):
        part, answers = drafts[start:start + size], read(review / f"{name}.answers.jsonl")
        start += size
        by_id = {a["id"]: a for a in answers}
        if len(by_id) != len(answers) or set(by_id) != {q["id"] for q in part}:
            wrong.append((name, "the answers are not one per question of the batch"))
            continue
        for q in part:
            a = by_id[q["id"]]
            if unknown := set(a) - ANSWER_FIELDS:
                wrong.append((q["id"], f"the answer has fields that are not the annotator's: {sorted(unknown)}"))
                continue
            m = merge(q, a)
            merged.append(m)
            wrong += [(q["id"], text) for text in problems(m, set(chunks))]
            if a["answerable"] and set(m["regulations"]) != set(q["regulations"]):
                notes.append((q["id"], f"acts {m['regulations']}, the draft had {q['regulations']}"))
            if not a["answerable"]:
                recount = grep_check([g["pattern"] for g in a["grep_check"]], chunks)
                notes += [(q["id"], f"search {g['pattern']!r}: {g['hits']} hits noted, {n['hits']} counted")
                          for g, n in zip(a["grep_check"], recount) if g != n]
    print(f"{split}: {len(merged)} questions, {sum(q['answerable'] for q in merged)} answerable")
    show(split, "problems", wrong)
    show(split, "notes (not errors)", notes)
    print("  types: " + ", ".join(f"{t} {n}" for t, n in sorted(collections.Counter(q["type"] for q in merged).items())))
    sources = collections.Counter((q["source"]["drafted_by"], q["source"]["verified_by"]) for q in merged)
    print("  source: " + ", ".join(f"drafted by {d}, verified by {v}: {n}" for (d, v), n in sorted(sources.items())))
    return merged, len(wrong)


def apply(chunks: dict[str, dict], review: Path, out: Path) -> int:
    """Merge, validate and write the three files and the manifest. Returns the number of problems; nothing is written
    when an answer has one."""
    if (out / "MANIFEST.json").exists() and json.loads((out / "MANIFEST.json").read_text()).get("status") == "frozen":
        raise SystemExit("eval/gold/v3 is frozen (record 0027); a change is a new dataset version with its own record")
    if (out / "MANIFEST.json").exists() and json.loads((out / "MANIFEST.json").read_text())["dataset"] != "v3.0-draft.2":
        raise SystemExit("eval/gold/v3 holds a later dataset than this script makes (new_questions.py apply added to it)")
    merged = {split: merge_split(split, chunks, review) for split in SPLITS}
    if bad := sum(n for _, n in merged.values()):
        return bad
    out.mkdir(parents=True, exist_ok=True)
    manifest = {"dataset": "v3.0-draft.2", "status": "draft, before second annotation", "date": ANNOTATED["date"], "files": {}}
    for split, (qs, _) in merged.items():
        path = out / f"{split}.jsonl"
        path.write_text("".join(json.dumps(q, ensure_ascii=False) + "\n" for q in qs), encoding="utf-8")
        answerable = sum(q["answerable"] for q in qs)
        manifest["files"][path.name] = {"sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "questions": len(qs),
                                        "answerable": answerable, "unanswerable": len(qs) - answerable}
        try:   # final_exam only lets the loader read the sealed file back; nothing is scored
            load_questions(path, final_exam=split == "final", chunk_ids=set(chunks), schema="v3")
            print(f"{path.name}: {len(qs)} questions loaded without a problem")
        except SystemExit as e:   # the message has ids
            bad += 1
            print(f"{path.name}: refused by the loader" + (f": {e}" if split == "dev" else ""))
    (out / "MANIFEST.json").write_text(json.dumps(manifest, indent=1) + "\n", encoding="utf-8")
    return bad


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=("draft", "check", "apply"))
    args = ap.parse_args()
    try:
        chunks = {c["chunk_id"]: c for c in read(CHUNKS)}
        if args.command == "apply":
            bad = apply(chunks, REVIEW, V3)
            print(f"{bad} problems" if bad else "ok: the three v3 files and MANIFEST.json are written")
            raise SystemExit(1 if bad else 0)
        rows = [r for name in QUESTION_FILES for r in read(EVAL / name)]
        evidence = [e for name in EVIDENCE_FILES for e in read(EVAL / name)]
        if len({r["id"] for r in rows}) != len(rows) or {e["id"] for e in evidence} - {r["id"] for r in rows}:
            raise SystemExit("a question id is used twice, or an evidence row has no question")
        built = build(rows, evidence, chunks)
        if args.command == "draft":
            write(built, REVIEW)
        errors = check(built, REVIEW)
    except Exception as e:   # its message could quote a validation or final question
        tb = e.__traceback__
        while tb.tb_next:
            tb = tb.tb_next
        raise SystemExit(f"{type(e).__name__} in {tb.tb_frame.f_code.co_name}, line {tb.tb_lineno}") from None
    print("\n".join(errors) if errors else "ok: drafts and batches match the source files")
    raise SystemExit(1 if errors else 0)


if __name__ == "__main__":
    main()
