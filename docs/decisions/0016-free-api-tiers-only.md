---
status: accepted
date: 2026-12-10
decision-makers: Maryam Hajishah
---

# Free API tiers only (Gemini or other well-known providers)

Recorded 11 Dec 2026 (retroactive).

## Context and Problem Statement

The project runs on one laptop CPU and has no budget. The local generator (qwen2.5:3b) missed the refusal and
citation targets (record 0007), and the judge needs a strong model. Which model APIs may the project use, and at what
cost?

## Considered Options

* A paid API: a paid Anthropic model for the optional generator and the judge, chosen on 28 Nov and dropped the same
  day (project notes, 28 Nov 2026)
* Local models only (Ollama on the CPU): qwen2.5:3b reached correct refusals 0.500 (5/10) and citation correctness
  0.641 (25/39) on dev with inline refusal (`RESULTS.md`, "v2 generator and faithfulness")
* The Gemini free tier only, decided on 28 Nov (project notes, 28 Nov 2026)
* Free tiers of Gemini or other well-known providers, for example Mistral, Groq, Cerebras or OpenRouter, decided on
  10 Dec (project notes, 10 Dec 2026)

## Decision Outcome

Chosen option: "free tiers only, Gemini or other well-known providers", because the project has no budget and the
local model is too weak for the answer targets. Billing is never enabled.

### Consequences

* Good, because other providers make it possible to take the judge and the second annotator from model families other
  than the generator's, as `docs/REQUIREMENTS.md` ("Measurement validity gates") requires; Gemini alone offers one
  family.

* Good, because model calls cost EUR 0: one judge run cost $0 on the free tier against $0.0535 at paid prices
  (`RESULTS.md`, "Faithfulness judge").
* Bad, because quotas limit every run: 20 requests per model per day on 29 Nov (`RESULTS.md`, "Not run"); on 9 Dec
  `gemini-3.1-flash-lite` allowed 15 per minute and 50 or 500 per day, `gemini-3.6-flash` 5 per minute and 20 per day
  (project notes, 9 Dec 2026). Judging 37 test answers at 20 a day needs two days; 32 had been judged when the runs
  stopped (`eval/results/judge_v2_gemini_inline.jsonl`).
* Bad, because free tiers can be overloaded or change: flash-lite answered 503 to every request for a time on 10 Dec
  (project notes, 10 Dec 2026), and an overnight judge run failed on 29 Nov when the laptop suspended (project notes,
  29 Nov 2026).
* Bad, because on the Gemini free tier Google may use prompts to improve its products (`RESULTS.md`, "Faithfulness
  judge"), so questions and passages leave the laptop.
* Bad, because every model call needs spaced requests, retries on per-minute limits and 503, a response cache and a
  clean pause when a daily quota is reached, so runs can resume instead of waiting.

## More Information

* Keys live only in `.env` (gitignored); `.env.example` has empty placeholders.
* Related: record 0007 (generator), record 0013 (judge), record 0018 (redesign).
