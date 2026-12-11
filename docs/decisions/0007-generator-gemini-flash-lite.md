---
status: accepted
date: 2026-12-10
decision-makers: Maryam Hajishah
---

# Generator: gemini-3.1-flash-lite on the free tier; qwen2.5:3b inline and the cascade superseded

Recorded 11 Dec 2026 (retroactive).

## Context and Problem Statement

Until 9 Dec the generator was `qwen2.5:3b` in Ollama on the laptop CPU, which keeps all text local. With it, citation
correctness stayed between 0.60 and 0.64 and the refusal targets were not met: a stricter prompt made citations
worse, and qwen's own sufficiency check refused 27 of 40 answerable dev questions (`RESULTS.md`, "v2 refusals and
prompt" and "v2 cascade and citation rule"). Can a larger hosted model on a free tier meet the refusal targets, and
what does sending text to it cost?

## Considered Options

Same retrieval and prompt for all (article mode, k 10, floor 0.6185, prompt v2), dev split of eval set v2 (40
answerable, 10 unanswerable) (`RESULTS.md`, "v2 generator and faithfulness"; `eval/results/s15_choice.json`):

| Generator, refusal design | Correct refusals | Wrong refusals | Citation correctness | Generate s, median |
|---|---|---|---|---|
| qwen2.5:3b, inline (the model replies `NOT_COVERED` itself) | 0.500 (5/10) | 0.025 (1/40) | 0.641 (25/39) | 84.5 |
| qwen2.5:3b, cascade (a `gemini-3.1-flash-lite` sufficiency check for best cosines from 0.6185 to 0.67) | 1.000 (10/10) | 0.150 (6/40) | 0.618 (21/34) | 74.0 |
| gemini-3.1-flash-lite, inline | 1.000 (10/10) | 0.025 (1/40) | 0.821 (32/39) | 4.9 |

The qwen cascade had been chosen on 9 Dec and run once on test: correct refusals 0.667 (8/12), wrong refusals 0.079
(3/38), citation correctness 0.600 (21/35) (`RESULTS.md`, "v2 cascade and citation rule").

Decision rule, set on 9 Dec before the runs and coded in `eval/s15.py`, from the project owner's preference of 9 Dec that
answering wrongly is worse than refusing wrongly: (1) correct refusals >= 0.95, (2) wrong refusals <= 0.05, (3) citation correctness,
(4) latency (`RESULTS.md`, "v2 generator and faithfulness").

## Decision Outcome

Chosen option: "gemini-3.1-flash-lite, inline refusal", because it is the only setup that meets both refusal targets
on dev, and it also cites correctly more often (0.821 against 0.641 and 0.618).

Test split, run once (`RESULTS.md`, "v2 generator and faithfulness"): correct refusals 0.917 (11/12), wrong refusals
0.053 (2/38), citation correctness 0.833 (30/36), median 5.0 s per answer.

### Consequences

* Good, because on test it refuses more unanswerable questions than the qwen cascade (11 of 12 against 8), wrongly
  refuses fewer answerable ones (2 against 3) and answers in about 5 s instead of 74 s.
* Bad, because the question and the retrieved passages go to Google. On the free tier Google may use prompts to
  improve its products; the passages are public EU law, but a user's question can contain private details.
  `LLM_PROVIDER=ollama` keeps all text on the laptop and misses the targets (`README.md`, "Design choices").
* Bad, because runs depend on free-tier quotas and availability: on 10 Dec flash-lite answered 503 to every request
  for a time, and the next dev runs had to wait (project notes, 10 Dec 2026).
* Bad, because the faithfulness judge then in use is also a Gemini model (record 0013).
* Bad, because on test both refusal rates miss their targets by one question each (`RESULTS.md`, same section).

## More Information

* Settings: `LLM_PROVIDER=gemini` and `GEMINI_MODEL=gemini-3.1-flash-lite` in `.env` (`RESULTS.md`, "v2 generator
  and faithfulness"); `.env.example` leaves the model id empty. `REFUSAL_DESIGN=inline`. The cascade stays available
  for qwen (`REFUSAL_DESIGN=cascade`, `GREY_HIGH=0.67`, `CASCADE_MODEL`).
* The grey-zone bound 0.67 lies above the highest unanswerable dev score, 0.665 (`RESULTS.md`, "v2 cascade and
  citation rule").
* Free-tier quota read from Google AI Studio on 9 Dec: flash-lite 15 requests per minute and 50 or 500 per day (the
  screenshot cut the number) (project notes, 9 Dec 2026).
* The test split was used to confirm this decision (record 0018).
* Related: record 0008 (prompt), record 0009 (refusal floor), record 0016 (free tiers).
