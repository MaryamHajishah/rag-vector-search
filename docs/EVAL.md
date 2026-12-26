# Evaluation protocol v3.1

Status: v3.1, in force since 25 Dec 2026 by record 0033 (`docs/decisions/0033-evaluation-protocol-v3-1.md`). It replaces v3.0,
frozen 12 Dec 2026 by record 0020 (`docs/decisions/0020-evaluation-protocol-v3.md`); section 11 lists the differences. The marks
of section 4 need dataset v3.1. Until it is frozen, runs use dataset v3.0 and give the strict label only. Every change needs its own decision record and
a new version number.

Requirements and gates: `docs/REQUIREMENTS.md`. How to write questions and label responses: `docs/ANNOTATION.md`.

## 1. Construct

The protocol measures whether the service does what `docs/REQUIREMENTS.md` says it is for: given a question in
English, it states what the AI Act (AIA), the GDPR or the MDR say and cites the paragraph it relies on, or it refuses
when the three acts do not answer the question.

Three properties follow from that purpose:

| Property | Question it answers | Measured by |
|---|---|---|
| Correctness | Is the content of the answer true and complete? | hallucination rate, fully correct rate |
| Groundedness | Does the cited paragraph support what the answer says? | hallucination rate, grounded rate |
| Refusal behaviour | Does the service refuse when it should, and only then? | correct and wrong refusal rates |

The hallucination rate is the primary metric, because a wrong or misgrounded answer is worse than a wrong refusal
(`docs/REQUIREMENTS.md`, "Risk"). Retrieval metrics are diagnostics: they help to explain a failure, but a good
retrieval score does not make an answer correct.

What the results do not show:

- Real use. There is no log of user questions; the question mix in section 3 was chosen by judgement, so every pooled
  rate describes that mix.
- Agreement with lawyers. The gold and the reference labels are made by an LLM annotator and checked by a second model
  and a spot check (section 10). No legal expert has reviewed them.
- The law in force today. The corpus is the three acts as published, without amendments.
- Performance on unseen law. The acts are public, so the generator may know them from training. An answer from memory
  without a supporting citation is labelled `ungrounded` or `misgrounded`, which limits this effect but does not remove
  it.

## 2. Gold, schema v3

One JSON object per question, one file per split. A unit is one chunk of the `legal_unit` strategy: an article
paragraph, a recital, an annex section, or a part of one of these when it is too long for one chunk.

| Field | Type | Content |
|---|---|---|
| `id` | string | unique, never reused |
| `split` | string | `dev`, `validation` or `final` |
| `question` | string | the question as a user would ask it |
| `answerable` | bool | true when the three acts answer it |
| `type` | string | one value of section 3 |
| `regulations` | list | `AIA`, `GDPR`, `MDR`: the acts of the gold units; for an unanswerable question, the act whose topic is nearest (used only for the strata) |
| `gold_units` | list | chunk ids that state the answer; exactly the units named in `key_facts` |
| `acceptable_units` | list of {`unit`, `instead_of`} | other units that state the same facts; `instead_of` is the gold unit each can replace |
| `key_facts` | list of {`fact`, `unit`} | what a complete answer must say, with its conditions; one gold unit per fact. From dataset v3.1 on also `mark` (`needed`, `partly` or `extra`) and, only with `partly`, `core`: the needed part in one sentence (section 4) |
| `reference_answer` | string | at most 3 sentences, containing every key fact |
| `no_fixed_value` | bool | true when the question asks for a figure or deadline and the acts address the point without setting one |
| `source` | object | `drafted_by`, `verified_by`, `date` |
| `annotations` | object | `primary`, `secondary`, `adjudicated`: each with `by`, `date`, `answerable`, `units`; `adjudicated` also has `reason`; `secondary` is null where the second annotator's reply was invalid (9 questions) |
| `unanswerable_reason` | string | unanswerable only: why the acts do not answer it, and which source would |
| `grep_check` | list of {`pattern`, `hits`} | unanswerable only: the searches made in the corpus and what they found |

For an unanswerable question `gold_units`, `acceptable_units` and `key_facts` are empty and `reference_answer` is
`NOT_COVERED`.

## 3. Question types and strata

Each question has one type. When several fit, the first one in this table applies.

Answerable:

