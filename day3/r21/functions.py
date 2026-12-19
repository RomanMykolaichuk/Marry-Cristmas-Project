"""Read-only academic calculations, independent of the MCP protocol."""
import csv
from pathlib import Path
from statistics import mean

DATA_FILE = Path(__file__).resolve().parent / "data" / "research_data.csv"


class ResearchError(ValueError):
    """An expected dataset or argument error."""


def load_records(path: Path = DATA_FILE) -> list[dict]:
    """Load a trusted local file; the path is never a tool argument."""
    records = []
    seen = set()
    try:
        with path.open(encoding="utf-8", newline="") as stream:
            reader = csv.DictReader(stream)
            if reader.fieldnames != ["id", "group", "pre_test", "post_test"]:
                raise ResearchError("Dataset must have id, group, pre_test, post_test columns.")
            for row in reader:
                if None in row or any(value is None for value in row.values()):
                    raise ResearchError("Dataset contains an incomplete or extra field.")
                try:
                    record_id = int(row["id"])
                    pre, post = int(row["pre_test"]), int(row["post_test"])
                except (ValueError, TypeError):
                    raise ResearchError("Dataset identifiers and scores must be integers.") from None
                group = row["group"]
                if record_id <= 0 or record_id in seen:
                    raise ResearchError("Dataset identifiers must be unique positive integers.")
                if group not in {"A", "B"} or not (0 <= pre <= 100 and 0 <= post <= 100):
                    raise ResearchError("Dataset contains an invalid group or score.")
                seen.add(record_id)
                records.append({"id": record_id, "group": group,
                                "pre_test": pre, "post_test": post})
    except (OSError, UnicodeError, csv.Error):
        raise ResearchError("The demonstration dataset could not be read.") from None
    if not records:
        raise ResearchError("The demonstration dataset is empty.")
    return records


def select_group(group: str, records: list[dict]) -> list[dict]:
    """Select a known group without accepting paths or queries."""
    if group not in ("A", "B"):
        raise ResearchError("Unknown group. Choose A or B.")
    selected = [row for row in records if row["group"] == group]
    if not selected:
        raise ResearchError("No records are available for the requested group.")
    return selected


def get_group_data(group: str) -> dict:
    """Return each selected synthetic record with its gain in points."""
    rows = select_group(group, load_records())
    annotated = [dict(r, gain=r["post_test"] - r["pre_test"]) for r in rows]
    return {"group": group, "count": len(rows), "records": annotated}


def _learning_gain(group: str, records: list[dict]) -> dict:
    rows = select_group(group, records)
    return {
        "group": group,
        "count": len(rows),
        "mean_pre_test": round(mean(row["pre_test"] for row in rows), 2),
        "mean_post_test": round(mean(row["post_test"] for row in rows), 2),
        "total_gain": sum(row["post_test"] - row["pre_test"] for row in rows),
        "mean_gain": round(mean(row["post_test"] - row["pre_test"] for row in rows), 2),
        "unit": "score points",
    }


def calculate_learning_gain(group: str) -> dict:
    """Return the sum and mean of paired score gains for one group."""
    return _learning_gain(group, load_records())


def compare_groups(group_a: str, group_b: str) -> dict:
    """Compare descriptive mean gains; difference is first minus second."""
    if group_a == group_b:
        raise ResearchError("Choose two different groups.")
    records = load_records()
    a = _learning_gain(group_a, records)
    b = _learning_gain(group_b, records)
    return {
        "group_a": group_a,
        "group_b": group_b,
        "mean_gain_a": a["mean_gain"],
        "mean_gain_b": b["mean_gain"],
        "difference": round(a["mean_gain"] - b["mean_gain"], 2),
        "unit": "score points",
        "interpretation": "Descriptive comparison of synthetic data only; no causal or statistical significance claim.",
    }


if __name__ == "__main__":
    print(compare_groups("A", "B"))
