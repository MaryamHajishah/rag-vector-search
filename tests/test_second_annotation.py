"""eval/gold/second_annotation.py on hand-made questions, passages and replies (no model call, no store)."""
import hashlib
import importlib.util
import json
from pathlib import Path

import pytest
import stats

from rvs.llm import client, providers

SPEC = importlib.util.spec_from_file_location("second_annotation",
                                              Path(__file__).parents[1] / "eval" / "gold" / "second_annotation.py")
S = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(S)

RANKED = [f"AIA:art:{n}" for n in range(1, 41)]
TEXTS = {u: f"text of {u}" for u in RANKED + ["GDPR:art:5", "GDPR:rct:9"]}


def question(qid: str = "q1", gold=("GDPR:art:5",), acceptable=(("GDPR:rct:9", "GDPR:art:5"),), qtype: str = "direct_fact") -> dict:
    units = list(gold) + [u for u, _ in acceptable]
    return {"id": qid, "question": f"What about {qid}?", "answerable": bool(gold), "type": qtype, "gold_units": list(gold),
            "acceptable_units": [{"unit": u, "instead_of": g} for u, g in acceptable],
            "key_facts": [{"fact": "A fact.", "unit": u} for u in gold], "reference_answer": "A fact.",
            "unanswerable_reason": "Another act.",
            "annotations": {"primary": {"by": "claude", "date": "2026-12-21", "answerable": bool(gold), "units": units}}}


def unanswerable(qid: str, qtype: str = "unanswerable_near_miss") -> dict:
    return question(qid, (), (), qtype)


def reply(true=(), answerable: bool = True, names=None) -> str:
    names = names or [f"P{n}" for n in range(1, 15)]
    return json.dumps({"reason": "Because.", "passages": [{"id": n, "states_answer": n in true} for n in names],
                       "answerable": answerable})


@pytest.fixture
def cohere(monkeypatch):
    """Answers the requests with the texts put in the returned list; the last one repeats."""
    texts = []

    def send(model, system, user, params):
        text = texts.pop(0) if len(texts) > 1 else texts[0]
        if isinstance(text, Exception):
            raise text
        return {"text": text, "tokens_in": 100, "tokens_out": 10, "stop_reason": "complete"}
    monkeypatch.setitem(providers.SEND, "cohere", send)
    monkeypatch.setattr(client, "MIN_INTERVAL_S", {"cohere command-a-03-2025": 0})
    monkeypatch.setattr(client, "RETRY_WAITS_S", ())
    monkeypatch.setattr(client, "_cache_on", True)
    return texts


@pytest.fixture
def gold(monkeypatch, tmp_path):
    """Three small splits with a manifest, and an empty review folder."""
    v3, review = tmp_path / "v3", tmp_path / "review"
    v3.mkdir()
    review.mkdir()
    monkeypatch.setattr(S, "V3", v3)
    monkeypatch.setattr(S, "REVIEW", review)
    splits = {"dev": [question("d1"), question("d2"), unanswerable("d3")], "validation": [question("SECRET-v"), unanswerable("v2")],
              "final": [question("SECRET-f"), unanswerable("f2")]}
    files = {}
    for split, qs in splits.items():
        text = "".join(json.dumps(q) + "\n" for q in qs)
        (v3 / f"{split}.jsonl").write_text(text)
        files[f"{split}.jsonl"] = {"sha256": hashlib.sha256(text.encode()).hexdigest()}
    (v3 / "MANIFEST.json").write_text(json.dumps({"dataset": "test", "files": files}))
    return review


# ---------- candidates ----------

def test_candidates_hold_every_gold_and_acceptable_unit_and_the_best_ranked_ones():
    shown = S.pick(question(), RANKED)
    assert len(shown) == len(set(shown)) == 14
    assert set(shown) == {"GDPR:art:5", "GDPR:rct:9", *RANKED[:12]}
    assert S.pick(question(), RANKED) == shown                        # the same order on a rerun
    assert shown != ["GDPR:art:5", "GDPR:rct:9", *RANKED[:12]]        # shuffled
    assert set(S.pick(unanswerable("q2"), RANKED)) == set(RANKED[:14])


