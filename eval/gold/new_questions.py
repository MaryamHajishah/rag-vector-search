"""New questions drafted by a model of another family from sampled passages (docs/EVAL.md sections 3 and 6, record 0023).

    python eval/gold/new_questions.py sample               # the seeded passage sample, one file per split
    python eval/gold/new_questions.py draft --split dev    # one draft per sampled passage, the filters, review batches

sample writes eval/gold/review/<split>_new_sample.jsonl. The pool is every article paragraph or annex section of the
legal_unit chunks (no recitals) with at least MIN_WORDS words that is not a gold or acceptable unit of an existing
question. Each article (or annex) goes to one split at random, so no article has new drafts in two splits. Per split
and act, passages are drawn without replacement to OVERSAMPLE times the targets; `number_deadline_amount` passages
come only from chunks with a figure. The draw order is the order in which accepted drafts are used.

draft sends each sampled passage of one split to the drafting model through rvs.llm (cache, spacing, clean pauses),
runs the filters on the reply and writes <split>_new_drafts.jsonl (every draft with its filter result) and
<split>_new_batch_NN.md (the passing drafts with their passage, its neighbours and an empty answer block). The annotator
writes the answers to <split>_new_batch_NN.answers.jsonl (docs/ANNOTATION.md part 1).

Validation and final drafts are written without printing anything but counts, and an unexpected error is reported
without its message (it could quote a question).
"""
import argparse
import collections
import hashlib
import json
import math
import random
import re
from pathlib import Path

from rvs.eval.schema import ACTS, CHUNKS, SPLITS
from rvs.llm import client

EVAL = Path(__file__).resolve().parents[1]
REVIEW = EVAL / "gold" / "review"
V3 = EVAL / "gold" / "v3"
PROMPT = EVAL / "gold" / "prompts" / "draft_question.txt"
SEED = 20261217
MIN_WORDS = 40          # shorter passages rarely hold a whole answer
OVERSAMPLE = 1.5        # drafts per needed question: room for rejected drafts
DUPLICATE_COSINE = 0.95
BATCH_SIZE = 25         # drafts per review batch, about the size of the migration batches
PROVIDER, MODEL = "groq", "qwen/qwen3.8-27b"   # record 0023
EMBED_MODEL = "BAAI/bge-base-en-v1.5"
TYPES = ("direct_fact", "who_must_do_what", "condition_or_exception", "number_deadline_amount")
# docs/EVAL.md section 3, "The question asks"
DEFINITIONS = {"direct_fact": "for a definition, a list or another single statement",
               "who_must_do_what": "which duties an actor has, or which actor has a duty",
               "condition_or_exception": "whether or when a rule applies, or what is exempt",
               "number_deadline_amount": "for a number, a date, a period or an amount"}
# New questions the drafts have to fill, per split: by type and by act (the model-drafted part of the targets).
TYPE_TARGETS = {"dev": {"direct_fact": 11, "who_must_do_what": 6, "condition_or_exception": 2, "number_deadline_amount": 8},
                "validation": {"direct_fact": 3, "who_must_do_what": 2, "condition_or_exception": 5, "number_deadline_amount": 3},
                "final": {"direct_fact": 20, "who_must_do_what": 14, "condition_or_exception": 17, "number_deadline_amount": 24}}
ACT_TARGETS = {"dev": {"AIA": 9, "GDPR": 8, "MDR": 10}, "validation": {"AIA": 8, "GDPR": 1, "MDR": 4},
               "final": {"AIA": 30, "GDPR": 22, "MDR": 23}}
ACT_NAMES = {"AIA": "the EU Artificial Intelligence Act (Regulation (EU) 2024/1689)",
             "GDPR": "the General Data Protection Regulation (GDPR, Regulation (EU) 2016/679)",
             "MDR": "the Medical Device Regulation (MDR, Regulation (EU) 2017/745)"}
