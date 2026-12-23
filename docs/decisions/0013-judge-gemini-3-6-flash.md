---
status: superseded by 0021
date: 2026-11-29
decision-makers: Maryam Hajishah
---

# Faithfulness judge: gemini-3.6-flash

Recorded 11 Dec 2026 (retroactive). Superseded on 13 Dec 2026 by record 0021, because this judge is from the
generator's family.

## Context and Problem Statement

Citation correctness checks which chunk an answer cites, not whether its claims are supported. A faithfulness judge
was needed: an LLM that reads the question, the context and the answer and says whether every claim is supported by
the context. Which model, and how is it checked before its verdicts are used?

## Considered Options

* A paid Anthropic model, chosen on 28 Nov and dropped the same day, when the project owner chose the Gemini free tier
  (project notes, 28 Nov 2026); never run
* `gemini-3.8-flash` on the free tier: hung (project notes, 29 Nov 2026); not used
* `gemini-3.6-flash` on the free tier, checked against 20 reference labels made by Claude on 10 test and
  10 dev answers of qwen2.5:3b: agreement 0.900 (18/20), Cohen's kappa 0.783; both disagreements (q12, q01) were
  labelled not faithful by Claude and faithful by the judge (`RESULTS.md`, "Faithfulness judge";
  `eval/results/judge_run1.jsonl`)

## Decision Outcome

Chosen option: "`gemini-3.6-flash`", because it ran on the free tier and its agreement with the reference labels
(kappa 0.783 on 20 items) was accepted on 29 Nov as enough to report its verdicts, stated as agreement between two
LLMs (project notes, 29 Nov 2026). No kappa threshold was set in advance (the plan for that step defines none;
project notes, 29 Nov 2026). Its verdicts are reported as the judge's, not as human labels.

### Consequences

* Good, because one judge run cost $0 on the free tier ($0.0535 at the paid prices of 29 Nov; `RESULTS.md`,
  "Faithfulness judge").
* Bad, because the kappa measures agreement between two LLMs (Claude and Gemini), not accuracy against a person
  (`RESULTS.md`, "Faithfulness judge").
* Bad, because the judge was lenient: both disagreements were answers it passed and Claude did not, and it passed
  answers that dropped conditions (project notes, 29 Nov 2026).
* Bad, because the model ignores `temperature`, so verdicts can change between runs, and only one run was made: the
  free tier allowed 20 requests a day and a run needs 20 (`RESULTS.md`, "Not run").
* Bad, because once `gemini-3.1-flash-lite` became the generator (record 0007), the judge and the generator were from
  the same family, so the judge may favour the generator. Of the 37 answered v2 test answers of flash-lite it judged
  32, 31 of them faithful, before the runs were stopped (record 0019; `eval/results/judge_v2_gemini_inline.jsonl`,
  field `judge_faithful`). The "19 of 37" in `RESULTS.md`, "v2 generator and faithfulness", was the status before the
  last runs on 10 Dec. `RESULTS.md` was corrected on 14 Dec 2026.

## More Information

* Code: `eval/judge.py` (`JUDGE_MODEL` in `.env`); `cohen_kappa` there is tested on a textbook example in
  `tests/test_eval_metrics.py`.
* The reference labels are in `eval/labels.csv`; they were made by Claude, not by the project owner or a legal expert
  (`RESULTS.md`, "Faithfulness judge").
* The redesign requires a judge from a different family than the generator, validated against adjudicated labels with
  kappa >= 0.6 on each dimension (`docs/REQUIREMENTS.md`, "Measurement validity gates").
* Related: record 0007 (generator), record 0016 (free tiers), record 0019 (judges stopped).
