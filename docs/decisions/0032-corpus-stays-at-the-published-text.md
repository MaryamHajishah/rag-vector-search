---
status: accepted
date: 2026-12-23
decision-makers: Maryam Hajishah
---

# The corpus stays at the published text until the final test; the update follows as a new dataset version

## Context and Problem Statement

The corpus is the three acts as first published in the Official Journal (record 0001). The law has changed since. The AI
Act was changed by Regulation (EU) 2026/1744, published on 24 July 2026 and in force since 27 July 2026. The MDR has been
amended too, for example by Regulations (EU) 2023/607 and (EU) 2024/1860. Some answers, dates above all, therefore no
longer match the law in force. Gold dataset v3.0 is frozen on the published text (record 0027). Does the corpus change
now, or after the final test?

## Considered Options

* Keep the published text until the final test, warn users, and update afterwards as a new dataset version
* Update the corpus and the gold now, before the judge validation and the baseline
* Update the corpus now and keep the gold. Rejected: gold units and reference answers would no longer match the text.

No option was measured. How many of the 360 questions the amendments affect has not been counted.

## Decision Outcome

Chosen option: "Keep the published text until the final test", because the dataset is frozen on this text, and a change
now would void the finished annotation: the second annotation, its agreement figures and the adjudication (177 questions,
record 0027) were all made on it. The evaluation measures whether the system answers from the text it is given, and that
can be measured on the published text.

Until the update, the README warns that later amendments are not included.

The update is a new dataset version with its own decision record. It covers the corpus, the gold and the reference
answers together.

### Consequences

* Good, because the annotation, the judge validation, the baseline and the final test all use one text.
* Good, because the numbers up to the final test stay comparable.
* Bad, because the service gives outdated answers where the law has changed. Citations do not reveal this, since the
  cited text is the old text. A warning lowers this risk but does not remove it.
* Bad, because the results describe the published text and say nothing about accuracy on the law in force.
* Bad, because the update will need new annotation for the questions it affects.

## More Information

* Regulation (EU) 2026/1744: https://eur-lex.europa.eu/eli/reg/2026/1744/oj
* MDR amendments named above: https://eur-lex.europa.eu/eli/reg/2023/607/oj and
  https://eur-lex.europa.eu/eli/reg/2024/1860/oj
* Related: record 0001 (corpus), 0017 (scope), 0020 (protocol v3), 0027 (dataset v3.0 frozen).
* Revisit after the final test, or earlier if the service is to be used for real compliance questions.