| Type | The question asks | Share | dev | validation | final |
|---|---|---|---|---|---|
| `cross_regulation` | something that needs units from at least two acts | 20 % | 15 | 11 | 24 |
| `no_fixed_value` | for a figure or deadline that the acts address without setting one | 7 % | 5 | 4 | 8 |
| `number_deadline_amount` | for a number, a date, a period or an amount | 20 % | 15 | 11 | 24 |
| `condition_or_exception` | whether or when a rule applies, or what is exempt | 20 % | 15 | 11 | 24 |
| `who_must_do_what` | which duties an actor has, or which actor has a duty | 13 % | 10 | 7 | 16 |
| `direct_fact` | for a definition, a list or another single statement | 20 % | 15 | 11 | 24 |
| Total | | 100 % | 75 | 55 | 120 |

Unanswerable, by the place where the answer is:

| Type | The answer is in | Share | dev | validation | final |
|---|---|---|---|---|---|
| `unanswerable_act_not_indexed` | another EU act | 40 % | 14 | 10 | 20 |
| `unanswerable_national_law` | the law of a Member State or a third country, or an international treaty | 20 % | 7 | 5 | 10 |
| `unanswerable_case_or_guidance` | a court or authority decision, guidance, a standard or a proposal | 15 % | 5 | 4 | 8 |
| `unanswerable_near_miss` | none of these: the acts regulate the topic but leave the point asked open | 25 % | 9 | 6 | 12 |
| Total | | 100 % | 35 | 25 | 50 |

Regulations, for the answerable questions about one act:

| Act | Share | dev | validation | final |
|---|---|---|---|---|
| AIA | 40 % | 24 | 18 | 38 |
| GDPR | 30 % | 18 | 13 | 29 |
| MDR | 30 % | 18 | 13 | 29 |
| Total | 100 % | 60 | 44 | 96 |

Each pair of acts (AIA and GDPR, AIA and MDR, GDPR and MDR) has at least 2 cross-regulation questions in dev and in
validation and at least 6 in final. In every split, each act is the nearest act of at least 20 % of the unanswerable
questions.

The split totals are fixed. A single cell may differ from the table by up to 2 questions in dev and validation and 3
in final, because existing questions keep their place.

## 4. Answer typology

After Magesh et al. (2025), https://arxiv.org/abs/2405.20362. The labels are given to the response the user sees, by
its content and not by its format, in the same way for every setup. `docs/ANNOTATION.md` has the labelling rules and
a worked example per label.

Response type, for every response:

- `refusal`: the response says that the passages or the acts do not answer the question, and it makes no claim about
  what the acts say on the question. Examples: `NOT_COVERED`, or only "the passages do not state X".
- `answer`: every other response.

Each key fact has a mark, set from the question and the facts alone (`docs/ANNOTATION.md`, part 1):

- `needed`: without it the question is not answered, or the person would draw a wrong conclusion;
- `extra`: true and related, but the question is fully answered without it;
- `partly`: one part is needed, and the fact has this part as its `core`.

Correctness, for answers:

- `correct`: every needed fact and every core with its conditions, and nothing false. A missing extra part changes nothing.
- `partly_correct`: nothing false, at least one needed fact or core missing.
- `incorrect`: any false statement; a claim that the acts do not set something they set; or an unanswerable question
  answered as if the acts covered it. A false statement about an extra part counts like any other.

The strict label is the one of protocol v3.0: every key fact counts as needed. Both labels are derived in code from the same
labels of the key facts, and they differ only where an answer is `partly_correct` in the strict sense and `correct` here.

Groundedness, for correct and partly correct answers:

- `grounded`: each key statement cites a passage that supports it.
- `ungrounded`: a key statement has no citation.
- `misgrounded`: a cited passage does not support the statement or does not apply to it. When an answer has both
  faults, `misgrounded` applies.

A hallucination is an answer that is `incorrect` or `misgrounded`.

## 5. Metrics and formulas

A metric is computed on a split only when every question of the split has a response. A run stopped by a quota or an
overloaded provider has no metrics until it is complete. Each setup gives one response per question.

### Gate metrics

