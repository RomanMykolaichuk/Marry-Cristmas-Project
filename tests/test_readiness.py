import csv
from pathlib import Path
import pytest
from scripts.readiness_summary import summarize, FIELDS

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "docs/instructor/readiness/roster.template.csv"


def rows():
    with TEMPLATE.open(newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def save(tmp_path, data, fields=FIELDS):
    path = tmp_path / "private.csv"
    with path.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(data)
    return path


def test_blank_is_not_ready():
    result = summarize(TEMPLATE)
    assert result["confirmed"] == result["essential_ready"] == 0
    assert result["cohort_essential_gate"] == "OPEN"
    assert result["launch_decision"].startswith("NOT MADE")


def test_essential_and_advanced_independent(tmp_path):
    data = rows()
    for row in data[:6]:
        row.update(confirmed="CONFIRMED", route="ESSENTIAL", materials="PASS", worksheet="PASS", meeting="PASS", recovery="PASS")
    data[0].update(route="ADVANCED", cp0="PASS", real_mcp="PASS")
    data[1].update(route="ADVANCED", cp0="PASS", real_mcp="BLOCKED")
    result = summarize(save(tmp_path, data))
    assert result["cohort_essential_gate"] == "PASS"
    assert result["essential_ready"] == 6
    assert result["advanced_requested"] == 2 and result["advanced_local_ready"] == 1
    assert result["launch_decision"].startswith("NOT MADE")
    data[2]["meeting"] = "BLOCKED"
    data[3]["materials"] = "NOT CHECKED"
    result = summarize(save(tmp_path, data))
    assert result["essential_ready"] == 4
    assert result["essential_blocked"] == result["essential_unverified"] == 1
    assert result["cohort_essential_gate"] == "OPEN"


@pytest.mark.parametrize("problem", ["duplicate", "unconfirmed-pass", "invalid", "extra"])
def test_reject_bad_records(tmp_path, problem):
    data = rows()
    fields = FIELDS
    if problem == "duplicate":
        data[1]["slot"] = data[0]["slot"]
    elif problem == "unconfirmed-pass":
        data[0]["meeting"] = "PASS"
    elif problem == "invalid":
        data[0]["confirmed"] = "yes"
    else:
        fields = (*FIELDS, "email")
        for row in data:
            row["email"] = "example"
    with pytest.raises(ValueError):
        summarize(save(tmp_path, data, fields))


def test_public_readiness_materials_have_no_collection():
    page = (ROOT / "web/get-ready.html").read_text(encoding="utf-8")
    assert "<form" not in page and "<script" not in page
    assert "NOT CHECKED" in page and "30 December 2026" in page
    assert "readiness-reply.txt" in page
    assert "No readiness data collected" in page
