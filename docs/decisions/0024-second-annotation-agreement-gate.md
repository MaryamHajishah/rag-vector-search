---
status: accepted
date: 2026-12-21
decision-makers: Maryam Hajishah
---

# Second annotation of the gold: candidates, instructions and agreement gate

## Context and Problem Statement

The 360 questions of dataset v3.0-draft.3 have one annotator, Claude, who also wrote part of them. `docs/EVAL.md`
(section 10) asks for a second annotator of another family than the generator, who sees the question and a shuffled list
of candidate passages with every gold and acceptable unit in it. Both Cohen's kappas (answerability and gold units) must
be at least 0.6 before the dataset is frozen. Record 0021 names the model. The protocol leaves open how the candidates
are chosen, what the annotator is told, and whether the gate applies per split or to all questions together. These
points are fixed here before the full run.

## Considered Options

* 14 candidates for every question, with every gold and acceptable unit among them, and a gate on the pooled kappas.
* Candidates of variable size, for example the gold units plus a fixed number of others. Rejected: the count would show
  how many gold units there are.
* Candidates from the ranking alone, so that a gold unit can be missing. Rejected: `docs/EVAL.md` requires every gold and
  acceptable unit in the list. In the plain top 14, all of them are present for 48 of 75 answerable questions in dev, 38
  of 55 in validation and 89 of 120 in final (`python eval/gold/second_annotation.py candidates`, 21 Dec 2026).
* A gate per split. Rejected as the gate, because the 80 questions of validation give wide intervals. The kappas per
  split are reported.

## Decision Outcome

Chosen option: "14 candidates for every question, and a gate on the pooled kappas", because the list then shows nothing
about the size of the gold, no gold unit can be missing from it, and the gate rests on all 360 questions.

Annotator: Cohere `command-a-03-2025`, temperature 0, at most 1,000 output tokens, JSON schema output, one request per
question. At most 400 calls are used, so that one full repeat fits into the 1,000 calls a month of the trial key.

Candidates:

1. every gold and acceptable unit of the question (at most 12, the same command);
2. filled up to 14 from the project's hybrid chunk ranking for the question text: bge-base on the configured store
   (pgvector, HNSW) and BM25, 50 chunks each, reciprocal rank fusion with weights 1 and 0.25 as in record 0005, without
   its recital factor and without one result per article;
3. shuffled with the seed `20261221:<question id>` and shown as P1 to P14, with the chunk text.

Instructions: `eval/gold/prompts/second_annotation.txt`, SHA-256
`61ea93a232ce9fa44a376e330c28f592fdc48c237b2768de6e79f5828f36307c`. The annotator marks each passage as stating the
answer or not, then the question as answerable or not. It does not see the primary annotation, the key facts, the
reference answer or the question type. A reply that is not the asked JSON, or does not name every passage exactly once,
is asked once more and then counted as invalid. A reply whose marks contradict its answerability is kept as given and
counted as inconsistent.

Agreement with `annotations.primary`:

* Answerability: Cohen's kappa over the questions.
* Gold units: Cohen's kappa over the pairs of question and candidate, on the questions that both annotators call
  answerable. A candidate is positive for the primary annotator when it is a gold or an acceptable unit.
* Invalid replies are left out of both and counted. Each kappa is reported with the raw agreement, the 2x2 table and a
  95 % percentile bootstrap interval over questions (2,000 resamples, seed 20261221), per split and pooled.

Gate: both pooled kappas are at least 0.6 (point estimates). A split below 0.6 is reported as a limitation in the
datasheet and does not stop the freeze.

If the gate is missed, nothing is adjudicated. The annotation rules and the instructions are corrected from the dev
disagreements, a new record says what changed, and the annotation is repeated once on all splits. If it is met, Claude
adjudicates every disagreement: a different answerability, a different label on a candidate when both say answerable, or
an invalid reply.

Spot check: the project owner checks 30 dev questions with Gemini as an aid, 20 answerable and 10 unanswerable, drawn
with seed 20261221 and spread over the types in proportion to dev (largest remainder). Flagged items are adjudicated too.

### Consequences

* Good, because the rules and the gate are fixed before the full run. Five dev questions were annotated beforehand to
  test the code; all five replies were valid.
* Good, because the second annotator can find units that the primary annotation missed: every candidate gets a mark.
* Bad, because the second annotator judges 14 passages and not the corpus. A unit that states the answer and is neither
  in the primary annotation nor ranked high enough stays unseen, and an unanswerable question is confirmed only against
  the 14 ranked passages.
* Bad, because the fill comes from the project's own retrieval, so a unit that this retrieval misses is less likely to be
  found.
* Bad, because the pairs of one question are not independent, and most candidates are negative for both annotators. Raw
  agreement on units is therefore high by construction; the kappa and its interval over questions are the numbers to read.
* Bad, because the pooled gate can pass while one split is below 0.6.
* Bad, because all questions, validation and final included, are sent to Cohere's API without an opt-out from training.
  Cohere's Data Controls need a payment method on file (seen 21 Dec 2026), which this project never adds (record 0016).
  The trial terms may let Cohere use the questions and passages for training. Therefore no Cohere model may be used as
  generator or judge on this dataset.

## More Information

* Code: `eval/gold/second_annotation.py`, `eval/stats.py` (kappa). Rules: `docs/EVAL.md` section 10, `docs/ANNOTATION.md`
  part 1. Limits of the trial key: `docs/PROVIDERS.md`, "Cohere".
* Related: record 0005 (retrieval), record 0020 (protocol v3), record 0021 (model providers).
* Revisit if the gate is missed, or if the model is withdrawn before all splits are annotated.
