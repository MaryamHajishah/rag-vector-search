# Decision records

One file per decision, in MADR format (record 0000). New records start from `adr-template.md` with status
`proposed`; a record becomes `accepted` only after the project owner approves it. Records 0001 to 0019 were written on
11 Dec 2026 for decisions taken earlier; each keeps its original date.

| Id | Title | Status | Date |
|---|---|---|---|
| [0000](0000-use-madr-for-decision-records.md) | Use MADR for decision records | accepted | 2026-12-10 |
| [0001](0001-corpus-official-journal-html-from-eur-lex.md) | Corpus: the three acts as Official Journal HTML from EUR-Lex, with a manifest | accepted | 2026-11-27 |
| [0002](0002-chunking-by-legal-unit.md) | Chunking by legal unit; fixed 510-token windows kept as the comparison | accepted | 2026-11-28 |
| [0003](0003-embeddings-bge-base.md) | Embeddings: bge-base-en-v1.5; bge-small superseded, bge-large rejected | accepted | 2026-12-01 |
| [0004](0004-vector-stores-pgvector-and-qdrant.md) | Vector stores: pgvector and Qdrant behind one VectorStore interface | accepted | 2026-11-28 |
| [0005](0005-retrieval-article-mode.md) | Retrieval: article mode (bge-base + BM25 x0.25, weighted RRF, recitals x0.9, one result per article, no reranker) | accepted | 2026-12-01 |
| [0006](0006-context-assembly-whole-units.md) | Context assembly: whole units for the top 10, capped at 2,500 / 16,000 tokens | accepted | 2026-12-10 |
| [0007](0007-generator-gemini-flash-lite.md) | Generator: gemini-3.1-flash-lite on the free tier; qwen2.5:3b inline and the cascade superseded | accepted | 2026-12-10 |
| [0008](0008-prompt-v2-inline-refusal.md) | Prompt v2 with inline refusal; prompts v3 and v4 rejected | accepted | 2026-12-10 |
| [0009](0009-refusal-floor-0-6185.md) | Refusal floor 0.6185 on the best bge-base cosine | accepted | 2026-12-09 |
| [0010](0010-citation-scoring-point-level-ids.md) | Citation scoring: point-level ids resolve to their chunk; the strict score is reported too | accepted | 2026-12-10 |
| [0011](0011-evaluation-protocol-v2.md) | Evaluation protocol v2: question set v2, dev/test split, targets of 29 Nov and 1 Dec | superseded by 0020 | 2026-12-01 |
| [0012](0012-sealed-final-question-set.md) | Sealed final question set f01-f30 with the --final-exam guard | accepted | 2026-12-01 |
| [0013](0013-judge-gemini-3-6-flash.md) | Faithfulness judge: gemini-3.6-flash | superseded by 0021 | 2026-11-29 |
| [0014](0014-ci-retrieval-quality-gate.md) | CI quality gate: pgvector service, AI Act subset, recall@5 minimum 0.43 | accepted (question set and minimum superseded by 0022) | 2026-11-29 |
| [0015](0015-incremental-reingestion-by-content-hash.md) | Incremental re-ingestion by content hash | accepted | 2026-11-29 |
| [0016](0016-free-api-tiers-only.md) | Free API tiers only (Gemini or other well-known providers) | accepted | 2026-12-10 |
| [0017](0017-scope-and-out-of-scope.md) | Scope: question answering over the three acts with answer-quality gates; what is out of scope | accepted | 2026-12-10 |
| [0018](0018-evaluation-first-redesign.md) | Evaluation-first redesign: production legal Q&A, ten phases with a gate each | accepted | 2026-12-10 |
| [0019](0019-pause-refusal-experiment-stop-gemini-judges.md) | Pause the refusal experiment on new near-miss questions; stop the Gemini judge runs | accepted | 2026-12-10 |
| [0020](0020-evaluation-protocol-v3.md) | Evaluation protocol v3: answer typology, paragraph gold, sizes from a power calculation, look budget | accepted | 2026-12-11 |
| [0021](0021-model-providers.md) | Model providers: Gemini generator, Groq gpt-oss-120b judge, Cohere Command A second annotator | accepted | 2026-12-12 |
| [0022](0022-ci-gate-dev-questions-only.md) | CI gate on dev questions only: 23 AI Act questions, recall@5 minimum 0.48 | accepted | 2026-12-13 |
| [0023](0023-question-drafting-model.md) | Drafting model for new questions: Qwen3.8 27B on Groq | accepted | 2026-12-19 |
| [0024](0024-second-annotation-agreement-gate.md) | Second annotation of the gold: candidates, instructions and agreement gate | accepted | 2026-12-21 |
| [0025](0025-gemini-check-of-the-gold.md) | Gemini check of every answerable gold question before the freeze | accepted | 2026-12-22 |
| [0026](0026-chatgpt-checks-of-the-gold.md) | ChatGPT checks of the gold after the Gemini check | accepted | 2026-12-22 |
| [0027](0027-gold-dataset-v3-frozen.md) | Gold dataset v3.0 frozen | accepted | 2026-12-22 |
| [0028](0028-judge-setup-and-validation.md) | Judge setup and its validation: gpt-oss-120b, one response per request, 30 calibration and 80 test questions | accepted | 2026-12-23 |
| [0029](0029-judge-validation-result.md) | Judge validation result: the judge is used for groundedness only, next to the reference labels | accepted | 2026-12-25 |
| [0030](0030-licences.md) | Licences: Apache-2.0 for the code, CC BY 4.0 for the evaluation data | accepted | 2026-12-23 |
| [0031](0031-protection-of-the-api-and-the-repository.md) | Protection of the API and the repository: local use, one shared key, limits, pinned builds | accepted | 2026-12-23 |
| [0032](0032-corpus-stays-at-the-published-text.md) | The corpus stays at the published text until the final test; the update follows as a new dataset version | accepted | 2026-12-23 |
| [0033](0033-evaluation-protocol-v3-1.md) | Evaluation protocol v3.1: needed and extra key facts, and gates that hold with two sets of citation labels | proposed | 2026-12-25 |
