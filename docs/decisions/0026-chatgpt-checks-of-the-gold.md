---
status: proposed
date: 2026-12-22
decision-makers: Maryam Hajishah
---

# ChatGPT checks of the gold after the Gemini check

## Context and Problem Statement

After the Gemini check (record 0025) the primary annotator corrected 68 questions. Nobody else had read those
corrections, and Gemini is the generator's family. The other answerable questions had been read only by Gemini. Who
checks the gold before the freeze?

## Considered Options

* ChatGPT: another family than the generator, available through the project owner's access.
* Gemini again. Rejected: the same reader would judge corrections made after its own flags, and it is the generator's
  family.
* No second check. Rejected: the annotator's earlier corrections had needed further correction (record 0025).

## Decision Outcome

Chosen option: "ChatGPT", because a different family finds other errors and offsets the influence of the generator's
family on the gold. As in record 0025 it only flags; the primary annotator decides each flag against the unit text and
writes every correction.

First check (22 Dec 2026), the 68 corrected questions: GPT-6.2, thinking effort High, unpersonalized temporary chats,
training setting off, 15 parts, one chat per part, same instruction and item format as in record 0025.

| Split | Checked | OK | PROBLEM | Accepted | Partly accepted | Rejected |
|---|---|---|---|---|---|---|
| dev | 22 | 15 | 7 | 5 | 2 | 0 |
| validation | 18 | 10 | 8 | 5 | 1 | 2 |
| final | 28 | 23 | 5 | 4 | 1 | 0 |
| all | 68 | 48 | 20 | 14 | 4 | 2 |

Most accepted flags were qualifiers that the unit states and the reference answer left out. Two were errors of
substance. In one question the rule that profiling systems are always high-risk had lost its limit to Annex III. In
another, the correction made after the Gemini check had removed the answer to half of the question; no unit answers that
half, so the question was reworded to what the unit states.

Second check (22 Dec 2026), all 250 answerable questions with the corrected gold: GPT-6.3 Astra, thinking effort High,
the strongest model of the plan. It is not offered in temporary chats, so normal chats were used, with training off, in
42 parts, one chat per part. The chats and files were deleted afterwards.

| Split | Checked | OK | PROBLEM | Accepted | Partly accepted | Rejected |
|---|---|---|---|---|---|---|
| dev | 75 | 48 | 27 | 17 | 5 | 5 |
| validation | 55 | 37 | 18 | 10 | 2 | 6 |
| final | 120 | 96 | 24 | 24 | 0 | 0 |
| all | 250 | 181 | 69 | 51 | 7 | 11 |

Most accepted flags were again conditions or details that the reference answer had dropped, often while the key fact had
them. A few statements were wrong. For example, one answer said that an AI medical device is high-risk only where the
device needs a third-party assessment, although it can also be high-risk under Annex III. Of the 11 rejected flags, 6
asked for a passage that proves that an act sets no figure; the annotation guide requires that statement, and the
annotator checked it by searching the whole act.

The acceptable units of every question with a corrected key fact were re-tested after both checks. Seven pairs were
removed, because the recital does not state every condition of the corrected fact
(`eval/gold/review/*_chatgpt_check_notes.md`).

### Consequences

* Good, because every answerable question was read by a model that is neither from the generator's nor from the annotator's
  family.
* Bad, because the planned judge, `gpt-oss-120b`, comes from the same maker as ChatGPT. It is a different model, so
  `docs/EVAL.md` section 10 is met, but the judge may agree with this gold more easily. The judge is used only where its
  kappa with the reference labels is at least 0.6.
* Bad, because the corrections made after the second check were not read by a further model. Another round would mostly
  find wording gaps, so checking stops here; the datasheet says that errors may remain.
* Bad, because the second check used normal chats, where the account's saved memory could have influenced the model.
* Bad, because validation and final items were sent to a third provider. OpenAI may keep temporary chats for up to 30
  days.

## More Information

* Notes: `eval/gold/review/{dev,validation,final}_chatgpt_check_notes.md`.
* Related: record 0021 (model providers), record 0024 (second annotation), record 0025 (Gemini check).
