---
status: accepted
date: 2026-12-11
decision-makers: Maryam Hajishah
---

# Evaluation protocol v3: answer typology, paragraph gold, sizes from a power calculation, look budget

Accepted 12 Dec 2026. Supersedes record 0011. `docs/EVAL.md` is frozen as protocol v3.0 from that date.

## Context and Problem Statement

The requirements of 10 Dec 2026 set five answer-quality gates, each with a target and a 95 % Wilson floor
(`docs/REQUIREMENTS.md`). Protocol v2 (record 0011) cannot check them: its gold is article-level, it has no correctness
or groundedness label for a gate, its targets are point values on 12 unanswerable and 38 answerable test questions,
and that test split has been used for four decisions (record 0018). How are the gates measured, on how many questions,
and under which rules?

## Considered Options

* Keep protocol v2 and add intervals. With 12 unanswerable questions the correct refusal gate cannot pass: even 20 of
  20 has a lower bound of 0.839, below the floor of 0.85 (`tests/test_power.py`).
* Protocol v3 with the sizes planned on 10 Dec 2026 (project notes): dev 75 answerable + 35 unanswerable, validation
  55 + 25, final 120 + 50.
* Protocol v3 with a larger final split. From n = 100 to 200, the pass probability of a system exactly at a target
  stays between 0.35 and 0.62 (`python eval/power.py`), so more questions do not help a system that only just meets its
  targets, and each question needs gold, a second annotation and a check.

Pass probability of each gate on the planned final split (`python eval/power.py`):

| Gate | n | Passes with | True rate halfway from target to perfect | True rate at target |
|---|---|---|---|---|
| Hallucination rate | 114 | at most 5 | 0.933 | 0.492 |
| Correct refusal rate | 50 | at least 48 | 0.871 | 0.541 |
| Wrong refusal rate | 120 | at most 6 | 0.968 | 0.606 |
| Fully correct rate | 120 | at least 96 | 1.000 | 0.554 |
| Grounded rate | 108 | at least 98 | 0.980 | 0.479 |

## Decision Outcome

Chosen option: "protocol v3 with the planned sizes", because every gate passes with probability at least 0.871 when
the true rate is halfway between the target and perfect, above the 0.8 asked for, and all five pass together with
probability at least 0.752 (Bonferroni bound). No planned size is changed.

The protocol is `docs/EVAL.md`, with the working rules in `docs/ANNOTATION.md`. Its main parts:

* Gold at paragraph level: gold units, acceptable units, key facts and a reference answer per question (schema v3).
* A label set per response after Magesh et al. (2025): refusal or answer; correct, partly correct or incorrect;
  grounded, ungrounded or misgrounded. A hallucination is an incorrect or misgrounded answer.
* Wilson intervals for rates, the exact McNemar test for paired outcomes, a bootstrap for means.
* Validation is scored at most 3 times before release, the final split once.
* Every experiment states its decision rule before it runs.
* Reference labels by Claude, a blind second annotator of another family, and a judge that is used for a dimension
  only if its Cohen's kappa there is at least 0.6.

### Consequences

* Good, because each gate of `docs/REQUIREMENTS.md` has one formula, a known sample size and a known chance of
  passing before any result exists.
* Good, because the same content rules apply to every setup: "the passages do not state X" is a refusal and "the act
  sets no X", when it does, is an incorrect answer.
* Bad, because a system exactly at its targets passes each gate only about half of the time. It has to be better than
  its targets to pass reliably.
* Bad, because validation is too small to check the gates (the correct refusal gate would need 25 of 25), and paired
  changes below 6 questions cannot be shown: 0.080 on the answerable and 0.171 on the unanswerable dev questions.
* Bad, because the question mix was chosen by judgement and not from user questions, so pooled rates depend on it.
* Bad, because the gold and the reference labels are LLM-made and no legal expert has checked them.
* Bad, because v2 numbers cannot be compared with v3 numbers. For example, dev answer q71 of setup A counted as an
  answer under v2 and is a refusal under v3.

## More Information

Choices in the protocol that the requirements leave open, accepted with this record as written:

1. A response that says the acts do not answer and adds a true remark on another point is still a refusal, if no
   reader would take the remark as the answer. In doubt it is an answer. The stricter alternative is to count every
   added statement as an answer, which makes it incorrect on an unanswerable question.
2. When an answer has both an uncited and a wrongly cited statement, `misgrounded` applies. A citation of an id that
   is not in the context is misgrounded, not ungrounded, so it counts as a hallucination.
3. The shares per question type, act and kind of unanswerable question (`docs/EVAL.md`, section 3).
4. recall@5, MRR and nDCG@10 count every chunk that a result adds to the context, so they depend on context assembly
   as well as on the ranking.
5. Kappa on gold units is computed over pairs of question and candidate passage. If a kappa is below 0.6, the rules
   are corrected and the annotation is repeated.
6. Gates are not checked on validation; its rates are reported with intervals.
7. The final split must keep at least 104 answerable and 45 unanswerable questions after annotation.

* Revisit when a gate or a target changes, when the final split falls below those sizes, or when questions from real
  users become available.
* References: Magesh et al. https://arxiv.org/abs/2405.20362 · Miller https://arxiv.org/abs/2411.00640 · Bowyer et al.
  https://arxiv.org/abs/2503.01747 · construct validity https://arxiv.org/abs/2511.04703
* Related: record 0010 (point-level ids), record 0011 (protocol v2), record 0012 (final questions and guard), record
  0013 (the old judge), record 0018 (redesign).
