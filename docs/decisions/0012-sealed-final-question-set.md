---
status: accepted
date: 2026-12-01
decision-makers: Maryam Hajishah
---

# Sealed final question set f01-f30 with the --final-exam guard

Recorded 11 Dec 2026 (retroactive).

## Context and Problem Statement

By 1 Dec the v2 test split had been partly inspected (the 20 v1 test questions, one by one) and the dev split had
been used for the 61 retrieval rows of record 0005 (`RESULTS.md`, "v2 baseline (100 questions)" and "v2 retrieval
improvements"). The final numbers need a set whose scores nobody has seen and that no tuning step can touch.

## Considered Options

* Use the v2 test split as the final measure
* A new sealed set, scored once at release, protected by convention only
* A new sealed set, scored once at release, with a guard in code that stops every scoring script on it

No option was measured; nothing may be measured on the sealed set before release.

## Decision Outcome

Chosen option: "a new sealed set with a guard in code", because a set that has been read or scored cannot show
held-out performance, and a guard does not depend on remembering the rule.

* `eval/questions_final.jsonl`: 30 questions, ids f01 to f30, split `final`. By category: direct 7 (one of them with
  `answer_type: "no_fixed_value"`), multi_article 5, cross_regulation 6, recital 2, unanswerable 10, of which at least
  7 are near misses (on topic, but answered by an act that is not indexed, or not at all) (project notes, 1 Dec 2026).
* Claude checked all 30 against their evidence on 1 Dec, with no changes (project notes, 1 Dec 2026).
* Guard (`src/rvs/sealed.py`, `refuse_final`): `eval/run_eval.py`, `eval/answer_eval.py` and `eval/judge.py` stop on
  a file with split `final` unless `--final-exam` is given; `eval/calibrate_refusal.py` stops on it always, so the
  sealed set never chooses a threshold.

### Consequences

* Good, because the release numbers will come from questions no tuning step has seen.
* Bad, because 30 questions with 10 unanswerable give wide intervals; the redesign adds new questions to the final
  test split (record 0018).
* Bad, because the set was written and checked by the same LLM annotator as the rest of the gold, and its gold is
  article-level like v2 (record 0011).
* Bad, because the guard only covers the scripts that call it; a new scoring script must call `refuse_final` too.

## More Information

* The final split is scored once, at release, with `--final-exam`. Before that its items are not read, printed or
  sampled, and its scores never choose anything.
* Related: record 0011 (protocol v2), record 0018 (redesign).
