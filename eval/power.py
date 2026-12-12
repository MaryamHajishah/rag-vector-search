"""Probability of passing each quality gate of docs/REQUIREMENTS.md as a function of the number of questions.

    python eval/power.py

A gate passes when the observed rate k/n meets the target and the 95 % Wilson bound on the bad side meets the floor.
For an assumed true rate, the number of hits k is binomial, so the probability of passing is the exact sum of the
binomial probabilities of every k that passes. No model call, no question file, standard library only.

Three true rates per gate: the target itself, halfway between the target and perfect, and the dev estimate of the
current system (setup B of docs/decisions/0006) where protocol v2 measured the same quantity.
"""
from math import comb, sqrt
from statistics import NormalDist

Z95 = NormalDist().inv_cdf(0.975)   # two-sided 95 % interval
WANTED = 0.8                        # pass probability asked for when the true rate is halfway to perfect
N_MAX = 400                         # the search for the smallest n stops here
# name, which side is good, target, floor, what n counts, dev estimate of setup B as (hits, n) or None.
# B, dev (eval/results/s15b_choice.json): refused 10 of 10 unanswerable and 2 of 40 answerable, 33 of 40 labelled
# correct. Groundedness was never labelled, so the hallucination and grounded rates have no dev estimate.
GATES = [
    ("Hallucination rate", "max", 0.05, 0.10, "answered questions", None),
    ("Correct refusal rate", "min", 0.95, 0.85, "unanswerable questions", (10, 10)),
    ("Wrong refusal rate", "max", 0.05, 0.12, "answerable questions", (2, 40)),
    ("Fully correct rate", "min", 0.80, 0.70, "answerable questions", (33, 40)),
    ("Grounded rate", "min", 0.90, 0.80, "correct or partly correct answers", None),
]
SPLITS = {"dev": (75, 35), "validation": (55, 25), "final": (120, 50)}   # planned (answerable, unanswerable)


def wilson(k: int, n: int) -> tuple[float, float]:
    """95 % Wilson score interval of k hits in n trials."""
    p, z2 = k / n, Z95 ** 2
    centre, half = p + z2 / (2 * n), Z95 * sqrt(p * (1 - p) / n + z2 / (4 * n * n))
    return (0.0 if k == 0 else (centre - half) / (1 + z2 / n)), (1.0 if k == n else (centre + half) / (1 + z2 / n))


def passes(gate: tuple, k: int, n: int) -> bool:
    _, side, target, floor, *_ = gate
    low, high = wilson(k, n)
    return k / n <= target and high <= floor if side == "max" else k / n >= target and low >= floor


def pass_probability(gate: tuple, rate: float, n: int) -> float:
    return sum(comb(n, k) * rate ** k * (1 - rate) ** (n - k) for k in range(n + 1) if passes(gate, k, n))


def halfway(gate: tuple) -> float:
    return gate[2] / 2 if gate[1] == "max" else (1 + gate[2]) / 2


def smallest_n(gate: tuple, rate: float) -> tuple[int | None, int | None]:
    """(first n with pass probability >= WANTED, first n from which every n up to N_MAX has it). They differ because
    k is a whole number: one more question can lower the probability."""
    good = [n for n in range(1, N_MAX + 1) if pass_probability(gate, rate, n) >= WANTED]
    stable = next((n for n in good if len(good) - good.index(n) == N_MAX - n + 1), None)
    return (good[0] if good else None), stable


def limit(gate: tuple, n: int) -> str:
    """The counts that pass at n, as a limit on k."""
    ok = [k for k in range(n + 1) if passes(gate, k, n)]
    return "no count passes" if not ok else f"at most {ok[-1]} of {n}" if gate[1] == "max" else f"at least {ok[0]} of {n}"


def planned_n(gate: tuple, answerable: int, unanswerable: int) -> int:
    """The gate's own n in a split. Answered questions and correct answers depend on the system, so the smallest n of a
    system that just meets the other targets is used: 5 % wrong refusals, then 5 % hallucinations."""
    answered = answerable - round(0.05 * answerable)
    return {"answered questions": answered, "unanswerable questions": unanswerable, "answerable questions": answerable,
            "correct or partly correct answers": answered - round(0.05 * answered)}[gate[4]]


def min_flips(alpha: float = 0.05) -> int:
    """Smallest number of changed questions, all in the same direction, that the exact two-sided McNemar test accepts."""
    flips = 1
    while 2 * 0.5 ** flips > alpha:
        flips += 1
    return flips


def main() -> None:
    for gate in GATES:
        name, side, target, floor, unit, dev = gate
        rates = [("at target", target), ("halfway", halfway(gate))]
        if dev:
            rates.append((f"dev B {dev[0]}/{dev[1]}", dev[0] / dev[1]))
        sign, bound = ("<=", "upper <=") if side == "max" else (">=", "lower >=")
        print(f"\n{name}: target {sign} {target:.2f}, 95 % Wilson {bound} {floor:.2f}; n = {unit}")
        print(f"{'n':>5}  {'passes with':<18}" + "".join(f"{f'{label} ({rate:.3f})':>25}" for label, rate in rates))
        for n in range(20, 101, 5) if unit == "unanswerable questions" else range(30, 201, 10):
            print(f"{n:>5}  {limit(gate, n):<18}" + "".join(f"{pass_probability(gate, r, n):>25.3f}" for _, r in rates))
        first, stable = smallest_n(gate, halfway(gate))
        print(f"smallest n with pass probability >= {WANTED} at the halfway rate: {first}; for every n from {stable}")
        if dev:
            print(f"dev B: {dev[0] / dev[1]:.3f} ({dev[0]}/{dev[1]}) [{wilson(*dev)[0]:.3f}, {wilson(*dev)[1]:.3f}]")
        else:
            print("dev B: no estimate (groundedness was not labelled under protocol v2)")

    flips = min_flips()
    print(f"\nPlanned splits, pass probability at the halfway rate (a paired test needs at least {flips} changed "
          "questions, all in one direction, for p < 0.05)")
    for split, (a, u) in SPLITS.items():
        print(f"{split}: {a} answerable, {u} unanswerable; smallest detectable paired change "
              f"{flips / a:.3f} ({flips}/{a}) answerable, {flips / u:.3f} ({flips}/{u}) unanswerable")
        probabilities = []
        for gate in GATES:
            n = planned_n(gate, a, u)
            probabilities.append(pass_probability(gate, halfway(gate), n))
            at_target = pass_probability(gate, gate[2], n)
            print(f"  {gate[0]:<21} n {n:>3}  {limit(gate, n):<18} halfway {probabilities[-1]:.3f}  at target {at_target:.3f}")
        at_least = max(0.0, 1 - sum(1 - p for p in probabilities))
        print(f"  all five gates, at the halfway rates: at least {at_least:.3f} (Bonferroni bound, no independence assumed)")


if __name__ == "__main__":
    main()
