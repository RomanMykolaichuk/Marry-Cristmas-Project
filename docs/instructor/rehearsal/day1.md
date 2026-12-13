# Day 1 — Would You Trust AI?
18 December 2026 | 90 minutes live | English | Instructor runbook

**Outcome:** Participants define MCP, distinguish host/client/server/tool and observed evidence, and identify one academic question of their own.

**S16 route briefing:** Days 2 and 4: Essential 40 minutes each (35–45 acceptable); Advanced 180 minutes total each, including Essential. Day 2: adapt two personal read-only tools from CP2 and save a private checkpoint (commit or reviewed ZIP). Day 4: continue the same Day 2 folder, add the third tool, test all three and save a private checkpoint. CP3/CP4 are separate recovery references; never overwrite the personal project.

**Before sharing:** open the [presentation](../../../web/day1-presentation.html), [speaker notes](day1-speaker-notes.md) and relevant tabs; keep a timer and the worksheet handy. Share only the intended window. All numeric answers below are expected checks until observed. Use the [recovery card](../s13.md#recovery-decision-card). Optional technologies never block the Essential route.

## 00–08 — Opening challenge
- Screen/action: public portal → Start the first challenge → show only A final 85 and B final 70. Do not reveal starting scores yet.
- Say: “Welcome to the Merry Christmas Project. Imagine two groups of students. Group A finished with 85 points, Group B with 70. Which group learned more? Please type A, B, or ‘not enough information’ in the chat. What makes you think so?”
- Participant action: predict individually; invite two explanations; select Not enough information and reveal the baseline.
- Expected: final scores alone do not establish gain; A started at 75, B at 50. First meaningful insight targeted within 8 minutes.
- Fallback: show the same four numbers on paper or read them aloud; collect predictions verbally.

## 08–38 — Conceptual presentation (10 slides)
- Screen/action: open [From AI Conversations to AI Capabilities](../../../web/day1-presentation.html). Follow the [speaker notes](day1-speaker-notes.md): slides 1–4 minutes 08–19; slides 5–8 minutes 19–33; slides 9–10 minutes 33–38. Use the opening gains (10 and 20) on slide 2. Keep the 30-minute limit.
- Say: “We have seen why data matter. Now let us understand how an AI application can find and use the right external capability.”
- Participant action: respond to short prompts; distinguish model, host, client, server and tool; explain why an input can be rejected.
- Expected: simple MCP definition and discovery/call/result flow. Essential requires no coding. Resources and prompts are conceptual only.
- Fallback: open the extracted offline deck or use the notes and draw the host/client/server flow.

## 38–53 — Real MCP Toolbox
- Screen/action: Open local /demo; show source data, Discover real tools, Compare A and B, Request group C, Retry group A. Inspect observed results and export JSON. Compute record 1 gain 23; distinguish the opening averages from the ten-record fixture.
- Say: “Which inputs does the tool need? What does the returned evidence support?”
- Participant action: Predict comparison, identify the invalid argument and retry; label evidence.
- Expected: A 22.0, B 7.8, difference 14.2; C rejected; retry A five records. No causation or significance claim.
- Fallback: Use reviewed actual direct recording or clearly labelled simulation. Model comparison is reserved for Day 3.

## 53–65 — CP0 → CP1: function becomes a tool
- Screen/action: Open separately prepared research CP0 and CP1. Show functions.py, schemas.py and CP1 server.py. Run the CP0 standard-library probe (py -3.12 probe.py or python3.12 probe.py); run CP1 probe with its venv interpreter. Explain the decorator and structured result; do not install live.
- Say: “The same function can be called by Python or exposed through MCP. Which part is the protocol?”
- Participant action: Essential observes and explains; prepared Advanced may follow in their own copy.
- Expected: CP0 checks ordinary functions; CP1 discovers one actual tool, validates inputs and recovers. No model required.
- Fallback: Use source files and independently calculated example; mark execution NOT CHECKED if unavailable.

## 65–75 — Modify description and rediscover
- Screen/action: In disposable CP1 only, run describe_tools.py with the local venv interpreter, then change the get_group_data wrapper docstring in server.py (not its name or logic) to 'Retrieve synthetic A or B records for an academic review.' Repeat describe_tools.py and probe.py. Compare the discovered description before and after; preserve the untouched ZIP.
- Say: “The catalogue is a real contract. Changing a description changes what the client sees, not the calculation.”
- Participant action: Predict what remains unchanged; observe the new description and the probe. Prepared Advanced may repeat.
- Expected: Updated description visible via tools/list; one real tool still passes valid/invalid/recovery checks. Keep reference untouched.
- Fallback: Show the edited text and expected behavior, without claiming rediscovery. Recover in a separate folder.

## 75–90 — Discussion and Day 2 instructions
- Screen/action: Show cases.html, worksheet.txt, missions.html#mission2, advanced.html#day2 and advanced-checkpoint.txt. Use the current [Day 2 message](../readiness/messages.md#day-2-mission). Explain the 40-minute Essential mission and optional 180-minute total Advanced CP2 assignment.
- Say: “Choose one question and dataset. Essential: change inputs and verify. Advanced: adapt two CP2 tools and save a private checkpoint; keep the same Day 2 folder for Day 4.”
- Participant action: Write personal question, data and output; select route; find worksheet and starter if needed.
- Expected: Everyone knows the Essential task; prepared Advanced understands two-tool milestone. No compulsory coding or account.
- Fallback: Use paper and the manual examples; do not extend class to install software.

## Exit question
“What is MCP, which component executes the tool, and what evidence would you verify?”
