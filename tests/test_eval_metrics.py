"""recall@5 and MRR (docs/EVAL.md section 5) on hand-made rankings with known answers."""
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

    def row(expected, refused=False, cited=(), invalid=(), partial=False):
        return {"expected_articles": expected, "refused": refused, "citations": list(cited),
                "invalid_citations": list(invalid), "partial": partial, "context": ["GDPR:art:45:1", "GDPR:rct:101"]}
    rows = [row(EXPECTED, cited=["GDPR:rct:101", "GDPR:art:45:1"]),            # correct: one cited chunk covers art 45
            row(EXPECTED, cited=["GDPR:art:45:1"], invalid=["GDPR:art:9:1"]),  # an id outside the context
            row(EXPECTED, cited=["GDPR:rct:101"], partial=True),               # cites only an unexpected recital
            row(EXPECTED),                                                     # answered without a citation
            row(EXPECTED, refused=True),                                       # false refusal
            row([], refused=True), row([], cited=["GDPR:rct:101"])]            # unanswerable: refused, answered
    assert AE.scores(rows, chunks) == {"citation_correctness": (1, 4), "citation_correctness_strict": (1, 4),
                                       "refusal_accuracy": (1, 2),
                                       "false_refusal_rate": (1, 5), "partial_answer_rate": (1, 4),
                                       "answered_without_citation": (1, 4),
                                       "context_recall": (2.5, 5)}   # context holds art 45 of the expected 45 and 46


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


spec = importlib.util.spec_from_file_location("summarize", Path(__file__).parents[1] / "eval" / "summarize.py")
S = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S)


def test_split_groups_and_ceilings():
    def q(i, split, expected=("X",), verified=True):
        return {"id": i, "split": split, "expected_articles": list(expected), "verified": verified}
    g = S.groups([q("q1", "dev"), q("q2", "test"), q("q41", "test"), q("q42", "test", ()), q("q43", "test", verified=False)],
                 {"q1", "q2"})
    assert {k: [x["id"] for x in v] for k, v in g.items()} == {"dev": ["q1"], "test": ["q2", "q41"], "test (new)": ["q41"]}
    articles = {"a": ["X"], "b": ["Y", "Z"]}
    assert S.recall_at(1, ["X", "Z"], ["a", "b"], articles) == 0.5
    assert S.recall_at(2, ["X", "Z"], ["a", "b"], articles) == 1.0


def test_runs_with_different_top_k_have_different_keys():
    run = {"strategy": "s", "store": "qdrant", "index": "hnsw", "settings": {}, "mode": "vector", "top_k": 10}
    assert S.key(run) != S.key(run | {"top_k": 50})


def test_missing_figure_detector():
    questions = {"a": {}, "b": {}, "c": {"answer_type": "no_fixed_value"}, "d": {}, "e": {}}
    rows = [{"id": "a", "refused": False, "answer": "The provided passages do not specify a maximum fine [X]."},
            {"id": "b", "refused": False, "answer": "The fine is up to EUR 35 000 000 [AIA:art:99:3]."},
            {"id": "c", "refused": False, "answer": "The regulation sets no such figure for accuracy [AIA:art:15:1]."},
            {"id": "d", "refused": False, "answer": "The passages do not contain information on encryption [X]."},
            {"id": "e", "refused": True, "answer": "Not covered by the indexed regulations."}]
    assert AE.missing_figure_ids(rows, questions) == ["a"]
    assert AE.MISSING_FIGURE.search("The regulation sets no such figure")
    assert AE.MISSING_FIGURE.search("do not set figures or limits regarding the costs")


def test_scores_report_resolved_and_strict_citations():
    chunks = {"MDR:art:7": {"articles": ["MDR:art:7"]}, "MDR:art:8:1": {"articles": ["MDR:art:8"]}}
    row = {"id": "q55", "expected_articles": ["MDR:art:7"], "refused": False, "partial": False,
           "answer": "No misleading claims [MDR:art:7], in particular [MDR:art:7:a].", "context": ["MDR:art:7", "MDR:art:8:1"],
           "citations": ["MDR:art:7"], "invalid_citations": ["MDR:art:7:a"]}   # as stored by a strict run
    s = AE.scores([row], chunks)
    assert s["citation_correctness"] == (1, 1) and s["citation_correctness_strict"] == (0, 1)