SCHEMA = {"type": "object", "additionalProperties": False, "required": ["question", "answer", "type"],
          "properties": {"question": {"type": "string"}, "answer": {"type": "string"}, "type": {"type": "string", "enum": list(TYPES)}}}
# Temperature 0.7 for varied wording, a fixed seed, thinking off (Groq accepts reasoning_effort "none" for this model;
# any <think> block left in a reply is stripped all the same), 400 tokens for a 35-word question and a one-line answer.
PARAMS = {"temperature": 0.7, "seed": SEED, "max_tokens": 400, "reasoning_effort": "none", "schema": SCHEMA}

NUMBER_WORDS = (r"one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|fifteen|eighteen|twenty|thirty|forty"
                r"|sixty|ninety|hundred")
UNITS_OF_TIME = r"(?:calendar |working )?(?:days?|weeks?|months?|years?|hours?|minutes?)"
FIGURE = re.compile(rf"(?i)\b(?:\d[\d ,.]*|{NUMBER_WORDS})(?:-| )?{UNITS_OF_TIME}\b|\bEUR ?\d|\d ?%|\d ?per ?cent\b")
ORDINALS = r"first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth"
REFERENCE = re.compile(r"(?i)\b(?:articles?|art\.|recitals?|(?:sub)?paragraphs?|para\.|annex(?:es)?)\s*\(?(?:\d+|[IVXLC]+\b)"
                       rf"|\bpoints? \(?[a-z]{{1,2}}\)|\b(?:{ORDINALS}) (?:sub)?paragraph\b")
WORD = re.compile(r"[a-z0-9]+")


# ---------- sample ----------

def body(chunk: dict) -> str:
    """The chunk text without its header ("GDPR Article 33 Title, paragraph 1: "), which names the article."""
    return chunk["text"].split(": ", 1)[1] if ": " in chunk["text"] else chunk["text"]


def has_figure(text: str) -> bool:
    """A number with a unit of time, EUR, per cent or %. "Article 6(2)" and "Annex III" are not figures."""
    return bool(FIGURE.search(text))


def existing_units(questions: list[dict]) -> set[str]:
    return {u for q in questions for u in q["gold_units"] + [a["unit"] for a in q["acceptable_units"]]}


def pool(chunks: list[dict], excluded: set[str]) -> list[dict]:
    """Article paragraphs and annex sections with at least MIN_WORDS words, not used by an existing question."""
    return [c for c in chunks if c["unit_type"] in ("article", "annex") and len(body(c).split()) >= MIN_WORDS
            and c["chunk_id"] not in excluded]


def needed(act_targets: dict) -> dict:
    """Passages to draw per split and act: OVERSAMPLE times the target, rounded up."""
    return {s: {a: math.ceil(OVERSAMPLE * n) for a, n in acts.items()} for s, acts in act_targets.items()}


def assign_articles(passages: list[dict], need: dict, rng: random.Random) -> dict[str, str]:
    """article_key -> split. Each article goes to one split, at random, with a chance in proportion to what the split
    still needs from that act."""
    out = {}
    for key in sorted({c["article_key"] for c in passages}):
        act = key.split(":")[0]
        weights = [need[s].get(act, 0) for s in need]
        out[key] = rng.choices(list(need), weights)[0] if sum(weights) else None
    return out


def apportion(total: int, shares: dict[str, int]) -> dict[str, int]:
    """`total` split in proportion to `shares` (largest remainder; a tie goes to the earlier key)."""
    whole = sum(shares.values())
    exact = {k: total * v / whole for k, v in shares.items()}
    out = {k: math.floor(x) for k, x in exact.items()}
    for k in sorted(exact, key=lambda k: -(exact[k] - out[k]))[:total - sum(out.values())]:
        out[k] += 1
    return out


