# From Python Functions to MCP Servers

Day 3 · English speaking / facilitation notes · 8 slides · 20 minutes

[Open the deck](../../../web/day3-presentation.html). Begin at minute 10 after the initial review; keep the presentation within its assigned time. Timings are planned, not a physical rehearsal. Keep Essential independent of coding and accounts. Slide values are expected examples unless actual evidence is separately observed.

## Slide 01 — What we already know

**Timing:** 2 min · minutes 10–12.

**Core message:** A reliable tool starts with a precise operation.

### Speaking notes
Begin after the ten-minute Day 2 debrief. Ask what changed and why missing is not zero. Revisit the two separate datasets: opening A=10, B=20; research fixture A=22.0, B=7.8. Today we focus on how an operation becomes accessible to a client, how it fails and how evidence is collected. Essential learners only need to understand and observe the mechanisms.

**Ask:** What did the browser exercise actually execute?

**Listen for:** A local simulation, not a real MCP server.

**Transition:** Now compare a plain function and MCP registration.

## Slide 02 — From a function to an MCP tool

**Timing:** 3 min · minutes 12–15.

**Core message:** Registration exposes a callable contract; it does not replace business logic.

### Speaking notes
Recall the prepared research CP0 and CP1 demonstrated on Day 1. CP0 checks ordinary Python functions using only the standard library. CP1 registers one tool in server.py using MCPServer, typed arguments and structured output; the real wrapper catches ValueError and raises ToolError. The function remains in functions.py. This is a simplified teaching snippet, not the full server code. Learners need not type code to explain this distinction.

**Ask:** Which part calculates or reads the data?

**Listen for:** The ordinary Python function; registration makes it available to the client.

**Transition:** Show the files and their roles.

## Slide 03 — Inside a starter MCP server

**Timing:** 3 min · minutes 15–18.

**Core message:** A passing probe is real protocol evidence only at CP1–CP4.

### Speaking notes
Explain the folder tree of one extracted starter. CP0 includes functions, schemas, expected checks and probe but no server.py. At CP1 onward, server.py registers the active tools and runs stdio. The probe launches the server as a subprocess and checks the actual catalogue and tool results. The expected.json file is a specification, not observed output. CP4 has PROJECT-NOTES.md. Keep the source dataset in a disposable copy rather than modifying the shared reference.

**Ask:** Which file contains independently predicted results?

**Listen for:** expected.json; probe.py compares them with returned output.

**Transition:** Explain how the client knows which tools are available.

## Slide 04 — Discovery and input schemas

**Timing:** 2 min · minutes 18–20.

**Core message:** Use the relevant tool with the correct arguments.

### Speaking notes
A session is established before discovery. The client calls tools/list and receives the available tool definitions. The comparison takes group_a and group_b, while a retrieval takes group. A correctly executed retrieval can be irrelevant to a comparison question. The server checks domain rules such as permitted groups and distinct comparison groups. Model selection is optional: a direct client can choose the tool explicitly.

**Ask:** Which operation answers the difference in mean gain?

**Listen for:** compare_groups, with A and B.

**Transition:** Inspect the output and rejected inputs.

## Slide 05 — Execution, errors and recovery

**Timing:** 3 min · minutes 20–23.

**Core message:** Observe the actual arguments, result and status.

### Speaking notes
Use the reference case. Compare A and B: expected A=22.0, B=7.8, difference=14.2 points. Request C and expect an explicit error; retry A with get_group_data and expect five records. The lab simulates these results; the local Toolbox can perform the real calls. Record the evidence type correctly and do not treat a successful call as proof of model accuracy, statistical significance or causal impact. In the practical block, test the wrong but valid retrieval too.

**Ask:** What if a valid tool answers a different question?

**Listen for:** It is irrelevant, not necessarily a protocol failure.

**Transition:** Compare local and remote transport.

## Slide 06 — Local versus remote MCP

**Timing:** 2 min · minutes 23–25.

**Core message:** Remote access is optional and requires external acceptance.

### Speaking notes
The reference server supports local stdio. The separate instructor hub exposes the same tools via Streamable HTTP on loopback port 8765 with a temporary bearer token. An approved tunnel can be used only after authentication, separate external-account and concurrency checks. Do not expose the Toolbox or Ollama ports. The address on the slide is local, not a remote endpoint. Keep remote access disabled unless verified; a local direct example is sufficient for Essential.

**Ask:** Does changing transport change the calculation?

**Listen for:** No, the tool's contract and data determine the result.

**Transition:** Relate this to a compatible AI host.

## Slide 07 — Connect MCP to an AI application

**Timing:** 2 min · minutes 25–27.

**Core message:** An AI model is optional; a real call is independently verifiable.

### Speaking notes
Describe the optional VS Code lab; the repo contains inert configuration examples and a generator for the current Copilot format. Account availability, quotas, policy and actual tool support must be checked before class. Do not share tokens or enable broad tool permissions. Distinguish the model choosing a tool from the client sending a direct call. Use local Toolbox or reviewed recorded evidence if remote access is not verified. Avoid installation during live instruction.

**Ask:** Can Essential participants complete the activity without VS Code?

**Listen for:** Yes. Observe or simulate and label the evidence.

**Transition:** Use a prepared starter to begin personal work.

## Slide 08 — Starter kits and AI-assisted development

**Timing:** 3 min · minutes 27–30.

**Core message:** AI-assisted coding is optional; review every change and test independently.

### Speaking notes
Choose just one of the research, literature or planner starter families. CP0–CP4 are standalone recovery snapshots, not five compulsory stages. Advanced learners resume their two-tool Day 2 folder on Day 4; CP3/CP4 are separate recovery references, not replacements. Use the first A post-test change 68→73 as an optional prediction recap, not a live result unless observed. A mean gain rises by one point, from 22 to 23; B stays 7.8; difference becomes 15.2. Update only independently justified expectations, then rerun the actual probe. Optional AI coding assistant can explain or edit the project, but do not share secrets, approve unsafe commands or weaken tests. Essential designs on paper or browser.

**Ask:** What must you predict before accepting an AI-generated change?

**Listen for:** An independently calculated result and invalid-input behavior.

**Transition:** Move to the verified same-question model comparison, or labelled direct fallback.

## S16 model comparison cue
At minute 30, use the identical question and verified provider in independent no-tools and with-tools requests. Inspect the actual tool name, arguments, result and status. If provider unavailable, use actual recorded model evidence only if reviewed; otherwise direct MCP, then reviewed direct recording, then labelled simulation. Do not invent model evidence. At 75–90 plan the third tool in the existing Day 2 project.

### Current S16 route reminder
Days 2 and 4: Essential 40 minutes each (35–45 acceptable); Advanced 180 minutes total each, including Essential. Day 2: adapt two personal read-only tools from CP2 and save a private checkpoint (commit or reviewed ZIP). Day 4: continue the same Day 2 folder, add the third tool, test all three and save a private checkpoint. CP3/CP4 are separate recovery references; never overwrite the personal project.
Use the [current independent instructions](independent.md) and [private checkpoint](../../../web/advanced-checkpoint.txt). This is a facilitation reminder, not an additional slide or extra time.
