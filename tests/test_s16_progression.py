"""Exercise S16 teaching workflows on disposable generated starter copies."""
import json
import os
import py_compile
from pathlib import Path
import subprocess
import sys
import pytest
from scripts.package_starters import content

ROOT = Path(__file__).resolve().parents[1]

def extract(case, stage, folder):
    for name, data in content(case, stage).items():
        path = folder / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)

def run(folder, script="probe.py"):
    return subprocess.run([sys.executable, str(folder / script)], cwd=folder,
                          capture_output=True, text=True, timeout=70)

def passed(folder, script="probe.py"):
    r = run(folder, script)
    assert r.returncode == 0, r.stdout + r.stderr
    return r.stdout

def test_description_rediscovery(tmp_path):
    extract("research", 1, tmp_path)
    assert "Retrieve synthetic records for A or B." in passed(tmp_path, "describe_tools.py")
    server = tmp_path / "server.py"
    server.write_text(server.read_text().replace("Retrieve synthetic records for A or B.", "Retrieve synthetic A or B records for an academic review."), encoding="utf-8")
    assert "Retrieve synthetic A or B records for an academic review." in passed(tmp_path, "describe_tools.py")
    assert "PASS:" in passed(tmp_path)

@pytest.mark.parametrize("case", ["research","literature","planner"])
def test_same_folder_two_to_three(case, tmp_path):
    extract(case, 2, tmp_path)
    assert "PASS:" in passed(tmp_path)
    spec_file = tmp_path / "expected.json"
    spec = json.loads(spec_file.read_text())
    if case == "research":
        data = tmp_path / "data/research_data.csv"
        data.write_text(data.read_text().replace("1,A,45,68", "1,A,45,73"), encoding="utf-8")
        spec["checks"][1]["valid"] = {"group":"A"}
        spec["checks"][1]["expected"] = {"group":"A","mean_gain":23.0}
        third_expected = {"mean_gain_a":23.0,"mean_gain_b":7.8,"difference":15.2}
    elif case == "literature":
        data = tmp_path / "data/literature.csv"
        data.write_text(data.read_text().rstrip()+"\nL7,New fictional entry,2026,education,review\n", encoding="utf-8")
        spec["checks"][0]["valid"] = {"id":"L7"}
        spec["checks"][0]["expected"] = {"id":"L7","year":2026}
        spec["checks"][1]["expected"] = {"ids":["L2","L5","L7"],"count":3}
        third_expected = {"counts":{"survey":1,"experiment":1,"review":2}}
    else:
        data = tmp_path / "data/planner.csv"
        data.write_text(data.read_text().replace("P3,Run pilot,Experiment,8,pending","P3,Run pilot,Experiment,8,done"), encoding="utf-8")
        spec["checks"][1]["expected"] = {"remaining_hours":12}
        third_expected = {"completed_hours":21,"total_hours":33,"completed_percent":63.6}
    spec_file.write_text(json.dumps(spec),encoding="utf-8")
    assert "PASS:" in passed(tmp_path)
    # Preserve the adapted data and two-tool specifications; add just the third registration.
    server = tmp_path / "server.py"
    prior = server.read_text(encoding="utf-8")
    marker = 'if __name__ == "__main__":'
    # Personalise description as evidence the first two registrations survive.
    prior = prior.replace("structured_output=True)", "structured_output=True)",1)
    prior = prior.replace("    try:", "    # Personal reviewed adaptation\n    try:",1)
    reference = content(case,3)["server.py"].decode()
    third = reference[reference.rfind("@mcp.tool"):reference.index(marker)]
    full = json.loads(content(case,3)["expected.json"])
    third_check = full["checks"][2]
    third_check["expected"] = third_expected
    if case == "literature":
        third_check["valid"] = {"topic":"education"}
    import_line = next(line for line in prior.splitlines() if line.startswith("from schemas import "))
    prior = prior.replace(import_line, import_line+", "+third_check["schema"])
    server.write_text(prior.replace(marker,third+marker),encoding="utf-8")
    spec["checks"].append(third_check)
    spec["checkpoint"] = 3
    spec_file.write_text(json.dumps(spec),encoding="utf-8")
    assert "Personal reviewed adaptation" in server.read_text()
    assert "PASS: 3 real MCP tools" in passed(tmp_path)

def test_clinic_failure_and_repair(tmp_path):
    extract("research",4,tmp_path)
    assert "PASS:" in passed(tmp_path)
    path = tmp_path/"functions.py"
    original = path.read_text(encoding="utf-8")
    expected = (tmp_path/"expected.json").read_bytes()
    # Force a real timestamp-based bytecode cache, then edit without changing
    # the recorded modification time or source size. This reproduces the
    # intermittent CI false PASS deterministically, without sleeps.
    baseline_stat = path.stat()
    py_compile.compile(str(path), doraise=True,
                       invalidation_mode=py_compile.PycInvalidationMode.TIMESTAMP)
    wrong = original.replace('round(a["mean_gain"] - b["mean_gain"], 2)','round(b["mean_gain"] - a["mean_gain"], 2)')
    assert original != wrong and len(original.encode()) == len(wrong.encode())
    path.write_text(wrong,encoding="utf-8",newline="")
    os.utime(path, ns=(baseline_stat.st_atime_ns, baseline_stat.st_mtime_ns))
    failure = run(tmp_path)
    assert failure.returncode != 0 and "difference: expected" in failure.stderr
    # Also verify recovery even if the wrong version has been cached.
    wrong_stat = path.stat()
    py_compile.compile(str(path), doraise=True,
                       invalidation_mode=py_compile.PycInvalidationMode.TIMESTAMP)
    path.write_text(original,encoding="utf-8",newline="")
    os.utime(path, ns=(wrong_stat.st_atime_ns, wrong_stat.st_mtime_ns))
    assert (tmp_path/"expected.json").read_bytes() == expected
    assert "PASS:" in passed(tmp_path)

def test_advanced_timed_assignments():
    import re
    html=(ROOT/"web/advanced.html").read_text(encoding="utf-8")
    for day, expected in [(2,[(0,40),(40,55),(55,75),(75,90),(90,115),(115,140),(140,160),(160,175),(175,180)]),(4,[(0,40),(40,60),(60,90),(90,110),(110,130),(130,150),(150,170),(170,180)])]:
        section=html.split(f'id="day{day}"',1)[1].split("</section>",1)[0]
        actual=[tuple(map(int,x)) for x in re.findall(r"<td>(\d+)–(\d+)</td>",section)]
        assert actual==expected
