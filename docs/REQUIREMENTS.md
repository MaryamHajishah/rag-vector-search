# Requirements

Status: accepted by Maryam Hajishah (project owner), 10 Dec 2026. Definitions of every metric: `docs/EVAL.md` (being written next, in the
evaluation protocol phase).

The decisions behind this file are `docs/decisions/0017-scope-and-out-of-scope.md` and
`docs/decisions/0018-evaluation-first-redesign.md`.

## Purpose and intended use

A question-answering service over three EU acts: the AI Act (Regulation (EU) 2024/1689), the GDPR (Regulation (EU)
2016/679) and the MDR (Regulation (EU) 2017/745). It answers what these acts say on a question and cites the article
paragraph it relies on, or it refuses clearly when the three acts do not answer the question.

It is a research aid, not legal advice.

## Users

Compliance staff and engineers who need to know what the AI Act, the GDPR or the MDR say on a question, with the
article paragraph cited.

## Risk

A wrong or misgrounded answer is worse than a wrong refusal (the project owner, 9 Dec 2026).

## Constraints

- Hardware: one CPU laptop (Intel Core i7-10510U, 15 GiB RAM, Docker capped at 3.9 GB).
- Cost: free API tiers only.
- Language: English.
- Corpus: the three acts as published in the Official Journal. No amendments, no case law, no national law.

## Quality gates

Measured on the final test split, which is run once, at release.

A gate passes when the point estimate meets the target and the 95 % Wilson bound on the bad side meets the floor.

| Metric | Definition (details in `docs/EVAL.md`) | Target | Floor (95 % bound) |
|---|---|---|---|
| Hallucination rate | incorrect or misgrounded answers / all answered questions | <= 0.05 | upper <= 0.10 |
| Correct refusal rate | refused unanswerable / unanswerable | >= 0.95 | lower >= 0.85 |
| Wrong refusal rate | refused answerable / answerable | <= 0.05 | upper <= 0.12 |
| Fully correct rate | correct and complete answers / answerable | >= 0.80 | lower >= 0.70 |
| Grounded rate | grounded / correct or partly correct answers | >= 0.90 | lower >= 0.80 |

## Diagnostics

These have targets but are not gates:

- paragraph-level context recall@k >= 0.85;
- recall@5 >= 0.85;
- MRR >= 0.75;
- nDCG@10 is reported.

## Measurement validity gates

These gates apply to the instruments, not to the system.

- Gold: inter-annotator Cohen's kappa >= 0.6 on answerability and on gold units, and every disagreement is
  adjudicated.
- Judge: kappa >= 0.6 against the adjudicated labels on each dimension (correctness, groundedness). Below that, the
  metric uses the adjudicated reference labels only. These labels are made by an LLM annotator (Claude) and checked
  by a second model and a spot check by the project owner; the project has no human expert labels, and the results
  say so.

## Non-functional

- p95 end-to-end latency <= 20 s on the free tier.
- Cost EUR 0.
- A rerun from the response cache reproduces every number exactly, and a live rerun lands inside the reported
  intervals.

## Out of scope

Agent frameworks (LangChain, LangGraph, LlamaIndex), MCP, cloud deployment, Kubernetes, a UI, other vector
databases, fine-tuning, multilingual questions, auth and streaming.

Query rewriting is allowed only through an experiment of the improvement phase that has its own decision record.
