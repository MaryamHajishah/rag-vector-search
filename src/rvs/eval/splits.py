"""Which split an eval script may score (docs/EVAL.md, sections 6 and 8).

dev is the default. Validation needs --look N, and look N must already be a row of docs/LOOKS.md, at most 3 of them.
The final split needs --final-exam. The question files of schema v2 call the validation split `test`.
"""
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
LOOKS = ROOT / "docs" / "LOOKS.md"
MAX_LOOKS = 3   # docs/EVAL.md, section 8: before release


def current(split: str) -> str:
    """The name of a split today: the v2 `test` split became validation."""
    return "validation" if split == "test" else split


def add_options(ap: argparse.ArgumentParser) -> None:
    ap.add_argument("--split", choices=("dev", "validation", "final"), help="default dev")
    ap.add_argument("--look", type=int, metavar="N", help="score validation as look N, logged in docs/LOOKS.md before the run")
    ap.add_argument("--final-exam", action="store_true", help="score the sealed final questions (once, at release)")


def logged_looks() -> dict[int, list[str]]:
    """Look number -> date, setups, purpose, from the first table of docs/LOOKS.md. A row with an empty cell is not a log
    entry."""
    section = LOOKS.read_text().split("## Looks", 1)[1].split("\n## ", 1)[0]
    rows = [[cell.strip() for cell in line.strip().strip("|").split("|")] for line in section.splitlines()
            if re.match(r"\|\s*\d+\s*\|", line)]
    return {int(row[0]): row[1:] for row in rows if len(row) == 4 and all(row)}


def require_look(look: int | None) -> None:
    """Stop unless validation may be scored now."""
    if look is None:
        raise SystemExit("validation is scored only as a look: add a row to docs/LOOKS.md (number, date, setups, purpose), "
                         f"then run with --look N (at most {MAX_LOOKS} before release)")
    if not 1 <= look <= MAX_LOOKS:
        raise SystemExit(f"--look {look}: the budget is looks 1 to {MAX_LOOKS} (docs/EVAL.md, section 8)")
    logged = logged_looks()
    if look not in logged:
        raise SystemExit(f"look {look} is not logged: add its row to docs/LOOKS.md first (logged so far: {sorted(logged) or 'none'})")
    print(f"validation, look {look}: {' | '.join(logged[look])}")


def choose(split: str | None, look: int | None, final_exam: bool) -> str:
    """The split to score. --look N alone means validation and --final-exam alone means final."""
    if split == "final" and not final_exam:
        raise SystemExit("the final split is sealed: it is scored once, with --final-exam")
    if final_exam:
        if split not in (None, "final") or look is not None:
            raise SystemExit("--final-exam scores the final split only")
        return "final"
    if split == "validation" or (split is None and look is not None):
        require_look(look)
        return "validation"
    if look is not None:
        raise SystemExit(f"--look is for validation, not for {split}")
    return "dev"


def require_allowed(splits: set[str], look: int | None, final_exam: bool) -> None:
    """For a script that gets rows instead of choosing questions: the same rules for the splits it finds."""
    splits = {current(s) for s in splits}
    if "final" in splits and not final_exam:
        raise SystemExit("these rows are from sealed questions (split final); they are scored once, with --final-exam")
    if "validation" in splits:
        require_look(look)


def pick(questions: list[dict], split: str, path: Path) -> list[dict]:
    """The questions of one split; an empty choice is a mistake, not a result."""
    chosen = [q for q in questions if current(q["split"]) == split]
    if not chosen:
        raise SystemExit(f"{path} has no {split} questions")
    return chosen
