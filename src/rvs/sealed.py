"""Guard for the sealed final question set (Subplan 13c): its questions are scored once, in Subplan 16."""
FINAL = "final"


def refuse_final(rows: list[dict], final_exam: bool) -> None:
    """Stop if any row has split `final` (verified or not), unless --final-exam was given."""
    if not final_exam and any(r.get("split") == FINAL for r in rows):
        raise SystemExit("this file has sealed questions (split final); they are scored once, with --final-exam")