def draw_split(split: str, passages: list[dict], need: dict[str, int], type_targets: dict[str, int],
               rng: random.Random) -> list[dict]:
    """The sample of one split in draw order. `passages` are the pool chunks of the articles given to this split."""
    total = sum(need.values())
    types = apportion(total, type_targets)
    numbers = apportion(types["number_deadline_amount"], need)
    shuffled = {}
    for act in need:
        shuffled[act] = [c for c in passages if c["regulation"] == act]
        rng.shuffle(shuffled[act])
    spare = {a: min(need[a], sum(has_figure(body(c)) for c in shuffled[a])) - numbers[a] for a in need}
    for act in need:   # type-by-act cells are no target: an act short of figures passes its slots to the act with most spare
        while spare[act] < 0 and max(spare.values()) > 0:
            donor = max(spare, key=spare.get)
            numbers[act], numbers[donor], spare[act], spare[donor] = (numbers[act] - 1, numbers[donor] + 1,
                                                                      spare[act] + 1, spare[donor] - 1)
    drawn = []
    for act in need:
        mine = shuffled[act]
        figures = [c for c in mine if has_figure(body(c))][:numbers[act]]
        rest = [c for c in mine if c not in figures][:need[act] - len(figures)]
        if len(figures) < numbers[act] or len(figures) + len(rest) < need[act]:
            raise SystemExit(f"{split} {act}: {len(mine)} passages ({len(figures)} with a figure) for {need[act]} draws "
                             f"({numbers[act]} with a figure)")
        drawn += [(c, "number_deadline_amount") for c in figures] + [(c, None) for c in rest]
    others = [t for t in TYPES if t != "number_deadline_amount" for _ in range(types[t])]
    rng.shuffle(others)
    it = iter(others)
    drawn = [(c, t or next(it)) for c, t in drawn]
    rng.shuffle(drawn)
    return [{"draw": i, "split": split, "chunk_id": c["chunk_id"], "regulation": c["regulation"],
             "article_key": c["article_key"], "intended_type": t, "has_figure": has_figure(body(c)), "seed": SEED}
            for i, (c, t) in enumerate(drawn, 1)]


def sample(chunks: list[dict], questions: list[dict], act_targets: dict = ACT_TARGETS,
           type_targets: dict = TYPE_TARGETS, seed: int = SEED) -> dict[str, list[dict]]:
    rng = random.Random(seed)
    need = needed(act_targets)
    passages = pool(chunks, existing_units(questions))
    split_of = assign_articles(passages, need, rng)
    return {s: draw_split(s, [c for c in passages if split_of[c["article_key"]] == s], need[s], type_targets[s], rng)
            for s in need}


# ---------- draft ----------

def prompt() -> tuple[str, str, str]:
    """(system, user template, SHA-256 of the prompt file)."""
    text = PROMPT.read_text(encoding="utf-8")
    system, user = text.split("=== user ===\n", 1)
    return system.strip(), user, hashlib.sha256(text.encode()).hexdigest()


def user_prompt(template: str, chunk: dict, intended: str) -> str:
    values = {"act": ACT_NAMES[chunk["regulation"]], "title": chunk["title"] or "(none)", "type": intended,
              "definition": DEFINITIONS[intended], "passage": body(chunk)}
    for name, value in values.items():   # not str.format: a passage may contain braces
        template = template.replace("{" + name + "}", value)
    return template


def parse(text: str) -> dict | None:
    """The reply as {question, answer, type}, or None when it is not that JSON. A thinking block is stripped first."""
    text = re.sub(r"(?s)<think>.*?</think>", "", text).strip()
    try:
        d = json.loads(text)
    except ValueError:
        return None
    ok = isinstance(d, dict) and all(isinstance(d.get(k), str) and d[k].strip() for k in ("question", "answer", "type"))
    return {k: d[k].strip() for k in ("question", "answer", "type")} if ok else None


def words(text: str) -> list[str]:
    """Lower case, punctuation removed."""
    return WORD.findall(text.lower().replace("’", "'").replace("'", ""))


def copied_run(question: str, passage: str, n: int = 5) -> str | None:
    """The first run of n words of the question that is also in the passage."""
    q, p = words(question), words(passage)
    runs = {tuple(p[i:i + n]) for i in range(len(p) - n + 1)}
    return next((" ".join(q[i:i + n]) for i in range(len(q) - n + 1) if tuple(q[i:i + n]) in runs), None)


