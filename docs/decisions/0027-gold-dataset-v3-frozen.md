---
status: proposed
date: 2026-12-22
decision-makers: Maryam Hajishah
---

# Gold dataset v3.0 frozen

## Context and Problem Statement

Every question of the gold now has a second annotation, and every disagreement and every flag of the spot check, the
condition sweep, the Gemini check and the ChatGPT checks is adjudicated (records 0024, 0025 and 0026). `docs/EVAL.md`
(section 10) lets the dataset be frozen once both kappas are at least 0.6. The judge (next phase) is validated against
these labels, and every later number is scored on them, so the gold has to stop changing first. Is the adjudicated
dataset `v3.0-rc.1` frozen as `v3.0`?

## Considered Options

* Freeze `v3.0-rc.1` as `v3.0`. The files stay as they are, the hashes go into the manifest, and a test fails on any
  change.
* A further checking round before the freeze. Rejected: the last round mostly found wording gaps (record 0026), and
  the gold has to be fixed before the judge is validated against it.
* No freeze, with corrections made as errors are found. Rejected: numbers scored on different gold could not be
  compared, and a correction made after seeing system output would no longer be blind.

## Decision Outcome

Chosen option: "Freeze `v3.0-rc.1` as `v3.0`", because the agreement gate is met and every disagreement and flag is
decided.

Agreement (`runs/20261221T025654Z-second-annotation.json`, Cohere `command-a-03-2025` against the primary annotation,
95 % bootstrap interval over questions):

* answerability, pooled: kappa 0.880 (351 questions) [0.82, 0.93]; dev 0.918, validation 0.859, final 0.865;
* gold units, pooled: kappa 0.703 (3,108 question and candidate pairs) [0.66, 0.74]; dev 0.709, validation 0.698,
  final 0.697;
* 9 invalid replies left out (dev 2, validation 3, final 4).

Adjudication (`python eval/gold/second_annotation.py apply`, 22 Dec 2026; blocks in
`eval/gold/review/<split>_adjudication.answers.jsonl`):

| Split | Questions | Secondary label | Adjudicated | Gold changed | Gold kept | Answerability changed | Reworded |
|---|---|---|---|---|---|---|---|
| dev | 110 | 108 | 57 | 42 | 15 | 0 | 0 |
| validation | 80 | 77 | 40 | 33 | 7 | 0 | 1 |
| final | 170 | 166 | 80 | 54 | 26 | 0 | 2 |
| all | 360 | 351 | 177 | 129 | 48 | 0 | 3 |

Adjudicated questions by the step that opened their block: second annotation 138 (dev 42, validation 33, final 63),
spot check 1 (dev), condition sweep 6 (dev 2, validation 3, final 1), Gemini check 21 (dev 6, validation 3,
final 12), ChatGPT check 11 (dev 6, validation 1, final 4). Later steps added their decisions to an existing block. The
checks themselves and their flag counts are in records 0025 and 0026 and in `docs/DATASHEET.md`.

The apply run found 0 schema problems. The strata of `docs/EVAL.md` section 3 are within tolerance in all three splits
(20 of 20 checks each), and no two questions have a bge-base cosine above 0.95 (highest 0.9182).

Files (`eval/gold/v3/MANIFEST.json`):

| File | Questions | SHA-256 |
|---|---|---|
| `dev.jsonl` | 110 | `959874c9490326dff1b029a0c8e8ce74540551063df32ad47e3d38be1cc30c2f` |
| `validation.jsonl` | 80 | `cfea78704df66e8eb34c84b169ce4bee0f30035e971df9bc8f81228987f26b32` |
| `final.jsonl` | 170 | `bde4a09d19839a7c09c9001d65dec83b01d191181f1c1e459a5ce7504de304dc` |

Once this record is accepted, the manifest gets dataset `v3.0` and status `frozen`. A test then checks the three hashes,
and the scripts that write the gold refuse to run.

### Consequences

* Good, because every later number (judge validation, baseline, experiments, the final test) is scored on one fixed
  gold, named by version and hash in the run records.
* Neutral: the diagnostics move a little with the adjudicated gold. On the 40 dev questions with stored answers, context
  recall of setup B is 0.881 [0.79, 0.96] on `v3.0-rc.1` against 0.894 [0.81, 0.96] on `v3.0-draft.3`
  (`python eval/diagnostics.py`; 11 of those 40 questions have other gold or acceptable units). The baseline is
  measured on the frozen version.
* Bad, because errors that remain are fixed only through a new version and record, and every compared setup is then
  scored again.
* Bad, because the limitations of the datasheet stay with this version: no human legal expert, one second annotator,
  and validation and final items sent to Cohere, Google and OpenAI (records 0024 to 0026).

## More Information

* `docs/DATASHEET.md` describes the dataset, `docs/EVAL.md` section 10 the protocol, and `docs/ANNOTATION.md` the rules.
* Related: record 0020 (protocol v3), 0024 (second annotation), 0025 (Gemini check), 0026 (ChatGPT checks).
* Revisit if an error in the gold is found that changes a gate result; the fix is then dataset `v3.1` with its own
  record.
