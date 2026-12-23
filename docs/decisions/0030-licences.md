---
status: accepted
date: 2026-12-23
decision-makers: Maryam Hajishah
---

# Licences: Apache-2.0 for the code, CC BY 4.0 for the evaluation data

## Context and Problem Statement

The repository is public but has no licence, so nobody else has permission to use the code or the evaluation data. It
also holds material that is not the project's to license: text of the acts, and text written by other models. Which
licence applies to what?

## Considered Options

For the code:

* Apache-2.0: permissive, with an explicit patent grant and a `NOTICE` file for attributions
* MIT: permissive and shorter, without an explicit patent grant
* AGPL-3.0: copyleft; whoever runs a changed version as a network service has to offer its source
* No licence: all rights stay reserved

For the questions, key facts, reference answers, adjudication and labels, CC BY 4.0 was the only licence considered.

No option was measured.

## Decision Outcome

Chosen option: "Apache-2.0" for the code and documentation, because it lets others reuse the work with few conditions,
grants patent rights explicitly, and has a place (`NOTICE`) for the EUR-Lex source line. MIT has neither the grant nor
the notice file. The AGPL sets conditions this project does not need, and without a licence the work cannot be reused.

The evaluation data is under CC BY 4.0, because it is a licence for content and data, and it asks for credit.

The data licence stands in `eval/`, next to the data, because GitHub looks for licence files in the repository root and a
second one there can make it show the code licence as unclear.

`eval/LICENSE.md` names what the data licence does not cover:

* the text of the acts (EUR-Lex, © European Union);
* the second annotator's replies and labels, made with a Cohere trial key that does not allow production or commercial
  use (`docs/PROVIDERS.md`, "Cohere");
* responses and drafts written by other models.

### Consequences

* Good, because others can use, change and share the code and the project's own evaluation data on known terms.
* Good, because the files say which parts come from someone else.
* Bad, because one data file can hold parts under different terms. The dataset files carry the second annotator's labels
  in `annotations.secondary`, which the data licence does not cover.
* Bad, because 114 of the 360 questions were drafted by Qwen (`docs/DATASHEET.md`), and much of the other data was
  written by Claude. How far copyright exists in such text is unsettled, so the licence covers it only as far as the
  project holds rights.
* Bad, because the licences given with a published version cannot be withdrawn for that version.

## More Information

* Files: `LICENSE` (unchanged from https://www.apache.org/licenses/LICENSE-2.0.txt), `NOTICE`, `eval/LICENSE.md`, and
  `README.md`, "Licence".
* Terms on model output, checked on 23 Dec 2026 through summaries of the pages, not their full text. Anthropic (consumer
  terms), OpenAI (terms of use) and Groq (services agreement) leave the rights in the output with the user, and Google
  (Gemini API terms) does not claim ownership. No summary showed a ban on publishing output. OpenAI does not allow its
  output to be used to develop competing models.
* `Qwen/Qwen3.8-27B`, which drafted 114 questions, is under Apache-2.0. `qwen2.5:3b`, the local generator, is under the
  Qwen Research License, which allows non-commercial use only.
* Not reviewed: Cohere's terms of use, and the licences of the Python dependencies.
* Related: record 0001 (corpus), 0021 (model providers), 0023 (drafting model), 0024 (second annotation).
* Revisit if a provider's terms turn out to forbid publishing its output, or if code under another licence is added.
