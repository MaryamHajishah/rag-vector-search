# Requirements

Status: accepted by Maryam Hajishah (project owner), 10 Dec 2026. Definitions of every metric: `docs/EVAL.md` (protocol v3.0,
record 0020). The parts below that name v3.1 are proposed by record 0033 and not in force until it is accepted.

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
- Local use only on the free tier: the Gemini terms require the paid services for a client offered to users in the EEA, Switzerland
  or the United Kingdom (`docs/PROVIDERS.md`, "Terms of use").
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
| Fully correct rate | correct and complete answers / answerable; under v3.1 complete means every needed key fact | >= 0.80 | lower >= 0.70 |
| Grounded rate | grounded / correct or partly correct answers | >= 0.90 | lower >= 0.80 |

Under v3.1:

- The strict fully correct rate, in which every key fact counts, is reported next to the fully correct rate everywhere. The target
  and the floor apply to the rate in the table. If the two annotators of the marks do not reach the kappa below, they apply to the
  strict rate.
- The hallucination rate and the grounded rate have to pass with both sets of citation labels, those of Claude and those of the
  judge (`docs/EVAL.md`, sections 7 and 10).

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
- Marks of the key facts (v3.1): Cohen's kappa >= 0.6 in total between two annotators, and every disagreement is decided with a
  reason.
- Judge: kappa >= 0.6 against the adjudicated labels on each dimension (correctness, groundedness). Below that, the
  metric uses the adjudicated reference labels only. These labels are made by an LLM annotator (Claude) and checked
  by a second model and a spot check by the project owner; the project has no human expert labels, and the results
  say so.

## Non-functional

- p95 end-to-end latency <= 20 s on the free tier.
- Cost EUR 0.
- A rerun from the response cache reproduces every number exactly, and a live rerun lands inside the reported
  intervals.

## Security

Decided in record 0031. The API requirements are tested in `tests/test_api.py`.

- `/search` and `/ask` answer only with the right `X-API-Key`, and not at all when `API_KEY` is not set. `/health` is open.
- A question or query longer than 1,000 characters gets 422, a body above 16 KB 413.
- At most 10 `/ask` and 60 `/search` requests a minute and `ASK_PER_DAY` `/ask` requests in 24 hours; above that 429 with `Retry-After`.
- An error reply has a fixed text without details, and no provider, database or settings error stops the server. After
  a database restart one request may fail; the next one opens a new connection.
- Every `/ask` reply carries the notice on the law version.
- The query log of the API holds no question text unless `LOG_QUESTIONS=1`.
- No container port is reachable from another machine (`docker compose ps` shows 127.0.0.1 only), and the API container gets no key
  that it does not use.
- CI has read-only permissions and pinned actions. CI, the image and `make install` install the exact
  versions in `requirements.txt`; `requirements.in` is the readable source.

## Out of scope

Agent frameworks (LangChain, LangGraph, LlamaIndex), MCP, cloud deployment, Kubernetes, a UI, other vector
databases, fine-tuning, multilingual questions, user accounts and streaming.

Query rewriting is allowed only through an experiment of the improvement phase that has its own decision record.