def test_the_order_depends_on_the_question():
    assert S.pick(unanswerable("q1"), RANKED) != S.pick(unanswerable("q2"), RANKED)


def test_a_unit_that_is_ranked_or_replaces_two_gold_units_is_shown_once():
    q = question(gold=("AIA:art:3", "GDPR:art:5"), acceptable=(("GDPR:rct:9", "AIA:art:3"), ("GDPR:rct:9", "GDPR:art:5")))
    shown = S.pick(q, RANKED)
    assert len(shown) == len(set(shown)) == 14
    assert set(shown) == {"AIA:art:3", "GDPR:art:5", "GDPR:rct:9", *(u for u in RANKED[:12] if u != "AIA:art:3")}


def test_too_few_or_too_many_units_stop():
    with pytest.raises(SystemExit):
        S.pick(question(), RANKED[:5])
    with pytest.raises(SystemExit):
        S.pick(question(gold=RANKED[:15], acceptable=()), RANKED)


def test_candidate_files_repeat_and_are_kept_once_the_annotation_began(gold, capsys):
    S.candidates(set(TEXTS), lambda q: RANKED)
    first = {s: (gold / f"{s}_candidates.jsonl").read_bytes() for s in S.SPLITS}
    S.candidates(set(TEXTS), lambda q: RANKED)
    assert first == {s: (gold / f"{s}_candidates.jsonl").read_bytes() for s in S.SPLITS}
    out = capsys.readouterr().out
    assert "SECRET" not in out and "in the plain top 14: 0 of 2 answerable" in out
    (gold / "dev_second.jsonl").write_text("")
    with pytest.raises(SystemExit, match="old file is kept"):
        S.candidates(set(TEXTS), lambda q: RANKED[::-1])
    assert first["dev"] == (gold / "dev_candidates.jsonl").read_bytes()


# ---------- replies ----------

SHOWN = RANKED[:14]


def test_marks_go_back_to_the_unit_ids_whatever_the_order_of_the_reply():
    names = [f"P{n}" for n in range(14, 0, -1)]
    parsed = S.parse(reply({"P2", "P14"}, names=names), SHOWN)
    assert [u for u, yes in parsed["labels"].items() if yes] == ["AIA:art:2", "AIA:art:14"]
    assert list(parsed["labels"]) == SHOWN and parsed["answerable"] is True


@pytest.mark.parametrize("text", [
    "not JSON", "[]", '{"reason": "x", "answerable": true}', reply(names=[f"P{n}" for n in range(1, 14)]),
    reply(names=[f"P{n}" for n in range(1, 14)] + ["P1"]), reply(names=[f"P{n}" for n in range(1, 16)]),
    reply().replace("false", '"no"', 1), reply().replace('"answerable": true', '"answerable": 1')])
def test_replies_that_are_not_valid(text):
    assert S.parse(text, SHOWN) is None


def test_the_model_sees_the_question_and_the_passages_only():
    user = S.user_prompt("What?", ["AIA:art:2", "AIA:art:1"], TEXTS)
    assert user == "Question: What?\n\nPassages:\n\n[P1] text of AIA:art:2\n\n[P2] text of AIA:art:1"


def test_an_invalid_reply_is_asked_once_more(cohere):
    cohere += [reply(names=["P1"]), reply({"P1"})]
    row = S.annotate_one(question(), SHOWN, TEXTS, "system", "sha")
    assert (row["status"], row["calls"], row["units"], row["tokens_in"]) == ("valid", 2, ["AIA:art:1"], 200)
    assert "reply" not in row


def test_a_second_invalid_reply_is_stored_as_invalid(cohere):
    cohere += [reply(names=["P1"]), "still not JSON"]
    row = S.annotate_one(question(), SHOWN, TEXTS, "system", "sha")
    assert (row["status"], row["calls"], row["answerable"], row["labels"], row["reply"]) == ("invalid", 2, None, {}, "still not JSON")


@pytest.mark.parametrize("true, answerable, status", [({"P1"}, True, "valid"), (set(), False, "valid"),
                                                       ({"P1"}, False, "inconsistent"), (set(), True, "inconsistent")])
