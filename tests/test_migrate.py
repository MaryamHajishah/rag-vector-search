"""The v2 to v3 migration (eval/gold/migrate.py) on hand-made questions and chunks."""
import importlib.util
import json
from pathlib import Path

import pytest

SPEC = importlib.util.spec_from_file_location("migrate", Path(__file__).parents[1] / "eval" / "gold" / "migrate.py")
M = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(M)


def chunk(cid: str, article: str, text: str) -> dict:
    return {"chunk_id": cid, "article_key": article, "text": text}


CHUNKS = {c["chunk_id"]: c for c in [
    chunk("AIA:rct:84", "AIA:rct:84", "Recital on elevated innovation."),
    chunk("AIA:art:25:1", "AIA:art:25", "Whoever puts its name on it is the provider."),
    chunk("AIA:art:25:2", "AIA:art:25", "The initial provider cooperates."),
    chunk("MDR:art:7", "MDR:art:7", "Claims of essential entities.")]}
ROW = {"id": "q45", "split": "dev", "question": "Are we the provider?", "expected_articles": ["AIA:art:25"], "note": "Art. 25(1)"}
EVIDENCE = [{"id": "q45", "chunk_id": "AIA:rct:84", "article_key": "AIA:rct:84", "quote": "Recital"}]
REFUSAL = {"id": "r02", "split": "dev", "question": "When must an entity warn?", "expected_articles": [],
           "note": "NIS2 (2022/2555), not indexed. No hit for 'VAT', 'essential entit'. GDPR Art. 33 is about breaches"}


def test_candidates_are_whole_articles_and_evidence_in_document_order():
    assert M.candidates(ROW, EVIDENCE, CHUNKS) == ["AIA:rct:84", "AIA:art:25:1", "AIA:art:25:2"]
    with pytest.raises(ValueError):
        M.candidates(ROW, [EVIDENCE[0] | {"chunk_id": "AIA:art:999"}], CHUNKS)


def test_answerable_draft_has_empty_gold_and_the_new_split_name():
    q = M.draft_question(ROW | {"split": "test"}, EVIDENCE, CHUNKS)
    assert (q["split"], q["answerable"], q["type"], q["regulations"]) == ("validation", True, "condition_or_exception", ["AIA"])
    assert q["gold_units"] == q["key_facts"] == [] and q["reference_answer"] == "" and "grep_check" not in q


def test_unanswerable_draft_takes_reason_and_searches_from_the_note():
    q = M.draft_question(REFUSAL, [], CHUNKS)
    assert (q["type"], q["regulations"], q["reference_answer"]) == ("unanswerable_act_not_indexed", ["GDPR"], "NOT_COVERED")
    assert q["unanswerable_reason"] == REFUSAL["note"]
    assert q["grep_check"] == [{"pattern": "VAT", "hits": 0}, {"pattern": "essential entit", "hits": 1}]


def test_nearest_act_is_left_open_on_a_tie():
    assert M.regulations(REFUSAL, "GDPR Art. 83 and AIA Art. 99 are other acts") == []


