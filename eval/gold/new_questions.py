"""New questions drafted by a model of another family from sampled passages (docs/EVAL.md sections 3 and 6, record 0023).

    python eval/gold/new_questions.py sample               # the seeded passage sample, one file per split
    python eval/gold/new_questions.py draft --split dev    # one draft per sampled passage, the filters, review batches
    python eval/gold/new_questions.py apply                # the reviewed questions into eval/gold/v3/ (v3.0-draft.3)

sample writes eval/gold/review/<split>_new_sample.jsonl. The pool is every article paragraph or annex section of the
legal_unit chunks (no recitals) with at least MIN_WORDS words that is not a gold or acceptable unit of an existing
question. Each article (or annex) goes to one split at random, so no article has new drafts in two splits. Per split
and act, passages are drawn without replacement to OVERSAMPLE times the targets; `number_deadline_amount` passages
come only from chunks with a figure. The draw order is the order in which accepted drafts are used.

draft sends each sampled passage of one split to the drafting model through rvs.llm (cache, spacing, clean pauses),
runs the filters on the reply and writes <split>_new_drafts.jsonl (every draft with its filter result) and
<split>_new_batch_NN.md (the passing drafts with their passage, its neighbours and an empty answer block). The annotator
writes the answers to <split>_new_batch_NN.answers.jsonl (docs/ANNOTATION.md part 1).

apply takes the blocks whose review.action is keep or edit from <split>_new*.answers.jsonl (draft batches, then
<split>_new_claude.answers.jsonl), gives them ids in file order (dev d01-d45, validation v01-v30, final f31-f170),
counts every grep_check again, validates each question with rvs.eval.schema, checks the strata of docs/EVAL.md section 3
and the bge-base cosine between all questions, and appends them to the older questions of eval/gold/v3/ with a new
MANIFEST.json. Nothing is written when anything fails. <split>_new_ids.jsonl maps each new id to its review block.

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
import sys
from pathlib import Path

from rvs.eval.schema import ACTS, CHUNKS, SPLITS, load_questions, problems
from rvs.llm import client

sys.path.insert(0, str(Path(__file__).parent))  # migrate.py is a sibling script, not a package
from migrate import grep_check  # noqa: E402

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


# ---------- apply ----------

DATASET = "v3.0-draft.3"
OLD_COUNTS = {"dev": 65, "validation": 50, "final": 30}      # dataset v3.0-draft.2, the questions before these
NEW_IDS = {"dev": ("d", 1, 45), "validation": ("v", 1, 30), "final": ("f", 31, 140)}   # prefix, first number, count
REVIEWED = {"dev": "2026-12-19", "validation": "2026-12-20", "final": "2026-12-21"}    # the day each split was annotated
USED = ("keep", "edit")
ACTIONS = ("keep", "edit", "reject", "unused")
BLOCK_FIELDS = {"id", "question", "drafted_by", "review", "type", "gold_units", "acceptable_units", "key_facts",
                "reference_answer", "no_fixed_value", "answerable"}
UNANSWERABLE_BLOCK_FIELDS = {"regulations", "unanswerable_reason", "grep_check"}
# docs/EVAL.md section 3: every split after these questions, the tolerance per cell, the pair minimum, the nearest-act share
SPLIT_TYPES = {"dev": {"cross_regulation": 15, "no_fixed_value": 5, "number_deadline_amount": 15,
                       "condition_or_exception": 15, "who_must_do_what": 10, "direct_fact": 15,
                       "unanswerable_act_not_indexed": 14, "unanswerable_national_law": 7,
                       "unanswerable_case_or_guidance": 5, "unanswerable_near_miss": 9},
               "validation": {"cross_regulation": 11, "no_fixed_value": 4, "number_deadline_amount": 11,
                              "condition_or_exception": 11, "who_must_do_what": 7, "direct_fact": 11,
                              "unanswerable_act_not_indexed": 10, "unanswerable_national_law": 5,
                              "unanswerable_case_or_guidance": 4, "unanswerable_near_miss": 6},
               "final": {"cross_regulation": 24, "no_fixed_value": 8, "number_deadline_amount": 24,
                         "condition_or_exception": 24, "who_must_do_what": 16, "direct_fact": 24,
                         "unanswerable_act_not_indexed": 20, "unanswerable_national_law": 10,
                         "unanswerable_case_or_guidance": 8, "unanswerable_near_miss": 12}}
SPLIT_ACTS = {"dev": {"AIA": 24, "GDPR": 18, "MDR": 18}, "validation": {"AIA": 18, "GDPR": 13, "MDR": 13},
              "final": {"AIA": 38, "GDPR": 29, "MDR": 29}}
TOLERANCE = {"dev": 2, "validation": 2, "final": 3}
PAIR_MINIMUM = {"dev": 2, "validation": 2, "final": 6}
NEAREST_SHARE = 0.20
# Review reasons are free text and may quote a question, so outside dev only these groups are printed.
REASON_GROUPS = (("third draft from the same article", r"third draft|at most two per article|article rule"),
                 ("not answered by the passage", r"not answered|does not answer|not in the passage|passage does not"),
                 ("ambiguous or garbled", r"ambiguous|garbled|unclear"),
                 ("trivial", r"trivial|answers itself"),
                 ("duplicate", r"duplicate"),
                 ("needs a lawyer's term", r"lawyer|legal term"),
                 ("wrong type, type full", r"wrong type|type is full"))


def reason_group(reason: str) -> str:
    return next((name for name, pattern in REASON_GROUPS if re.search(pattern, reason, re.IGNORECASE)), "other")


def answer_files(split: str, review: Path) -> list[Path]:
    """The answer files of one split in file order: the draft batches, then Claude's questions."""
    return sorted(review.glob(f"{split}_new_batch_*.answers.jsonl")) + [review / f"{split}_new_claude.answers.jsonl"]