def test_contradictions_are_stored_as_given(cohere, true, answerable, status):
    cohere.append(reply(true, answerable))
    row = S.annotate_one(question(), SHOWN, TEXTS, "system", "sha")
    assert (row["status"], row["answerable"], len(row["units"]), row["calls"]) == (status, answerable, len(true), 1)


def test_annotate_resumes_after_a_pause_and_prints_no_held_out_item(gold, cohere, capsys):
    S.candidates(set(TEXTS), lambda q: RANKED)
    cohere += [reply({"P1"}), providers.Retryable("quota")]
    assert S.annotate("validation", TEXTS) == 75
    assert len(S.read(gold / "validation_second.jsonl")) == 1
    cohere[:] = [reply(answerable=False)]
    assert S.annotate("validation", TEXTS) == 0
    rows = S.read(gold / "validation_second.jsonl")
    assert [r["answerable"] for r in rows] == [True, False]   # the first row was kept
    out = capsys.readouterr().out
    assert "SECRET" not in out and "Because" not in out and "2 of 2 done" in out


def test_rows_of_another_request_stop(gold, cohere):
    S.candidates(set(TEXTS), lambda q: RANKED)
    cohere.append(reply({"P1"}))
    S.annotate("dev", TEXTS)
    with pytest.raises(SystemExit, match="another request"):
        S.annotate("dev", TEXTS | {u: "changed" for u in RANKED})


def test_the_call_budget_stops(gold, cohere, monkeypatch):
    S.candidates(set(TEXTS), lambda q: RANKED)
    cohere.append(reply({"P1"}))
    monkeypatch.setattr(S, "CALL_BUDGET", 2)
    with pytest.raises(SystemExit, match="budget"):
        S.annotate("dev", TEXTS)
    assert len(S.read(gold / "dev_second.jsonl")) == 2


# ---------- agreement ----------

def test_kappa_against_a_table_computed_by_hand():
    # 20 + 15 of 50 agree: 0.7. By chance 25/50 * 30/50 + 25/50 * 20/50 = 0.5. Kappa = (0.7 - 0.5) / (1 - 0.5) = 0.4
    assert stats.kappa([20, 5, 10, 15]) == pytest.approx(0.4)
    assert stats.kappa([5, 0, 0, 5]) == 1.0
    assert stats.kappa([0, 5, 5, 0]) == -1.0
    assert stats.kappa([5, 0, 0, 0]) is None and stats.kappa([0, 0, 0, 0]) is None


def test_the_kappa_interval_repeats_with_the_seed():
    rows = [[1, 0, 0, 0]] * 20 + [[0, 1, 0, 0]] * 5 + [[0, 0, 1, 0]] * 10 + [[0, 0, 0, 1]] * 15
    a, b = (stats.kappa_report(rows, 2_000, S.SEED) for _ in range(2))
    assert a == b and a["kappa"] == pytest.approx(0.4) and a["low"] < 0.4 < a["high"] and a["table"] == [20, 5, 10, 15]
    assert stats.kappa_report(rows, 2_000, S.SEED + 1)["low"] != a["low"] or stats.kappa_report(rows, 2_000, S.SEED + 1)["high"] != a["high"]
    assert stats.kappa_report([], 10, 1)["kappa"] is None


def row(answerable, true=(), shown=SHOWN, status="valid") -> dict:
    labels = {} if status == "invalid" else {u: u in true for u in shown}
    return {"answerable": answerable, "labels": labels, "units": list(true), "status": status, "reason": "Because."}


def test_acceptable_units_count_as_positive_and_units_need_two_answerables():
    q = question()
    shown = S.pick(q, RANKED)
    answerable, units = S.tables(q, row(True, ("GDPR:rct:9", "AIA:art:1"), shown))
    assert answerable == [1, 0, 0, 0] and units == [1, 1, 1, 11]   # recital agreed, article missed, one extra
    assert S.tables(q, row(False, (), shown)) == ([0, 1, 0, 0], [0, 0, 0, 0])
    assert S.tables(unanswerable("q2"), row(True, ("AIA:art:1",))) == ([0, 0, 1, 0], [0, 0, 0, 0])


