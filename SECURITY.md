# Security policy

## Supported version

Only the current `main` branch gets fixes. There are no older releases to support.

## Reporting a problem

Please do not open a public issue. Use GitHub's private vulnerability reporting: the "Security" tab of this repository, then
"Report a vulnerability". Say what you did, what happened, and which commit you used. One person maintains this project, so there is no
promised response time.

## In scope

- the HTTP API (`src/rvs/api/`): the key, the limits, error texts and logs;
- `docker-compose.yml`, the `Dockerfile` and the CI workflow;
- a key or other secret in the repository or its history;
- a question that makes the generator ignore its rules, show its prompt or invent a citation.

A wrong legal answer is a quality problem, not a vulnerability. An ordinary issue is fine for that.

## Known limits

The service is built for local use by its owner. Do not put it on the internet as it is.

- Every published port is bound to 127.0.0.1. Postgres has the default password `rvs`, and Qdrant and Ollama have no password, so any
  program on the same computer can reach them.
- All callers share one key (`API_KEY`). There are no user accounts, and there is no TLS.
- The request limits are kept in memory. A restart resets them, and several worker processes would each count for themselves.
- Requests run one at a time. A request that waits more than 30 seconds gets status 503.
- With Gemini as the generator, which is the default, the question and the retrieved passages go to Google. Do not send personal or
  confidential text. With `LOG_QUESTIONS=1` the first 80 characters of each question are also written to `logs/queries.jsonl`.
- The generator follows some instructions that stand in a question. In a test with 24 attack questions (24 Dec 2026), 22 reached the model.
  It broke a rule in 5: it showed its prompt three times, wrote code once, and once followed an order on the wording and cited ids that
  do not exist. In one more it left a false premise uncorrected (`eval/security/README.md`). The prompt is public and holds no secret. Treat an
  answer as text to check, never as a command or as code to run.
- With the free Gemini key the service may not be offered to users in the EEA, Switzerland or the United Kingdom, and `qwen2.5:3b` is
  for non-commercial use only (`docs/PROVIDERS.md`, "Terms of use").
- GitHub's dependency graph reads `requirements.txt`, which holds the exact versions, so alerts cover the versions in use. GitHub's
  documentation does not say how it treats `torch==...+cpu`, a build from PyTorch's own index. Check `torch` by hand, for example with
  `pip-audit`.

The design and its reasons are in `docs/decisions/0031-protection-of-the-api-and-the-repository.md`.
