"""Extract and execute each standalone checkpoint in the verified CI environment."""
import json
from pathlib import Path
import subprocess
import sys
from zipfile import ZipFile
import pytest
from scripts.package_starters import build_starters, archive_names


@pytest.fixture(scope="module")
def built(tmp_path_factory):
    directory = tmp_path_factory.mktemp("starters")
    build_starters(directory)
    return directory


@pytest.mark.parametrize("name", archive_names())
def test_checkpoint_executes(built, tmp_path, name):
    archive = built / name
    with ZipFile(archive) as zip_file:
        entries = zip_file.namelist()
        assert len(entries) == len(set(entries))
        assert all(not Path(entry).is_absolute() and ".." not in Path(entry).parts for entry in entries)
        assert {"AGENTS.md", "PROMPTS.md", "fresh_imports.py"} <= set(entries)
        assert zip_file.read("AGENTS.md").decode().startswith("# Instructions for AI")
        assert zip_file.read("PROMPTS.md").decode().count("\n## ") == 8
        zip_file.extractall(tmp_path)
    spec = json.loads((tmp_path / "expected.json").read_text(encoding="utf-8"))
    stage = spec["checkpoint"]
    assert (tmp_path / "server.py").is_file() == (stage > 0)
    assert (tmp_path / "describe_tools.py").is_file() == (stage > 0)
    if stage:
        assert len(spec["checks"]) == min(stage, 3)
    assert (tmp_path / "PROJECT-NOTES.md").is_file() == (stage == 4)
    result = subprocess.run([sys.executable, str(tmp_path / "probe.py")], cwd=tmp_path,
                            capture_output=True, text=True, timeout=70)
    assert result.returncode == 0, result.stdout + result.stderr
    assert "PASS:" in result.stdout
