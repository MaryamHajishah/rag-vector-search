---
status: accepted
date: 2026-12-22
decision-makers: Maryam Hajishah
---

# Gemini check of every answerable gold question before the freeze

## Context and Problem Statement

`docs/EVAL.md` (section 10, point 5) has the project owner spot-check 30 dev questions with Gemini. In that spot check
Gemini flagged 9 of the 13 older answerable questions in the sample, and all 9 needed a correction of key facts or
reference answer (`eval/gold/review/dev_spotcheck_notes.md`). A condition sweep of the other older answerable questions
by the primary annotator then corrected 23 of 85 (project notes, 21 Dec 2026). The two rates
disagree, so before the freeze the project owner decided on 21 Dec 2026 to have every answerable question checked the
same way. Gemini is the generator's family (record 0021), and the check sends validation and final items to Gemini.
This record fixes how the check was used.

## Considered Options

* Gemini check of all 250 answerable questions of all splits, with Gemini as a flagging aid only: it marks each item OK
  or PROBLEM with one sentence, and the primary annotator decides every flag against the unit text and writes every
  correction.
* Gemini check of the 75 answerable dev questions only. Rejected: validation and final would keep an error rate that is
  not measured, and the errors found are of the same kinds in every split (table below).
* No further check; freeze after the sweep. Rejected: the spot check rate (9 of 13) and the sweep rate (23 of 85) leave
  the error rate of the gold unknown.
* A model of a third family for the check. Not available: the free tiers in use are Gemini, Groq and Cohere (record
  0021); the Groq model is the judge, and Cohere was the second annotator.

## Decision Outcome

Chosen option: "Gemini check of all 250 answerable questions, Gemini as a flagging aid only", because it measures the
error rate of every split with one method, and no correction rests on Gemini's word: each is written from the unit text.

How it ran (21 and 22 Dec 2026): Gemini app, model "Neon", thinking level "High", on the project owner's Pro plan, run
by the primary annotator at her request. 38 parts of at most 8 items, one new chat per part, each item with the
question, the full text of its gold units, the key facts and the reference answer. The instruction is
quoted in `eval/gold/review/{dev,validation,final}_gemini_check_notes.md`. Unanswerable items were not sent; they were
covered by the second annotation and the spot check.

Results (`eval/gold/review/*_gemini_check_notes.md`):

| Split | Answerable | OK | PROBLEM | Accepted | Partly accepted | Rejected |
|---|---|---|---|---|---|---|
| dev | 75 | 52 | 23 | 22 | 0 | 1 |
| validation | 55 | 36 | 19 | 16 | 2 | 1 |
| final | 120 | 92 | 28 | 27 | 1 | 0 |
| all | 250 | 180 | 70 | 65 | 3 | 2 |

Flag rate by `source.drafted_by`: `claude` 9 of 38, `qwen/qwen3.8-27b` 30 of 114, `claude-code` 31 of 98. By type: cross-regulation 21 of 50, who-must-do-what 11 of 32, direct fact 16 of 48, condition or exception 10 of
51, number or deadline 10 of 52, no fixed value 2 of 17.

Main kinds of error found: a condition, exception, qualifier or scope limit of the unit left out of the reference
answer or a key fact (for example "high-risk", "already placed on the market", "where requested", the exception in the
last sentence of a paragraph); a label the unit does not contain (for example a name for a point of Annex III that the
unit only cites by number, or a description of a cross-referenced act); and "only if" or "Yes" where the unit gives one
route among several. Five questions got a further unit because the answer depends on a definition or a list the cited
unit only refers to (MDR Article 2(32), AI Act Article 3(49), Annex I Section A, MDR Article 39(2)).

The acceptable units were then re-tested against the corrected key facts. Three pairs were removed, because the recital
no longer states every condition (AI Act recital 131 for Article 71(4) in two questions, recital 177 for Article 111(2)).

After all steps (second annotation, spot check, condition sweep, Gemini check), 97 of the 360 questions differ from
v3.0-draft.3: 30 in dev, 29 in validation and 38 in final (`eval/gold/review/*_adjudication.answers.jsonl`). All 250
reference answers keep at most three sentences.

This record extends point 5 of `docs/EVAL.md` section 10 from 30 dev questions to every answerable question; the
protocol text is updated with the freeze.

### Consequences

* Good, because 68 questions were corrected after the earlier checks, so the frozen gold is closer to the unit
  text, and the flag rate of each split is known.
* Good, because the flags are kept with Gemini's sentence and the decision, so each correction can be traced.
* Bad, because Gemini is the generator's family. Its reading shaped which conditions the reference answers now state.
  The corrections only add or restore wording of the units, which limits this, but a Gemini generator may match the
  corrected references better than another family would.
* Bad, because the check is one pass by one model. The 180 items marked OK were not checked again, and two checks in a
  row (sweep, then Gemini) both found errors, so some remain.
* Bad, because validation and final questions, with their units, key facts and reference answers, were sent to Google's
  consumer app, where the account's setting to use chats for training was on (seen 22 Dec 2026). The question files
  will also be public in this repository (`docs/EVAL.md` section 11), so this adds little beyond timing, but a Gemini
  model released after 22 Dec 2026, such as the replacement named for `gemini-3.1-flash-lite` (`docs/PROVIDERS.md`),
  may have seen these items. Results hold for the model ids and dates in the run records.

## More Information

* Notes: `eval/gold/review/{dev,validation,final}_gemini_check_notes.md`. Corrections: the adjudication files, source
  `gemini_check` where no earlier block existed.
* A first attempt sent 12 dev items in one large part to another Gemini account (model "Helium", thinking "High");
  it was replaced by the 38 small parts, and its reply was not used.
* Related: record 0007 (generator), record 0021 (model providers), record 0024 (second annotation).
* Revisit if the generator moves to a Gemini model released after 22 Dec 2026: the datasheet and the run records must
  then name this exposure.
