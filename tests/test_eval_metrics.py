"""recall@5 and MRR (rules.md section 6) on hand-made rankings with known answers."""
import importlib.util
import math
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location("run_eval", Path(__file__).parents[1] / "eval" / "run_eval.py")
E = importlib.util.module_from_spec(spec)
spec.loader.exec_module(E)

EXPECTED = ["GDPR:art:45", "GDPR:art:46"]
# Each entry is one retrieved chunk's `articles`, best first. A fixed window may cover several keys.
BOTH_IN_TOP5 = [["GDPR:art:44"], ["GDPR:art:46"], ["GDPR:rct:101"], ["GDPR:art:47", "GDPR:art:45"], ["X"]]
ONE_IN_TOP5 = [["X"], ["X"], ["GDPR:art:45"], ["X"], ["X"], ["GDPR:art:46"]]       # art 46 only at rank 6
RANK_11 = [["X"]] * 10 + [["GDPR:art:45"]]                                         # outside the top 10


def test_recall_at_5_is_the_share_of_expected_articles_found():
    assert E.recall_at_5(EXPECTED, BOTH_IN_TOP5) == 1.0   # rank 4 counts through the window's 2nd key
    assert E.recall_at_5(EXPECTED, ONE_IN_TOP5) == 0.5
    assert E.recall_at_5(EXPECTED, RANK_11) == 0.0
    assert E.recall_at_5(["GDPR:art:45"], [["GDPR:art:45"]] * 5) == 1.0   # repeats count once


def test_reciprocal_rank_uses_the_first_relevant_chunk_in_the_top_10():
    assert E.reciprocal_rank(EXPECTED, BOTH_IN_TOP5) == 0.5
    assert E.reciprocal_rank(EXPECTED, ONE_IN_TOP5) == pytest.approx(1 / 3)
    assert E.reciprocal_rank(EXPECTED, RANK_11) == 0.0


def test_means_skip_unanswerable_questions():
    rows = [(EXPECTED, BOTH_IN_TOP5), (EXPECTED, ONE_IN_TOP5), ([], [["X"]] * 10)]
    recall, mrr, answerable = E.mean_scores(rows)
    assert answerable == 2
    assert recall == pytest.approx((1.0 + 0.5) / 2)
    assert mrr == pytest.approx((0.5 + 1 / 3) / 2)


spec = importlib.util.spec_from_file_location("answer_eval", Path(__file__).parents[1] / "eval" / "answer_eval.py")
AE = importlib.util.module_from_spec(spec)
spec.loader.exec_module(AE)


def test_answer_scores_citations_and_refusals():
    chunks = {"GDPR:art:45:1": {"articles": ["GDPR:art:45"]}, "GDPR:rct:101": {"articles": ["GDPR:rct:101"]}}

    def row(expected, refused=False, cited=(), invalid=()):
        return {"expected_articles": expected, "refused": refused, "citations": list(cited),
                "invalid_citations": list(invalid)}
    rows = [row(EXPECTED, cited=["GDPR:rct:101", "GDPR:art:45:1"]),            # correct: one cited chunk covers art 45
            row(EXPECTED, cited=["GDPR:art:45:1"], invalid=["GDPR:art:9:1"]),  # an id outside the context
            row(EXPECTED, cited=["GDPR:rct:101"]),                             # cites only an unexpected recital
            row(EXPECTED, refused=True),                                       # false refusal
            row([], refused=True), row([], cited=["GDPR:rct:101"])]            # unanswerable: refused, answered
    assert AE.scores(rows, chunks) == {"citation_correctness": (1, 3), "refusal_accuracy": (1, 2),
                                       "false_refusal_rate": (1, 4)}


spec = importlib.util.spec_from_file_location("judge", Path(__file__).parents[1] / "eval" / "judge.py")
JG = importlib.util.module_from_spec(spec)
spec.loader.exec_module(JG)


def test_cohen_kappa_textbook_example():
    # Wikipedia "Cohen's kappa", worked example: 50 grant proposals, two readers. 20 yes/yes, 5 A yes / B no,
    # 10 A no / B yes, 15 no/no. Observed agreement 0.7, chance agreement 0.5*0.6 + 0.5*0.4 = 0.5, kappa 0.4.
    a = [1] * 20 + [1] * 5 + [0] * 10 + [0] * 15
    b = [1] * 20 + [0] * 5 + [1] * 10 + [0] * 15
    assert JG.cohen_kappa(a, b) == pytest.approx(0.4)
    assert JG.cohen_kappa(a, a) == 1.0
    assert JG.cohen_kappa([1, 0, 1, 0], [0, 1, 0, 1]) == pytest.approx(-1.0)   # always disagree
    assert math.isnan(JG.cohen_kappa([1, 1, 1], [1, 1, 1]))                     # one label only: undefined
