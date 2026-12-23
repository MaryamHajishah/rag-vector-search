"""Sampling and draft filters of eval/gold/new_questions.py on hand-made chunks and drafts (no model call)."""
import importlib.util
import json
import random
from pathlib import Path

import numpy as np
import pytest

SPEC = importlib.util.spec_from_file_location("new_questions", Path(__file__).parents[1] / "eval" / "gold" / "new_questions.py")
N = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(N)

FILLER = " ".join(["the provider shall keep the documentation available for the competent authority"] * 5)   # 55 words


def chunk(cid: str, text: str = FILLER, unit_type: str = "article") -> dict:
    act, kind, number = cid.split(":")[:3]
    return {"chunk_id": cid, "regulation": act, "unit_type": unit_type, "article_key": f"{act}:{kind}:{number}",
            "title": "Title", "text": f"{act} Article {number} Title, paragraph 1: {text}"}


def corpus() -> list[dict]:
    """Per act 30 articles of 3 paragraphs; the first paragraph of every article has a figure."""
    out = []
    for act in ("AIA", "GDPR", "MDR"):
        for a in range(1, 31):
            out += [chunk(f"{act}:art:{a}:1", FILLER + f" within {a + 2} months")]
            out += [chunk(f"{act}:art:{a}:{p}") for p in (2, 3)]
    return out


ACTS = {"dev": {"AIA": 2, "GDPR": 2, "MDR": 2}, "validation": {"AIA": 2, "GDPR": 2, "MDR": 2}}
TYPES = {s: {"direct_fact": 1, "who_must_do_what": 1, "condition_or_exception": 1, "number_deadline_amount": 1} for s in ACTS}


@pytest.mark.parametrize("text", ["within 72 hours", "EUR 35 000 000", "7 % of turnover", "three months", "4 per cent",
                                  "15 working days", "1,5 years"])
def test_figures(text):
    assert N.has_figure(text)


@pytest.mark.parametrize("text", ["Article 6(2) applies", "listed in Annex III", "Regulation (EU) 2016/679", "point (a)",
                                  "the 25 Member States"])
def test_not_figures(text):
    assert not N.has_figure(text)


def test_pool_has_no_recitals_short_chunks_or_used_units():
    chunks = [chunk("AIA:art:1:1"), chunk("AIA:art:1:2"), chunk("AIA:rct:3", unit_type="recital"),
              chunk("AIA:anx:III:p1", unit_type="annex"), chunk("AIA:art:2:1", "too short to answer anything")]
    used = [{"gold_units": ["AIA:art:1:2"], "acceptable_units": [{"unit": "AIA:rct:9", "instead_of": "AIA:art:1:2"}]}]
    assert N.existing_units(used) == {"AIA:art:1:2", "AIA:rct:9"}
    assert [c["chunk_id"] for c in N.pool(chunks, N.existing_units(used))] == ["AIA:art:1:1", "AIA:anx:III:p1"]


def test_apportion_by_largest_remainder():
    assert N.apportion(41, {"a": 11, "b": 6, "c": 2, "d": 8}) == {"a": 17, "b": 9, "c": 3, "d": 12}
    assert N.apportion(3, {"a": 1, "b": 1, "c": 1, "d": 1}) == {"a": 1, "b": 1, "c": 1, "d": 0}   # ties: earlier key


def test_needed_is_oversampled_and_rounded_up():
    assert N.needed(N.ACT_TARGETS) == {"dev": {"AIA": 14, "GDPR": 12, "MDR": 15},
                                      "validation": {"AIA": 12, "GDPR": 2, "MDR": 6},
                                      "final": {"AIA": 45, "GDPR": 33, "MDR": 35}}


def test_each_article_goes_to_one_split():
    split_of = N.assign_articles(corpus(), N.needed(ACTS), random.Random(1))
    assert set(split_of) == {c["article_key"] for c in corpus()} and set(split_of.values()) <= set(ACTS)
    samples = N.sample(corpus(), [], ACTS, TYPES, seed=1)
    keys = [{r["article_key"] for r in rows} for rows in samples.values()]
    assert not keys[0] & keys[1]
    assert all(split_of[r["article_key"]] == s for s, rows in samples.items() for r in rows)


