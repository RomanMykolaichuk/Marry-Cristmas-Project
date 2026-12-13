# Day 3 — Can We Make the Tool Fail?
21 December 2026 | 90 minutes live | English | Instructor runbook

**Outcome:** Participants choose the right tool, distinguish invalid from irrelevant calls, verify a recovery, and outline their own tool.

**Before sharing:** open the [technical presentation](../../../web/day3-presentation.html), [speaker notes](day3-speaker-notes.md) and relevant tabs; keep a timer and the worksheet handy. Share only the intended window. All numeric answers below are expected checks until observed. Use the [recovery card](../s13.md#recovery-decision-card). Optional technologies never block the Essential route.

## 00–10 — Debrief the experiment
- Screen/action: show Day 2 changed, tie and missing cases. Ask for predictions before displaying the checks. Original opening gains 10 and 20; changed A=30 and B=20; tie 20/20; missing B baseline cannot be calculated.
- Say: “What changed in your answer? Did the calculation fail, or was the input incomplete? Tell us one result you expected and one you actually observed.”
- Participant action: compare their worksheet with the checks; share one surprise and one limitation.
- Expected: missing is not zero, correct evidence label, no causal claim.
- Fallback: discuss the manual examples without requiring screenshots or accounts.

## 10–30 — Technical presentation (8 slides)
- Screen/action: open [From Python Functions to MCP Servers](../../../web/day3-presentation.html) and follow the [20-minute speaking notes](day3-speaker-notes.md). Show CP0/CP1, tool registration, discovery, execution, rejection and transport conceptually; no live installation.
- Say: “We know why evidence matters. Today we will see how an ordinary function becomes a discoverable operation, and how to verify its execution.”
- Participant action: explain function versus MCP wrapper, identify client/server roles, predict a valid and invalid input.
- Expected: a coherent discovery/call/result explanation; understand that direct calls do not require a model.
- Fallback: open the offline deck or draw the flow using the notes. Essential requires no programming.

## 30–45 — Tool selection, failure and recovery
- Screen/action: Playground #tool-lab. Select the comparison question, compare_groups, A and B; simulate. Try invalid C; retry A. Select get_group_data for the comparison question to demonstrate a valid but irrelevant result.
- Say: “A correct calculation may still answer the wrong question. What should the tool accept? What should it reject? If we ask for group C, should the AI invent a record, correct the input silently, or report the error?”
- Participant action: run the valid, invalid and retry cases; identify the irrelevant tool; record evidence as simulation. Invite two explanations.
- Expected: comparison 14.2 points; C rejected; valid retry; a retrieval is not a comparison.
- Fallback: use fallback.html#day3 and the CSV, explicitly label expected or manual results.

## 45–65 — Change a tool's data, not its answer
- Screen/action: use the already prepared disposable research CP4 folder. Show a prepared CP0 and CP1 briefly; compare ordinary functions with registered tools. In the disposable CP4 show data/research_data.csv, functions.py, schemas.py, server.py and expected.json. Explain the ordinary function and decorator in plain language. Run probe.py using the folder's virtual-environment interpreter. Change the first A record post_test from 68 to 73 only. Ask for a prediction before running. Update independently calculated expected mean_gain_a from 22.0 to 23.0 and difference from 14.2 to 15.2 in the compare_groups check. Rerun probe.py; inspect observed result or failure. Keep the backup ZIP untouched.
- Say: “Five points added to one of five A records increase its group mean by one point. Why? We predict before execution. A tool result changes because the data changed, not because we asked the model to agree with us.”
- Participant action: Essential predicts and verifies on paper; prepared Advanced follows along in their own copy. Show how a test detects a stale expectation. No participant coding or installation required.
- Expected: changed A mean gain 23.0, B remains 7.8, difference 15.2. A successful probe is real MCP, not model evidence. If running the changed project fails, label the new values expected only.
- Fallback: show the two CSV rows and calculation manually. If the original actual recording is available, keep it labelled as the original unmodified dataset; never substitute it for the modified result.

## 65–75 — Same tools, different transport
- Screen/action: compare local standard input/output (stdio) and Streamable HTTP. Only if all external-account and actual VS Code gates are verified, show the S11B connection in the approved client using the temporary token privately, actual discovery and compare_groups. Otherwise show local toolbox direct comparison and the architecture; use recorded direct evidence if necessary.
- Say: “A server can run on the same computer or on another approved computer. The client discovers the same tool contract. What changes is the transport, not the meaning of the calculation. We never need to open the local web application to the Internet.”
- Participant action: identify model, host, client, server and tool; inspect arguments and result. Essential observes; Advanced may connect only if prepared.
- Expected: distinguish architecture from observed execution; no claim of verified remote service without actual external evidence.
- Fallback: keep all unverified tunnels closed. Use local real MCP, then reviewed recorded evidence or simulation. No token shown or shared in chat.

## 75–90 — Prepare the personal design
- Screen/action: cases.html and Day 4 mission. Show example filter_references(topic=education, min_year=2025) → L2/L5 (fictional); demonstrate the design fields in worksheet.txt. Explain that planner uses planned, not actual hours.
- Say: “Choose one academic question. Who needs it? What data may it read? What arguments must it accept? What should it return when the input is wrong? How can a colleague check its answer without trusting the model?”
- Participant action: choose one case or their own related problem, sketch the input/output contract, valid case, invalid case and limitation. Invite short questions. Advanced may use one starter, not all three.
- Expected: everyone leaves with a feasible personal idea and knows the Day 4 deliverable. No compulsory remote connection or paid account.
- Fallback: write the design on paper using the provided template. Keep the task narrow enough for 40 minutes.

## Exit question
“What is one input your own tool should reject, and why?”
