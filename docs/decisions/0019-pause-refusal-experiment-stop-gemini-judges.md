---
status: accepted
date: 2026-12-10
decision-makers: Maryam Hajishah
---

# Pause the refusal experiment on new near-miss questions; stop the Gemini judge runs

Recorded 11 Dec 2026 (retroactive).

## Context and Problem Statement

Two pieces of work were open when the redesign was decided on 10 Dec (record 0018):

* A refusal experiment. The chosen system refused 10 of 10 unanswerable dev questions but 10 of 12 on test
  (`RESULTS.md`, "v2 whole-article context"), and 10 unanswerable dev questions give little signal. Claude wrote
  15 near-miss unanswerable dev questions, r01 to r15, in `eval/questions_refusal_dev.jsonl` (committed
  11 Dec 2026, `6c238e1`), to test refusal fixes on dev: a rule that counts pure "the passages do not state" replies as
  refusals, and a stricter prompt (project notes, 10 Dec 2026).
* Gemini judge runs. `make s15-resume` judges the 37 answered v2 test answers of the one-paragraph setup: 32 were
  judged, 31 of them faithful, when the runs stopped (`eval/results/judge_v2_gemini_inline.jsonl`, field
  `judge_faithful`; the "19 of 37" in `RESULTS.md`, "v2 generator and faithfulness", was the status before the last
  runs on 10 Dec). `RESULTS.md` was corrected on 14 Dec 2026. `make s15b-resume` was to judge the whole-unit setup's test answers after that (`RESULTS.md`, "v2 whole-article context"). Both use `gemini-3.6-flash`.

Should they continue under the old protocol while the evaluation is redone?

## Considered Options

* Finish both: up to 15 generator calls for r01 to r15 and about 59 more for a prompt variant on dev plus r01 to r15
  (project notes, 10 Dec 2026), and at least two more days of judge quota at 20 a day
* Pause the refusal experiment and stop the judge runs

## Decision Outcome

Chosen option: "pause and stop", because the experiment would change the system while the evaluation is being redone
(cause 3 in record 0018), and the judge is from the generator's family and scores under protocol v2, so its numbers
would not count under the new requirements (record 0013).

* The refusal experiment is paused. Its questions r01 to r15 join the dev split of the new dataset. Its rule and its
  prompt were never built.
* `make s15-resume` and `make s15b-resume` are not run again. The 32 judge verdicts stay in
  `eval/results/judge_v2_gemini_inline.jsonl` as a partial result of the old protocol.
* The current system stays as the starting point and is measured again in the baseline phase (record 0018).

### Consequences

* Good, because no quota or time goes into numbers that the new protocol would not use.
* Bad, because there is no faithfulness result for the whole-unit setup's test answers, and the one-paragraph setup's
  stops at 32 of 37.
* Bad, because the quota already spent on the 32 verdicts is not used further.
* Bad, because the refusal weakness seen on test (10 of 12 unanswerable questions refused) stays open until the
  improvement phase.

## More Information

* `eval/s15.py`, `eval/s15b.py` and their Makefile targets stay in the repository for the record of the v2 results.
* Related: record 0006 (whole units), record 0008 (prompt), record 0013 (judge), record 0018 (redesign).
