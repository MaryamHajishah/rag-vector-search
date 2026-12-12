---
status: superseded by 0020
date: 2026-12-01
decision-makers: Maryam Hajishah
---

# Evaluation protocol v2: question set v2, dev/test split, targets of 29 Nov and 1 Dec

Recorded 11 Dec 2026 (retroactive). Superseded on 12 Dec 2026 by record 0020, which freezes evaluation protocol v3
(`docs/EVAL.md`).

## Context and Problem Statement

Eval set v1 had 40 questions: 20 dev and 20 test, 32 answerable and 8 unanswerable, with retrieval metrics on all 32
answerable questions (`RESULTS.md`, "Eval set"). The v1 results were too weak for a RAG service (recall@5 0.646,
false refusal rate 0.375 on test; `RESULTS.md`, "Retrieval" and "Refusal and citations"), and 40 questions were too
few to measure improvements or calibrate refusal (project notes, 29 Nov 2026). How should improvements be measured?

## Considered Options

* Keep protocol v1 (40 questions, retrieval metrics over dev and test together, dev only for refusal calibration)
* Protocol v2: a larger question set with a dev/test split, fixed targets, and rules for tuning and testing

## Decision Outcome

Chosen option: "protocol v2", with these parts:

* Question set v2 (`eval/questions_v2.jsonl`): the 40 v1 questions unchanged plus 60 new ones, 100 in total. Dev 50
  (40 answerable, 10 unanswerable), test 50 (38 answerable, 12 unanswerable); "test (new)" is the 30 test questions
  new in v2 (22 answerable, 8 unanswerable) (`RESULTS.md`, "v2 baseline (100 questions)"). The gold is a list of
  expected articles per question, with a quote of evidence for each in `eval/questions_v2_evidence.jsonl`.
* Targets on the test split, set on 29 Nov, context recall added on 1 Dec (project notes, 29 Nov and 1 Dec 2026):
  recall@5 >= 0.85, context recall@k >= 0.85, MRR >= 0.75, wrong refusal rate <= 0.05, correct refusal rate >= 0.95,
  citation correctness >= 0.90, judged faithful >= 0.90.
* Every setting is chosen on dev; test is run once per final configuration of a step and reported as aggregates
  only. From 29 Nov errors are diagnosed on dev only (project notes, 29 Nov 2026).
* Ties: dev recall@5 differences under 0.025 count as ties (from 30 Nov; record 0005).

### Consequences

* Good, because settings were chosen on dev and test was not used for tuning, and the 30 new test questions gave a
  check that had not been inspected (`RESULTS.md`, "v2 baseline (100 questions)").
* Bad, because the targets were point values on small sets: one of the 12 unanswerable test questions moves the
  correct refusal rate by about 0.083, so most target misses were inside the noise (project notes, 10 Dec 2026).
* Bad, because the gold is article-level while answers depend on paragraphs: retrieval metrics looked fine while the
  answer paragraph was missing from the context (`RESULTS.md`, "v2 whole-article context").
* Bad, because the test split was used to confirm four decisions (records 0005, 0007 and 0006, and the qwen cascade
  of 9 Dec), and the 20 v1 test questions had been inspected one by one (`RESULTS.md`, "v2 baseline (100
  questions)").
* Bad, because the questions were drafted and checked by LLMs, not a legal expert (`README.md`, "Eval set").
* Bad, because the protocol had no answer-correctness metric: correctness was first labelled on 10 Dec, on dev only
  (record 0006), and faithfulness to the context, judged by a model of the generator's family (record 0013), does not
  catch a wrong answer copied from the wrong passage.

## More Information

* On 29 Nov three questions drafted as unanswerable (q90, q91, q97) were changed to answerable with `answer_type:
  "no_fixed_value"`: the acts address them without setting a figure (project notes, 29 Nov 2026).
* The redesign of 10 Dec replaces these targets with the gates in `docs/REQUIREMENTS.md`, checked with 95 % Wilson
  intervals; the protocol itself is replaced when `docs/EVAL.md` is frozen by its own record (record 0018).
* Related: record 0012 (sealed final set), record 0018 (redesign).
