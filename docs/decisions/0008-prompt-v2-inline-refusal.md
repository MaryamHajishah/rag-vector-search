---
status: accepted
date: 2026-12-10
decision-makers: Maryam Hajishah
---

# Prompt v2 with inline refusal; prompts v3 and v4 rejected

Recorded 11 Dec 2026 (retroactive).

## Context and Problem Statement

Prompt v1 told the model to answer only from the context, cite every claim and reply `NOT_COVERED` when the context
does not answer. With it the model refused whole questions when the passages covered only part of them: 11 of 40
answerable dev questions were refused with qwen2.5:3b (`RESULTS.md`, "v2 refusals and prompt"). Which instructions
should the generator get, and should a separate call decide whether the passages are enough?

## Considered Options

Prompt v2 answers the covered part and ends with a "Not covered:" line (a partial answer, counted as answered),
keeps conditions and numbers as the passage states them, cites after every sentence, retries once when an answer has
no citation, and replies `NOT_COVERED` only when no passage is relevant (`RESULTS.md`, "v2 refusals and prompt").

Dev split of eval set v2 (40 answerable, 10 unanswerable):

| Option | Setup | Correct refusals | Wrong refusals | Citation correctness | Source (`RESULTS.md`) |
|---|---|---|---|---|---|
| v1 | qwen, k 5, no floor | 1.000 (10/10) | 0.275 (11/40) | 0.552 (16/29) | "v2 refusals and prompt" |
| v2, inline | qwen, k 10, floor 0.6185 | 0.500 (5/10) | 0.025 (1/40) | 0.641 (25/39) | "v2 refusals and prompt" |
| v2 + separate sufficiency check (one extra qwen call: YES, PARTIAL or NO) | qwen, k 10, floor 0.6185 | 1.000 (10/10) | 0.675 (27/40) | 0.692 (9/13) | "v2 refusals and prompt" |
| v2 + post-hoc citation pass (stopped after 11 questions) | qwen | not measured | not measured | 5 of 11, against 7 without it | "v2 refusals and prompt" |
| v3: cite the article paragraph or annex section, recitals last | qwen, k 10, floor 0.6185 | 0.500 (5/10) | 0.025 (1/40) | 0.436 (17/39) | "v2 cascade and citation rule" |
| v2, whole units (setup B) | flash-lite | 10/10 | 2/40 | 0.947 resolved | "v2 whole-article context" |
| v4: rule 5 says the passages do not state a figure; "no such figure" only when a passage shows it (setup C) | flash-lite, whole units | 9/10 | 1/40 | 0.923 resolved | "v2 whole-article context" |
| v4, whole units for the top 5 only (setup D) | flash-lite | 10/10 | 1/40 | 0.923 resolved | "v2 whole-article context" |

In the flash-lite rows, the correctness labels were B 33 correct / 5 partly / 0 wrong, C 34 / 6 / 0, D 31 / 8 / 0, and
the missing-figure claims B 0, C 1, D 1 (`RESULTS.md`, "v2 whole-article context").

## Decision Outcome

Chosen option: "prompt v2 with inline refusal", because:

* against v1 it cut wrong refusals from 11 to 1 of 40 answerable dev questions with qwen;
* the separate sufficiency check refused 27 of 40 answerable questions, and the post-hoc citation pass cited worse
  (5 against 7 of 11) at 58 to 164 s extra per answer;
* v3 lowered citation correctness from 0.641 to 0.436 and left 4 of 39 answers without a citation (rejected 9 Dec);
* v4 missed the correct-refusal target on dev (C, 9/10), and with whole units for the top 5 (D) it lost to v2 on
  missing-figure claims and `correct` labels under the rule of record 0006 (rejected 10 Dec).

### Consequences

* Good, because partial answers keep the covered part of a question instead of refusing all of it.
* Bad, because the partial-answer rule also absorbs refusals: with qwen, v2 never replied `NOT_COVERED` on dev, and
  the 5 unanswerable dev questions above the floor all got a partial or full answer (`RESULTS.md`, "v2 refusals and
  prompt").
* Bad, because rule 5 of v2 ("the regulation sets no such figure") produced false claims when the answer paragraph
  was missing (4 claims in setup A on dev, 3 of them false). With whole units there were none on dev, but 2 on test,
  both on answered unanswerable questions (`RESULTS.md`, "v2 whole-article context").
* Bad, because a partial answer counts as answered, so the refusal metrics do not show how much of a question was
  left unanswered.

## More Information

* Code: `src/rvs/generate/answer.py` (`SYSTEMS`: v1 to v4); `PROMPT_VERSION=v2`, `REFUSAL_DESIGN=inline`,
  `CITATION_PASS=inline` in `.env.example`.
* The sufficiency check follows Joren et al., "Sufficient Context" (ICLR 2025); the post-hoc citation pass follows
  arXiv 2509.21557 (`RESULTS.md`, "v2 refusals and prompt").
* A prompt v5 (reply `NOT_COVERED` when the passages do not answer any part, even on the same topic) was planned for
  the paused refusal experiment and never built (record 0019).
* Related: record 0006 (context), record 0007 (generator), record 0009 (refusal floor).
