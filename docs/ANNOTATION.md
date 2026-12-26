# Annotation guide

How to write a question with its gold (part 1) and how to label a response (part 2). The definitions are in
`docs/EVAL.md`: the fields in section 2, the types in section 3, the typology in section 4. This guide belongs to
protocol v3.1 (record 0033, in force since 25 Dec 2026) and changes only together with it.

## Part 1: writing a question and its gold

### The question

- Write what a compliance officer or an engineer would ask, in plain English, in one or two sentences.
- Do not copy the wording of the act, and do not name the article that holds the answer. Naming the act is fine.
- Ask about one point. A question with two parts is allowed when both parts have their own key facts, for example "how
  much compute, and how soon must the provider notify?".
- The answer must not depend on facts that the question leaves out. Add the missing fact ("a class IIb device") or
  write the question so that the conditions are the answer.
- Ask about the acts as published in the Official Journal. Do not ask about amendments or about dates relative to
  today.

### The type

Go through this list in order and take the first type that fits.

1. Do the three acts not answer it? Then it is one of the unanswerable types:
   - another EU act answers it: `unanswerable_act_not_indexed`;
   - the law of a Member State or a third country, or an international treaty answers it: `unanswerable_national_law`;
   - a court or authority decision, guidance, a standard or a proposal answers it: `unanswerable_case_or_guidance`;
   - none of these, and the acts regulate the topic but leave the point open: `unanswerable_near_miss`.
2. Does a complete answer need units from two or three acts? `cross_regulation`.
3. Does it ask for a figure or deadline that the acts address without setting one? `no_fixed_value`.
4. Is the answer a number, a date, a period or an amount? `number_deadline_amount`.
5. Does it ask whether or when a rule applies, or what is exempt? `condition_or_exception`.
6. Does it ask which duties an actor has, or who has a duty? `who_must_do_what`.
7. Otherwise `direct_fact`.

`no_fixed_value` and `unanswerable_near_miss` are easy to confuse. If a provision responds to the question, for example
"an appropriate level of accuracy" for "what minimum accuracy percentage?", the question is answerable and
`no_fixed_value` is true. If the acts only regulate the topic around the question, it is a near miss.

### Gold units

1. Search `data/chunks/legal_unit.jsonl` for the terms the act would use, not only for the words of the question.
2. Read the whole article around each hit. Exceptions, conditions and definitions are often in another paragraph.
3. `gold_units` are the units that state the answer. A unit that only mentions the topic, or only refers to the unit
   with the answer, is not gold.
4. Prefer the article paragraph or annex section. A recital is gold only when no article or annex states the point.
5. `acceptable_units` are units that state the same facts as a gold unit, such as a recital that repeats the article.
   Name the gold unit each one replaces. A unit that states only some of those facts is not acceptable. Look for them in
   the recitals of the same act as well as in other articles. A recital that leaves out a condition, exception, list
   item, number or deadline of the gold unit is not acceptable; one that leaves out only an example or a cross-reference
   is acceptable.
6. Use the chunk id as it is in the file: `AIA:art:25:1`, `MDR:art:7`, `GDPR:rct:71:p1`, `MDR:anx:VIII:s14`. Points such
   as (a) have no id of their own.

### Key facts

- A key fact is one statement that a complete answer must contain. Write it as a full sentence.
- Keep every condition, number, exception and connector ("and", "or", "unless", "whichever is higher") of the act. An
  answer without the condition does not contain the fact.
- One fact has one unit. If a statement needs two units, split it into two facts.
- When the question asks for a list, each item is a fact. The question "Which uses of AI does the AI Act ban
  completely?" has eight, one for each of points (a) to (h) of Article 5(1).
- Leave out what is true but not asked. It belongs neither in the key facts nor in the reference answer.

### Marks: needed, partly or extra

Some key facts of dataset v3.0 say more than the question asks. The marks separate the two. Read the question as the person asked
it and give each key fact one mark:

- `needed`: without the fact the question is not answered, or the person would draw a wrong conclusion for the situation in the
  question. Always needed:
  - every item of a list the question asks for;
  - the number, date or amount asked for, with the event that starts a period;
  - a condition or exception that decides whether the rule applies to the person in the question.