def test_kinds_of_disagreement():
    q = question()
    shown = S.pick(q, RANKED)
    assert S.disagreement(q, row(True, ("GDPR:art:5", "GDPR:rct:9"), shown)) is None
    assert S.disagreement(q, row(True, ("GDPR:art:5",), shown)) == "units"
    assert S.disagreement(q, row(False, (), shown)) == "answerability"
    assert S.disagreement(q, row(None, (), shown, "invalid")) == "invalid"


def test_invalid_replies_are_left_out_and_counted():
    a = S.agreement([(question("a"), row(True, ("GDPR:art:5",))), (unanswerable("b"), row(False)),
                     (question("c"), row(None, status="invalid"))])
    assert (a["questions"], a["invalid"], a["answerability"]["items"], a["answerability"]["kappa"]) == (3, 1, 2, 1.0)


def test_gate_needs_both_pooled_kappas():
    def pooled(a, u):
        return {"answerability": {"kappa": a}, "units": {"kappa": u}}
    assert S.gate_met(pooled(0.6, 0.6)) and not S.gate_met(pooled(0.9, 0.59)) and not S.gate_met(pooled(None, 0.9))


def test_agree_and_disagreements_from_end_to_end(gold, cohere, capsys, tmp_path):
    S.candidates(set(TEXTS), lambda q: RANKED)
    cohere.append(reply(answerable=False))
    S.annotate("dev", TEXTS)
    with pytest.raises(SystemExit, match="0 of 2"):   # nothing on a part of the splits
        S.agree(TEXTS)
    S.annotate("validation", TEXTS)
    S.annotate("final", TEXTS)
    S.agree(TEXTS)
    S.disagreements(TEXTS)
    out = capsys.readouterr().out
    assert "MISSED" in out and "SECRET" not in out and "validation: 1 disagreements | answerability 1" in out
    (record,) = (tmp_path / "runs").glob("*-second-annotation.json")
    r = json.loads(record.read_text())
    assert r["metrics"]["answerability_kappa"]["table"] == [0, 4, 0, 3] and r["gate"]["met"] is False
    assert set(r["config"]["candidate_files"]) == set(S.SPLITS) and "SECRET" not in record.read_text()
    text = (gold / "validation_second_disagreements.md").read_text()
    assert "SECRET-v" in text and "acceptable instead of GDPR:art:5" in text and "> text of GDPR:art:5" in text


# ---------- spot check ----------

def test_spot_check_follows_the_types_and_the_seed():
    qs = ([question(f"a{i}") for i in range(30)] + [question(f"b{i}", qtype="condition_or_exception") for i in range(10)]
          + [unanswerable(f"c{i}") for i in range(12)] + [unanswerable(f"e{i}", "unanswerable_national_law") for i in range(8)])
    assert S.allocation(qs, S.SPOTCHECK) == {"direct_fact": 15, "condition_or_exception": 5, "unanswerable_near_miss": 6,
                                             "unanswerable_national_law": 4}
    chosen = S.draw_spotcheck(qs, S.SPOTCHECK)
    assert len({q["id"] for q in chosen}) == 30 and sum(q["answerable"] for q in chosen) == 20
    assert [q["id"] for q in S.draw_spotcheck(qs, S.SPOTCHECK)] == [q["id"] for q in chosen]


def test_spot_check_notes_are_never_overwritten(gold, monkeypatch):
    monkeypatch.setattr(S, "SPOTCHECK", {True: 2, False: 1})
    S.spotcheck(TEXTS)
    notes = gold / "dev_spotcheck_notes.md"
    assert notes.read_text().count("\n") == 5
    notes.write_text("my notes")
    S.spotcheck(TEXTS)
    assert notes.read_text() == "my notes"
    assert "NOT COVERED" in (gold / "dev_spotcheck.md").read_text()


# ---------- apply ----------

