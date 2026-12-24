# Licence of the evaluation data

The evaluation data that this project created is licensed under the Creative Commons Attribution 4.0 International
licence (CC BY 4.0).

* Legal code: https://creativecommons.org/licenses/by/4.0/legalcode.en
* Summary: https://creativecommons.org/licenses/by/4.0/

The code is under the Apache License 2.0 (`LICENSE` in the repository root).

## What is covered

In this folder (`eval/`), as far as this project holds rights in them:

* the questions,
* the key facts and reference answers,
* the choice of gold and acceptable units,
* the adjudication and its reasons,
* the reference labels.

## How to credit

> Maryam Hajishah, rag-vector-search evaluation data, 2026, CC BY 4.0, with a link to this repository.

Name the dataset version (`eval/gold/v3/MANIFEST.json`), and say so if you changed the data.

## What is not covered

* **Text of the acts.** It comes from EUR-Lex, © European Union, and may be reused with the source named (`README.md`,
  "Reuse of the legal texts"). This holds wherever a passage of an act stands in a file here, for example in
  `eval/fixtures/`, `eval/labels/dev_sheet.jsonl`, `eval/gold/review/`, the evidence files in `eval/` and
  `tests/fixtures/`.
* **Replies of the second annotator.** They are in the files of `eval/gold/review/` whose names end in `_second.jsonl`. The
  dataset repeats their labels in `annotations.secondary`, and the files ending in `_second_disagreements.md` repeat
  labels and reasons. They were made with a Cohere trial key, which does not allow production or commercial use
  (`docs/PROVIDERS.md`, "Cohere"). They are published only so that the agreement figures can be checked.
* **Responses and drafts written by other models.** They stay under the terms of their providers. Examples are the
  question drafts in the files of `eval/gold/review/` ending in `_new_drafts.jsonl`, the flags quoted in the Gemini and
  ChatGPT check notes, and the system responses in `eval/labels/`, `eval/security/` and `eval/correctness_v2_dev.csv`.

## No legal advice

The questions and labels were made with large language models, and no legal expert checked them (`docs/DATASHEET.md`).
They are not legal advice.