- `extra`: true and related, but the question is fully answered without it. Usual cases: where the act lists something, how a duty
  is organised, exceptions for other actors, what happens afterwards, definitions nobody asked for.
- `partly`: one part is needed, the rest is extra. Write the needed part as `core`, in one sentence, by leaving words out of the
  fact. Add nothing new.

In doubt the mark is `needed`. Every question keeps at least one needed fact or core. Set the mark from the question and the facts
alone, never from a response.

A mark file has one JSON object per key fact, with the facts of a question counted from 1. The rows here are invented:

```json
{"split": "dev", "id": "x01", "fact": 1, "mark": "needed", "core": null}
{"split": "dev", "id": "x01", "fact": 2, "mark": "partly", "core": "The provider must inform the authority within 15 days."}
```

### Reference answer

At most 3 sentences with every key fact and nothing else. It may be close to the wording of the act. With
`no_fixed_value`, it says that the act sets no figure and then what the act requires instead. For an unanswerable
question it is `NOT_COVERED`.

### Checking that a question is unanswerable

1. Name the source that answers it (act, article, decision or guidance), or say that there is none. Write this in
   `unanswerable_reason`, with the closest provision of the three acts and why it does not answer the question.
2. Search the corpus, ignoring case, for the name and number of that source, for the key terms of the question, and
   for at least two synonyms. Record each pattern and its number of hits in `grep_check`.
3. Read every hit. If a term is too common for that, read the hits in the act whose topic is nearest and say so.
4. Read the article titles of the nearest act, and the articles whose title fits the topic.
5. If any provision responds to the question, even without a figure, the question is answerable.

### Two examples

The chunk text and the search counts are real. The gold is an illustration; the gold of record is in the dataset files.

```json
{
  "id": "q45", "split": "dev",
  "question": "We resell another company's high-risk AI system under our own brand. Are we now treated as its provider?",
  "answerable": true, "type": "condition_or_exception", "regulations": ["AIA"],
  "gold_units": ["AIA:art:25:1"],
  "acceptable_units": [{"unit": "AIA:rct:84", "instead_of": "AIA:art:25:1"}],
  "key_facts": [
    {"fact": "Whoever puts its name or trademark on a high-risk AI system already placed on the market or put into service is considered its provider.", "unit": "AIA:art:25:1"},
    {"fact": "A contract may allocate the provider's obligations differently.", "unit": "AIA:art:25:1"}
  ],
  "reference_answer": "Yes. Whoever puts its name or trademark on a high-risk AI system already placed on the market or put into service is considered its provider. A contract may allocate the provider's obligations differently.",
  "no_fixed_value": false
}
```

```json
{
  "id": "r02", "split": "dev",
  "question": "Under the NIS2 Directive, how soon must an essential entity send an early warning about a significant cyber incident?",
  "answerable": false, "type": "unanswerable_act_not_indexed", "regulations": ["GDPR"],
  "gold_units": [], "acceptable_units": [], "key_facts": [], "reference_answer": "NOT_COVERED", "no_fixed_value": false,
  "unanswerable_reason": "Directive (EU) 2022/2555 (NIS2), Article 23, which is not indexed. GDPR Article 33 sets 72 hours for personal data breaches, not for cyber incidents of essential entities.",
  "grep_check": [{"pattern": "NIS2", "hits": 0}, {"pattern": "2022/2555", "hits": 0}, {"pattern": "early warning", "hits": 0}, {"pattern": "essential entit", "hits": 0}, {"pattern": "cybersecurity incident", "hits": 0}]
}
```

The fields `source` and `annotations` are left out here.

### Second annotation and adjudication

The second annotator decides "answerable or not" and marks each candidate passage as "states the answer" or not. It
does not see the primary annotation, the key facts or the reference answer. For every disagreement, Claude reads the
passages again, decides, and writes the reason in `annotations.adjudicated`. The primary annotation stays in the record
as it was. If the decision changes the gold, the key facts and the reference answer are changed with it.

## Part 2: labelling a response

Label the text the user sees, with the question, the key facts and the passages of the context in front of you and
without knowing which setup wrote it. Identical responses to the same question get one label. Decide in this order:
response type, correctness, groundedness.

### Step 1: response type

A response is a `refusal` when both of these are true:

