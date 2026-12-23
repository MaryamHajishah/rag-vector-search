---
status: accepted
date: 2026-12-10
decision-makers: Maryam Hajishah
---

# Evaluation-first redesign: production legal Q&A, ten phases with a gate each

Recorded 11 Dec 2026 (retroactive).

## Context and Problem Statement

On 10 Dec 2026 a review of the project found these root causes for the frequent changes and the weak numbers
(project notes, 10 Dec 2026):

1. The purpose moved from a one-week vector-database project to production legal Q&A, but the plan was not redone.
2. Targets were set after seeing results, as point values on small sets: one question is about 0.083 of the 12
   unanswerable test questions, so most target misses were inside the noise.
3. The evaluation and the system were changed at the same time.
4. The gold was article-level while answers depend on paragraphs, so retrieval metrics looked fine while the answer
   paragraph was missing (record 0006).
5. Answer correctness was measured last; faithfulness to the context does not catch wrong answers.
6. Free-tier and laptop limits forced redesigns (qwen 3B, quotas, 503 errors).
7. Fixes came from a few dev examples at a time, without an error taxonomy.
8. The test split had been used for four decisions (1 Dec, 9 Dec and twice on 10 Dec; records 0005, 0007 and 0006,
   and the qwen cascade of 9 Dec); the judge is from the generator's family (record 0013); one annotator (Claude)
   wrote and checked the gold.

## Considered Options

* Continue the improvement phase: run the planned refusal experiment on 15 new dev questions, finish the Gemini judge
  runs, then ship with the v2 protocol
* Redesign evaluation first: fix the requirements, the protocol and the gold before any further change to the system

No option was measured; the review counted the problems above from the existing results.

## Decision Outcome

Chosen option: "redesign evaluation first", because causes 2, 3, 4 and 8 make the v2 numbers unable to show whether
a change helps, so further system changes would not be measurable. Decided with the project owner on 10 Dec (project notes,
10 Dec 2026):

* Purpose: production legal Q&A over the AI Act, the GDPR and the MDR, with answer-quality gates (record 0017,
  `docs/REQUIREMENTS.md`).
* Budget: free tiers only (record 0016). Time: no limit; the gates decide when it ships.
* Ground truth: Claude annotates; a model of another family annotates blind; the project owner spot-checks with
  Gemini.

Standards adopted, one per part:

| Part | Standard |
|---|---|
| Process | CRISP-ML(Q) (Studer et al., 2021): phases from scope to maintenance, each with quality assurance |
| What a correct legal answer is | Magesh et al. 2025: correctness plus groundedness (grounded, ungrounded, misgrounded); hallucination = incorrect or misgrounded |
| RAG metrics | RAGAS-family definitions (context recall and precision, faithfulness, answer correctness), own code, gold at paragraph level |
| Statistics | Miller 2024 and Bowyer et al. 2025: Wilson intervals, exact McNemar for paired A/B, bootstrap for MRR, sample sizes from a power calculation |
| Benchmark design | Construct-validity checklist (arXiv 2511.04703): define the construct, keep a held-out set, plan for repeated use |
| LLM judge | A provider other than the generator's, validated with Cohen's kappa against the adjudicated reference labels (arXiv 2508.06709 on self- and family-bias). The standard validates against human labels; here the reference labels are LLM-made, which is stated as a limitation |
| Labels with error bars | ARES (prediction-powered inference), an option if the judge passes but labels are few |
| Decisions | MADR (record 0000) |
| Reproducibility | Pinned versions, run records, cached model calls |

Phases, in dependency order, each done when its gate is met: (0) requirements and decision records; (1) evaluation
protocol (`docs/EVAL.md`, annotation guide, power calculation, protocol v3 frozen by a record); (2) harness
foundations (question schema v3, provider layer with spacing, quota and 503 pauses and a response cache, run registry,
metric and interval functions); (3) migration of the 145 existing questions to schema v3 with paragraph gold,
reference answers and key facts; (4) about 215 new questions, stratified; (5) blind second annotation, kappa,
adjudication, dataset v3 frozen; (6) a judge of another family, validated against the adjudicated labels; (7) baseline
and error analysis; (8) improvements, one experiment per decision record; (9) release: the final test once, results
with intervals, a system card, the project owner's rerun.

Data plan: a dev split for tuning, a validation split for at most 3 looks before release (logged, aggregates only;
the v2 test questions are demoted to it), and a final test split scored once (f01 to f30 plus new questions). Sizes
are set by the power calculation in `docs/EVAL.md` (project notes, 10 Dec 2026).

### Consequences

* Good, because targets, metrics and data are fixed before the system is measured again, and every later change has
  a decision record with a rule written before its experiment.
* Good, because hallucination (incorrect or misgrounded answers) becomes the primary metric, matching the stated risk
  that a wrong answer is worse than a wrong refusal.
* Bad, because the gold work is large (145 questions migrated, about 215 new, a second annotation) and no system
  improvement happens until the baseline phase.
* Bad, because the v2 numbers in `RESULTS.md` are not comparable with v3 numbers: metrics, gold and splits change.
* Bad, because the free-tier quotas now apply to the annotation and the judge as well as the generator.

## More Information

* This record replaces the working rules of the improvement phase (29 Nov to 10 Dec 2026): targets on the v2 test
  split and the tune-on-dev rules of record 0011. Record 0011 is superseded when protocol v3 is frozen.
* The current system (article mode, whole units, prompt v2, floor 0.6185, `gemini-3.1-flash-lite`) stays as the
  starting point and is measured again in the baseline phase (record 0019).
* The 145 existing questions are the 100 of eval set v2, the 30 sealed final questions and the 15 dev questions in
  `eval/questions_refusal_dev.jsonl` (project notes, 10 Dec 2026).
* References: CRISP-ML(Q) https://arxiv.org/abs/2003.05155 · Magesh et al. https://arxiv.org/abs/2405.20362 ·
  RAG metrics survey https://arxiv.org/abs/2407.13193 · Miller https://arxiv.org/abs/2411.00640 · Bowyer et al.
  https://arxiv.org/abs/2503.01747 · Construct validity https://arxiv.org/abs/2511.04703 · ARES
  https://arxiv.org/abs/2311.09476 · Judge bias https://arxiv.org/abs/2508.06709 · MADR https://adr.github.io/madr
* Related: record 0000, record 0011, record 0016, record 0017, record 0019.
