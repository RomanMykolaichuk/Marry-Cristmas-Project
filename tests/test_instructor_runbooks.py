"""Check the written instructor timetable and safety/evidence boundaries.

This is document validation, not a physical rehearsal.
"""
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "docs/instructor"
RUN = GUIDE / "rehearsal"


def test_three_live_sessions_and_blocks():
    workshop = json.loads((ROOT / "docs/workshop.json").read_text(encoding="utf-8"))
    live = [day for day in workshop["delivery"]["days"] if day["mode"] == "live"]
    for day in live:
        text = (RUN / f'day{day["day"]}.md').read_text(encoding="utf-8")
        assert day["topic"] in text
        blocks = re.split(r"^## (\d{2})–(\d{2}) — ", text, flags=re.M)
        current = 0
        assert len(blocks) >= 13
        for start, end, content in zip(blocks[1::3], blocks[2::3], blocks[3::3]):
            assert int(start) == current
            assert int(end) > int(start)
            current = int(end)
            for label in ("Screen/action:", "Say:", "Participant action:", "Expected:", "Fallback:"):
                assert label in content, (day["day"], start, label)
        assert current == day["minutes"] == 90
        assert "Essential" in text and "Fallback:" in text


def test_independent_schedule_and_evidence_gates():
    text = (RUN / "independent.md").read_text(encoding="utf-8")
    for day in (2, 4):
        section = text.split(f"## Day {day} —", 1)[1].split("\n## ", 1)[0]
        spans = re.findall(r"^\| (\d+)–(\d+) \|", section, flags=re.M)
        assert spans == [("0","5"),("5","15"),("15","25"),("25","35"),("35","40")]
    guide = (GUIDE / "s13.md").read_text(encoding="utf-8")
    assert "physical rehearsal deferred" in guide
    assert "five minutes" in guide.lower()
    for name in ("day1.md","day3.md","day5.md","independent.md","cue-sheet.md"):
        assert (RUN / name).is_file()
        assert "rehearsal/" + name in guide
    record = (GUIDE / "evidence/s13-rehearsal-template.md").read_text(encoding="utf-8")
    assert "NOT CHECKED" in record
    assert "| PASS |" not in record
    assert "30 December 2026" in text
    assert "No compulsory presentation" in text


def test_demo_action_names_exist():
    demo = (ROOT / "app/static/demo.html").read_text(encoding="utf-8")
    cue = (RUN / "cue-sheet.md").read_text(encoding="utf-8")
    for label in ("Show source data","Discover real tools","Ask without tools","Ask with tools",
                  "Compare A and B","Request group C","Retry group A","Download observed evidence (JSON)"):
        assert label in demo and label in cue


def test_s16_current_route_consistency():
    """A documentation regression must not reintroduce the archived schedule."""
    workshop = json.loads((ROOT / "docs/workshop.json").read_text(encoding="utf-8"))
    for day in (2, 4):
        item = next(d for d in workshop["delivery"]["days"] if d["day"] == day)
        assert (item["required_minutes_min"], item["required_minutes_max"], item["extended_minutes"]) == (35, 45, 180)
    assert workshop["delivery"]["core_minutes_min"] == 340
    assert workshop["delivery"]["core_minutes_max"] == 360
    assert workshop["delivery"]["extended_minutes"] == 630
    # Core operational documents must describe the same project and both checkpoints.
    current = ["START-HERE.md", "plan.md", "s9.md", "s13.md", "s11c.md", "s14.md", "s16.md",
               "rehearsal/independent.md", "rehearsal/cue-sheet.md"]
    current += [f"rehearsal/day{d}.md" for d in (1, 3, 5)]
    current += [f"rehearsal/day{d}-speaker-notes.md" for d in range(1, 6)]
    for name in current:
        body = (GUIDE / name).read_text(encoding="utf-8")
        assert "Essential 40 minutes" in body and "Advanced 180 minutes total" in body, name
        assert "CP2" in body and "same Day 2 folder" in body, name
        assert "third tool" in body and "CP3/CP4 are separate recovery references" in body, name
        assert body.count("private checkpoint") >= 2, name
    archived = (GUIDE / "plan-mcp2.md").read_text(encoding="utf-8")
    assert archived.startswith("# ARCHIVED")
    assert "not a delivery" in (GUIDE / "START-HERE.md").read_text(encoding="utf-8")
    assert "S10 will package" not in (GUIDE / "s9.md").read_text(encoding="utf-8")
    assert "Day 3: show the case CSV" not in (GUIDE / "s11c.md").read_text(encoding="utf-8")


def test_s16_message_drafts_and_readiness():
    drafts = (GUIDE / "readiness/messages.md").read_text(encoding="utf-8")
    for day in (2, 4):
        section = drafts.split(f"## Day {day} mission", 1)[1].split("\n## ", 1)[0]
        assert "Essential — 40 minutes" in section
        assert "Advanced — 180 minutes total" in section
        assert "including the Essential 40 minutes" in section
        assert "CP2" in section and "same Day 2 folder" in section
        assert "private checkpoint" in section
        assert f"advanced.html#day{day}" in section and "advanced-checkpoint.txt" in section
        assert "two" in section
        if day == 4:
            assert "third" in section and "CP3/CP4 are separate recovery references" in section
    welcome = drafts.split("## Welcome and Day 0", 1)[1].split("\n## ", 1)[0]
    assert "180 minutes total" in welcome and "CP2" in welcome and "same Day 2 folder" in welcome
    submission = drafts.split("## Final submission", 1)[1].split("\n## ", 1)[0]
    assert "Day 2 two-tool and Day 4 three-tool private checkpoints" in submission
    assert "30 December 2026" in submission and "No compulsory final presentation" in submission
    for name in ("web/get-ready.html", "web/readiness-reply.txt", "invitation-en.md", "docs/participant/README.md"):
        body = (ROOT / name).read_text(encoding="utf-8")
        assert "40 minutes" in body and "180 minutes total" in body, name
        assert "CP2" in body and "same Day 2 folder" in body and "private checkpoint" in body, name
    assert "[confirmed channel and window]" in drafts
    assert "[confirmed cutoff and time zone]" in drafts
    release = json.loads((ROOT / "release.json").read_text(encoding="utf-8"))
    assert release["delivery_authorized"] is False
    assert release["physical_acceptance"] == "DEFERRED"
