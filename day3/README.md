# Day 3 · Research Data Analyst in VS Code

In 60 minutes, participants trace a real tool call, explain what each checkpoint adds and identify a change that a passing test can miss. Use the [Day 3 slides](https://romanmykolaichuk.github.io/Marry-Cristmas-Project/day3-live.html) or open `web/day3-live.html` locally in a browser.

## Rehearse from a checkout

1. Install Python 3.12 with the Python Launcher on Windows or Python 3.12 with venv support on Ubuntu. In desktop VS Code choose **File → Open Folder…** and select the repository root containing `.vscode/tasks.json`, `day3` and `scripts`. Review the checkout before granting workspace trust. No extensions or teaching archive are required.
2. Choose **Terminal → Run Task… → D3 0 Setup** while online. Wait for the environment check and real MCP smoke test to pass. Setup installs the locked packages in `.venv` and prepares **build/day3** with CP0–CP4 and R21. It keeps edits from earlier rehearsals. On a SOCKS network it also installs `socksio==1.0.0`.
3. Use **Terminal → Run Task…** for each selection below. Run **D3 4 Tools → Check data**, then **D3 4 Tools → Test agent**. Expect six matching CSVs and six passing agent tests. The agent tests use real local MCP with simulated provider responses.
4. Start **D3 1 Server** and leave it running. Wait for `http://127.0.0.1:8766/mcp`. Keep this port local. Leave the web app and instructor hub closed. The session expires after two hours.
5. Choose **D3 2 Agent → Direct / A - B**. The server and client share a split panel. Look for `tools/list`, `tools/call` and `compare_groups` with A first. The synthetic data give **22.0 − 7.8 = 14.2 score points**. This check needs no model or API key. Each Agent choice runs once. Repeat a choice to send another request.

### Optional models

- For Ollama, start the local application. Use **D3 4 Tools → Ollama / Download llama3.2:3b** once, then **Ollama / Show model**. Check for tool support. Existing model settings take precedence. Allow time to load the model before class.
- For Groq, configure the ignored root `.env` before sharing the screen. Close that file. Choosing **Groq cloud** authorizes sending the prompt and any tool definitions and results to Groq. Use only synthetic data. Keep credentials and `private/day3.token` off screen.
- With either provider, try **No tools** and **A - B** on the same question. Compare the model’s proposed call with the server log. If the model skips the call or is unavailable, use **Direct / A - B** and identify the result as a direct client call.

## The 60-minute demonstration

In **Explorer**, expand **build → day3**. Right-click the earlier file and choose **Select for Compare**, then right-click its counterpart and choose **Compare with Selected**. Each **D3 3 Lab** probe runs independently of the live HTTP server. CP0 uses plain Python. The other probes launch temporary stdio servers.

| Minutes | On screen | Ask the room |
| --- | --- | --- |
| 00–07 | Keep **D3 1 Server** visible. In **D3 2 Agent**, try **Ollama / No tools**, **Ollama / A - B**, then **Direct / A - B**. | Which output proves that a tool actually ran? |
| 07–12 | Use the slide poll and diagram. Match the proposal, call and result to the two panes. | Which component has access to the ten scores? |
| 12–20 | Open CP0’s CSV, `functions.py` and `expected.json`. Choose **D3 3 Lab → CP0 / Calculate**, then **CP0 / Test**. | How can Python produce 14.2 before MCP is involved? |
| 20–27 | Compare CP0 and CP1 folders. Open CP1’s new `server.py`. Choose **CP1 / List tools** and **CP1 / Show calls**. | Predict the outcomes for A, C and A again. What does recovery show? |
| 27–35 | Compare CP1 and CP2 `server.py` and `expected.json`. Choose **CP2 / List tools** and **CP2 / Test**. | Which group’s mean is checked? |
| 35–45 | Run the two CSV edits below. Compare CP2 and R21 `expected.json`, `probe.py`, `functions.py` and `schemas.py`. | Why does one test pass and the other fail? |
| 45–52 | Compare CP2 → CP3 → CP4 `server.py`. Choose **CP3 / Show calls** and **CP4 / List tools**. Open CP4’s `PROJECT-NOTES.md` and `load_cp4` in `day3/server.py`. | What changes when the same groups are supplied twice? What does CP4 add to the three tools? |
| 52–58 | Return to **D3 2 Agent → Ollama / B - A** or use **D3 3 Lab → CP4 / Show calls**. Alternatively, edit the live CP4 CSV as below. | Predict −14.2 for reversed arguments. Distinguish a reversal from changed data. |
| 58–60 | Run **D3 4 Tools → Check data**. Each participant names a tool, its arguments, result with units and one limitation. | Which test will you add to your Day 4 project? |

### Three separate CSVs

Edit only the generated `data/research_data.csv` under the specified folder. Save after each change. Always restore the starting value and save again.

| Folder under `build/day3` | Change the first data row | Evidence and reset |
| --- | --- | --- |
| CP2 | `1,A,45,68` → `1,A,45,73` | **CP2 / Test** still passes because it checks the A count and B mean. **CP2 / Calculate** gives 15.2. Restore 68. |
| R21 | First run **R21 / Test** at 73. Change `1,A,45,73` → `1,A,45,68`. | **R21 / Test** should fail on the A records. The stronger checks also cover both groups’ gains. Restore 73 and rerun to see PASS. |
| CP4 | `1,A,45,68` → `1,A,45,73` | **Direct / A - B** now gives 15.2 without restarting. Restore 68 and run it again for 14.2. |

The HTTP server reads only the CP4 CSV. **Check data** compares all six CSVs without modifying them. A descriptive difference alone cannot establish causation. Keep the personal Day 2 project separate for Day 4.

### Stop and recover

- Choose **Terminal → Terminate Task…** and select **D3 1 Server** if prompted. Restart this task after expiry. If port 8766 is busy, stop the earlier Day 3 server first.
- If installation is unavailable, **D3 4 Tools → CP0 / Python only** runs the calculation with Python 3.12 alone.
- For a clean copy, stop the server, move the affected generated folder out of `build/day3` and rerun **D3 0 Setup**. The launcher refuses modified CP4 Python sources. Save personal work elsewhere.

## Optional command-line controls

Use Python 3.12. From PowerShell run `py -3.12 scripts/setup_and_start.py --check-only` once with internet access. On Ubuntu use `python3.12 scripts/setup_and_start.py --check-only` and replace `.\.venv\Scripts\python.exe` below with `.venv/bin/python`. The setup smoke test exercises the existing reference server. Check the separate Day 3 server with the direct command below.

- **Ollama**. Start Ollama locally, run `ollama pull llama3.2:3b` and verify `tools` in `ollama show llama3.2:3b`. With no settings the agent selects this example and omits the optional thinking flag. An existing root `.env` or process environment takes precedence. For this example set `OLLAMA_MODEL=llama3.2:3b` and `OLLAMA_THINK=default` if you have other settings.
- **Groq**. Before screen sharing, set `GROQ_MODEL` to an available model supporting local tool calls and `GROQ_API_KEY` to your own key in the ignored root `.env`. Close that file. Groq receives the prompt and, when enabled, tool definitions and returned data. Only use the synthetic example. Never put a key in a terminal command, screenshot, issue or commit.
- If a SOCKS proxy causes an import error mentioning `socksio`, install `socksio==1.0.0` with the project interpreter and repeat the check. No paid account is required for the direct route.

### Terminal 1 · Server

```powershell
.\.venv\Scripts\python.exe -m day3.server
```

Leave this process running. It creates missing Research examples under `build/day3/CP0` through `CP4` from the [same generator](../scripts/package_starters.py) used for the course ZIPs. It also prepares the separate R21 exercise. It loads the exact CP4 `server.py`, functions, schemas and synthetic CSV. Only the launcher chooses a different transport. Running the checkpoint on its own still uses stdio.

The server listens on `http://127.0.0.1:8766/mcp` for two hours of authenticated access. The agent reads the temporary token from the ignored `private/day3.token`. Keep this file private and port forwarding off. Leave the separate instructor hub and web app closed for this exercise.

### Terminal 2 · Agent

First rehearse a **direct MCP call**. It needs no model.

```powershell
.\.venv\Scripts\python.exe -m day3.agent direct
```

Choose one interactive agent command. The second command explicitly allows cloud transmission.

```powershell
.\.venv\Scripts\python.exe -m day3.agent ollama
```

```powershell
.\.venv\Scripts\python.exe -m day3.agent groq --send-synthetic
```

Type any question or use a shortcut. Each turn starts fresh. Use `--ask "What is the mean learning gain for group B?"` for a single run, optionally with `--no-tools` for a baseline. A run with tools enabled exits with a failure status if no MCP call succeeds.

### Interactive shortcuts

| Input | What to ask the room | Evidence to inspect |
| --- | --- | --- |
| `0` | Can the model know our ten scores? | Baseline answer. No call should reach terminal 1. |
| Enter | Which tool and which argument order would you choose? | Same question. Look for `tools/list`, the model's native `message.tool_calls`, the actual `tools/call` and the CP4 result. |
| `d` | Does the model's answer agree with the server? | Independent direct comparison. The original A and B gains are 22.0 and 7.8 points. A minus B is 14.2. |
| `4` | Did the data change? | B minus A should be −14.2. Check what the model actually requested. |
| `1`, then `2` | How does retrieval differ from calculation? | Five A records versus the mean gain for B. |

Ask someone to pick the next check. Either reverse the order or change ID 1 from `1,A,45,68` to `1,A,45,73` in **build/day3/CP4/data/research_data.csv**. Save and press Enter, then `d`. Only the server reads this CSV. The changed comparison should give 23.0, 7.8 and 15.2. Restore 68 and repeat. Edits survive a restart. Keep all examples synthetic.

A successful call proves execution. Check relevance, direction and units separately. These descriptive gains cannot establish causation. If the model skips the call, reports a different number or is offline, keep that observation and use `d`. No text is parsed into an invented tool request.
