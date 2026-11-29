"""Pick REFUSAL_THRESHOLD on the dev questions and write it into .env.

    python eval/calibrate_refusal.py

For each dev question, the top retrieval score of the answer setting in .env (cosine for vector mode,
reranker score for hybrid_rerank). Answerable questions should score at or above the threshold,
unanswerable ones below it. Candidates are the midpoints between neighbouring scores; the best
accuracy wins, and among equal ones the widest gap (the midpoint farthest from any dev score).
"""
import json
import re
from pathlib import Path

from rvs.generate.answer import ROOT, search, settings

QUESTIONS = Path(__file__).parent / "questions.jsonl"
ENV = ROOT / ".env"


def best_threshold(scored: list[tuple[float, bool]]) -> tuple[float, float, float]:
    """(threshold, accuracy, gap to the nearest score) for (score, answerable) pairs."""
    xs = sorted({s for s, _ in scored})
    candidates = [xs[0] - 0.01] + [(a + b) / 2 for a, b in zip(xs, xs[1:])] + [xs[-1] + 0.01]

    def accuracy(t: float) -> float:
        return sum((s >= t) == answerable for s, answerable in scored) / len(scored)

    t = max(candidates, key=lambda c: (accuracy(c), min(abs(c - s) for s in xs)))
    return t, accuracy(t), min(abs(t - s) for s in xs)


def write_env(value: str) -> None:
    text = ENV.read_text() if ENV.exists() else ""
    line = f"REFUSAL_THRESHOLD={value}"
    text = re.sub(r"(?m)^REFUSAL_THRESHOLD=.*$", line, text) if "REFUSAL_THRESHOLD=" in text else text + line + "\n"
    ENV.write_text(text)


def main() -> None:
    s = settings()
    dev = [q for q in map(json.loads, QUESTIONS.open()) if q["verified"] and q["split"] == "dev"]
    scored = []
    for q in dev:
        hits, _ = search(q["question"], s)
        scored.append((hits[0].score, bool(q["expected_articles"])))
    t, acc, gap = best_threshold(scored)
    ans = sorted(round(sc, 4) for sc, a in scored if a)
    una = sorted(round(sc, 4) for sc, a in scored if not a)
    print(f"setting: {s['strategy']} {s['store']} {s['index']} {s['mode']} | dev questions {len(dev)} "
          f"({len(ans)} answerable, {len(una)} unanswerable)")
    print(f"top scores answerable:   {ans}")
    print(f"top scores unanswerable: {una}")
    wrong = [(q["id"], round(sc, 4)) for q, (sc, a) in zip(dev, scored) if (sc >= t) != a]
    print(f"threshold {t:.4f} | dev accuracy {acc:.3f} ({round(acc * len(dev))}/{len(dev)}) | gap to nearest score "
          f"{gap:.4f} | misclassified {wrong}")
    write_env(f"{t:.4f}")
    print(f"wrote REFUSAL_THRESHOLD={t:.4f} to {ENV}")


if __name__ == "__main__":
    main()
