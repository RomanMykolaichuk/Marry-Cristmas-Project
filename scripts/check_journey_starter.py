"""Run the exact participant setup in fresh extracted folders, then adapt a case."""
import csv
import json
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile
from scripts.package_starters import build_starters, CASES


def run(args, cwd):
    result = subprocess.run(args, cwd=cwd, capture_output=True, text=True, timeout=300)
    print(result.stdout)
    if result.returncode:
        print(result.stderr)
        raise RuntimeError("Starter command failed")
    return result.stdout


def adapt(case, folder):
    data = folder/"data"/CASES[case]["data"]
    with data.open(encoding="utf-8",newline="") as stream:
        reader = csv.DictReader(stream)
        rows, fields = list(reader), reader.fieldnames
    spec_path = folder/"expected.json"
    spec = json.loads(spec_path.read_text(encoding="utf-8"))
    checks = {check["name"]:check for check in spec["checks"]}
    if case == "research":
        rows[0]["post_test"] = str(int(rows[0]["post_test"])+5)
        checks["compare_groups"]["expected"].update(mean_gain_a=23.0,difference=15.2)
    elif case == "literature":
        rows.append(dict(id="L7",title="Fictional learning study",year="2026",topic="education",method="review"))
        checks["filter_references"]["expected"].update(ids=["L2","L5","L7"],count=3)
    else:
        rows[2]["status"]="done"
        checks["calculate_remaining_hours"]["expected"]["remaining_hours"]=12
        checks["summarize_progress"]["expected"].update(completed_hours=21,completed_percent=63.6)
    with data.open("w",encoding="utf-8",newline="") as stream:
        writer=csv.DictWriter(stream,fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    spec_path.write_text(json.dumps(spec,indent=2)+"\n",encoding="utf-8")


def main():
    with TemporaryDirectory() as temp:
        root=Path(temp)
        build_starters(root)
        for case in CASES:
            for stage,label in [(0,"ready"),(4,"final-template")]:
                folder=root/f"{case} CP{stage} working copy"
                folder.mkdir()
                with ZipFile(root/f"downloads/starters/{case}-cp{stage}-{label}.zip") as z:
                    z.extractall(folder)
                assert not (folder/".venv").exists()
                command=[sys.executable]
                if stage==0:
                    command+=["-S"]
                result=run(command+["prepare.py"],folder)
                assert "PASS:" in result
                if stage==0:
                    assert not (folder/".venv").exists()
                else:
                    python=folder/(".venv/Scripts/python.exe" if os.name=="nt" else ".venv/bin/python")
                    adapt(case,folder)
                    assert "PASS:" in run([str(python),"probe.py"],folder)
                    # Original recovery archive remains unchanged.
                    with ZipFile(root/f"downloads/starters/{case}-cp4-final-template.zip") as z:
                        assert z.read("expected.json") != (folder/"expected.json").read_bytes()
                print(f"PASS: {case} CP{stage} fresh setup"+(" and personal adaptation" if stage else " (no packages)"))


if __name__=="__main__":
    main()