def block_problems(block: dict, drafts: dict[str, dict]) -> list[str]:
    """What is wrong with one answer block before it is merged. The texts name fields, never the question."""
    allowed = BLOCK_FIELDS | (set() if block.get("answerable") else UNANSWERABLE_BLOCK_FIELDS)
    out = [f"unknown field {f}" for f in sorted(set(block) - allowed)]
    review = block.get("review")
    if not (isinstance(review, dict) and review.get("action") in ACTIONS and isinstance(review.get("reason"), str)
            and (review["action"] == "keep" or review["reason"].strip())):
        out.append(f"review needs an action of {ACTIONS}, and a reason unless it is keep")
    elif review["action"] in USED and block.get("drafted_by") == MODEL:
        draft = drafts.get(block["id"])
        if draft is None or draft["result"] != "pass":
            out.append("the block is not a passing draft")
        elif (block["question"] == draft["parsed"]["question"]) != (review["action"] == "keep"):
            out.append("a kept draft has another wording, or an edited one the same")
    if block.get("drafted_by") not in (MODEL, "claude"):
        out.append("drafted_by is neither the drafting model nor claude")
    return out


def to_question(block: dict, new_id: str, split: str, chunks: dict[str, dict]) -> dict:
    """The v3 question of one used block. The acts of an answerable question are those of its gold units; the searches of
    an unanswerable one are counted again on the corpus. `units` of the annotation holds gold and acceptable units (as
    in migrate.py)."""
    date = REVIEWED[split]
    q = {"id": new_id, "split": split, "question": block["question"], "answerable": block["answerable"],
         "type": block["type"], "regulations": [a for a in ACTS if any(u.startswith(f"{a}:") for u in block["gold_units"])]
         if block["answerable"] else block.get("regulations", []),
         "gold_units": block["gold_units"], "acceptable_units": block["acceptable_units"], "key_facts": block["key_facts"],
         "reference_answer": block["reference_answer"], "no_fixed_value": block["no_fixed_value"],
         "source": {"drafted_by": block["drafted_by"], "verified_by": "claude", "date": date}}
    if not block["answerable"]:
        q |= {"unanswerable_reason": block.get("unanswerable_reason", ""),
              "grep_check": grep_check([g["pattern"] for g in block.get("grep_check", [])], chunks)}
    units = block["gold_units"] + [u["unit"] for u in block["acceptable_units"]]
    return q | {"annotations": {"primary": {"by": "claude", "date": date, "answerable": block["answerable"], "units": units}}}


