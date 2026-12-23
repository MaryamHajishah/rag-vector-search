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

Repository: a read-only CI token, actions pinned to commit SHAs, weekly Dependabot proposals, `requirements.lock` with exact versions
for CI and the image, and `SECURITY.md`.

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
* Bad, because Dependabot reads `requirements.txt` but not a file named `requirements.lock` (its file fetcher accepts `.txt` and `.in`), so
  the lock is renewed by hand.
* Bad, because the lock has versions but no hashes, so it does not detect a replaced file on the package index.

## More Information

* Tests: `tests/test_api.py`.
* `pip-audit` on `requirements.lock`, 23 Dec 2026, OSV database: 48 known vulnerabilities in 3 of 84 packages: `filelock` 4.1.0 (44, fixed in
  4.3.0), `soupsieve` 2.10 (3, fixed in 4.0.0) and `transformers` 5.20.2 (1, fixed in 5.25.0). None was upgraded, because a new version needs
  the regression check first. Whether they can be reached from this service was not examined.
* Related: record 0016 (free tiers), 0017 (scope), 0021 (model providers), 0032 (law version).
* Revisit before the service is offered to anyone else, or when the corpus is updated automatically: a planted passage is not
  possible while the corpus is checked by hash.