APPLY_CHUNKS = {u: {"chunk_id": u, "text": f"text of {u}" + (" the NIS2 Directive" if u == "AIA:art:3" else "")}
                for u in ["GDPR:art:5", "GDPR:art:6", "GDPR:rct:9", "AIA:art:3"]}


def v3_question(qid: str, split: str, answerable: bool = True) -> dict:
    """A question that passes rvs.eval.schema.problems."""
    q = {"id": qid, "split": split, "question": f"What about {qid}?", "answerable": answerable,
         "type": "direct_fact" if answerable else "unanswerable_near_miss", "regulations": ["GDPR"],
         "gold_units": ["GDPR:art:5"] if answerable else [],
         "acceptable_units": [{"unit": "GDPR:rct:9", "instead_of": "GDPR:art:5"}] if answerable else [],
         "key_facts": [{"fact": "A fact.", "unit": "GDPR:art:5"}] if answerable else [],
         "reference_answer": "A fact." if answerable else "NOT_COVERED", "no_fixed_value": False,
         "source": {"drafted_by": "claude", "verified_by": "claude", "date": "2026-12-19"},
         "annotations": {"primary": {"by": "claude", "date": "2026-12-19", "answerable": answerable,
                                     "units": ["GDPR:art:5", "GDPR:rct:9"] if answerable else []}}}
    if not answerable:
        q |= {"unanswerable_reason": "Another act.", "grep_check": [{"pattern": "NIS2", "hits": 7}]}
    return q


def second_row(qid: str, status: str = "valid") -> dict:
    return {"id": qid, "model": "cohere/command-a-03-2025", "date": "2026-12-21", "status": status,
            "answerable": None if status == "invalid" else True, "units": [] if status == "invalid" else ["GDPR:art:5"]}


NEW_GOLD = {"gold_units": ["GDPR:art:5", "GDPR:art:6"], "acceptable_units": [],
            "key_facts": [{"fact": "A fact.", "unit": "GDPR:art:5"}, {"fact": "Another.", "unit": "GDPR:art:6"}],
            "reference_answer": "A fact and another.", "type": "direct_fact", "regulations": ["GDPR"],
            "no_fixed_value": False}


def block(qid: str, source: str, gold: dict | None = None) -> dict:
    units = ["GDPR:art:5", "GDPR:art:6"] if gold else ["GDPR:art:5", "GDPR:rct:9"]
    return {"id": qid, "source": source, "answerable": True, "units": units, "reason": "Decided on the unit text."} | (
        {"gold": gold} if gold else {})


@pytest.fixture
def applied(monkeypatch, tmp_path):
    """Three splits of draft.3 with second annotations and a block of every source; strata are left to their own tests."""
    v3, review = tmp_path / "v3", tmp_path / "review"
    v3.mkdir()
    review.mkdir()
    monkeypatch.setattr(S, "V3", v3)
    monkeypatch.setattr(S, "strata", lambda split, qs: ["ok   stub"])
    splits = {s: [v3_question(f"{s[0]}{n}", s) for n in range(1, 4)] + [v3_question(f"{s[0]}9", s, False)] for s in S.SPLITS}
    files = {}
    for split, qs in splits.items():
        text = "".join(json.dumps(q) + "\n" for q in qs)
        (v3 / f"{split}.jsonl").write_text(text)
        files[f"{split}.jsonl"] = {"sha256": hashlib.sha256(text.encode()).hexdigest()}
        (review / f"{split}_second.jsonl").write_text("".join(
            json.dumps(second_row(q["id"], "invalid" if q["id"].endswith("2") else "valid")) + "\n" for q in qs))
    (v3 / "MANIFEST.json").write_text(json.dumps({"dataset": S.BEFORE, "files": files}))
    blocks = {"dev": [block("d1", "second_annotation", NEW_GOLD), block("d3", "spotcheck")],
              "validation": [block("v1", "condition_sweep", NEW_GOLD | {"question": "Reworded?"})],
              "final": [block("f1", "gemini_check", NEW_GOLD), block("f3", "chatgpt_check")]}
    for split, rows in blocks.items():
        (review / f"{split}_adjudication.answers.jsonl").write_text("".join(json.dumps(b) + "\n" for b in rows))
    return v3, review