def strata(split: str, qs: list[dict]) -> list[str]:
    """The checks of docs/EVAL.md section 3 on a whole split, as printable lines; failures start with 'FAIL'."""
    tol, lines = TOLERANCE[split], []

    def line(ok: bool, text: str) -> None:
        lines.append(("ok   " if ok else "FAIL ") + text)
    total = sum(SPLIT_TYPES[split].values())
    line(len(qs) == total, f"split total {len(qs)}, fixed at {total}")
    types = collections.Counter(q["type"] for q in qs)
    for t, want in SPLIT_TYPES[split].items():
        line(abs(types[t] - want) <= tol, f"type {t}: {types[t]}, target {want} +-{tol}")
    single = [q for q in qs if q["answerable"] and len(q["regulations"]) == 1]
    acts = collections.Counter(q["regulations"][0] for q in single)
    for a, want in SPLIT_ACTS[split].items():
        line(abs(acts[a] - want) <= tol, f"single-act answerable {a}: {acts[a]}, target {want} +-{tol}")
    cross = [set(q["regulations"]) for q in qs if q["type"] == "cross_regulation"]
    for i, a in enumerate(ACTS):
        for b in ACTS[i + 1:]:
            n = sum({a, b} <= r for r in cross)
            line(n >= PAIR_MINIMUM[split], f"cross-regulation {a}-{b}: {n}, at least {PAIR_MINIMUM[split]}")
    refusals = [q for q in qs if not q["answerable"]]
    for a in ACTS:
        n = sum(a in q["regulations"] for q in refusals)
        line(n >= NEAREST_SHARE * len(refusals), f"nearest act {a}: {n} of {len(refusals)} unanswerable "
             f"({n / len(refusals):.2f}), at least {NEAREST_SHARE:.2f}")
    return lines


def near_duplicates(questions: list[dict], embed=embedder) -> list[tuple[str, str, float]]:
    """Pairs of questions (any split) with a cosine above DUPLICATE_COSINE, and the highest cosine of all as a last
    pair with empty ids."""
    import numpy as np
    vectors = embed([q["question"] for q in questions])
    sims = vectors @ vectors.T
    np.fill_diagonal(sims, -1.0)
    i, j = np.triu_indices(len(questions), 1)
    pairs = [(questions[a]["id"], questions[b]["id"], float(sims[a, b])) for a, b in zip(i, j) if sims[a, b] > DUPLICATE_COSINE]
    return pairs + [("", "", float(sims.max()))]


