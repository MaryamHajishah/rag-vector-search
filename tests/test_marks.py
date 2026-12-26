"""eval/gold/marks.py on invented questions and marks: the checks, the kappa, the merge, and what is never printed."""
import copy
import importlib.util
import json
import sys
from pathlib import Path

import pytest
from test_schema import ANSWERABLE, UNANSWERABLE

from rvs.eval import schema as S

SCRIPT = Path(__file__).parents[1] / "eval" / "gold" / "marks.py"
FACTS = ["SECRET one must report it within 15 days, by letter.", "SECRET two is told.", "SECRET three applies."]
CORE = "SECRET one must report it within 15 days."


def question(split: str) -> dict:
    return copy.deepcopy(ANSWERABLE) | {"id": f"{split}-1", "split": split, "question": "SECRET question?",
                                        "key_facts": [{"fact": f, "unit": "AIA:art:25:1"} for f in FACTS]}


@pytest.fixture
def M(monkeypatch, tmp_path):
    """The script on three invented split files, each with one answerable question of three facts and one unanswerable."""
    spec = importlib.util.spec_from_file_location("marks", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    folder = tmp_path / "v3"
    folder.mkdir()
    for split in S.SPLITS:
        rows = [question(split), copy.deepcopy(UNANSWERABLE) | {"id": f"{split}-2", "split": split}]
        module.write_rows(folder / f"{split}.jsonl", rows)
    monkeypatch.setattr(module, "V3", folder)
    monkeypatch.setattr(module, "gold", lambda split, final_exam=False: (
        folder / f"{split}.jsonl", S.load_questions(folder / f"{split}.jsonl", final_exam), "v3.0"))
    return module


def marks(second_mark: str = "extra", core: str = CORE) -> list[dict]:
    return [{"split": s, "id": f"{s}-1", "fact": n, "mark": m, "core": core if m == "partly" else None}
            for s in S.SPLITS for n, m in enumerate(("partly", second_mark, "needed"), 1)]


def decisions(**change) -> list[dict]:
    return [{"split": s, "id": f"{s}-1", "fact": 2, "mark": "needed", "core": None, "reason": "SECRET reason"} | change
            for s in S.SPLITS]


def save(M, folder: Path, **files: list[dict]) -> list[Path]:
    for name, rows in files.items():
        M.write_rows(folder / name, rows)
    return [folder / name for name in files]


def test_the_kappa_and_the_facts_to_decide(M, tmp_path, capsys):
    a, b = save(M, tmp_path, a=marks(), b=marks("needed", core="One must report it."))
    assert M.compare(a, b, tmp_path / "out") == 0
    k = M.agreement(*(M.load_marks(M.read(p), M.gold_facts())[0] for p in (a, b)))
    assert k["table"] == [3, 0, 0, 0, 3, 0, 3, 0, 0]   # needed, partly, extra; the first annotator in rows
    assert k["kappa"] == pytest.approx((6 / 9 - 27 / 81) / (1 - 27 / 81))
    printed = capsys.readouterr().out
    assert "total: kappa 0.500 (9 items)" in printed and "to decide: 3 marks, 3 cores" in printed
    assert "at least 0.6: not met" in printed
    assert [(r["fact"], r["kind"]) for r in M.read(tmp_path / "out") if r["split"] == "dev"] == [(1, "core"), (2, "mark")]
    assert "SECRET" not in printed and "validation-1" not in printed and "final-1" not in printed


def test_the_core_is_the_fact_with_words_left_out(M, tmp_path, capsys):
    assert M.shortened(CORE, FACTS[0]) and not M.shortened("One must report it by e-mail.", FACTS[0])
    assert not M.shortened("Within 15 days one must report it.", FACTS[0])   # another order
    a, b = save(M, tmp_path, a=marks(core="A new word."), b=marks(core="A new word."))
    assert M.compare(a, b, tmp_path / "out") == 0
    assert "in this order: 6" in capsys.readouterr().out and len(M.read(tmp_path / "out")) == 6


@pytest.mark.parametrize("change, text", [
    ({"mark": "vital"}, "unknown mark"), ({"mark": "partly"}, "core goes with"), ({"core": "x"}, "core goes with"),
    ({"fact": 4}, "no such key fact"), ({"fact": 1}, "more than one mark")])
def test_a_wrong_mark_file_is_refused_without_ids_of_held_out_questions(M, tmp_path, capsys, change, text):
    rows = marks()
    rows[4] |= change   # the second fact of the validation question
    a, b = save(M, tmp_path, a=rows, b=marks())
    bad, printed = M.compare(a, b, tmp_path / "out"), capsys.readouterr().out
    assert bad and text in printed and "kappa" not in printed and "validation-1" not in printed
    assert {(r["kind"], r["id"]) for r in M.read(tmp_path / "out")} == {("problem", "validation-1")}


def test_every_question_keeps_a_needed_part(M):
    rows = [r | {"mark": "extra", "core": None} for r in marks()]
    assert [t for _, t in M.load_marks(rows, M.gold_facts())[1]] == ["no key fact is needed or has a core"] * 3


def test_apply_writes_a_new_dataset_and_leaves_the_old_one(M, tmp_path, capsys):
    before = {p.name: p.read_bytes() for p in M.V3.iterdir()}
    a, b, d = save(M, tmp_path, a=marks(), b=marks("needed"), d=decisions())
    out = tmp_path / "v3.1"
    assert M.apply(a, b, d, out) == 0
    assert {p.name: p.read_bytes() for p in M.V3.iterdir()} == before
    facts = S.load_questions(out / "dev.jsonl")[0]["key_facts"]
    assert [(f["mark"], f.get("core")) for f in facts] == [("partly", CORE), ("needed", None), ("needed", None)]
    assert [{"fact": f["fact"], "unit": f["unit"]} for f in facts] == question("dev")["key_facts"]
    manifest = json.loads((out / "MANIFEST.json").read_text())
    assert (manifest["dataset"], manifest["status"], manifest["from"]) == ("v3.1-draft", "draft", "v3.0")
    assert len(manifest["files"]) == 3 and manifest["files"]["dev.jsonl"]["marks"] == {"needed": 2, "partly": 1, "extra": 0}
    assert "SECRET" not in capsys.readouterr().out


@pytest.mark.parametrize("rows, text", [
    (decisions()[:2], "no decision"), (decisions(reason=" "), "no reason"),
    (decisions() + [decisions()[0] | {"fact": 3}], "the annotators agree")])
def test_apply_needs_one_reasoned_decision_per_difference(M, tmp_path, capsys, rows, text):
    a, b, d = save(M, tmp_path, a=marks(), b=marks("needed"), d=rows)
    assert M.apply(a, b, d, tmp_path / "v3.1") > 0
    assert text in capsys.readouterr().out and not (tmp_path / "v3.1").exists()


def test_apply_refuses_the_folder_of_v3_0_and_a_frozen_one(M, tmp_path):
    a, d = save(M, tmp_path, a=marks(), d=[])
    frozen = tmp_path / "v3.1"
    frozen.mkdir()
    (frozen / "MANIFEST.json").write_text('{"status": "frozen"}')
    for folder in (M.V3, frozen):
        with pytest.raises(SystemExit, match="frozen"):
            M.apply(a, a, d, folder)


def test_an_unexpected_error_is_reported_without_its_message(M, monkeypatch):
    def broken(*args):
        raise RuntimeError("SECRET")
    monkeypatch.setattr(M, "compare", broken)
    monkeypatch.setattr(sys, "argv", ["marks.py", "compare", "a", "b", "--out", "c"])
    with pytest.raises(SystemExit) as e:
        M.main()
    assert "RuntimeError in broken" in str(e.value) and "SECRET" not in str(e.value)