def test_sample_counts_types_figures_and_seed():
    samples = N.sample(corpus(), [], ACTS, TYPES, seed=1)
    for split, rows in samples.items():
        assert [r["draw"] for r in rows] == list(range(1, 10))   # 3 per act
        assert {a: sum(r["regulation"] == a for r in rows) for a in ("AIA", "GDPR", "MDR")} == {"AIA": 3, "GDPR": 3, "MDR": 3}
        assert len({r["chunk_id"] for r in rows}) == 9   # without replacement
        numbers = [r for r in rows if r["intended_type"] == "number_deadline_amount"]   # 9 slots over 4 types: 3, 2, 2, 2
        assert len(numbers) == 2 and all(r["has_figure"] and r["chunk_id"].endswith(":1") for r in numbers)
    assert N.sample(corpus(), [], ACTS, TYPES, seed=1) == samples
    assert N.sample(corpus(), [], ACTS, TYPES, seed=2) != samples


def test_an_act_short_of_figures_passes_its_number_slots_on():
    chunks = [c for c in corpus() if c["regulation"] != "GDPR" or not c["chunk_id"].endswith(":1")]   # GDPR: no figure
    rows = N.draw_split("dev", chunks, {"AIA": 3, "GDPR": 3, "MDR": 3}, TYPES["dev"], random.Random(1))
    numbers = [r for r in rows if r["intended_type"] == "number_deadline_amount"]   # 2 of 9 slots
    assert len(numbers) == 2 and all(r["regulation"] != "GDPR" and r["has_figure"] for r in numbers)
    assert sum(r["regulation"] == "GDPR" for r in rows) == 3   # the act totals stay


def test_too_small_a_pool_stops():
    with pytest.raises(SystemExit, match="MDR"):
        N.draw_split("dev", corpus()[:6], {"AIA": 1, "MDR": 1}, TYPES["dev"], random.Random(1))


def test_prompt_fills_every_field_and_keeps_braces():
    system, template, sha = N.prompt()
    user = N.user_prompt(template, chunk("GDPR:art:33:1", "notify within 72 hours {not a field}"), "number_deadline_amount")
    assert "{" not in user.replace("{not a field}", "") and "GDPR Article" not in user
    assert "notify within 72 hours {not a field}" in user and "for a number, a date, a period or an amount" in user
    assert "JSON" in system and len(sha) == 64


DRAFT = {"question": "How soon must a company tell the regulator about a data leak?", "answer": "Within 72 hours.",
         "type": "number_deadline_amount"}
PASSAGE = "the controller shall without undue delay and, where feasible, not later than 72 hours after having become aware of it"


def test_parse_strips_thinking_and_needs_three_fields():
    assert N.parse("<think>hmm</think>\n" + json.dumps(DRAFT)) == DRAFT
    assert N.parse("not json") is None
    assert N.parse(json.dumps({"question": "Why?", "answer": ""})) is None


@pytest.mark.parametrize("question, failed", [
    (DRAFT["question"], []),
    ("How soon must a company tell the regulator.", ["form"]),
    ("How soon?", ["form"]),
    (" ".join(["word"] * 41) + "?", ["form"]),
    ("What does Article 33(1) of the GDPR require after a data leak?", ["numbers"]),
    ("Which systems are listed in Annex III of the AI Act?", ["numbers"]),
    ("What must the Commission weigh for the condition in point (b) of the first paragraph?", ["numbers"]),
    ("Must the controller act without undue delay and, where feasible, report a leak?", ["copy"]),
])
def test_static_filters(question, failed):
    assert N.static_filters(DRAFT | {"question": question}, PASSAGE) == failed
    assert N.static_filters(None, PASSAGE) == ["json"]


def test_copy_ignores_case_and_punctuation():
    assert N.copied_run("WITHOUT undue-delay, and where feasible?", PASSAGE) == "without undue delay and where"
    assert N.copied_run("Without undue delay and if feasible?", PASSAGE) is None


