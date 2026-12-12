"""eval/stats.py against published values and cases that can be computed by hand."""
import random
from math import comb

import pytest
import stats as S


# Newcombe (1998), Statistics in Medicine 17, 857-872, table I, score method without continuity correction.
@pytest.mark.parametrize("k, n, low, high", [(81, 263, 0.2553, 0.3662), (15, 148, 0.0624, 0.1605),
                                             (0, 20, 0.0, 0.1611), (1, 29, 0.0061, 0.1718)])
def test_wilson_matches_published_values(k, n, low, high):
    assert S.wilson(k, n) == pytest.approx((low, high), abs=5e-5)


def test_rate_is_printed_as_the_protocol_asks():
    assert S.rate(11, 12)["text"] == "0.917 (11/12) [0.65, 0.99]"   # the example of docs/EVAL.md, section 7
    assert S.rate(10, 10)["text"] == "1.000 (10/10) [0.72, 1.00]"   # docs/EVAL.md, section 6, setup B on dev
    assert S.rate(0, 0) == {"k": 0, "n": 0, "value": None, "low": None, "high": None, "text": "n/a (0)"}
    with pytest.raises(ValueError):
        S.wilson(3, 2)


def outcomes(both: int, first: int, second: int, neither: int) -> tuple[list[int], list[int]]:
    return [1] * both + [1] * first + [0] * second + [0] * neither, [1] * both + [0] * first + [1] * second + [0] * neither


def test_mcnemar_known_values():
    # Fay, "Exact McNemar's Test and Matching Confidence Intervals" (R package exact2x2): table 21, 9, 2, 12, p = 0.06543
    r = S.mcnemar(*outcomes(21, 9, 2, 12))
    assert (r["n"], r["only_first"], r["only_second"]) == (44, 9, 2) and r["p"] == pytest.approx(0.06543, abs=5e-6)
    assert S.mcnemar(*outcomes(3, 6, 0, 1))["p"] == pytest.approx(2 * 0.5 ** 6)   # 0.031: the 6 flips of docs/EVAL.md
    assert S.mcnemar(*outcomes(3, 0, 5, 1))["p"] == pytest.approx(2 * 0.5 ** 5)   # 0.0625: 5 are not enough
    assert S.mcnemar(*outcomes(5, 4, 4, 5))["p"] == 1.0                            # the two tails overlap: capped at 1
    assert S.mcnemar(*outcomes(7, 0, 0, 3))["p"] == 1.0                            # no difference at all


def test_mcnemar_is_symmetric_and_needs_the_same_questions():
    a, b = outcomes(10, 7, 1, 4)
    assert S.mcnemar(a, b)["p"] == S.mcnemar(b, a)["p"]
    with pytest.raises(ValueError):
        S.mcnemar(a, b[:-1])


def test_bootstrap_of_0_1_values_matches_the_binomial_quantiles():
    # The mean of a resample of 10 ones and 10 zeros is Binomial(20, 0.5) / 20, whose 2.5 % and 97.5 % quantiles are 6, 14.
    cdf = [sum(comb(20, i) for i in range(k + 1)) / 2 ** 20 for k in range(21)]
    assert cdf[5] < 0.025 < cdf[6] and cdf[13] < 0.975 < cdf[14]
    r = S.bootstrap([1] * 10 + [0] * 10)
    assert (r["mean"], r["low"], r["high"]) == (0.5, pytest.approx(0.30), pytest.approx(0.70))


def test_bootstrap_is_fixed_by_its_seed():
    values = [random.Random(1).random() for _ in range(40)]
    assert S.bootstrap(values) == S.bootstrap(values)
    assert S.bootstrap([])["text"] == "n/a (0)"


def test_paired_bootstrap_uses_the_differences():
    first = [0.2, 0.9, 0.5, 0.7]
    r = S.paired_bootstrap(first, [x - 0.1 for x in first])   # the same difference everywhere: no spread
    assert (r["mean"], r["low"], r["high"]) == pytest.approx((0.1, 0.1, 0.1))
    r = S.paired_bootstrap([1, 0] * 20, [0, 1] * 20)
    assert r["mean"] == 0 and r["low"] < 0 < r["high"]
    with pytest.raises(ValueError):
        S.paired_bootstrap(first, first[:-1])


# Limits from docs/EVAL.md, section 6, table "Final split".
@pytest.mark.parametrize("name, last_pass, first_fail", [
    ("Hallucination rate", (5, 114), (6, 114)), ("Correct refusal rate", (48, 50), (47, 50)),
    ("Wrong refusal rate", (6, 120), (7, 120)), ("Fully correct rate", (96, 120), (95, 120)),
    ("Grounded rate", (98, 108), (97, 108))])
def test_gate_check_at_the_limits_of_the_protocol(name, last_pass, first_fail):
    assert S.gate(name, *last_pass)["passed"] and not S.gate(name, *first_fail)["passed"]


def test_gate_needs_the_floor_too():
    r = S.gate("Correct refusal rate", 20, 20)   # meets the target, but the lower bound 0.839 misses 0.85
    assert not r["passed"]
    assert r["text"] == "Correct refusal rate: 1.000 (20/20) [0.84, 1.00], target >= 0.95, lower >= 0.85: FAIL"


def test_nearest_rank_percentile():
    values = [15, 20, 35, 40, 50]   # the worked example of the nearest-rank method on Wikipedia ("Percentile")
    assert [S.nearest_rank(values, p) for p in (5, 30, 40, 50, 100)] == [15, 20, 20, 35, 50]
