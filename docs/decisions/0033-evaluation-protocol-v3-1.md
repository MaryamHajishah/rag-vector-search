---
status: accepted
date: 2026-12-25
decision-makers: Maryam Hajishah
---

# Evaluation protocol v3.1: needed and extra key facts, and gates that hold with two sets of citation labels

## Context and Problem Statement

Under protocol v3.0 an answer is `correct` only if it states every key fact. On dev, setup B is fully correct on 0.507 (38/75)
[0.40, 0.62] of the answerable questions (`runs/20261224T215455Z-baseline-dev.json`). When its 41 failures were typed, 14 were
answers that lack only details the question does not ask for (project notes, 25 Dec 2026). `docs/ANNOTATION.md` says to leave
such details out of the key facts, so in these cases the gold broke its own rule. How is completeness scored when a question
has key facts that it does not need?

Record 0029 also needs a place in the protocol: the two gates that use groundedness have to be met with the labels of two
sources, and the protocol has to say how the judge's label is made.

## Considered Options

* Keep v3.0. The fully correct rate then goes on counting answers as incomplete that answer the question.
* Delete the unneeded facts from the gold. Rejected: the strict number could no longer be computed from the same dataset, and
  a false statement about such a fact would have no key fact to be checked against.
* Mark each key fact as needed, partly needed or extra, score the gate on the needed part, and report the strict number next
  to it. TREC has separated "vital" from "okay" nuggets since its question answering track of 2003, and its RAG tracks report a
  strict score over the vital nuggets (https://arxiv.org/abs/2411.09607, https://arxiv.org/abs/2504.15068).

## Decision Outcome

Chosen option: "Mark each key fact", because it corrects the gold by a rule that was fixed before any fact was marked, and it
keeps the old number visible.

### Rule for the marks

Fixed on 25 Dec 2026, before the first mark. Read the question as the person asked it. Each key fact gets one mark.

* `needed`: without the fact the question is not answered, or the person would draw a wrong conclusion for the situation in the
  question. Always needed are: every item of a list the question asks for; the number, date or amount asked for, with the event
  that starts a period; and a condition or exception that decides whether the rule applies to the person in the question.
* `extra`: true and related, but the question is fully answered without it. Usual cases are where the act lists something, how a
  duty is organised, exceptions for other actors, what happens afterwards, and definitions nobody asked for.
* `partly`: one part is needed and the rest is extra. The `core` is the needed part in one sentence. It is made by leaving words
  out of the fact and has nothing new.

In doubt the mark is `needed`. Every question keeps at least one needed fact or core. The mark is set from the question and the
facts alone, never from a response.

### Scoring

* `correct`: every needed fact and every core is stated, and nothing is false.
* A missing extra part changes nothing. A false extra part still makes the answer `incorrect`.
* The fully correct rate uses this label. Its target stays 0.80 and its floor 0.70.
* The strict rate, in which every key fact counts as in v3.0, is reported next to it everywhere.
* All other metrics are unchanged. The marks can only turn `partly_correct` into `correct`, and groundedness does not depend on
  them.

### Annotators and agreement gate

Claude marks first. ChatGPT, a model of another family than Claude and the generator, marks independently: it sees the questions
and the facts, but no response and no mark of Claude. The model and its settings are recorded with the result.

* Metric: Cohen's kappa with three values over the 610 key facts of the 250 answerable questions (dev 203, validation 143,
  final 264), per split and in total, with a 95 % bootstrap interval over questions.
* Rule: the kappa in total has to be at least 0.6. If it is lower, the rule for the marks is corrected once and both annotators
  mark again. If it is still lower, the strict number stays the gate.
* Claude decides each disagreement by the rule and writes the reason; in doubt the mark is `needed`. Two cores with different
  words for the same fact are decided in the same way.

`eval/gold/marks.py` checks the mark files, computes the kappa and writes the dataset with the marks to a new folder. Dataset
v3.0 stays as it is.

### Gate rule with two sets of citation labels

The gates "hallucination rate" and "grounded rate" count as met only if they are met with both of these sets:

1. correctness and groundedness from Claude;
2. correctness from Claude and groundedness from the judge.

In the second set, the judge's label comes from the `statements` of its reply, by the function that also derives Claude's label.
It is taken for every answer that Claude calls correct or partly correct, whatever the judge says about correctness. A reply
without any statement counts as `ungrounded`. A reply that is invalid twice gives no statements: the answer then counts as
`misgrounded` in the second set, the strictest reading, and the number of such replies is reported. There was none in the 96 test
rows. So each of these answers has a label in the second set.

On the 80 dev test questions of record 0028 (`python eval/judge_v3.py --test`, column "mixed", from the saved replies):

| Setup | Metric | Set 1, Claude | Set 2, Claude and judge |
|---|---|---|---|
| B | Hallucination rate | 0.089 (5/56) [0.04, 0.19] | 0.125 (7/56) [0.06, 0.24] |
| B | Grounded rate | 0.981 (51/52) [0.90, 1.00] | 0.904 (47/52) [0.79, 0.96] |
| v1 | Hallucination rate | 0.500 (18/36) [0.34, 0.66] | 0.500 (18/36) [0.34, 0.66] |
| v1 | Grounded rate | 0.640 (16/25) [0.45, 0.80] | 0.680 (17/25) [0.48, 0.83] |

These figures use the strict correctness of v3.0. The validation of the judge (record 0029) stays a result of v3.0.

### Consequences

* Good, because an answer is no longer called incomplete for leaving out what nobody asked.
* Good, because the strict number stays in every report, so the effect of the change can be seen.
* Good, because every graded answer has a groundedness label in both sets.
* Bad, because an invalid reply is a fault of the judge and counts against the system.
* Bad, because the change was made after the strict result of B on dev was known, and it can only raise the fully correct rate.
  The rule was fixed before the marks, but not before the result.
* Bad, because Claude had read the dev responses of B and v1 before it marked the facts, and it also wrote or adjudicated the
  facts. ChatGPT has not seen the responses.
* Bad, because both annotators are language models. No legal expert has checked which facts a question needs.
* Bad, because a `partly` fact that a response does not cover in full needs one more label: whether the core is stated.
* Bad, because the gate rule makes the two gates harder to pass than under v3.0, and the pass probabilities in `docs/EVAL.md`
  (section 6) are for one set of labels.

## More Information

* The protocol text is in `docs/EVAL.md` (sections 2, 4, 5, 7, 10 and 11), `docs/ANNOTATION.md` and `docs/REQUIREMENTS.md`. Accepted
  on 25 Dec 2026, so v3.1 is in force. The marks are not in a frozen dataset yet: until dataset v3.1 is frozen, the scripts use
  dataset v3.0 by default, which gives the strict number only, and their run records name v3.0 for both.
* Both setups of the baseline are scored again under v3.1. Results of v3.0 and v3.1 are not compared with each other, except for
  the strict rate, which has the same definition in both.
* Related: record 0020 (protocol v3.0), 0027 (dataset v3.0), 0028 (judge setup), 0029 (judge result).
* Revisit if the kappa of the marks stays below 0.6, or if a legal expert marks the facts.
