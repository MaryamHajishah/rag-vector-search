---
status: accepted
date: 2026-12-13
decision-makers: Maryam Hajishah
---

# CI gate on dev questions only: 23 AI Act questions, recall@5 minimum 0.48

This record supersedes the question set of record 0014 and the minimum measured on it. The rest of record 0014 stays in
force: the fixture, the model, the store, the retrieval mode, the rule for the minimum and the CI jobs.

## Context and Problem Statement

The 16 questions of the CI gate came from eval set v1: 8 from dev and 8 from its test split. The v1 test questions are
validation questions now. Validation may be scored at most three times before release, every look is logged, and only
aggregates are reported (`docs/EVAL.md`, section 8). The gate runs on every push to `main` and every pull request, and
prints the id and the top 5 of each question it misses. Which questions should it use?

## Considered Options

* Keep the 16 questions. Every CI run would score 8 validation questions outside the look budget.
* Keep only the 8 dev questions of the old file. One question would then be 1/8 = 0.125 of recall@5, more than the
  margin of 0.10.
* Apply the rule of record 0014 to all 50 dev questions of `eval/questions_v2.jsonl`: 23 questions.

## Decision Outcome

Chosen option: "the rule of record 0014 on all dev questions", because it takes no validation question and gives the
gate more questions than before.

The rule: every verified dev question with at least one AI Act entry in `expected_articles`. For cross-regulation
questions `expected_articles` is cut to the AI Act entry, because the fixture has no GDPR or MDR text, and the original
list is kept in `ci_trimmed_from`. Applied to `eval/questions.jsonl` without the split condition, the rule gives exactly
the 16 old rows. The minimum is the measured recall@5 minus 0.10, rounded down to two decimals, as in record 0014.

| | Record 0014 | This record |
|---|---|---|
| Questions | 16 (8 dev, 8 now validation) | 23 (all dev) |
| AI Act only | 9 | 14 |
| Cross-regulation, cut to the AI Act entry | 7 | 9 |
| recall@5 | 0.5312 | 0.5870 |
| MRR | 0.4688 | 0.4591 |
| Minimum | 0.43 | 0.48 |

Measured by `make ci-local` on 13 Dec 2026. The two columns are on different questions, so their difference says nothing
about retrieval quality. The retrieval code was not changed.

### Consequences

* Good, because CI no longer scores validation questions, and printing the missed questions is allowed on dev.
* Good, because one question going from 1 to 0 now costs 1/23 = 0.0435 of recall@5 instead of 0.0625.
* Bad, because the gate still catches only large drops: two questions going from 1 to 0 still pass (0.5000), three fail
  (0.4565).
* Bad, because dev is also used for tuning, so the gate guards against regressions and is no estimate of quality on new
  questions.
* Bad, because the gate still tests bge-small hybrid retrieval on the AI Act only, not the path the answers use
  (record 0014).

## More Information

* Questions: `eval/ci_questions.jsonl`. Minimum: `eval/thresholds.yaml`. Code: `eval/ci_gate.py`. Results: `RESULTS.md`,
  "CI gate".
* The file is a copy of the dev questions as of 13 Dec 2026. Later changes to the dev set do not reach it by themselves.
* Related: record 0014 (the gate), record 0020 (evaluation protocol v3).
