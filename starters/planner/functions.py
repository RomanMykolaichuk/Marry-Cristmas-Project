"""Synthetic planned hours; descriptive estimates, not actual productivity."""
import csv
from pathlib import Path
DATA_FILE = Path(__file__).resolve().parent / "data" / "planner.csv"
PHASES = ("Design", "Experiment", "Reporting")


def select(phase, allow_all=False):
    if phase not in PHASES and not (allow_all and phase == "All"):
        raise ValueError("Unknown phase.")
    with DATA_FILE.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    for row in rows:
        row["hours"] = int(row["hours"])
        if row["hours"] < 0 or row["status"] not in ("done", "pending"):
            raise ValueError("Invalid planned task data.")
    return rows if phase == "All" else [row for row in rows if row["phase"] == phase]


def list_phase_tasks(phase: str):
    """List tasks and planned hours for one phase."""
    rows = select(phase)
    return {"phase": phase, "tasks": rows, "count": len(rows)}


def calculate_remaining_hours(phase: str):
    """Sum planned hours of pending tasks."""
    return {"phase": phase, "remaining_hours": sum(
        row["hours"] for row in select(phase, True) if row["status"] == "pending")}


def summarize_progress(phase: str):
    """Compute the share of planned hours assigned to completed tasks."""
    rows = select(phase, True)
    total = sum(row["hours"] for row in rows)
    done = sum(row["hours"] for row in rows if row["status"] == "done")
    if total == 0:
        raise ValueError("No planned hours; a percentage cannot be calculated.")
    return {"phase": phase, "completed_hours": done, "total_hours": total,
            "completed_percent": round(100 * done / total, 1)}
