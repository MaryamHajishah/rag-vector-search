"""Reciprocal rank fusion on hand-made lists, and keyword search on the real chunk tables."""
import pytest

from rvs.retrieve.hybrid import rrf


def test_rrf_scores_and_order():
    vector, keyword = ["a", "b", "c"], ["c", "d", "a"]
    fused = dict(rrf([vector, keyword], k=60))
    assert fused["a"] == pytest.approx(1 / 61 + 1 / 63)   # rank 1 and rank 3
    assert fused["c"] == pytest.approx(1 / 63 + 1 / 61)   # rank 3 and rank 1
    assert fused["b"] == pytest.approx(1 / 62)
    assert fused["d"] == pytest.approx(1 / 62)
    # a and c tie, as do b and d: ties keep first-seen order, so the vector list wins
    assert [chunk_id for chunk_id, _ in rrf([vector, keyword])] == ["a", "c", "b", "d"]


def test_rrf_item_in_both_lists_beats_top_of_one():
    assert rrf([["x", "y"], ["z", "y"]])[0][0] == "y"   # 1/62 + 1/62 > 1/61


@pytest.mark.services
def test_keyword_search_finds_a_rare_exact_term():
    from rvs.retrieve.keyword import keyword_search
    for strategy in ("legal_unit", "fixed"):
        hits = keyword_search("Eudamed", strategy)
        assert 0 < len(hits) <= 20
        assert all("eudamed" in h.payload["text"].lower() for h in hits)
        assert {h.payload["regulation"] for h in hits} == {"MDR"}
        assert [h.score for h in hits] == sorted((h.score for h in hits), reverse=True)
    gdpr = keyword_search("Eudamed", "legal_unit", regulation="GDPR")
    assert gdpr == []  # the regulation filter applies
