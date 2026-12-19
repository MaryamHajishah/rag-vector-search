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
