"""Check the VS Code pickers and the Research teaching experiment without a model."""
import asyncio
import json
from pathlib import Path
import sys

import pytest

from day3 import ROOT, agent, menu, show_calls
from day3.lab import DATA

CONFIG = json.loads((ROOT / ".vscode/tasks.json").read_text(encoding="utf-8"))


def test_tasks_use_workspace_and_known_actions():
    tasks = CONFIG["tasks"]
    assert [t["label"] for t in tasks] == [
        "D3 0 Setup", "D3 1 Server", "D3 2 Agent", "D3 3 Lab", "D3 4 Tools"]
    assert tasks[1]["presentation"]["group"] == tasks[2]["presentation"]["group"] == "day3-live"
    actions = {"agent": set(menu.AGENT), "lab": set(menu.LAB_ACTIONS) | {"direct"},
               "tools": set(menu.TOOLS)}
    assert {item["id"] for item in CONFIG["inputs"]} == set(actions)
    for item in CONFIG["inputs"]:
        assert item["type"] == "pickString"
        assert {option["value"] for option in item["options"]} == actions[item["id"]]
    for task, action in zip(tasks, ["setup", None, "${input:agent}", "${input:lab}", "${input:tools}"]):
        assert task["type"] == "process" and task["options"]["cwd"] == "${workspaceFolder}"
        args = ["-m", "day3.menu", action] if action else ["-m", "day3.server"]
        assert task["args"] == args
        windows = task["windows"]
        if action in ("setup", "${input:tools}"):
            assert task["command"] == "python3.12"
            assert windows == {"command": "py", "args": ["-3.12", *args]}
        else:
            assert task["command"] == "${workspaceFolder}/.venv/bin/python"
            assert windows == {"command": r"${workspaceFolder}\.venv\Scripts\python.exe"}


def test_cloud_only_on_explicit_groq_choice():
    prompts = {"No tools": agent.QUESTION, "A - B": agent.QUESTION, "B - A": agent.PROMPTS["4"],
               "Records A": agent.PROMPTS["1"], "Gain B": agent.PROMPTS["2"]}
    for item in CONFIG["inputs"]:
        for option in item["options"]:
            if option["value"] not in menu.AGENT:
                continue
            provider, label = option["label"].split(" / ")
            args = menu.agent_args(option["value"])
            if provider in ("Direct", "Backup"):
                assert args == ["-m", "day3.agent", "direct"]
                continue
            assert args[2] == {"Groq cloud": "groq", "Ollama": "ollama"}[provider]
            assert ("--send-synthetic" in args) == (provider == "Groq cloud")
            assert ("--no-tools" in args) == (label == "No tools")
            assert args[args.index("--ask") + 1] == prompts[label]


def test_no_sdk_fallback_and_read_only_data_check(tmp_path, monkeypatch, capfd):
    monkeypatch.setattr(menu, "LAB", tmp_path)
    monkeypatch.setattr(menu, "VENV", tmp_path / "missing")
    assert menu.invoke("plain") == 0
    assert "14.2" in capfd.readouterr().out
    assert menu.invoke("check") == 0
    csv = tmp_path / "R21" / DATA
    csv.write_bytes(csv.read_bytes() + b"unexpected_record\n")
    before = csv.read_bytes()
    menu.prepare_lab(tmp_path)
    assert menu.invoke("check") == 1
    out = capfd.readouterr().out
    assert "R21: CHECK" in out and "unexpected_record" not in out
    assert csv.read_bytes() == before


def test_cp2_and_r21_check_different_evidence(tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(menu, "LAB", tmp_path)
    monkeypatch.setattr(menu, "VENV", Path(sys.executable))
    menu.prepare_lab(tmp_path)
    cp2, r21 = [tmp_path / folder / DATA for folder in ("CP2", "R21")]
    original = cp2.read_bytes()
    edited = r21.read_bytes()
    assert edited.splitlines() == original.replace(b"1,A,45,68", b"1,A,45,73").splitlines()
    cp2.write_bytes(edited)
    assert menu.invoke("cp2_test") == 0
    r21.write_bytes(original)
    assert menu.invoke("r21_test") != 0
    assert "Mismatch in records" in capsys.readouterr().out
    r21.write_bytes(edited)
    assert menu.invoke("r21_test") == 0
    assert (tmp_path / "CP4" / DATA).read_bytes() == original


@pytest.mark.parametrize("checkpoint, last", [("CP1", "'count': 5"), ("CP3", "'difference': -14.2")])
def test_show_calls_rejects_and_recovers(checkpoint, last, tmp_path, monkeypatch, capsys):
    monkeypatch.setattr(show_calls, "LAB", tmp_path)
    menu.prepare_lab(tmp_path)
    asyncio.run(show_calls.show(checkpoint))
    output = capsys.readouterr().out
    assert output.index("RETURNED") < output.index("REJECTED") < output.rindex(last)