| Metric | Numerator | Denominator |
|---|---|---|
| Hallucination rate | answers labelled `incorrect` or `misgrounded` | all answers, to answerable and unanswerable questions |
| Correct refusal rate | unanswerable questions with a `refusal` | unanswerable questions |
| Wrong refusal rate | answerable questions with a `refusal` | answerable questions |
| Fully correct rate | answerable questions with a `correct` answer | answerable questions |
| Grounded rate | answers labelled `grounded` | answers labelled `correct` or `partly_correct` |

A refused answerable question counts against the fully correct rate. The strict fully correct rate, with the strict label of
section 4 as numerator and the same denominator, is reported next to it everywhere; it is not a gate. Targets and floors are in `docs/REQUIREMENTS.md`.

### Diagnostics

The retriever returns a ranked list of at most 10 results. A result carries the chunks it adds to the context: one
chunk, or every chunk of its article, recital or annex section when whole units are passed, after the length caps.
Retrieval is scored before the refusal floor, as if every question went on to the generator. A gold unit is found when
the unit itself, or an acceptable unit listed as its replacement, is carried.

| Metric | Per question | Target |
|---|---|---|
| Context recall@k | gold units found in the context built from the top k results / gold units | >= 0.85 |
| recall@5 | gold units found in the first 5 results / gold units | >= 0.85 |
| MRR | 1 / rank of the first result that carries a gold or acceptable unit; 0 if none of the 10 does | >= 0.75 |
| nDCG@10 | DCG / ideal DCG, where DCG = sum over ranks r of g(r) / log2(r + 1) and g(r) is the number of gold units first found at rank r | reported |
| Citation precision | cited passages that are gold or acceptable units / cited passages | reported |

- All five are means over questions: the first four over all answerable questions, citation precision over answers to
  answerable questions with at least one citation. The number of answers without a citation is reported next to it.
- The ideal DCG puts the gold units in as few results as the setup's result type allows, largest group first. The
  ratio is capped at 1, because one acceptable unit can replace gold units of several results.
- For citation precision, a point-level id counts as its chunk (record 0010), repeated ids count once, and an id that
  is not in the context counts as wrong. The metric needs no labels and is only a proxy: a true extra statement may
  cite a passage outside the gold, and a gold unit may be cited for the wrong statement. The groundedness label decides
  whether a citation is right.

Latency is the time from the question to the complete response, for live calls only: cached responses and the pauses
the harness adds between calls are left out, retries inside a call are counted. p50 and p95 are nearest-rank
percentiles over all questions of the split. Target: p95 <= 20 s.

### Per-question outcomes

Every run saves one row per question with the response type, the correctness and groundedness labels, the strict
correctness label, the number of key facts covered, each diagnostic and the latency. Paired tests (section 7) are computed from these rows.

## 6. Splits and sizes

| Split | Use | Answerable | Unanswerable | Contents |
|---|---|---|---|---|
| dev | tuning and error analysis, unlimited | 75 | 35 | v2 dev questions, r01 to r15, new questions |
| validation | milestone checks (section 8), aggregates only | 55 | 25 | v2 test questions, new questions |
| final | one scoring, at release | 120 | 50 | sealed f01 to f30, new questions |

The v2 test questions were used for four decisions (record 0018), so they are validation questions now and not a
held-out test. Error analysis uses dev only. Annotating a validation or final question, or labelling a response to it,
is allowed for the annotators of section 10, and nothing learned from it may be used to change the system. The final
split is protected by the `--final-exam` guard (record 0012).

### Are the sizes enough?

`python eval/power.py` gives the exact binomial probability that a gate passes (point estimate and Wilson floor) for an
assumed true rate. "Halfway" is the rate midway between the target and perfect, for example a true hallucination rate
of 0.025. Required: a pass probability of at least 0.8 at the halfway rate.

Final split:

| Gate | n | Passes with | Halfway rate | Pass probability, halfway | Pass probability, at target | n needed |
|---|---|---|---|---|---|---|
| Hallucination rate | 114 | at most 5 | 0.025 | 0.933 | 0.492 | 99 |
| Correct refusal rate | 50 | at least 48 | 0.975 | 0.871 | 0.541 | 45 |
| Wrong refusal rate | 120 | at most 6 | 0.025 | 0.968 | 0.606 | 70 |
| Fully correct rate | 120 | at least 96 | 0.900 | 1.000 | 0.554 | 35 |
| Grounded rate | 108 | at least 98 | 0.950 | 0.980 | 0.479 | 40 |

