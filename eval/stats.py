"""The statistics of docs/EVAL.md, section 7: Wilson interval, exact McNemar test, bootstrap, gate check; and Cohen's kappa
for the agreement of two annotators (section 10).

Every report takes its intervals and tests from here. No model call and no file access.

    rate(11, 12)["text"]           0.917 (11/12) [0.65, 0.99]
    mcnemar(first, second)         paired 0/1 outcomes of two setups on the same questions
    paired_bootstrap(first, second) interval of the mean per-question difference (MRR, recall, ...)
    gate("Wrong refusal rate", 5, 120)
"""
from math import ceil, comb, isqrt, sqrt
from statistics import NormalDist

import numpy as np

Z95 = NormalDist().inv_cdf(0.975)   # two-sided 95 % interval
RESAMPLES = 10_000                  # bootstrap resamples, fixed by docs/EVAL.md
SEED = 0                            # bootstrap seed, fixed by docs/EVAL.md
# docs/REQUIREMENTS.md, "Quality gates": which side is good, target for the rate, floor for the 95 % bound on the bad side
GATES = {"Hallucination rate": ("max", 0.05, 0.10),
         "Correct refusal rate": ("min", 0.95, 0.85),
         "Wrong refusal rate": ("max", 0.05, 0.12),
         "Fully correct rate": ("min", 0.80, 0.70),
         "Grounded rate": ("min", 0.90, 0.80)}


def wilson(k: int, n: int) -> tuple[float, float]:
    """95 % Wilson score interval of k hits in n trials."""
    if not 0 <= k <= n or n == 0:
        raise ValueError(f"no interval for {k} of {n}")
    p, z2 = k / n, Z95 ** 2
    centre, half = p + z2 / (2 * n), Z95 * sqrt(p * (1 - p) / n + z2 / (4 * n * n))
    return (0.0 if k == 0 else (centre - half) / (1 + z2 / n)), (1.0 if k == n else (centre + half) / (1 + z2 / n))


def rate(k: int, n: int) -> dict:
    """A rate as every report shows it. `text` is the printed form; the numbers are unrounded."""
    if n == 0:
        return {"k": 0, "n": 0, "value": None, "low": None, "high": None, "text": "n/a (0)"}
    low, high = wilson(k, n)
    return {"k": k, "n": n, "value": k / n, "low": low, "high": high, "text": f"{k / n:.3f} ({k}/{n}) [{low:.2f}, {high:.2f}]"}


def mcnemar(first: list, second: list) -> dict:
    """Exact two-sided McNemar test on paired 0/1 outcomes. Only the questions where the setups differ count: under
    the null hypothesis each is equally likely to favour either setup, so the p-value is a binomial tail."""
    if len(first) != len(second):
        raise ValueError(f"{len(first)} and {len(second)} outcomes: the setups must have the same questions")
    only_first = sum(bool(a) and not b for a, b in zip(first, second))
    only_second = sum(bool(b) and not a for a, b in zip(first, second))
    changed = only_first + only_second
    tail = sum(comb(changed, i) for i in range(min(only_first, only_second) + 1)) / 2 ** changed
    return {"n": len(first), "only_first": only_first, "only_second": only_second, "p": min(1.0, 2 * tail)}


def bootstrap(values: list[float]) -> dict:
    """Mean with its 95 % percentile bootstrap interval. RandomState, not default_rng: numpy keeps its random stream
    the same in every version, so a rerun gives the same interval."""
    x = np.asarray(values, dtype=float)
    if not len(x):
        return {"n": 0, "mean": None, "low": None, "high": None, "text": "n/a (0)"}
    means = x[np.random.RandomState(SEED).randint(0, len(x), (RESAMPLES, len(x)))].mean(axis=1)
    mean, (low, high) = float(x.mean()), map(float, np.percentile(means, [2.5, 97.5]))
    return {"n": len(x), "mean": mean, "low": low, "high": high, "text": f"{mean:.3f} (n {len(x)}) [{low:.2f}, {high:.2f}]"}


def paired_bootstrap(first: list[float], second: list[float]) -> dict:
    """The interval of the mean of first - second, question by question."""
    if len(first) != len(second):
        raise ValueError(f"{len(first)} and {len(second)} values: the setups must have the same questions")
    return bootstrap([a - b for a, b in zip(first, second)])


def gate_passes(name: str, k: int, n: int) -> bool:
    """The point estimate meets the target and the Wilson bound on the bad side meets the floor, both unrounded."""
    side, target, floor = GATES[name]
    low, high = wilson(k, n)
    return k / n <= target and high <= floor if side == "max" else k / n >= target and low >= floor


def gate(name: str, k: int, n: int) -> dict:
    """The gate check with what a report prints next to it."""
    side, target, floor = GATES[name]
    passed = gate_passes(name, k, n)
    sign, bound = ("<=", "upper <=") if side == "max" else (">=", "lower >=")
    return rate(k, n) | {"gate": name, "target": target, "floor": floor, "passed": passed,
                         "text": f"{name}: {rate(k, n)['text']}, target {sign} {target:.2f}, {bound} {floor:.2f}: "
                                 f"{'PASS' if passed else 'FAIL'}"}


def kappa(table) -> float | None:
    """Cohen's kappa of two annotators. `table` is their square count table read row by row, with a row per label of the
    first annotator and a column per label of the second: yes-yes, yes-no, no-yes, no-no for two labels. None when it is
    undefined: no items, or both annotators gave the same single label to every item."""
    x = np.asarray(table, dtype=np.int64)
    x = x.reshape(isqrt(x.size), -1)
    n, same = int(x.sum()), int(np.trace(x))
    chance = int(x.sum(axis=1) @ x.sum(axis=0))   # expected agreement times n squared
    return None if chance == n * n else (n * same - chance) / (n * n - chance)


def kappa_report(tables: list[list[int]], resamples: int, seed: int) -> dict:
    """Kappa, raw agreement and the pooled table over questions, each given as its own counts in the form of kappa() (one
    item, many or none). The 95 % percentile interval resamples questions, so the items of one question stay together.
    Resamples in which kappa is undefined are left out and counted."""
    x = np.asarray(tables, dtype=np.int64).reshape(len(tables), -1 if len(tables) else 4)
    total = [int(v) for v in x.sum(axis=0)]
    items, value = sum(total), kappa(total)
    out = {"questions": int((x.sum(axis=1) > 0).sum()), "items": items, "table": total, "kappa": value, "low": None,
           "high": None, "undefined_resamples": 0, "text": f"n/a ({items} items)",
           "agreement": rate(sum(total[::isqrt(len(total)) + 1]), items)}   # the diagonal of the table
    if value is None:
        return out
    drawn = x[np.random.RandomState(seed).randint(0, len(x), (resamples, len(x)))].sum(axis=1)
    values = [k for row in drawn if (k := kappa(row)) is not None]
    low, high = (float(v) for v in np.percentile(values, [2.5, 97.5]))
    return out | {"low": low, "high": high, "undefined_resamples": resamples - len(values),
                  "text": f"{value:.3f} ({items} items) [{low:.2f}, {high:.2f}]"}


def nearest_rank(values: list[float], percent: float) -> float:
    """Nearest-rank percentile (docs/EVAL.md, latency): always one of the measured values."""
    return sorted(values)[max(1, ceil(percent / 100 * len(values))) - 1]
