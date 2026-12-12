"""Build a traceable candidate bundle from a clean, exact tracked checkout."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from scripts.package_portal import build
from scripts.package_starters import archive_names

ROOT = Path(__file__).resolve().parents[1]


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def zip_files(path, items):
    with ZipFile(path, "w") as archive:
        for name, payload in sorted(items.items()):
            info = ZipInfo(name, date_time=(2026,12,12,0,0,0))
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, payload)


def validate_source():
    if git("status", "--porcelain", "--untracked-files=no").strip():
        raise ValueError("Commit tracked changes before building a candidate.")
    commit = git("rev-parse", "HEAD").decode().strip()
    if not re.fullmatch(r"[a-f0-9]{40}", commit):
        raise ValueError("Exact source commit required.")
    files = (ROOT/"scripts/release-files.txt").read_text(encoding="utf-8").splitlines()
    if len(files) != len(set(files)) or any(not name or Path(name).is_absolute() or ".." in Path(name).parts for name in files):
        raise ValueError("Invalid release allowlist.")
    tracked = set(git("ls-tree","-r","--name-only","HEAD").decode().splitlines())
    if set(files) != tracked:
        raise ValueError("Tracked-file set changed: review and update release-files.txt.")
    for name in files:
        path = Path(name)
        if any(part in {"private","evidence.local",".venv",".git","logs","__pycache__"} for part in path.parts) or (path.name.startswith(".env") and name != ".env.example") or path.suffix in {".pem",".key",".log"} or path.name == "readiness.local.csv":
            raise ValueError("Private or secret path is not allowed in the release.")
        if not (ROOT/name).is_file() or (ROOT/name).is_symlink():
            raise ValueError("Missing or unsafe release source.")
    if len((ROOT/"readiness.csv").read_text(encoding="utf-8").splitlines()) != 1:
        raise ValueError("Legacy public roster must contain only its header.")
    from scripts.readiness_summary import summarize
    if summarize(ROOT/"docs/instructor/readiness/roster.template.csv")["confirmed"]:
        raise ValueError("Public roster template must remain blank.")
    for line in (ROOT/".env.example").read_text(encoding="utf-8").splitlines():
        if re.match(r"^[A-Z_]*(KEY|TOKEN|SECRET|PASSWORD)=",line) and line.split("=",1)[1]:
            raise ValueError("Example secret value must be empty.")
    return commit, files


def build_release(output):
    output = Path(output).resolve()
    if output.exists() and (not output.is_dir() or any(output.iterdir())):
        raise ValueError("Use a new or empty output directory.")
    if output == ROOT or (ROOT/"web") == output or (ROOT/"web") in output.parents:
        raise ValueError("Do not build into the public source folder.")
    commit, source_files = validate_source()
    release = json.loads((ROOT/"release.json").read_text(encoding="utf-8"))
    version = release["version"]
    if not re.fullmatch(r"v\d+\.\d+\.\d+-rc\.\d+",version) or release["delivery_authorized"] is not False:
        raise ValueError("Only non-authorized release candidates are supported.")
    evidence_path = ROOT/"evidence.local/s8-direct.json"
    evidence = json.loads(evidence_path.read_text(encoding="utf-8"))
    if (evidence.get("commit") != commit or evidence.get("status") != "PASS"
        or evidence.get("format") != "mcp3-recorded-direct-v1"
        or evidence.get("model_execution") != "NOT CHECKED"
        or len(evidence.get("observations",[])) != 4
        or any(item.get("status") != "PASS" for item in evidence["observations"])):
        raise ValueError("Capture passing actual direct evidence from this exact commit first.")
    output.mkdir(parents=True,exist_ok=True)
    prefix = "merry-christmas-project-" + version
    source = output/(prefix+"-source.zip")
    source.write_bytes(git("archive","--format=zip","HEAD","--",*source_files))
    with ZipFile(source) as archive:
        assert archive.testzip() is None
        assert {n for n in archive.namelist() if not n.endswith("/")} == set(source_files)
    with TemporaryDirectory() as temp:
        site = Path(temp)/"site"
        offline = build(site)
        shutil.copyfile(offline,output/(prefix+"-essential-offline.zip"))
        starter_files = {}
        for name in archive_names():
            for relative in (name,name+".sha256"):
                starter_files[Path(relative).name]=(site/relative).read_bytes()
        zip_files(output/(prefix+"-starter-checkpoints.zip"),starter_files)
    instructor_files = {name:(ROOT/name).read_bytes() for name in source_files if
        name.startswith("docs/instructor/") or name in {"README.md","CHANGELOG.md","release.json","docs/workshop.json","docs/decisions.md","invitation-en.md","runtime-manifest.json"}}
    instructor_files["recorded-evidence/s8-direct.json"]=evidence_path.read_bytes()
    instructor_files["recorded-evidence/README.txt"]=b"Actual recorded local MCP stdio execution from the build commit. Not live and not model execution. Review before sharing.\n"
    zip_files(output/(prefix+"-instructor-kit.zip"),instructor_files)
    artifacts = {p.name:digest(p) for p in sorted(output.glob("*.zip"))}
    assert len(artifacts)==4
    info = {"version":version,"source_commit":commit,"delivery_authorized":False,
            "physical_acceptance":"DEFERRED","direct_evidence":"recorded actual local stdio; no model tested",
            "evidence_capture_time":evidence["captured_at"],"artifacts_sha256":artifacts}
    manifest = output/"BUILD-INFO.json"
    manifest.write_text(json.dumps(info,indent=2)+"\n",encoding="utf-8")
    (output/"SHA256SUMS.txt").write_text("".join(f"{hash_value}  {name}\n" for name,hash_value in sorted({**artifacts,manifest.name:digest(manifest)}.items())),encoding="ascii")
    for archive in output.glob("*.zip"):
        with ZipFile(archive) as z:
            assert z.testzip() is None
    print(f"PASS: {version}, exact source {commit}, four checked archives; delivery NOT AUTHORIZED.")


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output",required=True,type=Path)
    args=parser.parse_args()
    build_release(args.output)


if __name__=="__main__":
    main()
