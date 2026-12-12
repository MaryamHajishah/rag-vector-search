"""Wilson intervals and gate pass probabilities of eval/power.py against known values."""
import importlib.util
from fractions import Fraction
from pathlib import Path

import pytest

spec = importlib.util.spec_from_file_location("power", Path(__file__).parents[1] / "eval" / "power.py")
P = importlib.util.module_from_spec(spec)
spec.loader.exec_module(P)
GATES = {g[0]: g for g in P.GATES}


# Newcombe (1998), Statistics in Medicine 17, 857-872, table I, score method without continuity correction.
@pytest.mark.parametrize("k, n, low, high", [(81, 263, 0.2553, 0.3662), (15, 148, 0.0624, 0.1605),
                                             (0, 20, 0.0, 0.1611), (1, 29, 0.0061, 0.1718)])
def test_wilson_matches_published_values(k, n, low, high):
    assert P.wilson(k, n) == pytest.approx((low, high), abs=5e-5)


def test_wilson_is_symmetric_and_stays_in_0_1():
    low, high = P.wilson(11, 12)
    assert P.wilson(1, 12) == pytest.approx((1 - high, 1 - low))
    assert P.wilson(0, 5)[0] == 0.0 and P.wilson(5, 5)[1] == 1.0


def test_a_gate_needs_the_target_and_the_floor():
    refusal, hallucination = GATES["Correct refusal rate"], GATES["Hallucination rate"]
    assert P.passes(refusal, 48, 50)
    assert not P.passes(refusal, 47, 50)        # 0.94 misses the target
    assert not P.passes(refusal, 20, 20)        # 1.00 meets the target, lower bound 0.839 misses the floor
    assert P.passes(hallucination, 5, 120)
    assert not P.passes(hallucination, 6, 120)  # 0.05 meets the target, upper bound 0.105 misses the floor


def test_rates_exactly_at_the_target_are_not_lost_to_rounding():
    for _, side, target, *_ in P.GATES:
        exact = Fraction(str(target))
        for n in range(1, 201):
            for k in range(n + 1):
                assert (k / n <= target if side == "max" else k / n >= target) == \
                    (Fraction(k, n) <= exact if side == "max" else Fraction(k, n) >= exact)


def test_pass_probability_on_cases_computed_by_hand():
    refusal = GATES["Correct refusal rate"]
    assert P.pass_probability(refusal, 0.975, 20) == 0.0                         # no count passes
    assert P.pass_probability(refusal, 0.975, 22) == pytest.approx(0.975 ** 22)  # only 22 of 22 passes
    assert P.pass_probability(refusal, 1.0, 50) == 1.0
    assert P.pass_probability(GATES["Hallucination rate"], 0.025, 40) == pytest.approx(0.975 ** 40)  # only 0 of 40


def test_halfway_rates_and_smallest_n():
    assert P.halfway(GATES["Hallucination rate"]) == 0.025
    assert P.halfway(GATES["Correct refusal rate"]) == pytest.approx(0.975)
    for gate in P.GATES:
        first, stable = P.smallest_n(gate, P.halfway(gate))
        probability = {n: P.pass_probability(gate, P.halfway(gate), n) for n in range(1, P.N_MAX + 1)}
        assert probability[first] >= P.WANTED and all(probability[n] < P.WANTED for n in range(1, first))
        assert all(probability[n] >= P.WANTED for n in range(stable, P.N_MAX + 1))
        assert stable == 1 or probability[stable - 1] < P.WANTED


def test_min_flips_is_the_exact_mcnemar_limit():
    assert P.min_flips() == 6   # 2 * 0.5**6 = 0.031, 2 * 0.5**5 = 0.0625