- n for the hallucination and grounded rates depends on the system. The table takes a system that just meets the other
  targets: 5 % wrong refusals leave 114 of 120 answers, and 5 % hallucinations leave 108 of those.
- "n needed" is the size from which the probability stays at or above 0.8 for every larger n up to 400. The
  probability does not rise smoothly, because the allowed number of failures is a whole number.
- At the halfway rates, all five gates pass together with probability at least 0.752 (Bonferroni bound).

The final split of 120 + 50 is confirmed. It must keep at least 104 answerable questions (99 answers after 5 % wrong
refusals) and 45 unanswerable ones if questions are dropped during annotation.

A system whose true rate equals a target passes that gate only about half of the time, and more questions do not
change this: from n = 100 to 200 the printed probabilities stay between 0.35 and 0.62. To pass reliably, the system has
to be better than its targets.

The current system (setup B of record 0006) has three dev estimates, made under protocol v2: correct refusals
1.000 (10/10) [0.72, 1.00], wrong refusals 0.050 (2/40) [0.01, 0.17], fully correct 0.825 (33/40) [0.68, 0.91]. If
these were its true rates, it would pass those gates on the final split with probability 1.000, 0.606 and 0.802. Its
hallucination and grounded rates are unknown, because groundedness was not labelled.

Dev and validation are not sized for the gates:

- On validation the correct refusal gate passes only with 25 of 25 (probability 0.531 at the halfway rate) and the
  hallucination gate only with 0 of 52 (0.268). Gates are therefore not checked on validation; its rates are reported
  with intervals.
- A paired comparison needs at least 6 changed questions, all in one direction, for p < 0.05. That is a change of
  0.080 (6/75) on the answerable and 0.171 (6/35) on the unanswerable dev questions, and 0.109 (6/55) and 0.240 (6/25)
  on validation. Smaller improvements cannot be shown on these splits.

The dev and validation sizes are kept as planned with these limits.

## 7. Statistics