def test_check_finds_a_changed_batch_and_prints_no_question(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(M, "BATCHES", {"dev": (1, 1), "validation": (1,)})
    rows = [ROW, REFUSAL, ROW | {"id": "q02", "split": "test", "question": "Is a secret printed?"}]
    built = M.build(rows, EVIDENCE, CHUNKS)
    M.write(built, tmp_path)
    assert M.check(built, tmp_path) == []
    block = (tmp_path / "dev_batch_01.md").read_text().split("```json\n")[1].split("\n")[0]
    assert json.loads(block)["id"] == "q45"
    batch = tmp_path / "validation_batch_01.md"
    batch.write_text(batch.read_text().replace("secret", "changed"))
    assert M.check(built, tmp_path) == ["validation_batch_01: the batch differs from the source files"]
    printed = capsys.readouterr().out
    assert "secret" not in printed and "q02" not in printed


def test_draft_does_not_replace_batches_that_have_answers(tmp_path):
    (tmp_path / "dev_batch_01.answers.jsonl").write_text("")
    with pytest.raises(SystemExit):
        M.write({}, tmp_path)


def annotated(tmp_path, monkeypatch, change: dict) -> tuple[Path, Path]:
    """A review folder with one answered question per batch: q45 and r02 in dev, q02 in validation, f01 in final.
    `change` replaces fields of the answer of a batch."""
    monkeypatch.setattr(M, "BATCHES", {"dev": (1, 1), "validation": (1,), "final": (1,)})
    rows = [ROW, REFUSAL, ROW | {"id": "q02", "split": "test", "question": "Is a secret printed?"},
            ROW | {"id": "f01", "split": "final"}]
    M.write(M.build(rows, EVIDENCE, CHUNKS), tmp_path)
    gold = {"type": "condition_or_exception", "gold_units": ["AIA:art:25:1"],
            "acceptable_units": [{"unit": "AIA:rct:84", "instead_of": "AIA:art:25:1"}],
            "key_facts": [{"fact": "It is the provider.", "unit": "AIA:art:25:1"}], "reference_answer": "Yes.",
            "no_fixed_value": False, "answerable": True}
    blocks = {"dev_batch_01": gold | {"id": "q45"}, "dev_batch_02": M.answer_block(M.draft_question(REFUSAL, [], CHUNKS)),
              "validation_batch_01": gold | {"id": "q02"}, "final_batch_01": gold | {"id": "f01"}}
    for name, block in blocks.items():
        (tmp_path / f"{name}.answers.jsonl").write_text(json.dumps(block | change.get(name, {})) + "\n")
    return tmp_path, tmp_path / "v3"


def test_apply_merges_the_answers_and_writes_the_manifest(tmp_path, monkeypatch, capsys):
    review, out = annotated(tmp_path, monkeypatch, {})
    assert M.apply(CHUNKS, review, out) == 0
    q45, r02 = M.read(out / "dev.jsonl")
    assert q45["regulations"] == ["AIA"] and "grep_check" not in q45
    assert q45["annotations"]["primary"] == {"by": "claude", "date": "2026-12-16", "answerable": True,
                                             "units": ["AIA:art:25:1", "AIA:rct:84"]}
    assert r02["reference_answer"] == "NOT_COVERED" and r02["annotations"]["primary"]["units"] == []
    assert M.read(out / "final.jsonl")[0]["source"]["drafted_by"] == "claude-code"
    manifest = json.loads((out / "MANIFEST.json").read_text())
    assert manifest["status"] == "draft, before second annotation"
    assert manifest["files"]["dev.jsonl"]["sha256"] == M.hashlib.sha256((out / "dev.jsonl").read_bytes()).hexdigest()
    assert "secret" not in capsys.readouterr().out


def test_apply_writes_nothing_on_a_problem_and_names_only_dev_ids(tmp_path, monkeypatch, capsys):
    wrong = {"gold_units": ["AIA:art:999"]}
    review, out = annotated(tmp_path, monkeypatch, {"dev_batch_01": wrong, "validation_batch_01": wrong})
    assert M.apply(CHUNKS, review, out) > 0 and not out.exists()
    printed = capsys.readouterr().out
    assert "q45: " in printed and "q02" not in printed and "secret" not in printed


def test_apply_needs_one_answer_per_question_and_no_other_field(tmp_path, monkeypatch):
    review, out = annotated(tmp_path, monkeypatch, {"dev_batch_02": {"id": "r03"}, "final_batch_01": {"split": "dev"}})
    assert M.apply(CHUNKS, review, out) == 2


def test_apply_refuses_to_overwrite_a_later_dataset(tmp_path, monkeypatch):
    review, out = annotated(tmp_path, monkeypatch, {})
    out.mkdir()
    (out / "MANIFEST.json").write_text(json.dumps({"dataset": "v3.0-draft.3"}))
    with pytest.raises(SystemExit, match="later dataset"):
        M.apply(CHUNKS, review, out)
