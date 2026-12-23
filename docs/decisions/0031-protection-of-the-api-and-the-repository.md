---
status: accepted
date: 2026-12-23
decision-makers: Maryam Hajishah
---

# Protection of the API and the repository: local use, one shared key, limits, pinned builds

## Context and Problem Statement

A review on 23 Dec 2026 found these gaps. `docker-compose.yml` published Postgres (password `rvs`), Qdrant (no password) and the API on
all network interfaces. `/ask` and `/search` had no key, no length limit and no request limit. The API container received every key in
`.env`. The CI workflow used actions by tag and default token permissions, and Python packages had lower bounds only. Record 0017 puts
auth out of scope. How much protection does a service for local use need?

## Considered Options

* Protection for local use: loopback ports, one shared key, limits in memory, pinned builds
* Leave it as it was and only document the risk
* User accounts, a gateway with TLS and a shared limit store, as a hosted service would need

No option was measured.

## Decision Outcome

Chosen option: "protection for local use", because it closes the gaps found without new services or packages. Documentation alone would
leave the databases open to the local network. The third option belongs to a hosted service, which stays out of scope.

This changes one line of the scope in record 0017: a shared key and request limits are now in. User accounts and cloud deployment stay out.

API (`src/rvs/api/protect.py`):

* `/search` and `/ask` need the header `X-API-Key`. Without `API_KEY` in the environment both answer 503. `/health` stays open.
* A question or query has at most 1,000 characters (the longest dataset question has 212), a request body at most 16 KB.
* 10 `/ask` and 60 `/search` requests a minute, and `ASK_PER_DAY` (default 200) `/ask` requests in 24 hours.
* A request waits at most 30 s for the one before it, then gets 503.
* Provider and database errors become 502 or 503 with a fixed text. Details go to the server log.
* `/ask` returns `notice`, one sentence on the law version. The answer itself is unchanged.
* The query log of API calls has no question text unless `LOG_QUESTIONS=1`. Evaluation runs log as before.

Containers: all ports are on 127.0.0.1. The API container gets a list of named settings and two keys (`GEMINI_API_KEY`, `API_KEY`), has no
Linux capabilities and cannot gain privileges.

Repository: a read-only CI token, actions pinned to commit SHAs, weekly Dependabot proposals, `requirements.txt` with exact versions
for CI, the image and `make install` (readable source: `requirements.in`), and `SECURITY.md`.

Two terms of use limit who may use the service (`docs/PROVIDERS.md`, "Terms of use"):

* A client of the Gemini API that is offered to users in the EEA, Switzerland or the United Kingdom may use the paid services only. With
  the free key, the service is therefore for the owner's own local use. Offering it to others needs the paid tier, which record 0016
  rules out.
* `qwen2.5:3b` is licensed for non-commercial use only.

### Consequences

* Good, because other machines on the network can no longer reach the databases or the API.
* Good, because a caller without the key cannot use up the free Gemini quota, and one with the key can use only part of it.
* Good, because a compromised action tag or a new package version cannot change a build unnoticed.
* Bad, because clients must now send a key, and the API does not answer until one is set.
* Bad, because the limits are counted per process and are lost on a restart.
* Bad, because `ASK_PER_DAY` counts requests, not model calls: an answer without citations is asked for once more.
* Bad, because GitHub's documentation does not say how the dependency graph and Dependabot treat `torch==...+cpu` or a
  `requirements.in` next to a `requirements.txt`, so the first Dependabot proposal must be read with care.
* Bad, because `requirements.txt` has versions but no hashes, so it does not detect a replaced file on the package index.

## More Information

* Tests: `tests/test_api.py`.
* `pip-audit` on the exact versions, 23 Dec 2026, OSV database: 48 known vulnerabilities in 3 of 84 packages: `filelock` 4.1.0 (44, fixed in
  4.3.0), `soupsieve` 2.10 (3, fixed in 4.0.0) and `transformers` 5.20.2 (1, fixed in 5.25.0). None was upgraded on that day, because a new version
  needs the regression check first.
* Update, 23 Dec 2026, file names: the exact versions were first in `requirements.lock`. GitHub's list of
  [supported package ecosystems](https://docs.github.com/en/code-security/supply-chain-security/understanding-your-software-supply-chain/dependency-graph-supported-package-ecosystems)
  names `requirements.txt` and `pipfile.lock` as the recommended files for pip and `pipfile` and `setup.py` as additional ones, so
  alerts would have missed them. The exact versions are now in `requirements.txt`, the lower bounds in `requirements.in`.
  [Dependabot](https://docs.github.com/en/code-security/dependabot/ecosystems-supported-by-dependabot/supported-ecosystems-and-repositories)
  "supports updates to any `.txt` file".
* Update, 23 Dec 2026, upgrades: `filelock` 4.3.0, `soupsieve` 4.0 and `transformers` 5.25.0 (which adds `kernels` and `tomlkit`). The fixed
  versions need Python 3.11, so the local environment moved from 3.10 to 3.11, the version of CI and the image. Before and after
  each step these were identical: all 2,854 chunks, their token ids, the bge-small and bge-base embeddings of the 2,209 legal-unit
  chunks and the 110 dev questions (largest difference 0), and the top 10 of the first and the current setup for the dev questions.
  `pip-audit` then found no known vulnerability.
* Could this service reach the old findings? `filelock` (44): most are about lock types that `huggingface_hub`, its user here, does not use
  by default, or about Windows. The rest need another local account that can write to the model cache folder, not an API request.
  `soupsieve` (3): no. They need a hostile selector or a descendant selector; `chunk.py` has three fixed selectors without one, and the
  API parses no HTML. `transformers` (1): no. It is in the `transformers serve` command, which is never started.
* Update, 23 Dec 2026, reconnect: the API kept its Postgres connections after a restart of the database and answered 503 until it was
  restarted too. It now drops them on a database error, so one request fails and the next one works.
* Related: record 0016 (free tiers), 0017 (scope), 0021 (model providers), 0032 (law version).
* Revisit before the service is offered to anyone else, or when the corpus is updated automatically: a planted passage is not
  possible while the corpus is checked by hash.