def apply(chunks: list[dict], review: Path, out: Path, embed=embedder) -> int:
    """Merge the used blocks into the v3 files, check them and write the files and the manifest. Returns the number of
    problems; nothing is written when there is one. Prints counts, and ids and texts for dev only."""
    if (out / "MANIFEST.json").exists() and json.loads((out / "MANIFEST.json").read_text()).get("status") == "frozen":
        raise SystemExit("eval/gold/v3 is frozen (record 0027); a change is a new dataset version with its own record")
    by_id = {c["chunk_id"]: c for c in chunks}
    bad, merged, notes = 0, {}, []
    for split in SPLITS:
        old = [q for q in read(out / f"{split}.jsonl") if not new_id_of(q["id"], split)]
        drafts = {r["draft_id"]: r for r in read(review / f"{split}_new_drafts.jsonl")}
        blocks = [(path.name, b) for path in answer_files(split, review) for b in read(path)]
        wrong = []
        if len(old) != OLD_COUNTS[split]:
            wrong.append(("-", f"{len(old)} older questions, expected {OLD_COUNTS[split]}"))
        batch_ids = [b["id"] for name, b in blocks if name != f"{split}_new_claude.answers.jsonl"]
        passing = [r["draft_id"] for r in drafts.values() if r["result"] == "pass"]
        if batch_ids != passing:
            wrong.append(("-", f"the batch answers are not one block per passing draft in draw order "
                               f"({len(batch_ids)} blocks, {len(passing)} passing drafts)"))
        if len({b["id"] for _, b in blocks}) != len(blocks):
            wrong.append(("-", "a block id is used twice"))
        for _, b in blocks:
            wrong += [(b.get("id", "?"), t) for t in block_problems(b, drafts)]
        used = [b for _, b in blocks if b.get("review", {}).get("action") in USED]
        prefix, first, count = NEW_IDS[split]
        if len(used) != count:
            wrong.append(("-", f"{len(used)} blocks are kept or edited, expected {count}"))
        new = []
        for n, b in enumerate(used, first):
            q = to_question(b, f"{prefix}{n:02d}", split, by_id)
            new.append((b, q))
            wrong += [(f"{q['id']} ({b['id']})", t) for t in problems(q, set(by_id))]
            if not b["answerable"]:
                noted = [g.get("hits") for g in b.get("grep_check", [])]
                if noted != [g["hits"] for g in q["grep_check"]]:
                    notes.append((split, q["id"], "a grep_check count differs from the recount; the recount is kept"))
        if clash := {q["id"] for _, q in new} & {q["id"] for q in old}:
            wrong.append(("-", f"{len(clash)} new ids are already used"))
        merged[split] = (old, new, blocks, drafts)
        bad += len(wrong)
        report_apply(split, old, new, blocks, drafts, wrong)
    for split, sid, text in notes:
        print(f"note, {split}: " + (f"{sid}: {text}" if split == "dev" else text))
    everything = [q for old, new, _, _ in merged.values() for q in old + [q for _, q in new]]
    pairs = near_duplicates(everything, embed)
    *close, (_, _, highest) = pairs
    dev_ids = {q["id"] for q in merged["dev"][0]} | {q["id"] for _, q in merged["dev"][1]}
    print(f"bge-base cosine over all {len(everything)} questions: highest {highest:.4f}, pairs above {DUPLICATE_COSINE}: "
          f"{len(close)}" + "".join(f"\n  {a} {b} {c:.4f}" for a, b, c in close if {a, b} <= dev_ids))
    bad += len(close)
    for split, (old, new, _, _) in merged.items():
        lines = strata(split, old + [q for _, q in new])
        print(f"{split} strata (docs/EVAL.md section 3):\n  " + "\n  ".join(lines))
        bad += sum(x.startswith("FAIL") for x in lines)
    if bad:
        return bad
    manifest = {"dataset": DATASET, "status": "draft, before second annotation", "date": max(REVIEWED.values()), "files": {}}
    for split, (old, new, _, _) in merged.items():
        qs = old + [q for _, q in new]
        path = out / f"{split}.jsonl"
        path.write_text("".join(json.dumps(q, ensure_ascii=False) + "\n" for q in qs), encoding="utf-8")
        answerable = sum(q["answerable"] for q in qs)
        manifest["files"][path.name] = {"sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "questions": len(qs),
                                        "answerable": answerable, "unanswerable": len(qs) - answerable}
        (review / f"{split}_new_ids.jsonl").write_text(
            "".join(json.dumps({"id": q["id"], "block": b["id"]}) + "\n" for b, q in new), encoding="utf-8")
        try:   # final_exam only lets the loader read the sealed file back; nothing is scored
            load_questions(path, final_exam=split == "final", chunk_ids=set(by_id), schema="v3")
            print(f"{path.name}: {len(qs)} questions loaded without a problem")
        except SystemExit as e:   # the message has ids
            bad += 1
            print(f"{path.name}: refused by the loader" + (f": {e}" if split == "dev" else ""))
    (out / "MANIFEST.json").write_text(json.dumps(manifest, indent=1) + "\n", encoding="utf-8")
    return bad


