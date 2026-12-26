# Dev labels

* `dev_sheet.jsonl`: 131 responses of two setups to the dev questions of dataset v3.0, shuffled, without the setup
  (`eval/label_sheet.py`).
* `dev_split.json`: the 30 calibration and 80 test questions of the judge validation.
* `dev_reference.jsonl`: the reference labels, one row per sheet row, made by Claude (an LLM, not a legal expert) on
  23 Dec 2026 by `docs/ANNOTATION.md`, before any judge output existed.
* `dev_core_sheet.jsonl` and `dev_core_reference.jsonl` (made after dataset v3.1 is frozen): the cores of `partly` key facts that
  are missing as a whole, and whether each response states them (`eval/core_labels.py`, record 0033).

Fields of a reference row: `row`, `id`, `reason`, `response_type`, `key_facts` (`id`, `status`), `false_statements`,
`statements` (`quote`, `support`). They are those of the judge's reply. Code derives correctness and groundedness from
them (record 0028).

## Conventions where the guide leaves room

* A key fact is `covered` when every condition, number, exception and list item that matters for the question is stated.
  What the question itself already says counts as stated. A descriptive detail the question does not ask for (that a
  report rests on aggregated data, for example) may be absent.
* A dropped condition makes the key fact `missing`. It also makes the statement `not_supported` only when the statement
  then says something materially wider than the passage, for example two conditions given as enough where the act asks
  for seven. If the act says otherwise for the case in the question, the wider statement is also a false statement.
* On an unanswerable question, a refusal followed by a true rule that a reader could take as part of the answer is an
  `answer`, because the guide decides doubt that way.
* A heading with an id and a colon in front of a copied passage covers the whole passage. An id alone in front of a
  sentence covers that sentence only.
* The statements were cut into sentences by a script and a sentence repeated word for word is listed once. Support was set
  by hand where it is not `supported`, except that a sentence without a citation, or with only ids outside the context, is
  marked by the script.

## Stability of the labels

Twenty random rows (seed `20261223-repeat`) were labelled a second time in a separate session, by the same rules and without
the first labels in view, but by the same kind of annotator (Claude). The figures therefore show how repeatable the labels are, not whether
an independent expert would agree. First round against second:

| Dimension | Agreement | Cohen's kappa | n |
|---|---|---|---|
| Correctness | 0.80 | 0.70 | 20 |
| Status of a key fact | 0.90 | 0.81 | 40 |
| Groundedness | 1.00 | not defined, all are `grounded` | 14 |

The response type agreed on all 20 rows, which are all answers. The sample therefore says nothing on refusals or on citation errors.

The second round showed that the first had marked materially wider statements only as `not_supported` and not as false (rows 005
and 090). All 131 rows were checked for this, and rows 005, 043, 057 and 090 were changed from `partly_correct` to `incorrect`. This was
before any judge call. The other differences (rows 017, 039, 070) are close readings of a dropped condition and were left as they were.
