# Datasheet: gold dataset v3

This datasheet follows the questions of Gebru et al. (2021), "Datasheets for Datasets",
https://arxiv.org/abs/1803.09010. It gives aggregates only: the validation and final questions are held out
(`docs/EVAL.md`, sections 6 and 8). Version described: `v3.0` (`eval/gold/v3/MANIFEST.json`), frozen on 22 Dec 2026
by record 0027 (accepted). It has the same files as the adjudicated `v3.0-rc.1`.

## Motivation

The dataset measures a question-answering service over three EU acts as published in the Official Journal: the AI Act
(Regulation (EU) 2024/1689), the GDPR (Regulation (EU) 2016/679) and the Medical Device Regulation (Regulation (EU)
2017/745). The service has to answer from the right article paragraph, or refuse when the three acts do not answer the
question (`docs/REQUIREMENTS.md`). Each question has its gold at paragraph level, so retrieval and answers can both be
scored against the units that state the answer. The gold of protocol v2 was at article level and missed this
(record 0020). The dataset was built for this project by its owner with model annotators, with no outside funding.

## Composition

360 questions in three files, one per split. One question is one JSON object of schema v3 (`docs/EVAL.md`, section 2):
the question; whether the acts answer it; its type; its acts; its gold units (paragraph-level chunk ids of
`data/chunks/legal_unit.jsonl`); acceptable units that can replace a gold unit (mostly recitals that state the same
facts); key facts, each with the unit that states it; a reference answer of at most three sentences; and the
annotations. An unanswerable question has no units, the reference answer `NOT_COVERED`, the reason the acts do not
answer it, and the corpus searches that back the reason (`grep_check`, counted again on every apply).

| Split | Questions | Answerable | Unanswerable | Use |
|---|---|---|---|---|
| dev | 110 | 75 | 35 | tuning and error analysis |
| validation | 80 | 55 | 25 | at most 3 looks before release, aggregates only (`docs/LOOKS.md`) |
| final | 170 | 120 | 50 | sealed; scored once at release |
| all | 360 | 250 | 110 | |

Questions per type (`docs/EVAL.md`, section 3). Every split is inside the tolerance of its targets.

| Type | dev | validation | final |
|---|---|---|---|
| cross_regulation | 15 | 11 | 24 |
| no_fixed_value | 5 | 4 | 8 |
| number_deadline_amount | 14 | 13 | 25 |
| condition_or_exception | 17 | 11 | 23 |
| who_must_do_what | 10 | 6 | 16 |
| direct_fact | 14 | 10 | 24 |
| unanswerable_act_not_indexed | 14 | 10 | 20 |
| unanswerable_national_law | 7 | 5 | 10 |
| unanswerable_case_or_guidance | 5 | 4 | 8 |
| unanswerable_near_miss | 9 | 6 | 12 |

Acts. Answerable questions with the gold in one act, then cross-regulation questions per pair of acts, then the nearest
act of the unanswerable questions (an unanswerable question can name two; dev has 3 such, validation 1, final 0).

| | dev | validation | final |
|---|---|---|---|
| single act: AI Act | 23 | 18 | 37 |
| single act: GDPR | 19 | 13 | 29 |
| single act: MDR | 18 | 13 | 30 |
| pair: AI Act and GDPR | 4 | 7 | 8 |
| pair: AI Act and MDR | 7 | 2 | 8 |
| pair: GDPR and MDR | 4 | 2 | 8 |
| unanswerable, nearest act AI Act | 15 | 8 | 16 |
| unanswerable, nearest act GDPR | 13 | 10 | 16 |
| unanswerable, nearest act MDR | 10 | 8 | 18 |

Gold units per answerable question: mean 2.00 in dev (at most 9), 1.87 in validation (at most 7), 1.39 in final
(at most 4). Acceptable units: 44, 28 and 17. Key facts per answerable question: mean 2.71, 2.60 and 2.20.

Who drafted the questions (`source.drafted_by`):

| Drafted by | dev | validation | final | all |
|---|---|---|---|---|
| `claude` (the primary annotator) | 33 | 18 | 65 | 116 |
| `claude-code` (same model family) | 50 | 50 | 30 | 130 |
| `qwen/qwen3.8-27b` (record 0023) | 27 | 12 | 75 | 114 |

Every question was verified by `claude` (`source.verified_by`). The questions contain no personal data. They are about
legal texts, and the corpus is the three acts.

## How it was made

1. **Questions.** 145 questions come from protocol v2 (dev, test and the sealed final set). The v2 test split became
   validation, because it had been used for four decisions (record 0020). 215 new questions were added. About half were
   drafted by Qwen from randomly sampled passages, so the primary annotator is not the only author (record 0023); the
   rest were written by the primary annotator for the hard types (cross-regulation, near-miss unanswerable, no fixed
   value). The splits are stratified by type and act (`docs/EVAL.md`, section 3). No two questions have a bge-base
   cosine above 0.95 (highest 0.918).
2. **Primary annotation.** The primary annotator (`claude`) marked every question as answerable or not and named the
   gold and acceptable units, the key facts and the reference answer, under `docs/ANNOTATION.md`. Older questions also
   went through a recital sweep that added recitals stating the same facts as acceptable units. The sweep was blind to
   any system output.
