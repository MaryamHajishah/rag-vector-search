---
status: accepted
date: 2026-12-09
decision-makers: Maryam Hajishah
---

# Refusal floor 0.6185 on the best bge-base cosine

Recorded 11 Dec 2026 (retroactive).

## Context and Problem Statement

The system refuses without calling the generator when the best retrieval score is below a floor. The v1 threshold
0.7229 was calibrated on bge-small cosines; with bge-base in article mode it would refuse 24 of 40 answerable dev
questions (`RESULTS.md`, "Final configuration, built in both stores"). Where should the floor sit for bge-base,
given that answerable and unanswerable dev questions overlap in score?

## Considered Options

* Keep the v1 threshold 0.7229 (bge-small, dev 19 of 20 questions on the right side; `RESULTS.md`, "Refusal and
  citations"). With bge-base it would refuse 24 of 40 answerable dev questions.
* No floor: the generator alone refuses. qwen, prompt v1, k 5: correct refusals 1.000 (10/10), wrong refusals 0.275
  (11/40) on dev (`RESULTS.md`, "v2 refusals and prompt").
* Floor 0.6185: the highest value with at most 1 answerable dev question below it. Answerable dev questions start at
  0.546 (q47), then 0.6185; at 0.6185, 5 of the 10 unanswerable dev questions (0.547 to 0.601) are refused without a
  model call; unanswerable top scores reach 0.665 (`RESULTS.md`, "v2 refusals and prompt").
* A lower floor, so that q47 is answered: rejected on 10 Dec, because it sends more unanswerable questions to the
  model (project notes, 10 Dec 2026).

## Decision Outcome

Chosen option: "floor 0.6185", because it keeps the cost to answerable dev questions at one (q47) and still refuses
half of the unanswerable dev questions without a model call. Above it, the generator decides (record 0008).

### Consequences

* Good, because 5 of 10 unanswerable dev questions are refused without spending a model call or quota.
* Bad, because q47, an answerable question, is refused by the floor in every setup (`RESULTS.md`, "v2 whole-article
  context").
* Bad, because the floor cannot do more: answerable scores (from 0.546) and unanswerable scores (up to 0.665)
  overlap, so the other half of the refusals depends on the generator.
* Bad, because it was fitted on 50 dev questions with only 10 unanswerable ones, so the dev refusal numbers have
  little signal; on test the chosen system refused 10 of 12 unanswerable questions (`RESULTS.md`, "v2 whole-article
  context").

## More Information

* Setting: `REFUSAL_THRESHOLD=0.6185` in `.env.example`; the floor uses the best cosine of the retrieved hits
  (`top_score` in `src/rvs/generate/answer.py`), also when the context is expanded to whole units.
* Confirmed unchanged on 10 Dec 2026 when whole-unit context was introduced (project notes, 10 Dec 2026).
* `eval/calibrate_refusal.py` refuses the sealed final set even with `--final-exam` (record 0012).
* Related: record 0003 (bge-base), record 0007 (cascade grey zone above the floor), record 0008 (inline refusal).