def static_filters(draft: dict | None, passage: str) -> list[str]:
    """The names of the filters a draft fails, except `duplicate`, which needs the other questions."""
    if draft is None:
        return ["json"]
    q, failed = draft["question"], []
    if "?" not in q or not 6 <= len(q.split()) <= 40:
        failed.append("form")
    if REFERENCE.search(q):
        failed.append("numbers")
    if copied_run(q, passage):
        failed.append("copy")
    return failed


def embedder(texts: list[str]):
    from rvs.ingest.embed import embed_passages   # questions on both sides: no query prefix
    return embed_passages(texts, EMBED_MODEL)


def mark_duplicates(rows: list[dict], known: list[str], embed=embedder) -> None:
    """Adds `max_cosine` and fails `duplicate` when a draft is closer than DUPLICATE_COSINE to a known question (existing
    questions of every split, passing drafts of other splits) or to an earlier passing draft of this split."""
    import numpy as np
    candidates = [r for r in rows if not r["filters_failed"]]
    if not candidates:
        return
    vectors = embed(known + [r["parsed"]["question"] for r in candidates])
    seen = list(vectors[:len(known)])
    for r, v in zip(candidates, vectors[len(known):]):
        best = float(np.max(np.stack(seen) @ v)) if seen else 0.0
        r["max_cosine"] = round(best, 4)
        if best > DUPLICATE_COSINE:
            r["filters_failed"].append("duplicate")
        else:
            seen.append(v)


def read(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.open(encoding="utf-8")] if path.exists() else []


def neighbours(cid: str, chunks: list[dict]) -> list[dict]:
    """The chunks right before and after `cid` in the same article or annex."""
    i = next(n for n, c in enumerate(chunks) if c["chunk_id"] == cid)
    return [chunks[j] for j in (i - 1, i + 1) if 0 <= j < len(chunks) and chunks[j]["article_key"] == chunks[i]["article_key"]]


def answer_block(row: dict) -> dict:
    """What the annotator fills in: the migrate.py answer block plus the question, its author and the review."""
    return {"id": row["draft_id"], "question": row["parsed"]["question"], "drafted_by": MODEL,
            "review": {"action": "", "reason": ""}, "type": row["intended_type"], "gold_units": [],
            "acceptable_units": [], "key_facts": [], "reference_answer": "", "no_fixed_value": False, "answerable": True}


def review_section(row: dict, by_id: dict[str, dict], chunks: list[dict]) -> str:
    c = by_id[row["chunk_id"]]
    lines = [f"## {row['draft_id']}", "", f"**Draft question:** {row['parsed']['question']}", "",
             f"- model's answer: {row['parsed']['answer']}", f"- intended type: `{row['intended_type']}`"
             + (f" (the model wrote `{row['parsed']['type']}`)" if row["parsed"]["type"] != row["intended_type"] else ""),
             f"- act: {row['regulation']}; title: {c['title'] or '(none)'}", f"- draw: {row['draw']}", "",
             f"**Sampled passage** `{c['chunk_id']}`", "", "> " + c["text"].replace("\n", "\n> ")]
    for n in neighbours(c["chunk_id"], chunks):
        lines += ["", f"Neighbour `{n['chunk_id']}`", "", "> " + n["text"].replace("\n", "\n> ")]
    return "\n".join([*lines, "", "**Answer**", "", "```json", json.dumps(answer_block(row), ensure_ascii=False), "```", ""])


