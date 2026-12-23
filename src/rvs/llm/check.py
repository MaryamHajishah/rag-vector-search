"""One real call per provider, to see that the key, the model id and the JSON output work. Uses no cache.

    python -m rvs.llm.check              # make llm-check: gemini, groq and cohere
    python -m rvs.llm.check mistral      # one provider; Mistral has no free API use (docs/PROVIDERS.md)
"""
import argparse
import json
import logging
import time

from rvs.llm.client import complete

MODELS = {"gemini": "gemini-3.1-flash-lite", "groq": "openai/gpt-oss-120b", "cohere": "command-a-03-2025",
          "mistral": "mistral-small-2603"}
DEFAULT = ("gemini", "groq", "cohere")
SCHEMA = {"type": "object", "required": ["word"], "properties": {"word": {"type": "string"}}, "additionalProperties": False}


def main() -> None:
    logging.basicConfig(level=logging.WARNING, format="%(message)s")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("providers", nargs="*", help=f"default: {' '.join(DEFAULT)}")
    chosen = ap.parse_args().providers or DEFAULT
    if not set(chosen) <= set(MODELS):
        ap.error(f"providers are {' '.join(MODELS)}")
    failed = False
    for provider in chosen:
        start = time.perf_counter()
        try:
            r = complete(provider, MODELS[provider], "Reply in JSON.", "Set word to ready.", {"temperature": 0, "schema": SCHEMA})
            ok = json.loads(r["text"]) == {"word": "ready"}
            print(f"{provider} {MODELS[provider]}: {'ok' if ok else 'unexpected reply'} {r['text']!r} | {r['tokens_in']} in, "
                  f"{r['tokens_out']} out | stop {r['stop_reason']} | {1000 * (time.perf_counter() - start):.0f} ms")
        except (RuntimeError, SystemExit) as e:
            ok = False
            print(f"{provider} {MODELS[provider]}: FAILED: {e}")
        failed |= not ok
    raise SystemExit(1 if failed else 0)


if __name__ == "__main__":
    main()
