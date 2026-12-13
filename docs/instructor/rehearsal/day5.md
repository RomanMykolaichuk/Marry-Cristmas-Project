# Day 5 — Would You Use This Tool?
23 December 2026 | 90 minutes live | English | Instructor runbook

**Outcome:** Participants review their individual designs, distinguish expected from observed evidence, and leave with a clear private submission plan.

**S16 route briefing:** Days 2 and 4: Essential 40 minutes each (35–45 acceptable); Advanced 180 minutes total each, including Essential. Day 2: adapt two personal read-only tools from CP2 and save a private checkpoint (commit or reviewed ZIP). Day 4: continue the same Day 2 folder, add the third tool, test all three and save a private checkpoint. CP3/CP4 are separate recovery references; never overwrite the personal project.

**Before sharing:** open the [consolidation presentation](../../../web/day5-presentation.html), [speaker notes](day5-speaker-notes.md) and relevant tabs; keep a timer and the worksheet handy. Share only the intended window. All numeric answers below are expected checks until observed. Use the [recovery card](../s13.md#recovery-decision-card). Optional technologies never block the Essential route.

## 00–10 — Review without compulsory presentations
- Screen/action: display completion criteria and worksheet. Give five minutes of quiet self-review. Ask volunteers to share one design decision, not a full project presentation.
- Say: “Today we will review usefulness, correctness and safety. A small tool with a clear purpose and verifiable result is more valuable than a complicated system that nobody can check.”
- Participant action: identify one missing field in their design and revise it; offer a short example if comfortable.
- Expected: individual question, intended user, permitted data, input/output contract, valid expected result, invalid case and limitation.
- Fallback: use the printed criteria. Accept written reflection; do not require cameras or a presentation.

## 10–25 — Consolidation presentation (6 slides)
- Screen/action: open [From Working Code to Trusted Academic Tools](../../../web/day5-presentation.html) and follow the [15-minute speaking notes](day5-speaker-notes.md). Consolidate protocol, evidence, reproducibility, safety, professional relevance and submission.
- Say: “MCP standardises interaction, not truth. Let us evaluate what our tool actually does and what it does not prove.”
- Participant action: classify evidence, state a professional benefit and limitation, distinguish the two assessment tracks.
- Expected: participants can explain MCP and assess a small tool without introducing new technical complexity.
- Fallback: use offline slides or the notes; no compulsory presentation or model use.

## 25–40 — Review common errors and evidence
- Screen/action: Playground #verify; contrast causal, descriptive and false real-execution claims. Show anonymised common errors only if observed; otherwise labelled teaching examples: irrelevant tool, missing argument, stale expected value.
- Say: “Which statement is supported? Which layer failed?”
- Participant action: Select supported claim; identify one missing test or design field.
- Expected: Descriptive only; distinguish simulation, expected and actual evidence.
- Fallback: Manual answer key after prediction.

## 40–55 — Project clinic: repair a reference
- Screen/action: Use prepared disposable research CP4, not shared source. Run its probe once. In functions.py reverse only round(a["mean_gain"] - b["mean_gain"], 2) to round(b["mean_gain"] - a["mean_gain"], 2). Run probe and inspect failed difference assertion. Restore correct subtraction without changing expected.json; rerun. The starter refreshes only generated local module caches before import, so a rapid same-size edit is actually tested. Optional AI asks for diagnosis, review diff before edit.
- Say: “Predict A minus B. Why does the failing test matter? What changes would be wrong?”
- Participant action: Essential predicts 14.2 and reversed −14.2; Advanced identifies defect and checks own tests.
- Expected: Observed baseline PASS, deliberate FAIL, repaired PASS only when actually executed. No altered expectations.
- Fallback: Explain manually if local run fails; label expected only. Do not change shared reference.

## 55–65 — Reproducibility check
- Screen/action: Use preprepared clean extracted copy of repaired source without .venv or credentials. Review file list; run prepare.py and probe in approved environment. Do not wait through installation live; show reviewed actual recorded run if available.
- Say: “Would a colleague reproduce this result from the saved version?”
- Participant action: Check README, dependencies, data and version; identify missing step.
- Expected: A clean-copy check is PASS only if actually run, otherwise NOT CHECKED.
- Fallback: Review the steps on paper; no claim of clean run.

## 65–75 — Optional examples
- Screen/action: Invite up to two short voluntary examples or show the instructor's actual direct example. Inspect actual trace and one limitation; only verified optional model/remote routes.
- Say: “One result, one test and one limitation are enough.”
- Participant action: Essential reviews a design; Advanced may show actual discovery and call.
- Expected: No compulsory presentation or remote/model evidence.
- Fallback: Use reviewed actual recording or manual design review.

## 75–90 — Assessment and private submission
- Screen/action: Show assessment, Day 2 and Day 4 private checkpoints and the current [final submission message](../readiness/messages.md#final-submission). Explain Pass / Revision required, final date 30 December 2026, exact cutoff and channel pending.
- Say: “What would you verify next? Submit privately without credentials or confidential data.”
- Participant action: Complete benefit, limitation, next step; self-check deliverables; Advanced includes source, version, actual three-tool evidence.
- Expected: Every participant knows track and submission; no grading by attendance.
- Fallback: Use printed criteria; announce logistics only once agreed.

## Exit question
“Would you use this tool in your research or teaching? What would you verify first?”
