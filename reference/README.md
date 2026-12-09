# Academic Research Toolbox

A real Model Context Protocol (MCP) server exposing three read-only Python functions over standard input/output (stdio). The client launches the server as a subprocess. No large language model, web application or application programming interface (API) key is required.

## Run

From the repository root, first complete [S1 setup](../docs/instructor/s1.md).

Ubuntu:
```bash
.venv/bin/python -m reference.research
.venv/bin/python -m scripts.smoke_mcp
.venv/bin/python -m pytest -q
```

Windows:
```powershell
.\.venv\Scripts\python.exe -m reference.research
.\.venv\Scripts\python.exe -m scripts.smoke_mcp
.\.venv\Scripts\python.exe -m pytest -q
```

Do not run the server alone expecting a web page; the server communicates with a client. It can be launched as `python -m reference.server` by an MCP host using the repository root as working directory.

## Tool contract

| Tool | Arguments | Expected reference result |
|---|---|---|
| get_group_data | group="A" | 5 records |
| calculate_learning_gain | group="A" | mean_gain=22.0 |
| calculate_learning_gain | group="B" | mean_gain=7.8 |
| compare_groups | group_a="A", group_b="B" | difference=14.2 |
| get_group_data | group="C" | tool error |

Gain is the mean of post-test minus pre-test values in score points (not percent or normalized gain). The difference is signed: first minus second. Identifiers and scores are validated; file paths are never provided by clients. The dataset is entirely synthetic. No significance or causal claims follow from these results.

## Files and boundaries

- research.py: deterministic computation and input validation.
- server.py: MCP SDK v2 registration, structured results and safe tool errors.
- client.py: subprocess client, reusable in S3.
- data/research_data.csv: ten synthetic records.
- ../scripts/smoke_mcp.py: real protocol smoke test.
- ../tests/test_research.py and ../tests/test_mcp.py: unit and protocol tests.

Implementation submitted; actual automated results are reported separately in GitHub Actions. The web client, model integration and participant checkpoints are future sprints.
