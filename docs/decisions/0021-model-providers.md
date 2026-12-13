---
status: accepted
date: 2026-12-12
decision-makers: Maryam Hajishah
---

# Model providers: Gemini generator, Groq gpt-oss-120b judge, Cohere Command A second annotator

Accepted on 13 Dec 2026. This record supersedes record 0013 (judge `gemini-3.6-flash`).

## Context and Problem Statement

The evaluation protocol needs three models besides the primary annotator: a generator, a second annotator for the gold,
and a judge. The second annotator and the judge must not be from the generator's family, and they must be two different
models (`docs/EVAL.md`, section 10). Only free tiers may be used (record 0016).

The evaluation harness was planned with Gemini, Mistral and Groq, with one successful live call to each. Mistral cannot
meet this: every chat request with the project's key returns HTTP 402, "You need a subscription to access this API"
(`docs/PROVIDERS.md`, "Mistral"). Which models take the three roles?

## Considered Options

* Gemini, Mistral and Groq, as planned. Mistral has no free API use, and billing is never enabled.
* Gemini and Groq only: `openai/gpt-oss-120b` as judge and `qwen/qwen3.8-27b` as second annotator. Both answer on the free
  tier. Groq refuses requests above 8,000 tokens, and it lists qwen3.8-27b as a preview model that can be withdrawn at
  short notice (`docs/PROVIDERS.md`, "Groq").
* Gemini, Groq and Cohere: `openai/gpt-oss-120b` as judge and Command A (`command-a-03-2025`) as second annotator.
  Cohere's trial key allows 20 requests a minute and 1,000 calls a month, with a context of 256,000 tokens
  (`docs/PROVIDERS.md`, "Cohere").
* OpenRouter (free models, 50 requests a day): the project owner decided against it on 12 Dec 2026.
* Cerebras: needs a payment method (`docs/PROVIDERS.md`, "Considered and not used").
* NVIDIA (build.nvidia.com): possible fallback for the judge or the second annotator. Its limits were not checked and no
  adapter was built.
* A separate OpenAI account: not needed for the OpenAI family, because `gpt-oss-120b` is OpenAI's open-weight model.

## Decision Outcome

Chosen option: "Gemini, Groq and Cohere", because it gives three model families on free tiers, and the annotator that
reads long lists of passages has no 8,000-token limit.

| Role | Provider and model | What it reads |
|---|---|---|
| Generator | Gemini, `gemini-3.1-flash-lite` (unchanged, record 0007) | the question and the context |
| Second annotator | Cohere, `command-a-03-2025` | the question and the shuffled candidate passages |
| Judge | Groq, `openai/gpt-oss-120b` | the question, the response, the key facts and the cited passages |

The judge does not get the whole context. 18 of the 44 prompts that setup B (record 0006) sent on dev were above 8,000
tokens, and Groq refuses those with HTTP 413. Question, response and cited passages together stay far below the limit: on
the 77 answered dev responses of setups A and B the longest has about 1,800 tokens and the median is about 600 (words
x 1.35, stored dev rows). The key facts and the instructions come on top.

Mistral is dropped. Its adapter stays in the code, tested with fake responses only, and is not part of
`make llm-check`. With Cohere in its place, the planned check of one live call per provider is met with a different third
provider; this record covers that deviation.

### Consequences

* Good, because the generator, the judge and the second annotator are from three families (Google, OpenAI, Cohere), as
  `docs/REQUIREMENTS.md` ("Measurement validity gates") asks.
* Good, because the annotation fits the trial key: the planned splits have 360 questions (`docs/EVAL.md`, section 6), so
  one request per question uses 360 of the 1,000 calls of a month.
* Good, because the judge's answers do not depend on a preview model.
* Bad, because the judge cannot see a passage that was in the context and not cited. It cannot tell whether the context
  held a better passage, and it can check a statement that is neither a key fact nor cited only against its own
  knowledge. The reference annotator sees the whole context (`docs/ANNOTATION.md`, part 2), so this can lower the
  agreement. The kappa gate of 0.6 per dimension decides whether the judge is used (`docs/EVAL.md`, section 10).
* Bad, because a second full annotation, for example after a correction of the annotation rules, needs 360 more calls. A
  third one does not fit into the same month.
* Bad, because Cohere's trial key may not be used for production or commercial purposes. The question-answering service
  must not depend on it.
* Bad, because three providers mean three sets of limits and terms, each of which can change.

## More Information

* Limits, error signals and sources: `docs/PROVIDERS.md`. Code: `src/rvs/llm/`. Live check: `make llm-check`.
* The judge's instructions and its validation are a later decision with its own record. This record fixes the model and
  what it reads.
* Revisit when a free tier ends or changes, when the judge misses the kappa gate, or before 7 May 2027, the earliest
  shutdown date of `gemini-3.1-flash-lite`.
* Related: record 0007 (generator), record 0013 (earlier judge), record 0016 (free tiers), record 0020 (protocol).