def new_id_of(qid: str, split: str) -> bool:
    """True for an id that apply gives to a new question of this split (so a second apply replaces them)."""
    prefix, first, count = NEW_IDS[split]
    return bool(re.fullmatch(rf"{prefix}\d\d+", qid)) and first <= int(qid[1:]) < first + count


def report_apply(split: str, old: list[dict], new: list[tuple[dict, dict]], blocks: list[tuple[str, dict]],
                 drafts: dict[str, dict], wrong: list[tuple[str, str]]) -> None:
    """Counts per split; ids and texts for dev only."""
    qs = [q for _, q in new]
    filters = collections.Counter(r["result"] for r in drafts.values())
    actions = collections.Counter((b["drafted_by"] == MODEL, b["review"]["action"]) for _, b in blocks if "review" in b)
    print(f"{split}: {len(old)} older + {len(qs)} new = {len(old) + len(qs)} questions"
          + (f" ({qs[0]['id']}-{qs[-1]['id']})" if qs else ""))
    print(f"  drafts: {len(drafts)}, filters: " + ", ".join(f"{k} {v}" for k, v in sorted(filters.items())))
    print("  review of passing drafts: " + ", ".join(f"{a} {actions[(True, a)]}" for a in ACTIONS)
          + f"; Claude's questions: keep {actions[(False, 'keep')]}, other {sum(v for (m, a), v in actions.items() if not m and a != 'keep')}")
    rejected = [b["review"]["reason"] for _, b in blocks if b.get("review", {}).get("action") == "reject"]
    groups = collections.Counter(reason_group(r) for r in rejected)
    print("  rejected by reason: " + (", ".join(f"{k} {v}" for k, v in groups.most_common()) or "none"))
    if split == "dev":
        print("".join(f"    {b['id']}: {b['review']['reason']}\n" for _, b in blocks
                      if b.get("review", {}).get("action") == "reject"), end="")
    print("  new by author: " + ", ".join(f"{k} {v}" for k, v in sorted(collections.Counter(q["source"]["drafted_by"] for q in qs).items())))
    print("  new by type: " + ", ".join(f"{t} {n}" for t, n in sorted(collections.Counter(q["type"] for q in qs).items())))
    print("  new by act: " + ", ".join(f"{'-'.join(k)} {n}" for k, n in sorted(collections.Counter(
        tuple(q["regulations"]) for q in qs).items())))
    # the texts name fields and unit ids, never the question, so outside dev they are printed without ids
    kinds = [f"{i}: {t}" for i, t in wrong] if split == "dev" else [
        f"{n} x {t}" for t, n in collections.Counter(t for _, t in wrong).most_common()]
    print(f"  problems: {len(wrong)}" + "".join(f"\n    {k}" for k in kinds))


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
    ap.add_argument("command", choices=("sample", "draft", "apply"))
    ap.add_argument("--split", choices=SPLITS)
    args = ap.parse_args()
    if args.command == "draft" and not args.split:
        ap.error("draft needs --split")
    try:
        chunks = read(CHUNKS)
        # the older questions only: after apply, the new ones would change the pool and so the seeded sample
        questions = [q for s in SPLITS for q in read(V3 / f"{s}.jsonl") if not new_id_of(q["id"], s)]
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
        elif args.command == "apply":
            bad = apply(chunks, REVIEW, V3)
            print(f"{bad} problems: nothing written" if bad else f"ok: the three v3 files and MANIFEST.json ({DATASET}) are written")
            code = 1 if bad else 0
        else:
            code = draft(args.split, chunks, questions, REVIEW)
    except SystemExit:
        raise
    except Exception as e:   # its message could quote a validation or final question
        if args.split == "dev" and args.command == "draft":
            raise
        tb = e.__traceback__
        while tb.tb_next:
            tb = tb.tb_next
        raise SystemExit(f"{type(e).__name__} in {tb.tb_frame.f_code.co_name}, line {tb.tb_lineno}") from None
    raise SystemExit(code)


if __name__ == "__main__":
    main()
