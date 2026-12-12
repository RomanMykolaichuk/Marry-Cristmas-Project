# Merry Christmas Project

## Model Context Protocol (MCP) for Science & Education

An international hands-on bootcamp for doctoral students, researchers, university teachers and instructors. Build your own verified academic tools for artificial intelligence (AI).

**Status:** planned pilot; implementation in progress. Revision MCP 2. All repository content and instruction are in English.

- 6–8 participants; one instructor; individual projects.
- Three 90-minute live BigBlueButton sessions (Day 1, Day 3, Day 5).
- Two independent 180-minute practical days (Day 2, Day 4), with no compulsory live meetings.
- 630 minutes (10.5 hours) of core learning; Day 0 readiness and finalisation are additional.
- Final submission within seven calendar days after Day 5.
- Core outcome: a real MCP server with three read-only tools, approved demonstration data, reproducible tests and documentation.
- Language-model integration is optional for completion. No paid service is required.

The sequence is independent of weekdays. Dates, time zone, meeting links and participant readiness are pending confirmation.

The instructor plan uses two independent products: a static GitHub Pages learning site with a clearly labelled simulator, and a local Python application with a real MCP client and server. The simulator is not evidence of real protocol execution.

See the [day-by-day instructor plan](docs/instructor/plan.md), [the roadmap](docs/instructor/roadmap.md), [decision log](docs/decisions.md), [programme configuration](docs/workshop.json) and [invitation](invitation-en.md). Do not publish credentials, participant records or confidential material.

## Current implementation: S5

The S1 environment and [S2 real MCP server](docs/instructor/evidence/s2.md) passed automated verification on Windows and Ubuntu. Sprint S3 adds the [local web client](app/README.md) with real tool discovery, structured results and execution traces.

From the repository root, install the updated locks using `bash scripts/run.sh --setup` (Ubuntu) or `.\scripts\run.ps1 -Setup` (Windows), then launch using `bash scripts/start_web.sh` or `.\scripts\start_web.ps1`. Open http://127.0.0.1:8000. See [S3 acceptance](docs/instructor/s3.md) and [GitHub Actions](https://github.com/RomanMykolaichuk/Marry-Cristmas-Project/actions). S3 automated checks passed on Windows and Ubuntu; the instructor reported 12/12 physical functional checks passed on Windows/Chrome. [Physical acceptance report](docs/instructor/evidence/s3-physical.md): exact tested commit not recorded; local dependency installation defect S3-DEP-01 remains open. Full deployment acceptance is pending. The dataset preview passed automated checks and received instructor approval. S4 adds [optional Ollama and Groq model chat](docs/instructor/s4.md), with a no-tools baseline and real MCP tool-call evidence. Live provider verification is pending.

### Simplified local setup

Windows: double-click `start_windows.cmd` or run `py -3.12 scripts/setup_and_start.py` from the project directory. Ubuntu: `bash start_ubuntu.sh`. The launcher installs the locked libraries, checks the environment and performs a real MCP smoke test before opening the local host. Use `--check-only` with the Python script or Ubuntu wrapper to verify without starting the host. Local clean-install acceptance remains open (S3-DEP-01).


### Diagnostics and regression checks

Use **Run checks** in the Local diagnostics panel for a real reference verification with no provider requests. For a shareable environment report, run `.venv\Scripts\python.exe -m scripts.diagnose` (Windows) or `.venv/bin/python -m scripts.diagnose` (Ubuntu). See [S5 instructor guide](docs/instructor/s5.md). Hosted tests are distinct from clean physical installation and live model checks.
