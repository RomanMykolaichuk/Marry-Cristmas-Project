"""Check the VS Code pickers and the Research teaching experiment without a model."""
import asyncio
import json
from pathlib import Path
import sys

import pytest

from day3 import ROOT, agent, menu, show_calls
from day3.lab import DATA

CONFIG = json.loads((ROOT / ".vscode/tasks.json").read_text(encoding="utf-8"))


def test_presenter_can_show_example_and_lab_without_exposing_local_settings():
    settings = json.loads((ROOT / ".vscode/settings.json").read_text(encoding="utf-8"))
    excluded = settings["files.exclude"]
    assert excluded[".env"] is True
    assert excluded["private"] is True
    # The generated CP folders live under build/, which Git ignores.
    assert settings["explorer.excludeGitIgnore"] is False
    for path in (".env.example", "build", "build/day3"):
        assert not excluded.get(path), path
    assert (ROOT / ".env.example").is_file()
    ignored = (ROOT / ".gitignore").read_text(encoding="utf-8").splitlines()
    assert {".env", "private/", "build/", "!.env.example"} <= set(ignored)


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
            if label == "Ask freely":
                assert args == ["-m", "day3.agent", "ollama"]
                continue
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


def test_live_check_menu_uses_real_agent(monkeypatch):
    monkeypatch.setattr(menu, "VENV", Path(sys.executable))
    calls = []
    monkeypatch.setattr(menu.subprocess, "call", lambda cmd, cwd: calls.append(cmd) or 0)
    assert menu.invoke("live") == 0
    assert calls == [[sys.executable, "-m", "day3.agent", "ollama", "--live-check"]]


def test_signed_result_and_csv_edit_are_checked_after_inference():
    from day3.evidence import mismatch

    result = {"group_a": "B", "group_b": "A", "mean_gain_a": 7.8, "mean_gain_b": 22.0,
              "difference": -14.2, "unit": "score points"}
    call = {"name": "compare_groups", "arguments": {"group_a": "B", "group_b": "A"},
            "result": result, "status": "success"}
    report = {"calls": [call], "answer": "B 7.8, A 22, B minus A = −14.2 points",
              "evidence_status": "tool_backed"}
    assert mismatch("4", report, original=True) is None
    assert "group order" in mismatch("3", report)
    report["answer"] = "B 7.8, A 22, B minus A = 14.2 points"
    assert "wrong sign" in mismatch("4", report)
    result.update(mean_gain_b=23.0, difference=-15.2)
    report["answer"] = "B 7.8, A 23, difference -15.2"
    assert mismatch("4", report) is None
    assert "original" in mismatch("4", report, original=True)
    report["calls"].append(call)
    assert mismatch("4", report)


def test_no_automatic_correction_of_inverted_call(monkeypatch, capsys):
    async def incorrect(provider, prompt, with_tools):
        assert prompt == agent.PROMPTS["4"]
        return {"error": None, "answer": "A 22, B 7.8, difference 14.2",
                "catalogue": list(agent.model_chat.ALLOWED), "evidence_status": "tool_backed",
                "calls": [{"name": "compare_groups", "status": "success",
                           "arguments": {"group_a": "A", "group_b": "B"},
                           "result": {"group_a": "A", "group_b": "B", "mean_gain_a": 22,
                                      "mean_gain_b": 7.8, "difference": 14.2, "unit": "score points"}}]}
    monkeypatch.setattr(agent, "request", incorrect)
    assert not asyncio.run(agent.ask("ollama", agent.PROMPTS["4"]))
    out = capsys.readouterr().out
    assert "CP4 order: A - B" in out and "CHECK FAILED" in out
    assert "DIRECT MCP" not in out
    assert "Answer:" not in out


def test_no_invented_scores_after_error(monkeypatch, capsys):
    async def rejected(*args):
        return {"error": None, "answer": "Invented gain: 99.1", "evidence_status": "tool_errors",
                "calls": [{"status": "tool_error"}]}
    monkeypatch.setattr(agent, "request", rejected)
    assert not asyncio.run(agent.ask("ollama", "Compare these groups"))
    out = capsys.readouterr().out
    assert "Model text withheld" in out and "99.1" not in out


def test_live_check_refuses_wrong_model(monkeypatch, capsys):
    monkeypatch.setattr(agent.providers, "configuration", lambda _: ("different", "", {}))
    monkeypatch.setattr(sys, "argv", ["day3.agent", "ollama", "--live-check"])
    assert agent.main() == 1
    assert "OLLAMA_MODEL=llama3.2:3b" in capsys.readouterr().out
