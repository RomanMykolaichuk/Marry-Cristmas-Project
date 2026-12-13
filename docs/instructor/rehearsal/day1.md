# Day 1 — Would You Trust AI?
18 December 2026 | 90 minutes live | English | Instructor runbook

**Outcome:** Participants define MCP, distinguish host/client/server/tool and observed evidence, and identify one academic question of their own.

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

## 38–58 — From a question to a real tool
- Screen/action: open local /demo. Minutes 38–40: Show source data and Discover real tools. Explain that the ten-record reference dataset differs from the opening averages. Minutes 40–43: optional same-question model comparison only if prechecked and responsive. Minutes 43–46: Compare A and B; inspect result and actual protocol trace. Minutes 46–48: Request group C, then Retry group A. Minutes 48–53: distinguish data preview, model text and direct execution; export evidence. Minutes 53–58: participants explain what happened.
- Say: “Model Context Protocol, or MCP, is a standard way for an AI application to discover and use tools. It is not the language model itself. A tool is a named operation with specified inputs and results. Let us ask the same question with and without access to the tools, if our model is available.”
- Demo question (use the editable default): “Which group had the larger mean paired learning gain? Give both gains, the difference in points, and evidence.”
- Participant action: predict what inputs compare_groups needs; inspect the actual arguments and compare the two gains. Identify whether the model actually called a tool.
- Expected: three tools discovered; A = 22.0, B = 7.8, difference = 14.2 score points; C rejected; A returns five records. A correct-looking model answer is not sufficient evidence of a tool call.
- Fallback: after optional model delay, use direct MCP. If direct execution fails, show the reviewed, labelled real direct recording. If absent, use the clearly labelled simulation. No invented model response.

## 58–75 — Guided practical exploration
- Screen/action: open cases.html#research and the ten-record fixture. Compute record 1 gain 68 − 45 = 23; compare with mean A = 22.0. Match a question to a tool and identify permitted inputs.
- Say: “Why is one person's gain not the group's gain? Which tool would answer this question? What does the result not prove?”
- Participant action: calculate one gain, select a tool, record evidence type and state a limitation.
- Expected: distinguish descriptive gain from causal or significance claims; distinguish the two datasets.
- Fallback: use the offline CSV or manual activity.

## 75–90 — Discussion and Day 2 instructions
- Screen/action: show three academic cases, missions.html#mission2 and worksheet.txt. Invite personal questions, then explain the 40-minute independent mission.
- Say: “Choose a question you regularly answer using data. Change a score, predict what will happen, test a tie and remove a starting score. Record expected and observed results. No software installation is needed.”
- Participant action: write one academic question, data source and output; locate Day 2 and worksheet.
- Expected: each learner has an initial idea and knows the independent task and recovery route.
- Fallback: use paper and read the three manual cases.

## Exit question
“What is MCP, which component executes the tool, and what evidence would you verify?”
