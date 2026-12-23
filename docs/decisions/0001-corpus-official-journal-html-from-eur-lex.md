---
status: accepted
date: 2026-11-27
decision-makers: Maryam Hajishah
---

# Corpus: the three acts as Official Journal HTML from EUR-Lex, with a manifest

Recorded 11 Dec 2026 (retroactive).

## Context and Problem Statement

The service answers from three EU acts: the AI Act (Regulation (EU) 2024/1689), the GDPR (Regulation (EU) 2016/679)
and the MDR (Regulation (EU) 2017/745). Which text of each act is indexed, where does it come from, and how can a
later run prove that it used the same text?

## Considered Options

* The English HTML of each act as published in the Official Journal, from EUR-Lex, with a manifest that records URL,
  download time, size and SHA-256
* Add later versions of the acts (amendments, consolidated texts)
* Add other sources: case law, national law, guidance documents

No option was measured. The second and third options were set aside as scope (record 0017).

## Decision Outcome

Chosen option: "Official Journal HTML from EUR-Lex, with a manifest", because it is the published text of each act,
the three files can be fetched by URL from one public source, and the manifest lets every run check that the text
has not changed.

The manifest `data/manifest.json` records, per act (all from that file):

| Act | CELEX | Bytes | Downloaded (UTC) | SHA-256 (first 12 characters) |
|---|---|---|---|---|
| AI Act | 32024R1689 | 1,353,990 | 2026-11-27 17:45:18 | bd9957deaef3 |
| GDPR | 32016R0679 | 873,276 | 2026-11-27 17:46:04 | 42f8e9cb3910 |
| MDR | 32017R0745 | 1,801,994 | 2026-11-27 17:46:16 | 3ccfbc5c2e18 |

The parsed texts hold 180, 173 and 101 recitals, 113, 99 and 123 articles, and 13, 0 and 17 annexes for the AI Act,
the GDPR and the MDR (`RESULTS.md`, "Corpus and chunks").

### Consequences

* Good, because the hashes in `data/manifest.json` identify the exact text behind every result.
* Good, because EU legal texts may be reused with the source acknowledged (Commission Decision 2011/833/EU;
  `README.md`, "Reuse of the legal texts").
* Bad, because amendments and corrigenda published after each act are not in the corpus, so an answer can be out of
  date where an act was later changed.
* Bad, because `data/raw/` is gitignored: a fresh clone downloads the HTML again, and if EUR-Lex changes its markup
  the hash differs and the parser may need changes.
* Bad, because `src/rvs/ingest/download.py` stops when a page has no "Article 1" (a bot-check page), and then the
  page has to be saved from a browser by hand.

## More Information

* Code: `src/rvs/ingest/download.py` (`make download`).
* All three manifest entries say `"source": "existing file"`, which `download.py` writes when the HTML was already in
  `data/raw/` rather than fetched in that run. How the files first got there (fetched by the script or saved from a
  browser) is not recorded.
* Related: record 0002 (chunking), record 0017 (scope).
* 23 Dec 2026: the AI Act was changed by Regulation (EU) 2026/1744, in force since 27 July 2026, and the MDR has also been
  amended. The corpus does not include these changes, so some answers, dates above all, no longer match the law in force.
  Record 0032 keeps the published text until the final test.
