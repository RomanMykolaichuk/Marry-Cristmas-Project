"""Fictional bibliographic metadata; no real publication claims."""
import csv
from pathlib import Path
DATA_FILE = Path(__file__).resolve().parent / "data" / "literature.csv"


def records():
    with DATA_FILE.open(encoding="utf-8", newline="") as stream:
        rows = list(csv.DictReader(stream))
    for row in rows:
        row["year"] = int(row["year"])
    return rows


def select_topic(topic):
    if topic not in ("education", "research"):
        raise ValueError("Choose education or research.")
    return [row for row in records() if row["topic"] == topic]


def get_reference(id: str):
    """Look up one fictional metadata record by its identifier."""
    for row in records():
        if row["id"] == id:
            return row
    raise ValueError("Unknown reference identifier.")


def filter_references(topic: str, min_year: int):
    """Select known metadata by topic and minimum year."""
    if not 2023 <= min_year <= 2026:
        raise ValueError("Choose a year from 2023 to 2026.")
    ids = [row["id"] for row in select_topic(topic) if row["year"] >= min_year]
    return {"ids": ids, "count": len(ids)}


def count_by_method(topic: str):
    """Count methods recorded for the selected topic."""
    counts = {}
    for row in select_topic(topic):
        method = row["method"]
        counts[method] = counts.get(method, 0) + 1
    return {"topic": topic, "counts": counts}