def write_batches(split: str, rows: list[dict], chunks: list[dict], review: Path) -> list[str]:
    passing = [r for r in rows if r["result"] == "pass"]
    by_id = {c["chunk_id"]: c for c in chunks}
    names = []
    for n, start in enumerate(range(0, len(passing), BATCH_SIZE), 1):
        name, part = f"{split}_new_batch_{n:02d}", passing[start:start + BATCH_SIZE]
        head = (f"# New questions: {name} ({len(part)} drafts)\n\nWritten by `python eval/gold/new_questions.py draft`. "
                f"Drafted by `{MODEL}` from the sampled passage. Rules: `docs/ANNOTATION.md`, part 1.\nAnswers: "
                f"`{name}.answers.jsonl`, one JSON object per line. `review.action` is keep, edit or reject, with the reason; "
                "an edit changes the wording only.\nThe gold may be other units than the sampled passage.\n\n")
        (review / f"{name}.md").write_text(head + "\n".join(review_section(r, by_id, chunks) for r in part), encoding="utf-8")
        names.append(name)
    return names


def draft(split: str, chunks: list[dict], questions: list[dict], review: Path) -> int:
    """Draft, filter and write one split. Returns the exit code (0, or that of a pause)."""
    if list(review.glob(f"{split}_new*.answers.jsonl")):
        raise SystemExit(f"{split} has review answers; drafting again would change the batches they belong to")
    rows_sampled = read(review / f"{split}_new_sample.jsonl")
    if not rows_sampled:
        raise SystemExit(f"no sample for {split}: run sample first")
    if rows_sampled != sample(chunks, questions)[split]:
        raise SystemExit(f"{split}_new_sample.jsonl is not the seeded sample of the current pool")
    by_id = {c["chunk_id"]: c for c in chunks}
    system, template, prompt_sha = prompt()
    settings = {k: v for k, v in PARAMS.items() if k != "schema"} | {"thinking": "off (reasoning_effort none)",
                                                                     "schema": "question, answer, type"}
    client.use_cache(True)
    rows, code = [], 0
    for s in rows_sampled:
        c = by_id[s["chunk_id"]]
        try:
            reply = client.complete(PROVIDER, MODEL, system, user_prompt(template, c, s["intended_type"]), PARAMS)
        except client.Paused as e:
            print(f"paused after {len(rows)} of {len(rows_sampled)} drafts: {e}")
            code = e.code
            break
        except RuntimeError as e:
            if "json_validate_failed" not in str(e):
                raise
            # Groq checks the JSON schema itself and answers HTTP 400 when the model's output breaks it: that output
            # is an invalid reply (filter `json`). The error text keeps the first 400 characters; nothing is cached.
            reply = {"text": f"HTTP 400 json_validate_failed: {e}", "tokens_in": 0, "tokens_out": 0,
                     "stop_reason": "json_validate_failed", "cached": False}
        parsed = parse(reply["text"])
        rows.append({"draft_id": f"{split}-n{s['draw']:03d}", "draw": s["draw"], "chunk_id": s["chunk_id"],
                     "regulation": s["regulation"], "intended_type": s["intended_type"], "provider": PROVIDER,
                     "model": MODEL, "settings": settings, "prompt_sha256": prompt_sha, "output": reply["text"],
                     "parsed": parsed, "tokens_in": reply["tokens_in"], "tokens_out": reply["tokens_out"],
                     "stop_reason": reply["stop_reason"], "cached": reply["cached"],
                     "filters_failed": static_filters(parsed, body(c))})
    if code:
        return code
    others = [r["parsed"]["question"] for s in SPLITS if s != split
              for r in read(review / f"{s}_new_drafts.jsonl") if r["result"] == "pass"]
    mark_duplicates(rows, [q["question"] for q in questions] + others)
    for r in rows:
        r["result"] = r["filters_failed"][0] if r["filters_failed"] else "pass"
    review.mkdir(parents=True, exist_ok=True)
    (review / f"{split}_new_drafts.jsonl").write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows),
                                                      encoding="utf-8")
    for old in review.glob(f"{split}_new_batch_*.md"):
        old.unlink()
    names = write_batches(split, rows, chunks, review)
    report(split, rows, names)
    return 0