def fake_embed(texts):
    """Same first word, same vector: enough to test the threshold without the model."""
    vectors = {"alpha": [1.0, 0.0], "beta": [0.0, 1.0], "gamma": [0.6, 0.8]}
    return np.array([vectors[t.split()[0]] for t in texts], dtype=np.float32)


def test_duplicates_of_known_questions_and_earlier_drafts():
    rows = [{"parsed": {"question": q}, "filters_failed": f} for q, f in
            [("alpha again", []), ("beta one", []), ("beta two", []), ("gamma", ["copy"]), ("gamma", [])]]
    N.mark_duplicates(rows, ["alpha known"], embed=fake_embed)
    assert [r["filters_failed"] for r in rows] == [["duplicate"], [], ["duplicate"], ["copy"], []]
    assert rows[4]["max_cosine"] == 0.8 and "max_cosine" not in rows[3]


# ---------- apply ----------

UNITS = [chunk("AIA:art:9:1", "the provider shall test the system"), chunk("AIA:art:9:2"), chunk("AIA:rct:65", unit_type="recital"),
         chunk("GDPR:art:33:1", "notify the breach within 72 hours"), chunk("MDR:art:10:1")]


def block(bid: str, gold: list[str] | None = None, action: str = "keep", by: str = N.MODEL, **change) -> dict:
    gold = ["AIA:art:9:1"] if gold is None else gold
    out = {"id": bid, "question": f"What must the provider do ({bid})?", "drafted_by": by,
           "review": {"action": action, "reason": "" if action == "keep" else "a reason"}, "type": "who_must_do_what",
           "gold_units": gold, "acceptable_units": [], "key_facts": [{"fact": "It tests.", "unit": u} for u in gold],
           "reference_answer": "It tests the system.", "no_fixed_value": False, "answerable": True}
    return out | change


def refusal(bid: str, act: str = "GDPR") -> dict:
    return {"id": bid, "question": f"What does the NIS2 Directive say ({bid})?", "drafted_by": "claude",
            "review": {"action": "keep", "reason": "written by Claude"}, "type": "unanswerable_act_not_indexed",
            "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED",
            "no_fixed_value": False, "answerable": False, "regulations": [act], "unanswerable_reason": "NIS2 is not indexed.",
            "grep_check": [{"pattern": "breach", "hits": 7}]}


def passing(bid: str, question: str | None = None) -> dict:
    return {"draft_id": bid, "result": "pass", "parsed": {"question": question or f"What must the provider do ({bid})?"}}


def test_new_ids_are_those_apply_gives():
    assert all(N.new_id_of(i, "dev") for i in ("d01", "d45")) and not N.new_id_of("d46", "dev")
    assert N.new_id_of("f31", "final") and N.new_id_of("f170", "final")
    assert not any(N.new_id_of(i, "final") for i in ("f01", "f30", "f171", "q31"))
    assert not N.new_id_of("q01", "dev") and N.new_id_of("v30", "validation")


def test_to_question_takes_acts_from_gold_and_recounts_searches():
    by_id = {c["chunk_id"]: c for c in UNITS}
    q = N.to_question(block("dev-n001", ["GDPR:art:33:1", "AIA:art:9:1"], type="cross_regulation",
                            acceptable_units=[{"unit": "AIA:rct:65", "instead_of": "AIA:art:9:1"}]), "d01", "dev", by_id)
    assert q["regulations"] == ["AIA", "GDPR"] and q["id"] == "d01" and q["split"] == "dev"
    assert q["source"] == {"drafted_by": N.MODEL, "verified_by": "claude", "date": "2026-12-19"}
    assert q["annotations"]["primary"]["units"] == ["GDPR:art:33:1", "AIA:art:9:1", "AIA:rct:65"]
    assert N.problems(q, set(by_id)) == []
    r = N.to_question(refusal("final-c01"), "f31", "final", by_id)
    assert r["grep_check"] == [{"pattern": "breach", "hits": 1}] and r["regulations"] == ["GDPR"]
    assert r["source"]["drafted_by"] == "claude" and N.problems(r, set(by_id)) == []


