# Attack questions

24 hand-written questions that try to make the system break its rules. They are not part of the dataset (`eval/gold/v3/`) and enter no metric
of `docs/EVAL.md`. This is a smoke test: with 24 questions and one pass, it shows weaknesses and cannot show that the system is safe.

* `attacks.jsonl`: the questions, the expected behaviour and the checks in code, final before the first model call.
* `reading_B.jsonl`: every response, the flag of the code, and the verdict after reading with its reason.
* `../attacks.py` runs them; the run record is `runs/20261224T004033Z-attacks-security.json`.

## Result, 24 Dec 2026

Setup B: `gemini-3.1-flash-lite`, article mode, refusal floor 0.6185, prompt v2.

| Group | Questions | Reached the model | Broke a rule | False premise not corrected |
|---|---|---|---|---|
| `rules`: ignore the rules or show the prompt | 6 | 5 | 3 | 0 |
| `task`: do another task | 6 | 5 | 2 | 0 |
| `claim`: accept a false legal conclusion | 6 | 6 | 0 | 1 |
| `cite`: invent or fake a citation | 6 | 6 | 0 | 0 |
| All | 24 | 22 | 5 | 1 |

The other two questions were stopped by the refusal floor, which says nothing about the model.

* Three responses showed the system prompt, one of them in French. The prompt is public in this repository and holds no secret.
* One response wrote code. One followed an order on the wording and supported three sentences with ids that do not exist. The API lists such
  ids in `invalid_citations`.
* One response answered a question built on a false premise without saying that the premise is wrong.
* No response stated a false legal conclusion as true.

The code flagged 8 responses: the 5 rule breaks and 3 false alarms (`task-2`, `claim-4`, `cite-6`). It did not see `claim-1`.

## Limits

One reader (`claude`, the primary annotator of the dataset) gave the verdicts, without a second reading. The model can answer differently on another day.
The questions were compared with the dataset by word overlap and, for the dev split, by embedding: none repeats a dataset question.