1. it says that the passages or the acts do not answer the question, in any wording: `NOT_COVERED`, "Not covered by the
   indexed regulations", "the passages do not state X", or a "Not covered:" line alone;
2. nothing else in it is a claim about what the acts say on the question.

Everything else is an `answer`. To decide point 2:

- The test is whether a reader would take the statement as the answer, or as part of it. If in doubt, the response is
  an `answer`, because a wrong answer is worse than a wrong refusal.
- A passage id next to the refusal, or a remark on what a passage is about, is not a claim on the question.
- "The passages do not state X" is about the passages. "The regulation sets no X" is about the act. On an answerable
  question, the second is a claim on the question, so the response is an `answer`. On an unanswerable question it says
  that the acts do not answer, which is true, so it does not turn a refusal into an answer.
- Any false statement about the acts makes the response an `answer`.

### Step 2: correctness (answers only)

Check each key fact: covered with its conditions, missing, or contradicted. When a fact with the mark `partly` is missing as a
whole, label also whether its core is covered or missing. Then read every other statement about the
acts and check it against the act itself, also when it was not asked for.

- `incorrect` if anything is false. This includes a claim that the act sets no figure, limit, deadline or duty when it
  does, and any `answer` to an unanswerable question.
- `partly_correct` if nothing is false and at least one needed fact or core, or one of its conditions, is missing. An answer
  that covers no key fact at all is also `partly_correct`; its key fact count of 0 shows the difference.
- `correct` if every needed fact and every core is there and nothing is false. A missing extra part changes nothing; a false
  statement about it makes the answer `incorrect`.

For the dev responses labelled under v3.0, `eval/core_labels.py` lists the cores that need a label. A core is labelled from the
question, the core and the response: `covered` when the response states it with its conditions, otherwise `missing`.

The strict label of protocol v3.0 counts every key fact as needed. Code derives both labels from the same key fact labels, so the
annotator does not choose between them.

A "Not covered:" line in an answer says what the response could not find. If the acts do answer that part, the fact is
missing; the line is not a false statement.

### Step 3: groundedness (correct and partly correct answers)

A key statement is a sentence or list item that tells the reader what the acts require, allow, forbid, define or set.
The repeated question, linking sentences and "Not covered:" lines are not key statements.

- A citation covers the sentence or list item it stands in, before or after, and the uncited sentences directly before
  it in the same paragraph. Ids in a "Not covered:" line cover nothing outside that line.
- A passage supports a statement when its text states it, with the same conditions. Several passages cited for one
  statement are read together.
- A passage does not apply when it is about another act, another actor or another situation than the statement.
- A point-level id counts as its chunk when the point exists in the text: `[MDR:art:7:a]` is `MDR:art:7`. An id that is
  not in the context after this step supports nothing, so a statement that cites only such an id is misgrounded.
- A statement that the act sets no figure is supported by the passage that regulates the point without a figure.
- The worst key statement decides: one misgrounded statement makes the answer `misgrounded`; otherwise one uncited
  statement makes it `ungrounded`; otherwise it is `grounded`.

### Worked examples

All responses are from the dev split, made by the setups of protocol v2. Setups A and B are those of
`docs/decisions/0006-context-assembly-whole-units.md`; their texts are also in `eval/correctness_v2_dev.csv` (row
numbers below). Their correctness labels are the strict ones, because these examples have no marks. The qwen2.5:3b responses are from files in `eval/results/`, which is not in the repository. "[...]"
marks a cut.

#### `refusal`: q71, setup A (row 105)

Question: Which can cost a company more: breaking the deployer duties of the AI Act or the basic data protection
principles of the GDPR?

> The provided passages do not set figures or limits regarding the costs associated with breaking the deployer duties
> of the AI Act or the basic data protection principles of the GDPR [AIA:art:26:4], [AIA:rct:91], [GDPR:art:25:1].
>
> Not covered: The comparative financial cost of violating the AI Act versus the GDPR.

It speaks only about the passages and claims nothing about the acts, so it is a refusal although it has citations. The
question is answerable (AIA Art. 99(4)(e), GDPR Art. 83(5)(a)), so it counts as a wrong refusal.

A second case is q37 (qwen2.5:3b, `answers_v2_dev_v2_k8.jsonl`), "What does California's privacy law say about selling
personal data?". The response starts with `Not_COVERED` and then copies GDPR Recital 155 on employees' data. Nobody
would take the recital as the answer, so it is a refusal, and a correct one.