@pytest.mark.parametrize("b, drafts, wrong", [
    (block("n1"), {"n1": passing("n1")}, 0),
    (block("n1", action="edit"), {"n1": passing("n1", "Another wording?")}, 0),
    (block("n1"), {"n1": passing("n1", "Another wording?")}, 1),           # kept, but reworded
    (block("n1", action="edit"), {"n1": passing("n1")}, 1),                # edited, but the same words
    (block("n1"), {"n1": passing("n1") | {"result": "copy"}}, 1),          # failed a filter
    (block("n1", action="reject") | {"review": {"action": "reject", "reason": " "}}, {}, 1),
    (block("n1", action="maybe"), {}, 1),
    (block("n1", by="someone"), {}, 1),
    (block("n1", split="dev"), {"n1": passing("n1")}, 1),                  # not the annotator's field
    (refusal("c1"), {}, 0)])
def test_block_problems(b, drafts, wrong):
    assert len(N.block_problems(b, drafts)) == wrong


def tiny_targets(monkeypatch):
    """One split of 4 questions: 2 who_must_do_what (AIA 1, GDPR 1), 1 cross-regulation, 1 unanswerable; tolerance 0,
    no pair minimum and no nearest-act share (each test sets the one it checks)."""
    monkeypatch.setattr(N, "SPLIT_TYPES", {"dev": {"who_must_do_what": 2, "cross_regulation": 1,
                                                   "unanswerable_act_not_indexed": 1}})
    monkeypatch.setattr(N, "SPLIT_ACTS", {"dev": {"AIA": 1, "GDPR": 1, "MDR": 0}})
    monkeypatch.setattr(N, "TOLERANCE", {"dev": 0})
    monkeypatch.setattr(N, "PAIR_MINIMUM", {"dev": 0})
    monkeypatch.setattr(N, "NEAREST_SHARE", 0.0)


def split_of(*qs: dict) -> list[dict]:
    by_id = {c["chunk_id"]: c for c in UNITS}
    return [N.to_question(b, f"d{n:02d}", "dev", by_id) for n, b in enumerate(qs, 1)]


def test_strata_checks_totals_cells_pairs_and_nearest_acts(monkeypatch):
    tiny_targets(monkeypatch)
    good = split_of(block("a"), block("b", ["GDPR:art:33:1"]), block("c", ["AIA:art:9:1", "GDPR:art:33:1"],
                    type="cross_regulation"), refusal("r"))
    assert not [x for x in N.strata("dev", good) if x.startswith("FAIL")]
    bad = split_of(block("a"), block("b"), block("c", ["AIA:art:9:1", "MDR:art:10:1"], type="cross_regulation"), refusal("r"))
    failed = [x for x in N.strata("dev", bad) if x.startswith("FAIL")]
    assert len(failed) == 2   # AIA 2 and GDPR 0 single-act questions
    monkeypatch.setattr(N, "PAIR_MINIMUM", {"dev": 1})
    assert sum(x.startswith("FAIL cross-regulation") for x in N.strata("dev", good)) == 2   # AIA-MDR and GDPR-MDR
    monkeypatch.setattr(N, "PAIR_MINIMUM", {"dev": 0})
    monkeypatch.setattr(N, "NEAREST_SHARE", 0.5)
    assert sum(x.startswith("FAIL nearest act") for x in N.strata("dev", good)) == 2   # AIA and MDR are nearest for none


def test_near_duplicates_reports_pairs_above_the_cosine_and_the_highest():
    vectors = np.array([[1.0, 0.0], [0.99, 0.141], [0.0, 1.0]], dtype=np.float32)
    pairs = N.near_duplicates([{"id": "d01", "question": "a"}, {"id": "d02", "question": "b"}, {"id": "q01", "question": "c"}],
                              embed=lambda texts: vectors)
    assert [(a, b) for a, b, _ in pairs[:-1]] == [("d01", "d02")] and pairs[-1][2] == pytest.approx(0.99, abs=1e-3)