3. **Second annotation** (record 0024). Cohere `command-a-03-2025`, another family than the generator, labelled every
   question blind: answerable or not, and for each of 14 shuffled candidate passages whether it states the answer. The
   candidates always hold every gold and acceptable unit, filled up from the project's hybrid ranking. 9 replies were
   invalid and are left out of the kappas, and 3 were inconsistent. Cohen's kappa, with a 95 % bootstrap interval over
   questions (2,000 resamples), run record `runs/20261221T025654Z-second-annotation.json`:

   | | Answerability kappa | Raw agreement | Gold-unit kappa | Raw agreement |
   |---|---|---|---|---|
   | dev | 0.918 (108 questions) [0.83, 0.98] | 0.963 (104/108) | 0.709 (966 pairs) [0.63, 0.78] | 0.912 (881/966) |
   | validation | 0.859 (77) [0.73, 0.97] | 0.935 (72/77) | 0.698 (658) [0.63, 0.77] | 0.921 (606/658) |
   | final | 0.865 (166) [0.78, 0.94] | 0.940 (156/166) | 0.697 (1,484) [0.63, 0.76] | 0.931 (1,381/1,484) |
   | pooled | 0.880 (351) [0.82, 0.93] | 0.946 (332/351) | 0.703 (3,108) [0.66, 0.74] | 0.923 (2,868/3,108) |

   2x2 tables, pooled (primary, then second): answerability yes-yes 222, yes-no 19, no-yes 0, no-no 110; gold units
   yes-yes 356, yes-no 74, no-yes 166, no-no 2,512. The gate (both pooled kappas at least 0.6) is met, and every split
   is above 0.6 too.
4. **Spot check.** The project owner checked 30 dev questions (20 answerable, 10 unanswerable), with Gemini as an aid.
   Gemini flagged 9 items, all answerable questions from before the new drafts, and all 9 were corrected.
5. **Condition sweep.** The primary annotator then checked the other 85 older answerable questions, clause by clause,
   for scope limits, conditions, exceptions, qualifiers and connectors. 23 were corrected.
6. **Gemini check** (record 0025). All 250 answerable questions went to the Gemini app (model "Neon", thinking "High")
   in 38 parts. 70 flags: 65 accepted, 3 partly accepted, 2 rejected.
7. **ChatGPT checks** (record 0026). The 68 questions corrected after the Gemini check were checked with GPT-6.2 (High):
   20 flags, of which 14 were accepted, 4 partly accepted and 2 rejected. Then all 250 answerable questions were
   checked with GPT-6.3 Astra (High): 69 flags, of which 51 were accepted, 7 partly accepted and 11 rejected.
8. **Adjudication.** The primary annotator decided every second-annotation disagreement and every flag of steps 4 to 7
   against the unit text, under `docs/ANNOTATION.md`. In steps 4 to 7 the models only flagged; every correction was
   written from the unit text. 177 questions have `annotations.adjudicated` (dev 57, validation 40, final 80). Their
   blocks, by the step that opened them: second annotation 138, spot check 1, condition sweep 6, Gemini check 21,
   ChatGPT check 11. A block opened by one step can hold the decisions of later steps on the same question.
   The gold changed for 129 questions (dev 42, validation 33, final 54) and stayed the same for 48. No answerability
   changed. 3 questions were reworded to what their units state. `annotations.primary` keeps the first annotation, and
   `annotations.secondary` keeps the second annotator's labels (null for the 9 invalid replies).

## Limitations

- Small wording errors may remain. The corrections made after the last ChatGPT check were not checked again by
  another model, and each round of checks found errors that the round before had missed.
- No human legal expert labelled or checked the gold. The labels are made by a model and checked by other models and
  by the project owner's spot check.
- The primary annotator wrote 116 of the 360 questions. `claude-code`, of the same model family, drafted 130 and Qwen
  114. The primary annotator verified all of them and also adjudicated every disagreement.
- Agreement is measured against one second annotator. Its labels may share errors with the primary annotation that
  neither kappa can show.
- The questions and candidate passages of every split went to Cohere's API without a training opt-out: the opt-out
  needs a payment method on file, which this project never adds (records 0016 and 0024). No Cohere model may be used
  as generator or judge on this dataset.
- The Gemini check used the generator's family. It sent validation and final items to the Gemini app while the
  account's setting to use chats for training was on (record 0025). A Gemini model released after 22 Dec 2026 may
  have seen these items.
- The ChatGPT checks sent validation and final items to a third provider, with training off. The second check used
  normal chats, so the account's saved memory could have influenced it. The planned judge comes from the same maker
  as ChatGPT (record 0026).
- The gold covers the three acts as published in the Official Journal, in English: no amendments, case law, national
  law or guidance. Unanswerable questions are "not answered by these three texts", not "not answered by EU law".
- The law has changed since. The AI Act was changed by Regulation (EU) 2026/1744, in force since 27 July 2026, and the
  MDR has also been amended, so some reference answers, dates above all, no longer match the law in force. The dataset
  stays on the published text until the final test (record 0032).

## Uses

Evaluation of this project's question-answering setups only, with the protocol of `docs/EVAL.md`. Dev is for tuning
and error analysis. Validation is for at most three looks before release, each logged in `docs/LOOKS.md`, aggregates
only. The final set is sealed and scored once, at release, with `--final-exam`. The dataset is not training data, and
it is not a legal reference.

## Maintenance

After the freeze (record 0027) the three files are fixed by the SHA-256 in `eval/gold/v3/MANIFEST.json`, and a test
fails on any change. A correction after the freeze is a new dataset version with its own decision record. It is
applied to every setup that is compared, and the earlier version stays in the git history.

## Licence

The questions, key facts, reference answers, adjudication and labels are under CC BY 4.0 (`eval/LICENSE.md`; record 0030).
Not covered are the text of the acts (EUR-Lex, © European Union), the second annotator's replies and labels
(Cohere trial key: no production or commercial use) and text written by other models. The dataset is not legal advice.
