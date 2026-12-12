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