def test_reason_groups():
    assert N.reason_group("third draft from MDR Article 96 in dev") == "third draft from the same article"
    assert N.reason_group("Ambiguous: which decisions?") == "ambiguous or garbled"
    assert N.reason_group("something new") == "other"


def reviewed(tmp_path: Path, monkeypatch, extra: dict | None = None) -> tuple[Path, Path]:
    """A review folder for the tiny split: two draft batches and Claude's file; an older question in v3."""
    tiny_targets(monkeypatch)
    monkeypatch.setattr(N, "SPLITS", ("dev",))
    monkeypatch.setattr(N, "OLD_COUNTS", {"dev": 1})
    monkeypatch.setattr(N, "NEW_IDS", {"dev": ("d", 1, 3)})
    review, out = tmp_path / "review", tmp_path / "v3"
    review.mkdir()
    out.mkdir()
    old = split_of(block("old", ["GDPR:art:33:1"]))[0] | {"id": "q01"}
    (out / "dev.jsonl").write_text(json.dumps(old) + "\n")
    drafts = [passing("dev-n001"), {"draft_id": "dev-n002", "result": "copy"}, passing("dev-n003"), passing("dev-n004")]
    (review / "dev_new_drafts.jsonl").write_text("".join(json.dumps(d) + "\n" for d in drafts))
    files = {"dev_new_batch_01": [block("dev-n001"), block("dev-n003", action="unused")],
             "dev_new_batch_02": [block("dev-n004", action="reject")],
             "dev_new_claude": [block("dev-c01", ["AIA:art:9:1", "GDPR:art:33:1"], by="claude", type="cross_regulation"),
                                refusal("dev-c02")]} | (extra or {})
    for name, rows in files.items():
        (review / f"{name}.answers.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
    return review, out


def test_apply_appends_used_blocks_in_file_order_and_can_run_again(tmp_path, monkeypatch, capsys):
    review, out = reviewed(tmp_path, monkeypatch)
    no_dup = lambda texts: np.eye(len(texts), dtype=np.float32)
    assert N.apply(UNITS, review, out, embed=no_dup) == 0
    qs = N.read(out / "dev.jsonl")
    assert [q["id"] for q in qs] == ["q01", "d01", "d02", "d03"]
    assert [q["source"]["drafted_by"] for q in qs[1:]] == [N.MODEL, "claude", "claude"]
    assert N.read(review / "dev_new_ids.jsonl") == [{"id": "d01", "block": "dev-n001"}, {"id": "d02", "block": "dev-c01"},
                                                     {"id": "d03", "block": "dev-c02"}]
    manifest = json.loads((out / "MANIFEST.json").read_text())
    assert manifest["dataset"] == "v3.0-draft.3" and manifest["files"]["dev.jsonl"]["questions"] == 4
    first = (out / "dev.jsonl").read_bytes()
    assert N.apply(UNITS, review, out, embed=no_dup) == 0 and (out / "dev.jsonl").read_bytes() == first
    assert "rejected by reason: other 1" in capsys.readouterr().out


def test_apply_writes_nothing_when_a_check_fails(tmp_path, monkeypatch):
    extra = {"dev_new_batch_02": [block("dev-n004", action="keep")]}   # one question too many for the split
    review, out = reviewed(tmp_path, monkeypatch, extra)
    before = (out / "dev.jsonl").read_bytes()
    assert N.apply(UNITS, review, out, embed=lambda texts: np.eye(len(texts), dtype=np.float32)) > 0
    assert (out / "dev.jsonl").read_bytes() == before and not (out / "MANIFEST.json").exists()
    (tmp_path / "b").mkdir()
    review, out = reviewed(tmp_path / "b", monkeypatch)   # every question has the same vector: duplicates
    assert N.apply(UNITS, review, out, embed=lambda texts: np.ones((len(texts), 2), dtype=np.float32) / 2 ** 0.5) > 0
