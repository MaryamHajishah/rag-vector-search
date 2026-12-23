---
status: accepted
date: 2026-12-10
decision-makers: Maryam Hajishah
---

# Use MADR for decision records

Recorded 11 Dec 2026 (retroactive).

## Context and Problem Statement

Between 27 Nov and 10 Dec 2026 the retrieval mode, the embedding model, the refusal threshold, the prompt, the
generator and the context assembly all changed, some of them twice. The reasons were spread over `RESULTS.md`,
comments in `.env.example` and planning notes kept outside this repository, and some settings were changed after
their results had been seen. The evaluation-first redesign of 10 Dec needs one place per decision that states the
options, the evidence and the status, so that every later change can be traced and reviewed.

## Considered Options

* MADR (Markdown Any Decision Records), one file per decision in `docs/decisions/`
* Keep the reasons in `RESULTS.md` sections and `.env.example` comments, as until 10 Dec
* Keep the reasons in planning notes outside the repository

No option was measured; this is a process decision.

## Decision Outcome

Chosen option: "MADR in `docs/decisions/`", because the records are plain Markdown versioned with the code, every
record has the same sections and a status, and a reader of the public repository can check why a setting has its
value without access to the planning notes.

### Consequences

* Good, because a change to the architecture, a model, a prompt, a threshold, a metric, a target, the evaluation
  protocol or a dataset version now needs a record first, so results cannot quietly move the rules.
* Good, because a superseded decision stays readable, with a pointer to the record that replaced it.
* Bad, because every such change costs a record and an approval before it lands.
* Bad, because records 0001 to 0019 are written after the fact and can only cite what was recorded at the time;
  missing sources are marked "not recorded".

## More Information

* Template: `docs/decisions/adr-template.md` (MADR minimal template plus "More Information"). Index:
  `docs/decisions/README.md`. MADR: https://adr.github.io/madr
* Status values: `proposed`, `accepted`, `rejected`, `deprecated`, `superseded by NNNN`. A `proposed` record becomes
  `accepted` only after the project owner approves it.
* Sources are cited as repository files, `RESULTS.md` sections, `eval/results/` files (gitignored, recreated by a
  rerun) and dates. A fact found only in the planning notes is cited as "project notes, <date>".
