# Day 3 — Can We Make the Tool Fail?
21 December 2026 | 90 minutes live | English | Instructor runbook

**Outcome:** Participants choose the right tool, distinguish invalid from irrelevant calls, verify a recovery, and outline their own tool.

**S16 route briefing:** Days 2 and 4: Essential 40 minutes each (35–45 acceptable); Advanced 180 minutes total each, including Essential. Day 2: adapt two personal read-only tools from CP2 and save a private checkpoint (commit or reviewed ZIP). Day 4: continue the same Day 2 folder, add the third tool, test all three and save a private checkpoint. CP3/CP4 are separate recovery references; never overwrite the personal project.

**VS Code route.** For the [Research demonstration with the VS Code task menu](../../../day3/README.md), use the first 60 minutes to show the finished CP4 interaction, rewind to CP0 and compare each checkpoint. Use minutes 60–75 for the Day 2 debrief and transport discussion, then rejoin the Day 4 briefing at minute 75. The browser route below remains available.

**Before sharing:** open the [technical presentation](../../../web/day3-presentation.html), [speaker notes](day3-speaker-notes.md) and relevant tabs; keep a timer and the worksheet handy. Share only the intended window. All numeric answers below are expected checks until observed. Use the [recovery card](../s13.md#recovery-decision-card). Optional technologies never block the Essential route.

## 00–10 — Debrief the experiment
- Screen/action: show Day 2 changed, tie and missing cases. Ask for predictions before displaying the checks. Original opening gains 10 and 20; changed A=30 and B=20; tie 20/20; missing B baseline cannot be calculated.
- Say: “What changed in your answer? Did the calculation fail, or was the input incomplete? Tell us one result you expected and one you actually observed.”
- Participant action: compare their worksheet with the checks; share one surprise and one limitation. Advanced reports two-tool checkpoint or exact blocker; no compulsory demo.
- Expected: missing is not zero, correct evidence label, no causal claim.
- Fallback: discuss the manual examples without requiring screenshots or accounts.

## 10–30 — Technical presentation (8 slides)
- Screen/action: open [From Python Functions to MCP Servers](../../../web/day3-presentation.html) and follow the [20-minute speaking notes](day3-speaker-notes.md). Show CP0/CP1, tool registration, discovery, execution, rejection and transport conceptually; no live installation.
- Say: “We know why evidence matters. Today we will see how an ordinary function becomes a discoverable operation, and how to verify its execution.”
- Participant action: explain function versus MCP wrapper, identify client/server roles, predict a valid and invalid input.
- Expected: a coherent discovery/call/result explanation; understand that direct calls do not require a model.
- Fallback: open the offline deck or draw the flow using the notes. Essential requires no programming.

## 30–50 — Same question: AI with and without MCP
- Screen/action: Open /demo. Use identical question: Which group had the larger mean paired learning gain? Give both gains, the difference in points, and evidence. Select the same prechecked provider; Ask without tools then Ask with tools, each an independent request. Inspect model text and actual name, arguments, result/status; compare directly using Compare A and B; download observed evidence JSON. Limit optional model waiting to about 60 seconds before switching.
- Say: “Does the model have the data? Did it actually request a tool? What evidence supports its answer?”
- Participant action: Predict the tool and arguments, distinguish baseline from actual tool-backed response, verify the expected reference values.
- Expected: A 22.0, B 7.8, difference 14.2 points. No model call claimed if no trace. An honest missing-data answer is valid.
- Fallback: Use only reviewed actual recorded model evidence if available; otherwise actual direct MCP, then reviewed direct recording, then labelled simulation. Mark model NOT CHECKED if not observed. No invented traces.

## 50–65 — Tool selection, failure and recovery
- Screen/action: Open Playground #tool-lab: choose comparison A/B, try C then A, show valid but irrelevant retrieval. Contrast with actual direct Request group C and Retry group A if available. Optional quick recap: first A post-test 68→73 in disposable copy predicts A=23 and difference=15.2; not a live result unless tested.
- Say: “A tool can run correctly and answer the wrong question. What should it reject?”
- Participant action: Essential runs simulated cases; prepared Advanced inspects its own invalid/retry evidence.
- Expected: Correct selection, error and recovery, clearly labelled evidence; a retrieval is not a comparison.
- Fallback: Use fallback.html#day3 and paper; no setup detour.

## 65–75 — Same tools, different transport
- Screen/action: Compare stdio and Streamable HTTP. Only if external-account and VS Code gates passed, show approved S11B connection and actual tool discovery/call; otherwise local direct toolbox. Keep port 8000 private.
- Say: “The transport changes, not the calculation. A model or a remote endpoint is optional.”
- Participant action: Identify host, client, server and tool; inspect the actual result where available.
- Expected: Distinguish direct vs model-backed and local vs remote evidence.
- Fallback: Keep unverified tunnel closed; use local real call, reviewed recording or simulation; no token shown.

## 75–90 — Prepare the third personal tool
- Screen/action: Show cases.html, missions.html#mission4, advanced.html#day4 and advanced-checkpoint.txt. Use the current [Day 4 message](../readiness/messages.md#day-4-mission). Explain 40 minutes Essential or 180 minutes total Advanced including Essential. Essential specifies one design; Advanced continues the Day 2 CP2 folder and registers a third operation, preserving the two personal tools. CP3/CP4 are separate recovery references. Save a private checkpoint with actual three-tool checks.
- Say: “Who needs the tool? What inputs should it reject? How can a colleague verify it?”
- Participant action: Sketch one contract, expected valid result, invalid input and limitation; Advanced proposes the third tool.
- Expected: Clear Day 4 deliverable for either track; no compulsory remote connection or paid account.
- Fallback: Use paper design and the case examples; keep the task narrow enough for Essential 40 minutes.

## Exit question
“What is one input your own tool should reject, and why?”
