---
status: accepted
date: 2026-12-10
decision-makers: Maryam Hajishah
---

# Context assembly: whole units for the top 10 (CONTEXT_EXPAND=unit), capped at 2,500 / 16,000 tokens

Recorded 11 Dec 2026 (retroactive).

## Context and Problem Statement

Article mode (record 0005) selects 10 articles and, until 10 Dec, passed one paragraph per article to the generator:
the paragraph that scored best, which is often not the one with the answer. On dev, `gemini-3.1-flash-lite` then
said four times that the act sets no figure (q03, q09, q43, q71). Three of these were false: the answer paragraphs
(AI Act Art. 99(3), GDPR Art. 83(5), AI Act Art. 57(1)) were not among the 10 paragraphs it saw (`RESULTS.md`, "v2
whole-article context"). How much of each retrieved unit should the generator see?

## Considered Options

Dev split of eval set v2 (40 answerable, 10 unanswerable), `gemini-3.1-flash-lite`, article mode, k 10, floor 0.6185,
inline refusal (`RESULTS.md`, "v2 whole-article context"; `eval/results/s15b_choice.json`). Labels are correctness
labels made blind by Claude against each question's note: correct / partly / wrong.

| Setup | Correct refusals | Wrong refusals | Labels | Missing-figure claims | Citation correctness resolved (strict) | Input tokens, median | Generate s, median |
|---|---|---|---|---|---|---|---|
| A: one paragraph per article, prompt v2 | 10/10 | 1/40 | 20 / 16 / 3 | 4 | 0.821 (0.821) | 2,315 | 4.8 |
| B: whole units for all 10, prompt v2 | 10/10 | 2/40 | 33 / 5 / 0 | 0 | 0.947 (0.921) | 7,172 | 5.8 |
| C: whole units for all 10, prompt v4 | 9/10 | 1/40 | 34 / 6 / 0 | 1 | 0.923 (0.897) | 7,192 | 6.1 |
| D: whole units for the top 5 only, prompt v4 | 10/10 | 1/40 | 31 / 8 / 0 | 1 | 0.923 (0.897) | 4,860 | 5.3 |

A window of 2 paragraphs on each side of the hit was also considered and rejected without a run: it would have fixed
only 4 of the 6 dev cases found, because q03 and q43 are four paragraphs from their answer (project notes, 10 Dec
2026).

Decision rule, written before the labels were read and coded in `eval/s15b.py`: among setups that meet both refusal
targets on dev (correct >= 0.95, wrong <= 0.05), fewest `wrong` labels, then fewest missing-figure claims, then most
`correct` labels, then citation correctness, then latency (`RESULTS.md`, "v2 whole-article context").

## Decision Outcome

Chosen option: "B, whole units for all 10 hits, prompt v2", because C misses the correct-refusal target (9/10), B and
D have no `wrong` labels, and B has no missing-figure claims while D has one.

With `CONTEXT_EXPAND=unit` and `CONTEXT_EXPAND_TOP=10`, after the refusal floor each hit is replaced by its whole
article, all parts of a recital, or its annex section, in document order, each chunk with its own id. One unit is
capped at about 2,500 tokens and the whole context at about 16,000, with tokens estimated as words x 1.35
(`src/rvs/generate/answer.py`, `UNIT_CAP`, `CONTEXT_CAP`, `TOKENS_PER_WORD`).

Test split, run once with B, against A (`RESULTS.md`, "v2 whole-article context"):

| Setup | Correct refusals | Wrong refusals | Citation correctness resolved (strict) |
|---|---|---|---|
| A | 0.917 (11/12) | 0.053 (2/38) | 0.833 (0.833) |
| B | 0.833 (10/12) | 0.026 (1/38) | 0.919 (0.919) |

### Consequences

* Good, because the three false "no such figure" answers on dev are answered and cited correctly with whole units,
  and test citation correctness passes 0.90.
* Bad, because the input is about three times larger (dev median 7,172 against 2,315 tokens) and generation about
  1 s slower (`eval/results/s15b_choice.json`).
* Bad, because it works with Gemini only: qwen's 8,192-token context does not fit (`README.md`, "Design choices").
* Bad, because B answered 2 of the 12 unanswerable test questions where A answered 1, so correct refusals fell from
  0.917 to 0.833 on test, below the 0.95 target.
* Bad, because B sits at the wrong-refusal limit on dev (2/40), and the choice rests on LLM labels, not a person's.

## More Information

* Settings: `CONTEXT_EXPAND=unit`, `CONTEXT_EXPAND_TOP=10` in `.env.example`.
* The correctness labels are in `eval/correctness_v2_dev.csv` (141 rows, identical texts merged), with the setups
  only in `eval/results/correctness_key.json` (`RESULTS.md`, "v2 whole-article context").
* The test split was used to confirm this decision (record 0018 counts the uses).
* Related: record 0005 (retrieval), record 0008 (prompt), record 0010 (citation scoring).