def fake_embed(texts):
    import numpy as np
    return np.eye(len(texts))


def files_of(v3: Path) -> dict[str, bytes]:
    return {p.name: p.read_bytes() for p in sorted(v3.iterdir())}


def test_apply_adds_both_annotations_and_the_blocks_of_every_source(applied, capsys):
    v3, review = applied
    assert S.apply(APPLY_CHUNKS, review, v3, fake_embed) == 0
    manifest = json.loads((v3 / "MANIFEST.json").read_text())
    assert (manifest["dataset"], manifest["status"]) == (S.AFTER, S.STATUS)
    qs = {q["id"]: q for s in S.SPLITS for q in S.load_questions(v3 / f"{s}.jsonl", final_exam=s == "final",
                                                                     chunk_ids=set(APPLY_CHUNKS), schema="v3")}
    assert qs["d1"]["gold_units"] == ["GDPR:art:5", "GDPR:art:6"] and qs["d1"]["annotations"]["adjudicated"]["by"] == "claude"
    assert qs["d1"]["annotations"]["primary"]["units"] == ["GDPR:art:5", "GDPR:rct:9"]           # kept as it was
    assert qs["d3"]["gold_units"] == ["GDPR:art:5"] and qs["d3"]["annotations"]["adjudicated"]["reason"]
    assert qs["v1"]["question"] == "Reworded?" and qs["f1"]["key_facts"] == NEW_GOLD["key_facts"]
    assert "adjudicated" in qs["f3"]["annotations"] and "adjudicated" not in qs["d2"]["annotations"]
    assert qs["d2"]["annotations"]["secondary"] is None                                          # invalid reply
    assert qs["d1"]["annotations"]["secondary"] == {"by": "cohere/command-a-03-2025", "date": "2026-12-21",
                                                    "answerable": True, "units": ["GDPR:art:5"]}
    assert qs["d9"]["grep_check"] == [{"pattern": "NIS2", "hits": 1}]                            # counted again
    out = capsys.readouterr().out
    assert "dev: questions 4, secondary 3, adjudicated 2, gold kept 1, gold changed 1" in out
    assert "validation: questions 4, secondary 3, adjudicated 1, gold kept 0, gold changed 1, question reworded 1" in out
    assert "Reworded" not in out and "What about v" not in out and "What about f" not in out


def test_apply_twice_gives_the_same_files(applied):
    v3, review = applied
    assert S.apply(APPLY_CHUNKS, review, v3, fake_embed) == 0
    first = files_of(v3)
    assert S.apply(APPLY_CHUNKS, review, v3, fake_embed) == 0
    assert files_of(v3) == first


@pytest.mark.parametrize("change", [
    lambda b: b | {"source": "a_guess"},
    lambda b: b | {"units": ["GDPR:art:5"]},                                     # not the gold after the decision
    lambda b: b | {"answerable": False},                                         # answerability without gold
    lambda b: b | {"reason": " "},
    lambda b: b | {"gold": NEW_GOLD | {"gold_units": ["GDPR:art:6"]}},           # gold_units no longer fit key_facts
])
def test_apply_writes_nothing_when_a_check_fails(applied, change, capsys):
    v3, review = applied
    path = review / "final_adjudication.answers.jsonl"
    rows = [json.loads(line) for line in path.read_text().splitlines()]
    rows[1] = change(rows[1])
    path.write_text("".join(json.dumps(r) + "\n" for r in rows))
    before = files_of(v3)
    assert S.apply(APPLY_CHUNKS, review, v3, fake_embed) > 0
    assert files_of(v3) == before
    assert "f3" not in capsys.readouterr().out                                    # no ids outside dev


def test_apply_refuses_another_dataset(applied):
    v3, review = applied
    manifest = json.loads((v3 / "MANIFEST.json").read_text()) | {"dataset": "v3.0-draft.2"}
    (v3 / "MANIFEST.json").write_text(json.dumps(manifest))
    with pytest.raises(SystemExit, match="draft.2"):
        S.apply(APPLY_CHUNKS, review, v3, fake_embed)
