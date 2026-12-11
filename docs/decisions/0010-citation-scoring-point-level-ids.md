---
status: accepted
date: 2026-12-10
decision-makers: Maryam Hajishah
---

# Citation scoring: point-level ids resolve to their chunk; the strict score is reported too

Recorded 11 Dec 2026 (retroactive).

## Context and Problem Statement

Citation correctness counts answered answerable questions with at least one cited chunk of an expected article and
no cited id outside the context (`RESULTS.md`, "v2 refusals and prompt"). Once `gemini-3.1-flash-lite` saw whole
articles, it cited points inside a paragraph, such as `[MDR:art:7:a]` for point (a) of MDR Art. 7. That id is not a
chunk id, so the scorer counted it as an id outside the context and the answer as a citation failure, although the
cited text was in the context (`RESULTS.md`, "v2 whole-article context"). How should such ids be scored?

## Considered Options

Dev split, setup B of record 0006 (`eval/results/s15b_choice.json`; `RESULTS.md`, "v2 whole-article context"):

* Strict: a point-level id counts as an id outside the context. B: 35 of 38 cited answers correct (0.921).
* Resolved: a context chunk id followed by points (`MDR:art:7:a`) counts as that chunk (`MDR:art:7`). B: 36 of 38
  (0.947). The one dev question that differs is q55 (MDR Art. 7).

## Decision Outcome

Chosen option: "resolved, with the strict score reported next to it", because the point lies inside a chunk the model
was given, so the citation is checkable, and reporting both keeps the effect of the rule visible.

The rule was applied to all four setups of record 0006 at once, so it did not change their order: A 0.821 (0.821),
B 0.947 (0.921), C 0.923 (0.897), D 0.923 (0.897), resolved (strict) (`RESULTS.md`, "v2 whole-article context").
On test, B scored 0.919 both ways (same section).

### Consequences

* Good, because answers that cite the exact point are not counted as failures.
* Bad, because the metric was changed on 10 Dec while the setups using it were being compared; a later metric change
  needs its own record and must be applied to every compared setup.
* Bad, because resolution only strips trailing points (lower-case letters or roman numerals) and does not check that
  the point exists in the chunk text, so a made-up point letter on a valid chunk still counts as correct.

## More Information

* Code: `resolve_point` and `parse_citations` in `src/rvs/generate/answer.py`; `eval/answer_eval.py` reports
  `citation_correctness` (resolved, the default) and `citation_correctness_strict`.
* Related: record 0006 (whole units), record 0011 (the v2 metrics).
