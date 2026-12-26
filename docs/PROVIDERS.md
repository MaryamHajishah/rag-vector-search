# Model providers

Free-tier limits, data use and error signals of the providers in `src/rvs/llm/`. Read and measured on 12 Dec 2026 unless
a line gives another date. Only free tiers are used (record 0016). Which provider does what: record 0021.

| Provider | Adapter | Live call on 12 Dec 2026 (`make llm-check`) |
|---|---|---|
| Gemini | `google-genai` | works, `gemini-3.1-flash-lite` |
| Groq | `httpx`, OpenAI chat format | works, `openai/gpt-oss-120b` |
| Cohere | `httpx`, chat API v2 | works, `command-a-03-2025` |
| Mistral | `httpx`, OpenAI chat format | refused, HTTP 402: no API use without a subscription |
| Ollama | `httpx`, local | not part of the check; runs on the laptop, no limits |

## Gemini

| Model | Requests per minute | Requests per day | Spacing in the code |
|---|---|---|---|
| `gemini-3.1-flash-lite` | 15 | not recorded | 5 s |
| `gemini-3.6-flash` | 5 | 20 | 13 s |

- Google's documentation does not list these numbers; it refers to AI Studio, which needs a login. The numbers above were
  read there by the project owner on 9 Dec 2026.
- Limits apply per project, not per key. The daily quota resets at midnight Pacific time (09:00 in Rome).
- A 429 names the quota it comes from. A `quotaId` with `PerDay` is the daily quota.
- Content sent on the free tier is used to improve Google's products (read on the pricing page for `gemini-3.6-flash`).
- `gemini-3.1-flash-lite`, the generator, can be shut down from 7 May 2027. Google names `gemini-3.5-flash-lite` as the
  replacement. No date is announced for `gemini-3.6-flash`.

Sources: https://aistudio.google.com/docs/rate-limits, https://aistudio.google.com/docs/pricing,
https://aistudio.google.com/docs/deprecations.

## Groq

| Model | Requests per minute | Requests per day | Tokens per minute | Tokens per day | Spacing in the code |
|---|---|---|---|---|---|
| `openai/gpt-oss-120b` | 30 | 100 (headers, 21 Dec 2026) | 8,000 | limit unknown, use measured below | 3 s |
| `openai/gpt-oss-20b` | 30 | 1,000 | 8,000 | 200,000 | 3 s |
| `qwen/qwen3.8-27b` | 30 | 100 (headers, 20 and 21 Dec 2026) | 8,000 | not measured | 3 s |

The response headers of `openai/gpt-oss-20b` confirm 1,000 requests per day and 8,000 tokens per minute. For
`qwen/qwen3.8-27b` (20 and 21 Dec 2026) and `openai/gpt-oss-120b` (21 Dec 2026) the headers give 100 requests per day
(`x-ratelimit-limit-requests`) and 8,000 tokens per minute (`x-ratelimit-limit-tokens`), not the 1,000 requests per day
listed earlier for all three models. Their limit of tokens per day has no header and is not known.

The token limit is the one that matters here:

- A single request above 8,000 tokens is refused with HTTP 413 ("Request too large"). Retrying does not help, so the run
  stops with the message.
- Of the 44 dev questions that setup B (record 0006) sent to the generator, 18 had a prompt of more than 8,000 tokens, up
  to 12,165, as counted by Gemini. A model on Groq cannot read those contexts in one request.
- The 44 prompts together have 314,042 tokens. That is more than one day of the token limit for a single model.
- The 3 s spacing only respects the requests per minute. With long prompts the token limit answers 429 and the retry after
  20 s succeeds (measured with two requests of 4,486 tokens).

How a 429 is sorted: `x-ratelimit-remaining-requests` counts requests per day, so 0 is a daily limit. Tokens per day have
no header. A `retry-after` above 60 s or the words "per day" in the error text count as a daily limit; everything else
is per minute. Both cases were seen: the per-minute case in the measurements below, the daily case on 19 Dec 2026, when
`qwen/qwen3.8-27b` stopped after about 118 requests in one day (the limit is 100 requests per day; see above).

Preview models such as `qwen/qwen3.8-27b` can be withdrawn at short notice. JSON schema output works on all
three models (one call each). Data use was not checked.

`qwen/qwen3.8-27b`, measured on 19 Dec 2026 while drafting questions (record 0023):

- `reasoning_effort: "none"` is accepted, with and without a JSON schema, and the reply has no thinking block (three
  calls). The adapter sends this parameter to Groq only.
- When the model's output breaks the JSON schema, Groq answers HTTP 400 with code `json_validate_failed` and the broken
  output in `failed_generation` (1 of 41 dev drafts; the same request sent again later gave valid JSON).
- 41 drafts of about 500 tokens each, 3 s apart, met the 8,000 tokens per minute limit 10 times; every retry after 20 s
  succeeded.

`openai/gpt-oss-120b`, measured on 23 to 25 Dec 2026 while judging dev responses (records 0028 and 0029), with JSON schema output
and reasoning effort "medium":

| Run (`runs/`) | Responses judged | Requests sent | Of these, per-minute 429 | End |
|---|---|---|---|---|
| `20261223T120530Z-judge_v3-dev` | 32 | 50 | 18 | complete |
| `20261224T141016Z-judge_v3-dev` | 32 | 52 | 19 | complete |
| `20261224T151440Z-judge_v3-dev` | 58 | 95 | 35 | daily limit, exit code 75 |
| `20261225T213621Z-judge_v3-dev` | 38 | 58 | 20 | complete |

- Tokens per response, on the 96 test rows (`python eval/judge_v3.py --test`): in median 1,615, max 3,458; out, with the reasoning,
  median 904, max 2,943. Together 265,552 for the 96 rows, a mean of 2,766.
