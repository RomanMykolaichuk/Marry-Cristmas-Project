# Day 1 — Would You Trust AI?
18 December 2026 | 90 minutes live | English | Instructor runbook

**Outcome:** Participants explain why evidence matters, distinguish observed gains from causal claims, and identify one academic question of their own.

**Before sharing:** open the relevant tabs; keep a timer and the worksheet handy. Share only the intended window. All numeric answers below are expected checks until observed. Use the [recovery card](../s13.md#recovery-decision-card). Optional technologies never block the Essential route.

## 00–08 — Opening challenge
- Screen/action: public portal → Start the first challenge → show only A final 85 and B final 70. Do not reveal starting scores yet.
- Say: “Welcome to the Merry Christmas Project. Imagine two groups of students. Group A finished with 85 points, Group B with 70. Which group learned more? Please type A, B, or ‘not enough information’ in the chat. What makes you think so?”
- Participant action: predict individually; invite two explanations; select Not enough information and reveal the baseline.
- Expected: final scores alone do not establish gain; A started at 75, B at 50. First meaningful insight targeted within 8 minutes.
- Fallback: show the same four numbers on paper or read them aloud; collect predictions verbally.

## 08–25 — Evidence before confidence
- Screen/action: show the opening table. Compute 85 − 75 = 10 and 70 − 50 = 20. Ask participants to explain why B's observed gain is higher.
- Say: “The answer changed when we received more evidence. A fluent answer is not necessarily a verified answer. What information would you need before claiming that a teaching method caused this improvement?”
- Participant action: identify one missing variable or alternative explanation, then suggest a similar problem in their own teaching or research. Invite short responses, not presentations.
- Expected: descriptive gain is not causation; an academic question requires evidence that can be independently checked.
- Fallback: use a simple worked example from the manual activities. Allow quiet written reflection if chat fails.

## 25–45 — From a question to a real tool
- Screen/action: open local /demo. Minutes 25–27: Show source data and Discover real tools. Explain that the ten-record reference dataset differs from the opening averages. Minutes 27–30: optional same-question model comparison only if prechecked and responsive. Minutes 30–33: Compare A and B; inspect result and actual protocol trace. Minutes 33–35: Request group C, then Retry group A. Minutes 35–40: distinguish data preview, model text and direct execution; export evidence. Minutes 40–45: participants explain what happened.
- Say: “Model Context Protocol, or MCP, is a standard way for an AI application to discover and use tools. It is not the language model itself. A tool is a named operation with specified inputs and results. Let us ask the same question with and without access to the tools, if our model is available.”
- Demo question (use the editable default): “Which group had the larger mean paired learning gain? Give both gains, the difference in points, and evidence.”
- Participant action: predict what inputs compare_groups needs; inspect the actual arguments and compare the two gains. Identify whether the model actually called a tool.
- Expected: three tools discovered; A = 22.0, B = 7.8, difference = 14.2 score points; C rejected; A returns five records. A correct-looking model answer is not sufficient evidence of a tool call.
- Fallback: after optional model delay, use direct MCP. If direct execution fails, show the reviewed, labelled real direct recording. If absent, use the clearly labelled simulation. No invented model response.

## 45–65 — Inspect the reference data
- Screen/action: open cases.html#research and Playground reference fixture; display ten records. Ask participants to calculate the gain for record 1 (45→68 gives 23) and compare with A's mean gain.
- Say: “Why is one person's gain not the group's gain? Which value should we use, and what unit does it have? Can we claim statistical significance from this comparison alone?”
- Participant action: compute one paired gain; verify the group-level result from the dataset; label an evidence source in the worksheet.
- Expected: mean paired gain, score points, no claim of causality or statistical significance. Distinguish the two synthetic datasets.
- Fallback: use offline research CSV or read the example values; keep the observed/expected distinction explicit.

## 65–80 — Apply to research and teaching
- Screen/action: show the three case cards. Briefly explain retrieval of a record, filtering literature metadata and calculation of planned hours.
- Say: “Think of a question you regularly answer using data. Could you describe a small, reliable tool that would answer it? Who would use that tool? What must it never do?”
- Participant action: write one academic question, one data source and one expected output. Invite two short volunteer examples. Keep public/synthetic data only.
- Expected: each participant begins an individual idea; not everyone must program. The three cases are starting points, not mandatory topics.
- Fallback: invite written notes; use examples from the three case cards.

## 80–90 — Launch Day 2
- Screen/action: show missions.html#mission2 and worksheet.txt. Explain the 40-minute independent activity and 35–45 minute target. Paste the Day 2 link privately into BBB chat or give the offline path.
- Say: “Your task is to change a score, predict what will happen, test a tie, and remove a starting score. Record the expected and observed results. Explain why missing data is not zero. No software installation is needed.”
- Participant action: locate the instructions and worksheet, identify the first step, ask one remaining question.
- Expected: everyone knows how to complete Day 2 independently and where to seek private help.
- Fallback: give the three manual cases and ask learners to record answers on paper. Do not extend the session to install software.

## Exit question
“What can the data support that a fluent answer alone cannot?” Record common misunderstandings privately for Day 3.
