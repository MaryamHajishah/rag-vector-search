"""The run registry: every eval run writes runs/<run_id>.json, and tables are built from these files.

    python -m rvs.eval.runs                                   # every record as a Markdown table, oldest first
    python -m rvs.eval.runs --script answer_eval --split dev

A record holds what is needed to judge and repeat a number: git commit and dirty flag, settings, model ids, protocol
and dataset version with the SHA-256 of the question file, start and end, requests sent and replies taken from the
cache, the metrics (aggregates with count and 95 % interval), and the path and SHA-256 of the per-question rows. The
records are committed. The per-question rows are not, so a record never holds a question, an answer or a question id.

`status` is "complete", "paused" (a daily quota or an overloaded provider, exit code 75 or 76; no metrics) or "failed".
"""
import argparse
import contextlib
import datetime as dt
import hashlib
import json
import subprocess
from pathlib import Path

from rvs.llm.client import Paused, usage

ROOT = Path(__file__).resolve().parents[3]
RUNS_DIR = ROOT / "runs"
PAUSE_CODES = (75, 76)   # rvs.llm.client: DailyQuota, ProviderBusy
PROTOCOL_V2 = "v2"   # docs/decisions/0011: article-level gold, citation correctness; what the scripts of v2 measure
DATASETS = {"questions.jsonl": "v1", "questions_v2.jsonl": "v2"}   # any other file is "unversioned"


def now() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc)


def sha256(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def shown(path: Path) -> str:
    """The path inside the repository, or only the file name for one outside it: records are public."""
    path = Path(path).resolve()
    return str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else path.name


def git_state() -> dict:
    """The commit, and whether any file differs from it. runs/ is left out: a new record does not change the code."""
    def git(*args: str) -> str | None:
        try:
            return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()
        except (OSError, subprocess.CalledProcessError):
            return None
    changes = git("status", "--porcelain", "--", ".", ":(exclude)runs")
    return {"sha": git("rev-parse", "HEAD"), "dirty": None if changes is None else bool(changes)}


def dataset(path: Path, questions: list[dict], split: str) -> dict:
    """The question file a run used. `questions` are the ones it scored, after the split filter."""
    return {"file": shown(path), "version": DATASETS.get(Path(path).name, "unversioned"), "schema": questions[0]["schema"],
            "sha256": sha256(path), "split": split, "answerable": sum(q["answerable"] for q in questions),
            "unanswerable": sum(not q["answerable"] for q in questions)}


def rows_file(path: Path) -> dict:
    """The file with the per-question rows, identified by its hash."""
    return {"file": shown(path), "sha256": sha256(path)}


@contextlib.contextmanager
def record(script: str, setup: str, models: dict, config: dict, data: dict | None = None, protocol: str = PROTOCOL_V2,
           look: int | None = None):
    """Write one run record when the block ends, whatever ends it. The block adds `metrics`, `outcomes` and, when it
    measured them, `latency_ms`. A Paused that reaches the end of the block becomes the script's exit code."""
    start = now()
    split = (data or {}).get("split")
    r = {"run_id": f"{start:%Y%m%dT%H%M%SZ}-{script}" + (f"-{split}" if split else ""), "script": script, "setup": setup,
         "status": "failed", "started_utc": start.isoformat(timespec="seconds"), "ended_utc": None, "git": git_state(),
         "protocol": protocol, "look": look, "dataset": data, "models": models, "config": config, "metrics": {}, "outcomes": None}
    try:
        yield r
        r["status"] = "complete"
    except (Paused, SystemExit) as e:
        if e.code in PAUSE_CODES:
            r |= {"status": "paused", "exit_code": e.code}
        if isinstance(e, Paused):
            print(e)
            raise SystemExit(e.code) from e
        raise
    finally:
        r |= {"ended_utc": now().isoformat(timespec="seconds"), "llm": usage()}
        write(r)


def write(r: dict) -> Path:
    """Never over another record: two runs within one second get -2, -3, ..."""
    RUNS_DIR.mkdir(exist_ok=True)
    base, n = r["run_id"], 1
    while True:
        try:
            with (RUNS_DIR / f"{r['run_id']}.json").open("x") as f:
                f.write(json.dumps(r, indent=1) + "\n")
            break
        except FileExistsError:
            n += 1
            r["run_id"] = f"{base}-{n}"
    path = RUNS_DIR / f"{r['run_id']}.json"
    print(f"run record ({r['status']}): {shown(path)}")
    return path


def load(script: str | None = None, split: str | None = None, status: str = "complete") -> list[dict]:
    records = sorted((json.loads(p.read_text()) for p in RUNS_DIR.glob("*.json")),
                     key=lambda r: (r["started_utc"], r["run_id"]))   # oldest first
    return [r for r in records if r["status"] == status and script in (None, r["script"])
            and split in (None, (r["dataset"] or {}).get("split"))]


def table(records: list[dict]) -> str:
    """One row per record, one column per metric, each cell as the metric's own text: value (count) [interval]."""
    metrics = list(dict.fromkeys(m for r in records for m in r["metrics"]))
    head = ["Run", "Setup", "Dataset", "Protocol", "Commit", *metrics]
    lines = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    for r in records:
        d, g = r["dataset"], r["git"]
        cells = [r["run_id"], r["setup"], f"{d['version']} {d['split']}" if d else "-", r["protocol"],
                 (g["sha"] or "unknown")[:7] + (" (dirty)" if g["dirty"] else "")]
        lines.append("| " + " | ".join(cells + [r["metrics"][m]["text"] if m in r["metrics"] else "-" for m in metrics]) + " |")
    return "\n".join(lines)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--script", help="only records of this script")
    ap.add_argument("--split", help="only records of this split")
    ap.add_argument("--status", choices=("complete", "paused", "failed"), default="complete")
    args = ap.parse_args()
    records = load(args.script, args.split, args.status)
    print(table(records) if records else "no such records")


if __name__ == "__main__":
    main()
