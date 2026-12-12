# Local web client — S3

A local FastAPI host connects the browser to the real Model Context Protocol (MCP) server using standard input/output (stdio). The browser never invokes Python or a language model directly. No simulation, cloud service or application programming interface (API) key is used.

## Launch from the repository root

Windows (PowerShell):
```powershell
.\scripts\run.ps1 -Setup
.\scripts\start_web.ps1
```
If scripts are restricted, use the equivalent manual commands:
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r locks/windows-py312.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```
Ubuntu:
```bash
bash scripts/run.sh --setup
bash scripts/start_web.sh
```
Open http://127.0.0.1:8000 in a browser. Stop with Ctrl+C. Do not expose this educational host on a public network.

## Workflow
1. Discover tools (real tools/list).
2. Choose a tool; inspect its discovered schema and enter parameters.
3. Execute (real tools/call) and inspect the structured result.
4. Read the execution trace: connection, discovery, call, status and elapsed time.
5. Try an invalid group C, then a valid call again.

Health reports web-host readiness only. Successful discovery verifies the MCP connection. Calls launch a fresh local session; the browser retains up to 20 traces in memory, not on disk. The result pane never displays a synthetic fallback. The current generated form supports the simple reference schema; complex nested schemas will require further UI work.

## Endpoints
GET /api/health, GET /api/tools, POST /api/tools/call (JSON object with name and arguments). Validation, timeout, unknown tool and connection errors are surfaced. Host and origin restrictions, bounded JSON bodies, no cross-origin permission and local-only binding reduce exposure. This is not a production authentication system.

See [manual acceptance](../docs/instructor/s3.md).

## Inspect the source data

Select **View synthetic dataset** beside Discover tools. The table loads all validated records from the same local CSV used by the reference server. Gain is calculated in the browser as post-test minus pre-test. Use Refresh data to reload the source; Hide synthetic dataset collapses the table. The read-only GET /api/dataset route is deliberately separate from MCP execution and does not add a protocol trace or a fourth tool. No new dependencies are needed.

## Optional AI chat — S4

Follow [model setup and acceptance](../docs/instructor/s4.md). Use the same question in Without tools and With real MCP tools modes, then inspect the evidence. A tool-backed status means at least one real MCP call succeeded, not that the answer is correct. Direct mode does not require configuration. No new dependencies are needed. Live provider acceptance remains pending.

## Simplified installation and launch

Windows: double-click `start_windows.cmd` in the project root, or run `py -3.12 scripts/setup_and_start.py`. Ubuntu: `bash start_ubuntu.sh` (Python 3.12 and venv are required). These launchers use the same platform locks, create `.venv` if absent, install libraries, run preflight and a real smoke test, then start the host. An existing incomplete virtual environment is not deleted. Rename it if instructed and retry. The launchers do not install Python itself or bypass institutional restrictions. For diagnosis, add `--check-only` to the Python or Ubuntu command. S3-DEP-01 remains open pending a clean physical installation.

## Project artwork

The Merry Christmas Project artwork is bundled locally as `app/static/merry-christmas-project.avif` and shown in the home page header. It is a web-optimised version of the instructor-provided visual (780 × 439 pixels). No external image host or client-side script is required.

## Local diagnostics — S5

Run checks in the web panel to inspect actual reference data, discovery, comparison and rejection/recovery. Copy the report for support after reviewing it. For environment problems, run the diagnostic CLI from the project root with the virtual environment interpreter; if it cannot start, run the setup launcher first. The report intentionally excludes paths, credentials and raw logs. It does not contact model providers or prove browser usability.

## Instructor demonstration — S8

Open http://127.0.0.1:8000/demo after starting the local host. Show source records, compare the same question with/without tools, run a real direct comparison, reject C and recover with A. Export observed evidence; no model account is needed for direct calls. See [S8 guide](../docs/instructor/s8.md). Do not forward the toolbox port.

Groq now uses the official Python SDK. After updating, run start_windows.cmd or bash start_ubuntu.sh to install the new locked dependencies. To check a minimal Groq request locally: python -m scripts.probe_groq (inside the project virtual environment). No credentials or raw provider errors are printed. Ollama and direct MCP workflows are unchanged.

Both providers now use their official Python SDKs. Run the setup launcher to install the updated locks. For Ollama use python -m scripts.probe_ollama; it checks the running local service and a short response, without downloading a model. The direct MCP mode still needs no running language model or provider account.
