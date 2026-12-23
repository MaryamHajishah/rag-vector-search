---
status: accepted
date: 2026-12-19
decision-makers: Maryam Hajishah
---

# Drafting model for new questions: Qwen3.8 27B on Groq

## Context and Problem Statement

Dataset v3 needs 215 new questions (`docs/EVAL.md`, sections 3 and 6). Up to now Claude wrote and labelled the gold, so
one model family decides what a "good question" is. Part of the new single-passage questions (direct fact, who must do
what, condition or exception, number or deadline) are therefore drafted by a model of another family from randomly
sampled passages, and Claude reviews and annotates every draft. Which model drafts them?

The model must come from a family that has no other role in the evaluation: Claude is the primary annotator, Gemini is
the generator (record 0007), Cohere Command A is the second annotator and `openai/gpt-oss-120b` on Groq is the judge
(record 0021). It must be free (record 0016).

## Considered Options

* `qwen/qwen3.8-27b` on Groq (Alibaba). Free tier: 30 requests per minute, 1,000 per day, 8,000 tokens per minute,
  200,000 per day (`docs/PROVIDERS.md`, "Groq"). JSON schema output works (one call, 12 Dec 2026) and Groq accepts
  `reasoning_effort: "none"` for it, so thinking is off (three calls, 19 Dec 2026). A preview model.
  Corrected on 20 Dec 2026: the free tier allows 100 requests per day for this model (response headers), not 1,000.
* `llama-3.3-70b-versatile` on Groq (Meta). A production model on Groq; its free-tier limits were not read.
* Gemini, Cohere or `gpt-oss`: excluded, because each already has a role above. A drafter of the generator's family
  could write questions in the way that model answers them, and a drafter of the second annotator's or judge's family
  would make their checks less independent.

## Decision Outcome

Chosen option: "`qwen/qwen3.8-27b` on Groq", chosen by the project owner on 17 Dec 2026 (project notes, 17 Dec 2026),
because its family has no other role (it is none of Claude, Gemini, Cohere and gpt-oss), and the harness already calls
Groq through `rvs.llm` with spacing, cache and pauses.

Settings, in `eval/gold/new_questions.py`: temperature 0.7, seed 20261217, at most 400 output tokens, thinking off,
JSON reply with `question`, `answer` and `type`. Prompt: `eval/gold/prompts/draft_question.txt`. One draft per sampled
passage: 174 in all (dev 41, validation 20, final 113), 1.5 times the 115 drafted questions, rounded up per split and act.

### Consequences

* Good, because the questions no longer all come from the annotator's family, and the raw replies, the prompt hash and
  the settings are kept with each draft (`eval/gold/review/<split>_new_drafts.jsonl`).
* Good, because the automatic filters (invalid JSON, form, article numbers, copied runs of 5 words, near-duplicates)
  and Claude's review stand between a draft and the dataset; a weak draft costs review time, not quality.
* Bad, because a preview model can be withdrawn at short notice. The cached replies keep the drafts reproducible from
  the cache, but not from a live rerun.
* Bad, because a smaller model may draft easier questions than Claude writes by hand. Scores are reported by author
  later, so the difference can be seen.
* Bad, because Groq's data use for the free tier was not checked (`docs/PROVIDERS.md`); the passages are public EU law.

## More Information

* Code: `eval/gold/new_questions.py`; limits and error handling: `docs/PROVIDERS.md`.
* Related: record 0016 (free tiers), record 0020 (protocol v3), record 0021 (model providers).
* Revisit if the model is withdrawn before the drafts of all splits are made, or if fewer than 2 in 3 passing dev drafts
  are usable after review.
