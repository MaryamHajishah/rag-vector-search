---
status: accepted
date: 2026-12-10
decision-makers: Maryam Hajishah
---

# Scope: question answering over the three acts with answer-quality gates; what is out of scope

Recorded 11 Dec 2026 (retroactive).

## Context and Problem Statement

The project began on 27 Nov 2026 as a small, CPU-only RAG service of about one week part-time whose point was vector
databases and measured retrieval quality (project notes, 27 Nov 2026). From 29 Nov the work turned to answer quality,
and by 10 Dec the purpose had become production legal question answering, while the scope rules still described the
first project (project notes, 10 Dec 2026). What is the service for, and what will it not include?

## Considered Options

* The original scope: a vector-database comparison (pgvector against Qdrant) with measured retrieval, cited answers or
  refusals, and a CI gate
* Production legal question answering over the AI Act, the GDPR and the MDR, with answer-quality gates
* A broader legal assistant: more sources (amendments, case law, national law, guidance), more languages, a UI

No option was measured; this is a scope decision.

## Decision Outcome

Chosen option: "production legal question answering over the three acts, with answer-quality gates", because the project
owner set this purpose on 10 Dec, and the plan and the gates had to follow the purpose instead of the first project (project
notes, 10 Dec 2026). It is a research aid, not legal advice. The full
statement, with users, risk, constraints and gates, is `docs/REQUIREMENTS.md`.

In scope: questions in English about the three acts as published in the Official Journal; an answer that cites the
article paragraph, or a clear refusal when the acts do not answer the question.

Out of scope: agent frameworks (LangChain, LangGraph, LlamaIndex), MCP, cloud deployment, Kubernetes, a UI, other
vector databases, fine-tuning, multilingual questions, auth and streaming. Query rewriting is allowed only through an
experiment of the improvement phase that has its own decision record.

### Consequences

* Good, because the gates now measure what matters for the stated use (wrong answers, refusals, grounding) rather than
  retrieval alone.
* Bad, because the service has no UI and no auth, so it is not ready for end users as it stands.
* Bad, because amendments, case law and national law are out, so some real compliance questions will be refused or
  answered from an outdated text.
* Bad, because English only: questions in other EU languages are not supported.

## More Information

* Query rewriting was dropped on 29 Nov because on the Gemini free tier it costs one call per question per run, which
  20 calls a day could not support (project notes, 29 Nov 2026).
* Embedding models other than bge-small were out of scope until 29 Nov; bge-base and bge-large were then allowed and
  compared (record 0003).
* Related: record 0001 (corpus), record 0016 (free tiers), record 0018 (redesign).
