"""Build a public-only portal and a deterministic offline learning archive."""
import argparse
import hashlib
import shutil
from html import escape
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
from scripts.package_starters import build_starters

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / "web"
FILES = (
    "index.html", "missions.html", "cases.html", "playground.html", "demo-guide.html",
    "help.html", "fallback.html", "vscode-lab.html", "starter-lab.html", "get-ready.html", "readiness-reply.txt", "day1-presentation.html", "day2-presentation.html", "day3-live.html", "day3-presentation.html", "day4-presentation.html", "day5-presentation.html", "advanced.html", "vibe-coding.html", "advanced-checkpoint.txt", "day1-presentation.css", "day1-presentation.js",
    "day5-closing.html", "day5-closing.css", "day5-christmas.webp", "day5-letter.webp",
    "day4-mcp.html", "day4-test.html", "day4-player.css", "day4-player.js",
    "day4-mcp-scorm12.zip", "day4-test-scorm12.zip",
    "config/copilot-remote.example.json", "config/copilot-loopback.example.json",
    "config/local-legacy-remote.example.json", "config/local-legacy-stdio.example.json", "style.css", "missions.css", "playground.css",
    "app.js", "playground-core.js", "playground.js", "favicon.svg", "project.avif",
    "worksheet.txt", "support-report.txt", "data/research.csv", "data/literature.csv",
    "data/planner.csv",
)
D3_VIDEO = "https://www.youtube.com/watch?v=oRXNAkgkKmw&list=PLE7TjGu3Sh18&index=37"
OFFLINE_README = """MCP for Science & Education — offline learning pack
Extract the entire archive. Open index.html in a modern browser.
For Day 4 Essential, open day4-mcp.html first, then day4-test.html. The SCORM ZIPs are for LMS import.
Use help.html for support and fallback.html for printable activities.
This pack does not contain a real MCP server, model, keys or private records.
Online-only archive links and live meeting services need internet access.
Keep your own worksheet and notes outside this folder.
"""


def build(output):
    output = Path(output).resolve()
    # Never overwrite a source directory or arbitrary existing files.
    if output.exists() and any(output.iterdir()):
        raise ValueError("Choose a new or empty output directory.")
    if output == ROOT or output == WEB or WEB in output.parents:
        raise ValueError("Choose an output directory outside the source web folder.")
    output.mkdir(parents=True, exist_ok=True)
    for name in FILES:
        source = WEB / name
        if not source.is_file() or source.is_symlink():
            raise ValueError(f"Missing or unsafe public asset: {name}")
        target = output / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
    downloads = output / "downloads"
    downloads.mkdir()
    archive = downloads / "mcp-learning-offline.zip"
    with ZipFile(archive, "w") as z:
        for name, data in sorted([(n, (output / n).read_bytes()) for n in FILES] +
                                 [("START-HERE.txt", OFFLINE_README.encode("utf-8"))]):
            info = ZipInfo(name, date_time=(2026, 12, 12, 0, 0, 0))
            info.compress_type = ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, data)
    digest = hashlib.sha256(archive.read_bytes()).hexdigest()
    archive.with_suffix(".zip.sha256").write_text(digest + "  " + archive.name + "\n", encoding="ascii")
    # Only the online site links out. The ZIP retains the local walkthrough.
    marker = "<!-- D3 video -->"
    link = (f'<a href="{escape(D3_VIDEO)}" target="_blank" rel="noopener noreferrer">'
            'D3.01 | Behind the Magic · YouTube (English, 3:49)</a><br>')
    for page in ("index.html", "missions.html"):
        path = output / page
        source = path.read_text(encoding="utf-8")
        if source.count(marker) != 1:
            raise ValueError(f"Expected one D3 video slot in {page}")
        path.write_text(source.replace(marker, link), encoding="utf-8", newline="\n")
    build_starters(output)
    return archive


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    archive = build(args.output)
    print(f"PASS: public-only portal and offline archive ({archive.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
