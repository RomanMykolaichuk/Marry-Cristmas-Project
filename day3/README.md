# Day 3 · Research Data Analyst in VS Code

[Interactive slides](../web/day3-live.html) · [90-minute instructor guide](../docs/instructor/rehearsal/day3.md) · [Questions to ask](../docs/instructor/rehearsal/day3-speaker-notes.md)

## Before the first call

Start in Explorer with build/day3, day3, app and .vscode. Compare the two functions.py files in CP0 and CP4. Show CP4/server.py, day3/server.py, day3/agent.py, app/model_chat.py and the task definitions before running anything. Use Question on slides 1, 3, 5, 6, 7 and 9. [Video review](https://www.youtube.com/watch?v=oRXNAkgkKmw&list=PLE7TjGu3Sh18&index=37) is optional after class.

## Prepare privately

1. Open the repository root in VS Code. Use Python 3.12. Choose **Terminal → Run Task… → D3 0 Setup** once while online.
2. Start Ollama. If needed use **D3 4 Tools → Ollama / Download llama3.2:3b**. Keep any .env closed. The default local example needs no key.
3. Run **D3 1 Server** once. Leave it open. Run **D3 2 Agent → Ollama / Ask freely**. Press Enter to compare A and B. The original mean gains are 22 and 7.8 score points. The difference is +14.2.
4. Close the agent with q and stop the server through **Terminal → Terminate Task…** before the session. For the live demonstration start with **D3 3 Lab → CP0 / Calculate**, then repeat step 3. Show only the question, the name of the tool and the result.

If the model is unavailable, show the prepared example on slide 9. **Direct / A - B** is a real MCP call made without a model. Always identify which one you used.

## Keyboard shortcuts

Install [day3/keybindings.json](keybindings.json) once in your current VS Code profile. The five shortcuts select the matching task in the repository's [task menu](../.vscode/tasks.json).

| Shortcut (Windows / Ubuntu) | Menu item | Action |
| --- | --- | --- |
| **Ctrl+Alt+0** | **D3 0 Setup** | Prepare the environment and the Day 3 lab. |
| **Ctrl+Alt+1** | **D3 1 Server** | Start the separate CP4 HTTP server. |
| **Ctrl+Alt+2** | **D3 2 Agent** | Choose an agent mode or **Ollama / Ask freely**. |
| **Ctrl+Alt+3** | **D3 3 Lab** | Choose a checkpoint and lab action. |
| **Ctrl+Alt+4** | **D3 4 Tools** | Choose a preparation or diagnostic action. |

### Enable once through VS Code

1. Use **File → Open Folder…** and open the repository root as the only folder in the window.
2. Open `day3/keybindings.json` in Explorer and copy its contents.
3. Choose **View → Command Palette…**, then **Preferences: Open Keyboard Shortcuts (JSON)**. This opens the editable user/profile file.
4. If that file contains only an empty `[]` array, replace it with the copied array. If you already have shortcuts, add only the five objects **inside the existing array**, separated by commas. Keep your other entries; replace earlier copies of these Day 3 entries instead of duplicating them.
5. Save the user/profile file. The shortcuts are ready to use in this repository window. No terminal command or extension is needed to install them.

VS Code reads keyboard shortcuts from the user/profile file. Keeping this template in the checkout, or placing a copy under `.vscode/keybindings.json`, does not activate it automatically. Repeat the installation when using a different profile or computer unless your keyboard shortcuts are synced.

### Use during the lesson

Prepare once with **Ctrl+Alt+0** and wait for Setup to finish. Start the server with **Ctrl+Alt+1** and wait for its ready message. Press **Ctrl+Alt+2**, choose **Ollama / Ask freely**, then click the agent terminal to type a question. **Ctrl+Alt+3** opens the checkpoint picker; **Ctrl+Alt+4** opens the tools picker. These three pickers remain part of the workflow. Use **Terminal → Terminate Task…** to stop the server; pressing its shortcut again is not a stop command.

The bindings are enabled by `"mcpWorkshop.day3Shortcuts": true` in [the repository settings](../.vscode/settings.json), together with `workspaceFolderCount == 1`. Keep this flag in the repository settings, not User Settings. The shortcuts are inactive in other single-folder projects without this flag and in workspaces with multiple folders. To disable them here, set the flag to `false`; to uninstall them, remove the five objects from your user/profile keyboard shortcuts.

The flag is a project-defined boolean. VS Code may underline it as **Unknown Configuration Setting** because no extension registers it; the documented `config.*` when-clause still reads its value.

### If a shortcut does not respond

- Use the number keys on the top row, with left **Ctrl** and left **Alt**. The numeric keypad and **AltGr** can behave differently.
- Check that you opened the repository root and saved the entries in the user/profile file. Confirm that the workspace flag is `true`.
- Open **File → Preferences → Keyboard Shortcuts** (**Ctrl+K**, then **Ctrl+S**). Find the shortcut and use **Show Same Keybindings** to inspect conflicts. You can change its `key` while keeping `command`, `args` and `when`.
- If the operating system intercepts a combination, choose an unused combination in VS Code. **Developer: Toggle Keyboard Shortcuts Troubleshooting** in the Command Palette shows which key and command VS Code receives.
- **Terminal → Run Task…** remains available for every action.

References: [bind keys to tasks](https://code.visualstudio.com/docs/debugtest/tasks#_binding-keyboard-shortcuts-to-tasks), [edit user keybindings](https://code.visualstudio.com/docs/configure/keybindings#_advanced-customization), and [configuration contexts](https://code.visualstudio.com/api/references/when-clause-contexts#available-context-keys).

## Day 5 project

Use one [CP4 download](../web/starter-lab.html#projects). It includes an editable agent for Research, Literature or Planner. The zip uses its own VS Code tasks. **1 Prepare project** prepares the environment. **2 Ask my agent** starts the local server automatically and asks Ollama to choose one tool. The student adapts both programs and demonstrates the result on Day 5.

## Technical reference for the instructor

The remaining material supports troubleshooting and optional experiments outside the lesson.


## Rehearse from a checkout

1. Install Python 3.12 with the Python Launcher on Windows or Python 3.12 with venv support on Ubuntu. In desktop VS Code choose **File → Open Folder…** and select the repository root containing `.vscode/tasks.json`, `day3` and `scripts`. Review the checkout before granting workspace trust. No extensions or teaching archive are required.
2. Choose **Terminal → Run Task… → D3 0 Setup** while online. Wait for the environment check and real MCP smoke test to pass. Setup installs the locked packages in `.venv` and prepares **build/day3** with CP0–CP4 and R21. It keeps edits from earlier rehearsals. On a SOCKS network it also installs `socksio==1.0.0`.
3. Use **Terminal → Run Task…** for each selection below. Run **D3 4 Tools → Check data**, then **D3 4 Tools → Test agent**. Expect six matching CSVs and all agent tests to pass. The agent tests use real local MCP with simulated provider responses.
4. Start **D3 1 Server** and leave it running. Wait for `http://127.0.0.1:8766/mcp`. Keep this port local. Leave the web app and instructor hub closed. The session expires after two hours.
5. Choose **D3 2 Agent → Direct / A - B**. The server and client share a split panel. Look for `tools/list`, `tools/call` and `compare_groups` with A first. The synthetic data give **22.0 − 7.8 = 14.2 score points**. This check needs no model or API key. Each preset runs once. **Ollama / Ask freely** stays open until you enter `q`.

### Rehearse with real Ollama

6. The default local Day 3 model needs no `.env`. VS Code Explorer hides the root `.env` and `private/` while keeping `.env.example` and the generated `build/day3` folders visible. To check local settings before screen sharing, choose **File → Open File…**, enter the path to the root `.env` and close it when finished. Git ignores `.env` and `private/`. During the session, show only the example settings below.

   ```dotenv
   OLLAMA_MODEL=llama3.2:3b
   OLLAMA_THINK=default
   OLLAMA_TIMEOUT_SECONDS=120
   ```

   Start Ollama. Select **D3 4 Tools → Ollama / Download llama3.2:3b** once, then **Ollama / Show model**. Check for `tools`. Downloading the model does not change existing settings. If you copied the root `.env.example`, set `OLLAMA_MODEL=llama3.2:3b` and `OLLAMA_THINK=default` in the ignored `.env`. Environment variables take priority. Close the file before sharing. The menu now respects the configured timeout (default 120 seconds per request).
7. Leave **D3 1 Server** running. On the original data, run **D3 4 Tools → Ollama / Live check**. Expect **Live Ollama checks: 5/5**. This uses the local model and the live CP4 server. The separate **Test agent** command uses simulated provider replies.
8. Keep the trace visible. Read the model proposal `message.tool_calls`, then the server's `tools/call` and `[CP4]`, then the model answer. The agent offers all three discovered tools. It never turns plain text into a call, edits the proposed arguments or substitutes Direct for a missing model call. The independent checker in `day3/evidence.py` runs **after** inference.

| Agent choice | Expected model request | Original CP4 observation |
| --- | --- | --- |
| Ollama / No tools | Same question as A - B, no MCP access | No discovery or call. Check that the model admits the missing data. |
| Ollama / Records A | `get_group_data(group="A")` | 5 records. Compare the rows with the CSV. |
| Ollama / Gain B | `calculate_learning_gain(group="B")` | 7.8 score points |
| Ollama / A - B | `compare_groups(group_a="A", group_b="B")` | 22.0 − 7.8 = 14.2 score points |
| Ollama / B - A | `compare_groups(group_a="B", group_b="A")` | 7.8 − 22.0 = −14.2 score points |

For each tool-enabled Ollama preset, expect exactly one successful call with the right arguments. Check **CP4 order** against the question. The field names represent positions. The numeric checks look for values in the answer and flag a wrong sign. Review group labels, wording, units and the absence of causal or significance claims yourself. **Live check** also checks the original reference values. During CSV edits use the individual presets instead.

**D3 2 Agent → Ollama / Ask freely** opens an interactive session. Type English questions without tool names. Try “How much did group A improve, on average?” and “How many records belong to group B? Show the individual scores.” Then ask for group C and repeat with B. Look for rejection followed by recovery. Each turn starts fresh. Use `q` to exit.

**A useful failure to discuss.** In the initial real run, “in reverse order” still led to A first. The revised presets explicitly identify the first and second groups and use temperature 0 in Day 3 Ollama requests. Free phrasing such as “Subtract the average learning gain of A from that of B” can still produce invalid arguments. The agent keeps the failed call and error visible and withholds unsupported model text. A rejected call once led to invented scores in the raw model response. In interactive mode, type `4` to try the B minus A preset. Rephrase as “Compare mean learning gains. First group: B. Second group: A. Report both gains and the signed difference in score points.” Compare that with the original trace. A successful free call still needs human review.

### Alternative provider

- For Groq, configure the ignored root `.env` before sharing the screen. Close that file. Choosing **Groq cloud** authorizes sending the prompt and any tool definitions and results to Groq. Use only synthetic data. Keep credentials and `private/day3.token` off screen.
- With **D3 1 Server** running, select **D3 2 Agent → Groq cloud / A - B**, then **Groq cloud / B - A**. On the original CSV expect **+14.2** and **−14.2** score points. Ask who performed the subtraction.
  - One `compare_groups` call means CP4 returned the difference. Check **CP4 order**.
  - Two `calculate_learning_gain` calls mean CP4 returned one gain per group. Groq supplies the difference. The agent checks both numbers and the signed result in question order, even if B was fetched first. Look for **two CP4 gains**. The raw trace keeps both calls.
- A model request is a conversation turn. Two tool calls followed by a third request for the final answer can be valid. If the check fails, inspect the groups, units, errors and signed result. Use **Direct / A - B** as an independent control. It runs without a model.
- With either provider, try **No tools** and **A - B** on the same question. Compare the model’s proposed call with the server log. If the model skips the call or is unavailable, use **Direct / A - B** and identify the result as a direct client call.

### Three separate CSVs

Edit only the generated `data/research_data.csv` under the specified folder. Save after each change. Always restore the starting value and save again.

| Folder under `build/day3` | Change the first data row | Evidence and reset |
| --- | --- | --- |
| CP2 | `1,A,45,68` → `1,A,45,73` | **CP2 / Test** still passes because it checks the A count and B mean. **CP2 / Calculate** gives 15.2. Restore 68. |
| R21 | First run **R21 / Test** at 73. Change `1,A,45,73` → `1,A,45,68`. | **R21 / Test** should fail on the A records. The stronger checks also cover both groups’ gains. Restore 73 and rerun to see PASS. |
| CP4 | `1,A,45,68` → `1,A,45,73` | Run **Ollama / A - B** and **Direct / A - B** without restarting. Both should return 15.2. **Ollama / B - A** should give −15.2. Restore 68 and verify 14.2 and −14.2. |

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

For a repeatable five-case run, add `--live-check` to the Ollama command. In interactive mode, type any question or use a shortcut. Each turn starts fresh. Use `--ask "What is the mean learning gain for group B?"` for a single run, optionally with `--no-tools` for a baseline. Single requests fail when no MCP call succeeds or the preset evidence check fails.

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
