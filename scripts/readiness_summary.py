"""Local anonymised readiness counts; no network, writes or launch authorization."""
import argparse
import csv
import json
from pathlib import Path

FIELDS = ("slot", "confirmed", "materials", "worksheet", "meeting", "recovery",
          "route", "cp0", "real_mcp", "vscode", "remote")
SLOTS = {f"P{i:02d}" for i in range(1, 9)}
STATUS = {"PASS", "BLOCKED", "NOT CHECKED"}
ESSENTIAL = ("materials", "worksheet", "meeting", "recovery")


def summarize(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if tuple(reader.fieldnames or ()) != FIELDS:
            raise ValueError("Use the fixed anonymised roster header; no extra columns.")
        rows = list(reader)
    if len(rows) != 8 or {r["slot"] for r in rows} != SLOTS:
        raise ValueError("Use exactly the eight unique anonymised slots P01–P08.")
    for row in rows:
        if None in row or any(v is None for v in row.values()):
            raise ValueError("Incomplete or extra fields.")
        if row["confirmed"] not in {"CONFIRMED", "UNCONFIRMED"} or row["route"] not in {"ESSENTIAL", "ADVANCED", "UNDECIDED"}:
            raise ValueError("Invalid confirmation or route status.")
        if any(row[field] not in STATUS for field in (*ESSENTIAL, "cp0", "real_mcp", "vscode", "remote")):
            raise ValueError("Invalid check status. Use PASS, BLOCKED or NOT CHECKED.")
        if row["confirmed"] == "UNCONFIRMED" and (row["route"] != "UNDECIDED" or any(row[f] != "NOT CHECKED" for f in (*ESSENTIAL, "cp0", "real_mcp", "vscode", "remote"))):
            raise ValueError("Unconfirmed slots must remain blank-status placeholders.")
    confirmed = [row for row in rows if row["confirmed"] == "CONFIRMED"]
    ready = [row for row in confirmed if all(row[f] == "PASS" for f in ESSENTIAL)]
    advanced = [row for row in confirmed if row["route"] == "ADVANCED"]
    advanced_ready = [row for row in advanced if row in ready and row["cp0"] == row["real_mcp"] == "PASS"]
    blocked = sum(any(row[f] == "BLOCKED" for f in ESSENTIAL) for row in confirmed)
    return {"confirmed": len(confirmed), "target_cohort_met": 6 <= len(confirmed) <= 8,
            "essential_ready": len(ready), "essential_blocked": blocked,
            "essential_unverified": len(confirmed)-len(ready)-blocked,
            "advanced_requested": len(advanced), "advanced_local_ready": len(advanced_ready),
            "advanced_vscode_reported_pass": sum(row["vscode"]=="PASS" for row in advanced),
            "advanced_remote_reported_pass": sum(row["remote"]=="PASS" for row in advanced),
            "cohort_essential_gate": "PASS" if 6 <= len(confirmed) <= 8 and len(ready) == len(confirmed) else "OPEN",
            "launch_decision": "NOT MADE — instructor must review other gates"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("roster", type=Path)
    args = parser.parse_args()
    try:
        report = summarize(args.roster)
    except (ValueError, OSError, csv.Error) as exc:
        # Do not print raw rows or local filenames.
        parser.exit(1, "Readiness summary failed: check the file and fixed status format.\n")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
