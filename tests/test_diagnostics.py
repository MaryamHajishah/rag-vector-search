"""The paragraph-level diagnostics (docs/EVAL.md section 5) on hand-made questions and results with known answers."""
import importlib.util
from math import log2
from pathlib import Path

import pytest

SPEC = importlib.util.spec_from_file_location("diagnostics", Path(__file__).parents[1] / "eval" / "diagnostics.py")
D = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(D)


def question(gold: list[str], acceptable: dict[str, str] | None = None) -> dict:
    """`acceptable`: unit -> the gold unit it can replace."""
    return {"id": "q1", "gold_units": gold,
            "acceptable_units": [{"unit": u, "instead_of": g} for u, g in (acceptable or {}).items()]}


def article(chunk_id: str) -> str:
    return chunk_id.rsplit(":", 1)[0]


G1, G2, G3 = "AIA:art:5:1", "AIA:art:5:2", "GDPR:art:83:4"
R84, R85 = "AIA:rct:84", "AIA:rct:85"


def test_another_paragraph_of_the_gold_article_is_not_found():
    q = question([G1])
    ranks = D.first_ranks(q, [["AIA:art:5:8"], [R84]])
    assert ranks == {} and D.recall(q, ranks, 10) == 0 and D.rr(ranks) == 0 and D.ndcg(q, ranks, article) == 0


def test_recall_cuts_at_k_and_the_list_ends_at_rank_10():
    q = question([G1, G2, G3])
    ranks = D.first_ranks(q, [["x"], [G1]] + [["x"]] * 3 + [[G2]] + [["x"]] * 4 + [[G3]])   # ranks 2, 6 and 11
    assert ranks == {G1: 2, G2: 6}
    assert D.recall(q, ranks, 5) == pytest.approx(1 / 3) and D.recall(q, ranks, 10) == pytest.approx(2 / 3)
    assert D.rr(ranks) == 0.5


def test_an_acceptable_unit_counts_only_for_the_gold_unit_it_replaces():
    q = question([G1, G2], {R84: G1})
    ranks = D.first_ranks(q, [[R84], [G1]])
    assert ranks == {G1: 1}   # found once, at its first rank; G2 stays missing
    assert D.recall(q, ranks, 10) == 0.5 and D.rr(ranks) == 1


def test_a_whole_unit_result_finds_several_gold_units_at_one_rank():
    q = question([G1, G2, G3])
    ranks = D.first_ranks(q, [["x"], [G1, G2, "AIA:art:5:3"], [G3]])
    assert ranks == {G1: 2, G2: 2, G3: 3}


def test_ndcg_by_hand_for_single_chunks_and_whole_units():
    q = question([G1, G2, G3])
    ranks = {G1: 2, G2: 2, G3: 1}
    dcg = 2 / log2(3) + 1
    assert D.ndcg(q, ranks, article) == pytest.approx(dcg / (2 + 1 / log2(3)))   # ideal: article 5 (two units), then 83
    single = {G1: 1, G2: 3}
    assert D.ndcg(q, single, lambda g: g) == pytest.approx((1 + 1 / 2) / (1 + 1 / log2(3) + 1 / 2))
    assert D.ndcg(q, {G1: 1, G2: 1, G3: 2}, article) == pytest.approx(1)


def test_ndcg_is_capped_when_one_acceptable_unit_replaces_gold_of_two_results():
    q = question([G1, G3])
    q["acceptable_units"] = [{"unit": R84, "instead_of": G1}, {"unit": R84, "instead_of": G3}]
    ranks = D.first_ranks(q, [[R84]])
    assert ranks == {G1: 1, G3: 1}
    assert D.ndcg(q, ranks, article) == 1.0   # uncapped it would be 2 / (1 + 1 / log2(3)) = 1.23


def test_citation_precision_counts_gold_acceptable_and_ids_outside_the_context():
    q = question([G1], {R84: G1})
    assert D.citation_precision(q, [G1, R84], []) == 1
    assert D.citation_precision(q, [G1, R85], ["AIA:art:999"]) == pytest.approx(1 / 3)
    assert D.citation_precision(q, [], ["AIA:art:999"]) == 0
    assert D.citation_precision(q, [], []) is None


def test_score_resolves_point_ids_counts_repeats_once_and_skips_refusals():
    q = question(["MDR:art:7"])
    row = {"refused": False, "context": ["MDR:art:7", "MDR:art:8"],
           "answer": "One [MDR:art:7:a]. Two [MDR:art:7:b]. Three [MDR:art:7]. Four [MDR:art:8]."}
    s = D.score(q, row, [["MDR:art:8"], ["MDR:art:7"]], lambda g: g)
    assert s["citation_precision"] == 0.5 and s["mrr"] == 0.5 and s["missed"] == []
    refused = D.score(q, row | {"refused": True}, [["MDR:art:7"]], lambda g: g)
    assert refused["citation_precision"] is None and refused["context_recall"] == 1 and not refused["answered"]


def chunk(chunk_id: str, article_key: str, words: int) -> dict:
    return {"chunk_id": chunk_id, "article_key": article_key, "unit_type": "article", "paragraph": None, "text": "w " * words}


def test_whole_unit_results_follow_the_length_caps():
    chunks = {c["chunk_id"]: c for c in [
        chunk("AIA:art:5:1", "AIA:art:5", 10), chunk("AIA:art:5:2", "AIA:art:5", 10), chunk("AIA:art:5:10", "AIA:art:5", 10),
        chunk("AIA:art:6:1", "AIA:art:6", 1500), chunk("AIA:art:6:2", "AIA:art:6", 1500)]}   # 2 x 2,025 tokens > UNIT_CAP
    units = D.unit_chunks(chunks)
    assert D.whole_unit_results(["AIA:art:6:2", "AIA:art:5:2"], chunks, units, 10) == [
        ["AIA:art:6:2"], ["AIA:art:5:1", "AIA:art:5:2", "AIA:art:5:10"]]
    assert D.whole_unit_results(["AIA:art:5:2", "AIA:art:6:1"], chunks, units, 1) == [
        ["AIA:art:5:1", "AIA:art:5:2", "AIA:art:5:10"], ["AIA:art:6:1"]]


def test_a_result_after_the_context_cap_adds_nothing():
    chunks = {f"AIA:art:{n}:1": chunk(f"AIA:art:{n}:1", f"AIA:art:{n}", 1800) for n in range(1, 9)}   # 2,430 tokens each
    results = D.whole_unit_results(list(chunks), chunks, D.unit_chunks(chunks), 10)
    assert [len(r) for r in results] == [1] * 6 + [0, 0]   # 6 x 2,430 fit into 16,000


def test_questions_without_a_stored_answer_of_every_setup_are_skipped():
    qs = [{"id": "q01"}, {"id": "d01"}, {"id": "q02"}]
    kept, skipped = D.with_answers(qs, [{"q01", "q02", "x"}, {"q01", "d01", "q02"}])
    assert [q["id"] for q in kept] == ["q01", "q02"] and skipped == ["d01"]
