---
status: accepted
date: 2026-12-25
decision-makers: Maryam Hajishah
---

# Judge validation result: the judge is used for groundedness only, next to the reference labels

Accepted 25 Dec 2026.

## Context and Problem Statement

Record 0028 fixed how the judge (`openai/gpt-oss-120b` on Groq) is validated: it is used for a dimension only if its kappa
against the reference labels is at least 0.6 on the rows of the 80 dev test questions. The test run is complete. For which
dimensions is the judge used, and who labels the rest?

## Considered Options

* The rule of record 0028 alone: the judge labels groundedness and Claude labels correctness.
* The rule of record 0028, and Claude labels groundedness as well. Both results are reported, and a gate that uses
  groundedness has to be met with both.
* Claude labels both dimensions and the judge is not used. Rejected: the judge passed for groundedness under a rule fixed
  before the run, and it is the only label source outside the annotator who also wrote the gold.
* Another prompt or another judge model. Rejected: record 0028 allows no change after the test run, and a new prompt would be
  tested on questions whose errors are already known.

## Decision Outcome

Chosen option: "The rule of record 0028, and Claude labels groundedness as well", because the groundedness kappa passes but
rests on the answers of setup v1, and the released system will be closer to setup B.

* Correctness: kappa 0.529, below 0.6. Claude labels correctness on validation and final, blind to the setup. The judge is not
  used as an alarm for wrong answers either.
* Groundedness: kappa 0.802, at least 0.6. The judge is used, as record 0028 fixed. Claude labels groundedness too, blind to the
  setup, and both numbers are reported.
* The gates "grounded rate" and "hallucination rate" count as met only if they are met with the judge's groundedness labels and
  also with Claude's. Correctness comes from Claude in both cases.
* For these two gates the judge's groundedness comes from the `statements` of its reply, by the same function as before, for every
  answer that Claude calls correct or partly correct, whatever the judge itself says about correctness. A reply without any
  statement counts as `ungrounded`, so no such answer is left without a label.

The last two points change the gate rule of `docs/EVAL.md` (section 7), so they are written into protocol v3.1 (record 0033). The
gate rule is stricter than record 0028 and was added after the result was known. It can only make a gate harder to pass.

### Result

Judge run with prompt `judge_v1` at reasoning effort "medium", 96 rows of 61 questions, no invalid reply. The other 19 test
questions have no row, because code recognised both responses as refusals. All figures are from
`python eval/judge_v3.py --test --prompt judge_v1 --effort medium` (`runs/20261225T215922Z-judge_v3-dev.json`, computed from the
rows of `runs/20261225T213621Z-judge_v3-dev.json` without a model call). Kappas have a 95 % bootstrap interval over questions,
rates a 95 % Wilson interval.

| Rows | Correctness: kappa | Agreement | Groundedness: kappa | Agreement |
|---|---|---|---|---|
| all | 0.529 (96) [0.38, 0.67] | 0.698 (67/96) [0.60, 0.78] | 0.802 (72) [0.53, 1.00] | 0.958 (69/72) [0.88, 0.99] |
| B | 0.517 (60) [0.36, 0.68] | 0.700 (42/60) [0.57, 0.80] | 0.000 (49) [0.00, 0.00] | 0.959 (47/49) [0.86, 0.99] |
| v1 | 0.531 (36) [0.28, 0.75] | 0.694 (25/36) [0.53, 0.82] | 0.904 (23) [0.67, 1.00] | 0.957 (22/23) [0.79, 0.99] |

The kappa of the response type is -0.037 (96) [-0.07, 0.00] with an agreement of 0.927 (89/96) [0.86, 0.96]. The reference has 4
refusals and the judge 3, and none of them is the same row.

Correctness, all rows:

| Reference / judge | refusal | correct | partly correct | incorrect | Total |
|---|---|---|---|---|---|
| refusal | 0 | 0 | 0 | 4 | 4 |
| correct | 0 | 28 | 8 | 0 | 36 |
| partly correct | 0 | 2 | 34 | 5 | 41 |
| incorrect | 3 | 0 | 7 | 5 | 15 |
| Total | 3 | 30 | 49 | 14 | 96 |

Groundedness, on the rows that both call correct or partly correct:

| Reference / judge | grounded | ungrounded | misgrounded | Total |
|---|---|---|---|---|
| grounded | 62 | 0 | 2 | 64 |
| ungrounded | 1 | 0 | 0 | 1 |
| misgrounded | 0 | 0 | 7 | 7 |
| Total | 63 | 0 | 9 | 72 |

* Wrong answers: of the 15 that the reference calls incorrect, the judge finds 5, all from v1. Of the 4 from B it finds none.
  Of the 10 it misses, it calls 3 refusals and 7 partly correct, 3 of these 7 misgrounded.