def report(split: str, rows: list[dict], batches: list[str]) -> None:
    """Counts only."""
    results = collections.Counter(r["result"] for r in rows)
    failed = collections.Counter(f for r in rows for f in r["filters_failed"])
    print(f"{split}: {len(rows)} drafts, {results['pass']} pass")
    print("  first failed filter: " + ", ".join(f"{f} {results[f]}" for f in ("json", "form", "numbers", "copy", "duplicate")))
    print("  any failed filter:   " + ", ".join(f"{f} {failed[f]}" for f in ("json", "form", "numbers", "copy", "duplicate")))
    passing = [r for r in rows if r["result"] == "pass"]
    print("  passing by act: " + ", ".join(f"{a} {sum(r['regulation'] == a for r in passing)}" for a in ACTS))
    print("  passing by intended type: " + ", ".join(f"{t} {sum(r['intended_type'] == t for r in passing)}" for t in TYPES))
    print(f"  model wrote another type than asked: {sum(r['parsed']['type'] != r['intended_type'] for r in passing)}")
    fresh = [r for r in rows if not r["cached"]]
    print(f"  tokens in/out, all drafts: {sum(r['tokens_in'] for r in rows)} / {sum(r['tokens_out'] for r in rows)}; "
          f"sent now: {len(fresh)} requests, {sum(r['tokens_in'] for r in fresh)} / {sum(r['tokens_out'] for r in fresh)}")
    print(f"  stop reasons: {dict(collections.Counter(r['stop_reason'] for r in rows))}")
    print(f"  usage: {client.usage()}")
    print(f"  batches: {', '.join(batches) or '(none)'}")


def print_sample(samples: dict[str, list[dict]], n_pool: int, n_articles: int) -> None:
    print(f"pool: {n_pool} passages in {n_articles} articles and annexes")
    for split, rows in samples.items():
        acts = collections.Counter(r["regulation"] for r in rows)
        types = collections.Counter(r["intended_type"] for r in rows)
        print(f"{split}: {len(rows)} passages from {len({r['article_key'] for r in rows})} articles | "
              + ", ".join(f"{a} {acts[a]}" for a in ACTS) + " | " + ", ".join(f"{t} {types[t]}" for t in TYPES))
        cells = collections.Counter((r["regulation"], r["intended_type"]) for r in rows)
        print("  act x type: " + "; ".join(f"{a} " + "/".join(str(cells[(a, t)]) for t in TYPES) for a in ACTS))
        print(f"  with a figure: {sum(r['has_figure'] for r in rows)} "
              f"(all {types['number_deadline_amount']} number_deadline_amount passages among them)")
    keys = [{r["article_key"] for r in rows} for rows in samples.values()]
    print(f"articles in two splits: {sum(len(a & b) for i, a in enumerate(keys) for b in keys[i + 1:])}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("command", choices=("sample", "draft"))
    ap.add_argument("--split", choices=SPLITS)
    args = ap.parse_args()
    if args.command == "draft" and not args.split:
        ap.error("draft needs --split")
    try:
        chunks = read(CHUNKS)
        questions = [q for s in SPLITS for q in read(V3 / f"{s}.jsonl")]
        if args.command == "sample":
            samples = sample(chunks, questions)
            REVIEW.mkdir(parents=True, exist_ok=True)
            for split, rows in samples.items():
                (REVIEW / f"{split}_new_sample.jsonl").write_text(
                    "".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
            passages = pool(chunks, existing_units(questions))
            print(f"existing questions: {len(questions)}, units excluded: {len(existing_units(questions))}")
            print_sample(samples, len(passages), len({c["article_key"] for c in passages}))
            code = 0
        else:
            code = draft(args.split, chunks, questions, REVIEW)
    except SystemExit:
        raise
    except Exception as e:   # its message could quote a validation or final question
        if args.split == "dev":
            raise
        tb = e.__traceback__
        while tb.tb_next:
            tb = tb.tb_next
        raise SystemExit(f"{type(e).__name__} in {tb.tb_frame.f_code.co_name}, line {tb.tb_lineno}") from None
    raise SystemExit(code)


if __name__ == "__main__":
    main()