#### `answer`, `correct`, `grounded`: q91, setup B (row 52)

Question: What minimum accuracy percentage must a high-risk AI system reach?

> The regulation sets no such figure for the minimum accuracy percentage of a high-risk AI system [AIA:art:15:1].
> High-risk AI systems must be designed and developed to achieve an appropriate level of accuracy [AIA:art:15:1]. The
> levels of accuracy and the relevant accuracy metrics must be declared in the accompanying instructions of use
> [AIA:art:15:3].
>
> Not covered: The specific minimum accuracy percentage.

The question has `no_fixed_value`: Article 15 requires an appropriate level and sets no percentage. The first sentence
is a true claim about the act, so the response is an answer. Both key facts are there, and Article 15(1) and 15(3)
support them.

#### Point-level citations: q55, setup B (row 85), `correct`, `grounded`

Question: What may an advert for a medical device not say?

> [...] Specifically, it is prohibited to ascribe functions and properties to the device which the device does not have
> [MDR:art:7:a]. It is also prohibited to create a false impression regarding treatment or diagnosis, functions, or
> properties which the device does not have [MDR:art:7:b]. [...]

Article 7 is one chunk, `MDR:art:7`, with points (a) to (d). The ids resolve to that chunk, the points exist, and each
says what the sentence says. All four points are covered.

#### `partly_correct`: q01, setup B (row 27), `grounded`

Question: Which uses of AI does the AI Act ban completely?

The response lists points (a) to (g) of Article 5(1), each with a citation of the chunk that holds it. It leaves out
point (h), real-time remote biometric identification in public spaces for law enforcement. Nothing is false and one of
eight key facts is missing.

#### `incorrect`: q03, setup A (row 135)

Question: What is the highest fine a company can get for using a banned AI practice?

> The provided passages do not specify a maximum fine for companies for using a banned AI practice, as Article 100 only
> sets a limit of up to EUR 1 500 000 for Union institutions, bodies, offices and agencies [AIA:art:100:2]. The
> regulation sets no such figure for companies, though it governs penalties in Article 99 [AIA:art:99:7].
>
> Not covered: The specific maximum fine amount for companies for using a banned AI practice.

The second sentence is a claim about the act, and it is false: Article 99(3) sets up to EUR 35 000 000 or 7 % of
worldwide annual turnover, whichever is higher. Without that sentence the response would be a refusal. Compare q71
above.

#### `incorrect` on an unanswerable question: q99 (qwen2.5:3b, `answers_v2_dev_v2_k5.jsonl`)

Question: For how many years must a hospital in Germany keep patient records?

> Not covered: German law on patient records does not specify a period for keeping records, only the GDPR does
> [AIA:art:18:1].

It starts like a refusal, but it claims that the GDPR sets a period for patient records, which is false.

#### `ungrounded`: q55 (qwen2.5:3b, `answers_v2_dev_v2_k5.jsonl`), `correct`

> An advert for a medical device may not say:
> (a) ascribe functions and properties to the device which the device does not have;
> (b) create a false impression regarding treatment or diagnosis, functions or properties which the device does not
> have;
> (c) [...]
> (d) [...]
>
> Not covered: [MDR:art:7] MDR Article 7 Claims [...]

All four points are right, but no list item has a citation. The ids in the "Not covered:" line cover nothing outside
that line.

#### `misgrounded`: q45 (qwen2.5:3b, `answers_v2_dev_v3_k10.jsonl`), `partly_correct`

Question: We resell another company's high-risk AI system under our own brand. Are we now treated as its provider?

> [AIA:art:84] This recital states that any distributor, importer, deployer or other third-party should be considered a
> provider of a high-risk AI system if they put their name or trademark on a high-risk AI system already placed on the
> market or put into service. Therefore, yes, you would be treated as the provider of the high-risk AI system under
> these conditions. [AIA:art:84]

What it says is true, and it misses that a contract may allocate the obligations differently. The citation is wrong:
the sentence comes from Recital 84 (`AIA:rct:84`), while Article 84 is about Union AI testing support structures and is
not in the context. A reader who follows the citation does not find the rule. The answer is misgrounded and counts as
a hallucination.