* Groundedness of B: the reference has only grounded answers among the 49 rows, so kappa is 0 however well the judge does. All 8
  rows that the reference calls ungrounded or misgrounded are from v1. The 2 false alarms of the judge are both on B.

Gate metrics on the 80 test questions (55 answerable, 25 unanswerable). Refusals that code recognised count as refusals on both
sides. They compare the two sources of labels; gates are decided on the final split only.

| Setup | Metric | Judge | Reference |
|---|---|---|---|
| B | Hallucination rate | 0.155 (9/58) [0.08, 0.27] | 0.089 (5/56) [0.04, 0.19] |
| B | Correct refusal rate | 0.840 (21/25) [0.65, 0.94] | 0.920 (23/25) [0.75, 0.98] |
| B | Wrong refusal rate | 0.018 (1/55) [0.00, 0.10] | 0.018 (1/55) [0.00, 0.10] |
| B | Fully correct rate | 0.382 (21/55) [0.27, 0.51] | 0.473 (26/55) [0.35, 0.60] |
| B | Grounded rate | 0.961 (49/51) [0.87, 0.99] | 0.981 (51/52) [0.90, 1.00] |
| v1 | Hallucination rate | 0.486 (17/35) [0.33, 0.64] | 0.500 (18/36) [0.34, 0.66] |
| v1 | Correct refusal rate | 0.960 (24/25) [0.80, 0.99] | 0.920 (23/25) [0.75, 0.98] |
| v1 | Wrong refusal rate | 0.382 (21/55) [0.27, 0.51] | 0.382 (21/55) [0.27, 0.51] |
| v1 | Fully correct rate | 0.164 (9/55) [0.09, 0.28] | 0.182 (10/55) [0.10, 0.30] |
| v1 | Grounded rate | 0.607 (17/28) [0.42, 0.76] | 0.640 (16/25) [0.45, 0.80] |

In these counts the judge is not lenient. It is harder on B than the reference and close to it on v1. Similar rates can still
hide different rows, as the table of wrong answers shows.

### Consequences

* Good, because correctness rests on the labels that the protocol names for this case (`docs/EVAL.md`, section 10).
* Good, because groundedness is checked by a second model, and a gate cannot pass on the judge's labels alone.
* Bad, because the reference labels come from Claude, which also wrote and adjudicated the gold. Correctness now has no
  independent check.
* Bad, because the groundedness kappa rests on 8 responses that are not grounded, all from v1. How well the judge finds a
  citation error in answers like those of B is not known.
* Bad, because this is one run of the judge. How much its labels change from run to run was not measured.
* Bad, because Claude has to label every validation and final response, which the judge was meant to save.
* Neutral: in the tables above the judge has a groundedness label only for answers it calls correct or partly correct itself. 5 of
  the 77 answers that the reference calls correct or partly correct have none there. The rule for the gates gives them one. With it,
  the counts on the 80 test questions are as follows (`python eval/judge_v3.py --test`, column "mixed", from the saved replies;
  the run record does not have them):

| Setup | Metric | Claude's correctness, judge's groundedness | Reference |
|---|---|---|---|
| B | Hallucination rate | 0.125 (7/56) [0.06, 0.24] | 0.089 (5/56) [0.04, 0.19] |
| B | Grounded rate | 0.904 (47/52) [0.79, 0.96] | 0.981 (51/52) [0.90, 1.00] |
| v1 | Hallucination rate | 0.500 (18/36) [0.34, 0.66] | 0.500 (18/36) [0.34, 0.66] |
| v1 | Grounded rate | 0.680 (17/25) [0.48, 0.83] | 0.640 (16/25) [0.45, 0.80] |

## More Information

* Rule and setup: record 0028. Protocol: `docs/EVAL.md`, sections 4, 5, 7 and 10. Gates: `docs/REQUIREMENTS.md`.
* Reference labels and their conventions: `eval/labels/README.md`.
* Prompt choice on the 35 calibration rows: correctness kappa 0.566 [0.36, 0.77] with `judge_v1` and 0.551 [0.33, 0.74] with
  `judge_v2` (`runs/20261223T120530Z-judge_v3-dev.json`, `runs/20261224T141016Z-judge_v3-dev.json`). The prompt with the higher
  value was used.
* Requests and tokens of the judge: `docs/PROVIDERS.md`, "Groq".
* Related: record 0016 (free tiers), 0021 (model providers), 0027 (dataset v3.0), 0033 (protocol v3.1, with the gate rule).
* Revisit if another judge model or prompt is validated on new questions, or if independent human labels become available.