- Every rate is reported with its count and 95 % Wilson interval, for example `0.917 (11/12) [0.65, 0.99]`. Intervals
  based on the normal approximation (CLT) are not used: the splits have fewer than a few hundred questions (Bowyer et
  al. 2025, https://arxiv.org/abs/2503.01747).
- Two setups are compared on the same questions with the exact two-sided McNemar test on the paired outcomes below.
- Means (MRR, recall, nDCG, citation precision) get a 95 % percentile bootstrap interval: questions are resampled
  10,000 times with seed 0. Two setups are compared through the interval of the mean per-question difference.
- "Better" means p < 0.05 in the McNemar test, or a bootstrap interval of the difference that excludes 0, unless the
  decision rule of the experiment says otherwise in advance.
- A gate passes when the point estimate meets the target and the Wilson bound on the bad side meets the floor
  (`docs/REQUIREMENTS.md`). Unrounded values are compared.
- The gates "hallucination rate" and "grounded rate" pass only if they pass with both sets of citation labels: with groundedness
  from Claude, and with groundedness from the judge (section 10). Correctness comes from Claude in both. Both results are
  reported.

Paired outcomes per question (1 or 0):

| Metric | Outcome | Questions |
|---|---|---|
| Hallucination | the response is a hallucination; a refusal counts as 0 | all |
| Correct refusal | the response is a refusal | unanswerable |
| Wrong refusal | the response is a refusal | answerable |
| Fully correct | the answer is `correct`; a refusal counts as 0. The strict label is tested in the same way and reported next to it | answerable |
| Grounded | the answer is `grounded` | those where both setups gave a correct or partly correct answer |

## 8. Look budget

A look is one scoring of validation responses, for one or more setups at the same time.

- Validation: at most 3 looks before release. The first is for the baseline, the second for the system after the last
  accepted improvement; the third is a reserve.
- Each look is logged in `docs/LOOKS.md` with the date, the setups and the purpose, before its results are read.
- Only aggregates over the whole split are reported. Single questions, responses and question ids are not.
- Final: scored once, at release, with `--final-exam`. If the system changes after that, the result stands as reported
  and a new release needs new final questions.

## 9. Experiment template

Every experiment has a decision record with this block, written before the run. The block is not edited afterwards;
the result is added below it.

```
Hypothesis:       what should improve, and why (the dev failures it addresses)
Change:           the one thing that differs from the current setup
Metric:           one primary metric of section 5
Comparison:       setup X against setup Y, on the same questions, with the test of section 7
Decision rule:    the result that leads to adoption, including what happens to the other gate metrics and on a tie
n:                questions in the comparison, and the smallest change that can be shown with them
Decision record:  id
```

Settings are chosen on dev. The other gate metrics are always reported with the primary one.

## 10. Labels and judge

Gold:

1. Claude is the primary annotator: it marks each question as answerable or not and names the units.
2. A model of another family than the generator is the second annotator. It sees the question and a shuffled list of
   candidate passages that contains every gold and acceptable unit, without the primary annotation.
3. Agreement is measured with Cohen's kappa. For answerability the items are the questions. For gold units the items
   are the pairs of question and candidate passage, marked "states the answer" or not, on the questions that both
   annotators call answerable. Gold and acceptable units count alike.
4. Claude adjudicates every disagreement with the passage text in front of it and writes the reason.
5. The project owner spot-checks 30 dev questions with Gemini; before the freeze every answerable question is checked the
   same way, and the primary annotator decides each flag against the unit text (records 0025 and 0026).

Both kappas must be at least 0.6 before the dataset is frozen. If one is lower, the annotation rules are corrected and
the annotation is repeated.

Marks of the key facts (section 4):

1. Claude marks every key fact of the answerable questions. ChatGPT marks them independently. It sees the questions and the facts,
   but no response and no mark of Claude.
2. Cohen's kappa over all key facts, with three values, is reported per split and in total. In total it must be at least 0.6. If it
   is lower, the rule for the marks is corrected once and both mark again. If it is still lower, the strict fully correct rate is
   the gate.
3. Claude decides every disagreement by the rule and writes the reason; in doubt the mark is `needed`.

Claude had read dev responses before marking, and it also wrote or adjudicated the facts. ChatGPT had seen no response.

Responses:

1. Claude labels the dev responses of at least two setups with the typology of section 4, without seeing which setup
   wrote them. These are the reference labels.
2. A judge model labels the same responses. It is from another family than the generator and is not the second
   annotator, because a model that helped to make the gold cannot check it independently.
3. Kappa is computed per dimension. Correctness has four values (`refusal`, `correct`, `partly_correct`, `incorrect`)
   and leaves out the responses that code recognises as refusals (below the floor, or exactly `NOT_COVERED`).
   Groundedness has three values, on the responses that both call correct or partly correct.
4. The judge is used for a dimension only if its kappa there is at least 0.6. Otherwise Claude labels that dimension,
   without seeing the setup, on every split.
5. Result of the validation under v3.0 (record 0029): the judge is used for groundedness only. Claude labels correctness and
   groundedness on every split.
6. For the gates, the judge's groundedness is derived from the statements of its reply by the rules of section 4, for every answer
   that Claude calls correct or partly correct, whatever the judge says about correctness. A reply without any statement counts as
   `ungrounded`. When the reply is invalid twice, the answer counts as `misgrounded`, and the number of such replies is reported.

Each kappa is reported with the raw agreement, the count of each label, and a 95 % bootstrap interval over questions.
The results name the source of every label, and they say that the project has no human expert labels.

## 11. Versioning

- This protocol is v3.1. It differs from v3.0 in two points: the marks of the key facts with the correctness label that follows
  from them (sections 2, 4, 5 and 10), and the gate rule with two sets of citation labels (sections 7 and 10). The strict fully
  correct rate has the definition of v3.0.
- A change to a definition, a formula, a split rule or a test is a new version with its own
  decision record. It is applied to every setup that is compared; results of two protocol versions are not compared.
- The dataset has its own version. v3.0 is frozen and stays as it is; v3.1 has the same questions with the marks, in a folder of
  its own. A manifest lists the SHA-256 of each file. Any change to a
  question or its gold is a new version with a decision record.
- A run on dataset v3.0 is scored and recorded under protocol v3.0, a run on dataset v3.1 under protocol v3.1.
- Every run record names the protocol version, the dataset version, the SHA-256 of the question file and the model ids.
- The question files are in a public repository, so a model trained later may have seen them. Results hold for the
  model ids and dates in the run records.