- Requests per day: on 24 Dec the two runs sent 147 requests within 80 minutes before the daily limit stopped them. Without the 54
  per-minute 429s that is 93. This fits a limit of 100 requests a day in which a request refused with a per-minute 429 does not
  count, but the headers were not read during the runs. A check of the 3 longest rows on that day has no run record and is not
  in these counts.
- Tokens per day: the 90 responses of 24 Dec used about 249,000 tokens at the mean above (an estimate). The run record
  does not hold the error text, so it does not show whether requests or tokens stopped the run.
- About one request in three met the 8,000 tokens per minute limit. The 38 responses of 25 Dec took 9 minutes.
- For planning: at most about 90 responses a day.

Sources: https://console.groq.com/docs/rate-limits, https://console.groq.com/docs/models,
https://console.groq.com/docs/structured-outputs, https://console.groq.com/docs/errors.

## Cohere

| Limit of a trial key | Value | Spacing in the code |
|---|---|---|
| Chat requests per minute, Command A | 20 | 4 s |
| API calls per month | 1,000 | |
| Tokens per minute | 100,000 (named in an example error text only) | |

- Trial keys are free and "are not permitted to be used for production or commercial purposes" (pricing page). In this
  project the key is for annotating evaluation questions. The question-answering service does not use it.
- The model is `command-a-03-2025` (Command A), with a context of 256,000 tokens and up to 8,000 tokens of output. No
  shutdown date is listed.
- JSON output with a schema: `response_format` with `type: json_object` and the schema in `json_schema`. One guide calls
  the field `schema`. With `json_schema`, a live reply used a key that only the schema named. The top level must be an
  object, and every object needs at least one required field.
- The token counts in the code are `usage.tokens`. They include a prompt that Cohere adds itself, about 600 tokens on a
  one-line request.
- The documentation names no rate-limit header and shows no error text for the monthly limit. The adapter takes a 429 as
  monthly when its text mentions a month, and stops with exit code 75. This has not been seen live. If the text says
  something else, the run stops with exit code 76 after the retries.
- Data use: for trial keys Cohere refers to its terms of use and privacy policy, which were not read. The
  dashboard's switch against training on prompts ("Data Controls") needs a payment method on file (seen 21 Dec 2026), so
  this project cannot use it. What follows from this: record 0024.

Sources: https://docs.cohere.com/docs/rate-limits, https://docs.cohere.com/reference/chat,
https://docs.cohere.com/docs/structured-outputs, https://docs.cohere.com/docs/models,
https://docs.cohere.com/reference/errors, https://cohere.com/pricing, https://cohere.com/data-usage-policy.

## Mistral

- The documentation says that the free mode includes "no API usage". Calls with a free-mode key return HTTP 402, code
  2314, until pay-as-you-go or a paid plan is enabled.
- This is what happens here: the key lists the models, and a chat request to `mistral-small-2603` or `ministral-3b-2512`
  returns 402 ("You need a subscription to access this API"). The header shows a limit of 0 requests per minute.
- The numbers for paid plans are shown in the admin panel only, which needs a login.
- The adapter is tested with fake responses. No live call has succeeded, so its JSON schema format is unconfirmed: the
  documentation calls the field `schema_definition`, the code sends `schema` as in the OpenAI format.

Sources: https://docs.mistral.ai/deployment/laplateforme/tier/, https://docs.mistral.ai/admin/billing-usage/subscriptions,
https://docs.mistral.ai/api/endpoint/chat.

## Terms of use

Both pages were read on 23 Dec 2026 through a text extraction, not as a legal review.

Gemini API Additional Terms of Service, effective 23 March 2026 (https://ai.google.dev/gemini-api/terms, which redirects to
https://aistudio.google.com/docs/terms):

- An API client that is made available to users in the EEA, Switzerland or the United Kingdom may use the paid services only. With
  the free key this service is therefore for the owner's own local use. Offering it to others needs the paid tier, which
  record 0016 rules out. The page does not say anything about a developer's own use of the free quota from these countries.
- On unpaid services Google uses prompts and replies to improve its products, and human reviewers may read them. For users in the
  EEA, Switzerland and the United Kingdom the page applies the data terms of the paid services to the free quota too, and under those
  Google does not use prompts or replies to improve its products. The other notes on data use in this repository describe the general
  rule for the free tier.
- Personal, sensitive or confidential information must not be sent to the unpaid services. Users must be 18 or older.

Qwen Research License Agreement, 19 September 2024, for `qwen2.5:3b`
(https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE):

- Use is allowed for non-commercial purposes only, which the licence defines as research or evaluation. Commercial use needs a
  separate licence from Alibaba Cloud.
- Whoever passes the model on must include the licence and its attribution notice. This repository does not contain the model.

## Considered and not used

| Provider | What its documentation says | Why not |
|---|---|---|
| Cerebras | API access needs a payment method; the 5 USD of credit expires after 30 days | billing is never enabled (record 0016) |
| OpenRouter | free models: 20 requests per minute, 50 per day, no token limit documented | the project owner decided against it, 12 Dec 2026 |
| NVIDIA (build.nvidia.com) | not read | possible fallback, no adapter built (record 0021) |

Sources: https://inference-docs.cerebras.ai/support/rate-limits, https://openrouter.ai/docs/api-reference/limits.

## What the harness does with a failure

| Signal | Action |
|---|---|
| 429, per minute | retry after 20, 40 and 60 s; then stop with exit code 76 |
| 503 | the same |
| 429, per day or per month | stop at once with exit code 75 |
| any other error | stop with the provider's message |

After exit code 75 or 76 the finished rows are saved, and the same command continues later. Replies are cached in
`cache/llm/` (not in the repository), so a repeated request costs no quota. The API does not use the cache.
