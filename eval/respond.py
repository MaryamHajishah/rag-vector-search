"""Responses of a named setup to one split of the gold (schema v3), for the judge and the baseline.

    python eval/respond.py --setup B                    # dev
    python eval/respond.py --setup v1
    python eval/respond.py --setup B --look 1           # validation, after look 1 was logged in docs/LOOKS.md
    python eval/respond.py --setup B --dataset v3.1     # any split; the questions are those of v3.0, the run record names v3.1

The setups are fixed here (SETUPS), so the answer settings in .env have no effect. One row per question goes to
eval/results/responses_v3_<split>_<setup>.jsonl as soon as it is made: settings, response, context ids, valid and invalid
citations, refusal reason, latency. The same command continues after the saved rows. When a daily quota is reached or the
provider stays overloaded, the run exits with code 75 or 76. The reply cache of rvs.llm.client is on, so a repeated
request costs no quota. Questions and ids are printed for dev only.

A finished run writes one run record with the counts and the latency. It has no quality metrics: those need labels
(docs/EVAL.md, section 5). Running the command again sends nothing and changes no file.
"""
import argparse
import collections
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))  # the eval scripts are siblings, not a package
from answer_eval import SETTINGS, latency, load_chunks, models, run_saved, setup  # noqa: E402

from rvs.eval.runs import dataset, load, record, rows_file, sha256  # noqa: E402
from rvs.eval.schema import load_questions  # noqa: E402
from rvs.eval.splits import add_options, choose  # noqa: E402
from rvs.generate.answer import settings  # noqa: E402
from rvs.llm.client import usage, use_cache  # noqa: E402

EVAL = Path(__file__).parent
GOLD = EVAL / "gold" / "v3"
GOLD_MARKED = EVAL / "gold" / "v3.1"   # the same questions with the marks of the key facts (record 0033)
DATASETS = ("v3.0", "v3.1")   # a run on dataset v3.x is scored and recorded under protocol v3.x
DATASET = "v3.0"              # the default until v3.1 is frozen
RESULTS = EVAL / "results"
COMMON = {"RETRIEVAL_STORE": "pgvector", "RETRIEVAL_INDEX": "hnsw", "RETRIEVAL_STRATEGY": "legal_unit",
          "REFUSAL_DESIGN": "inline", "CITATION_PASS": "inline",
          "GREY_HIGH": "0.67", "CASCADE_MODEL": "gemini-3.1-flash-lite"}   # the last two are saved but unused with inline
SETUPS = {
    # the first version: RESULTS.md, "Refusal and citations" and "Answers, v2 test"; vector mode means bge-small
    "v1": COMMON | {"LLM_PROVIDER": "ollama", "OLLAMA_MODEL": "qwen2.5:3b", "RETRIEVAL_MODE": "vector",
                    "REFUSAL_THRESHOLD": "0.7229", "ANSWER_K": "5", "PROMPT_VERSION": "v1",
                    "CONTEXT_EXPAND": "off", "CONTEXT_EXPAND_TOP": "10"},
    # the current system: docs/decisions/0006
    "B": COMMON | {"LLM_PROVIDER": "gemini", "GEMINI_MODEL": "gemini-3.1-flash-lite", "RETRIEVAL_MODE": "article",
                   "REFUSAL_THRESHOLD": "0.6185", "ANSWER_K": "10", "PROMPT_VERSION": "v2",
                   "CONTEXT_EXPAND": "unit", "CONTEXT_EXPAND_TOP": "10"},
}


def responses_path(split: str, name: str) -> Path:
    return RESULTS / f"responses_v3_{split}_{name}.jsonl"


def add_dataset_option(ap: argparse.ArgumentParser) -> None:
    ap.add_argument("--dataset", choices=DATASETS, default=DATASET, help=f"version of the gold, default {DATASET}")


def gold(split: str, final_exam: bool = False, version: str = DATASET) -> tuple[Path, list[dict], str]:
    """(file, questions, dataset version) of one split. The file must be the one the manifest names."""
    folder = {"v3.0": GOLD, "v3.1": GOLD_MARKED}[version]
    if not (folder / "MANIFEST.json").exists():
        raise SystemExit(f"there is no dataset {version} yet")
    path, manifest = folder / f"{split}.jsonl", json.loads((folder / "MANIFEST.json").read_text())
    if (manifest["dataset"], manifest["status"]) != (version, "frozen") or sha256(path) != manifest["files"][path.name]["sha256"]:
        raise SystemExit(f"{path.name} is not the frozen file of the manifest of dataset {version}")
    return path, load_questions(path, final_exam, schema="v3"), manifest["dataset"]


def with_articles(questions: list[dict], chunks: dict) -> list[dict]:
    """The rows of answer_eval carry expected_articles; for v3 gold these are the articles of the gold units."""
    return [q | {"expected_articles": sorted({a for u in q["gold_units"] for a in chunks[u]["articles"]})} for q in questions]


def outcomes(rows: list[dict]) -> dict:
    return {"answered": sum(not r["refused"] for r in rows),
            "refused_by_code": dict(collections.Counter(r["refusal_reason"] for r in rows if r["refused"]))}


def respond(name: str, split: str, look: int | None = None, final_exam: bool = False, version: str = DATASET) -> list[dict]:
    os.environ.update(SETUPS[name])
    s = settings()
    path, questions, version = gold(split, final_exam, version)
    out = responses_path(split, name)
    before = sum(1 for _ in out.open()) if out.exists() else 0
    use_cache(True)
    if before == len(questions) and any(r["outcomes"]["sha256"] == sha256(out) for r in load("respond", split)):
        rows = run_saved(questions, s, out)   # every row is saved: this only checks the settings
        print(f"{out.name}: complete and recorded, nothing to do")
        return rows
    with record("respond", f"{name}: {setup(s)}", models(s), {k: s[k] for k in SETTINGS},
                dataset(path, questions, split) | {"version": version}, protocol=version, look=look) as r:
        rows = run_saved(with_articles(questions, load_chunks(s["strategy"])), s, out)
        r |= {"counts": outcomes(rows), "latency_ms": latency(rows),
              "outcomes": rows_file(out) | {"rows": len(rows), "from_earlier_runs": before}}
    return rows


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--setup", choices=SETUPS, required=True)
    add_options(ap)
    add_dataset_option(ap)
    args = ap.parse_args()
    split = choose(args.split, args.look, args.final_exam)
    rows = respond(args.setup, split, args.look, args.final_exam, args.dataset)
    print(f"\nsetup {args.setup}, {split}: {len(rows)} responses | {outcomes(rows)}")
    if ms := latency(rows):
        print(f"latency ms over {ms['n']} live responses, without spacing pauses: p50 {ms['p50']} p95 {ms['p95']}")
    print(f"LLM use this run: {usage()}")


if __name__ == "__main__":
    main()
