# From Working Code to Trusted Academic Tools

Day 5 · English speaking / facilitation notes · 6 slides · 15 minutes

[Open the deck](../../../web/day5-presentation.html). Begin at minute 10 after the initial review; keep the presentation within its assigned time. Timings are planned, not a physical rehearsal. Keep Essential independent of coding and accounts. Slide values are expected examples unless actual evidence is separately observed.

## Slide 01 — What have we learned about MCP?

**Timing:** 2 min · minutes 10–12.

**Core message:** MCP standardises interaction, not truth.

### Speaking notes
After the ten-minute private design review, ask participants to describe MCP in one sentence. Review host, client, server and tool. A model may propose an action, but a direct client can call without it. Distinguish the protocol from the function and the model. This is consolidation, not a new technical topic.

**Ask:** What is MCP and what is it not?

**Listen for:** A client-server protocol, not a language model or correctness guarantee.

**Transition:** Distinguish working code from a reliable tool.

## Slide 02 — Working code versus a reliable tool

**Timing:** 3 min · minutes 12–15.

**Core message:** A successful run alone is insufficient.

### Speaking notes
A successful execution may still be irrelevant or implement a wrong formula. Check the task contract, expected result and data. For Essential, a colleague should reproduce the expected answer from the design. Advanced additionally needs real discovery and positive/negative/recovery tests with reproducible instructions. Explain the difference between planned hours and actual productivity in the planner case. Use the criteria in the worksheet, not visual polish or attendance.

**Ask:** What could pass a test yet still be unhelpful?

**Listen for:** A correct but irrelevant operation or an incomplete contract.

**Transition:** Classify evidence accurately.

## Slide 03 — How to evaluate execution evidence

**Timing:** 3 min · minutes 15–18.

**Core message:** Descriptive gain is not causal effect or statistical significance.

### Speaking notes
The fixture values describe observed paired gains if actual execution is available; the slide itself shows expected values. A browser simulation is not evidence of MCP. Recorded direct evidence is real protocol execution but not live in the session or evidence of a model decision. A model-backed trace must actually show the call and result. Ask learners to classify their own evidence. A correct-looking answer is not proof that the call occurred. Do not claim causal effect or significance from this small comparison.

**Ask:** Which claim is supported by the comparison?

**Listen for:** A's descriptive mean paired gain exceeds B's by 14.2 points; no causal claim.

**Transition:** Review safety and privacy.

## Slide 04 — Security, privacy and limitations

**Timing:** 2 min · minutes 18–20.

**Core message:** MCP does not grant unrestricted access or guarantee security.

### Speaking notes
Review the reference boundary: three read-only tools, validated input, no arbitrary filesystem access. Remote hub is optional and physically unverified; keep closed unless separately accepted. Model services may receive prompts and tool results; use synthetic or public data and follow institutional rules. Generated code must be reviewed. Authentication is not authorization for every operation, and a shared token does not identify individual users. Avoid a general deployment claim.

**Ask:** Should a tool accept an arbitrary file path from a model?

**Listen for:** Not in our course; use approved, narrow inputs.

**Transition:** Identify professional value and a responsible next step.

## Slide 05 — MCP in research and education

**Timing:** 3 min · minutes 20–23.

**Core message:** Decide what a human must still verify.

### Speaking notes
Ask each learner to identify one task that their tool improves and one decision that remains human responsibility. Research example is descriptive only; literature data are fictional; planner uses estimated hours. Avoid claims of real publication discovery or productivity assessment. Essential design is a valid learning outcome; Advanced is a reproducible implementation. Ask how a colleague could reuse the contract safely without accessing confidential data.

**Ask:** What benefit and limitation would you explain to a colleague?

**Listen for:** A specific time-saving or checking task, with a concrete boundary.

**Transition:** Close with submission and next steps.

## Slide 06 — Your next steps beyond the bootcamp

**Timing:** 2 min · minutes 23–25.

**Core message:** No compulsory presentation; Pass / Revision required.

### Speaking notes
Recap what each track must submit. No public repo, paid service, model connection or remote deployment is required. Provide revision feedback on missing criteria. State the date but do not invent exact time or channel. Invite a personal next step: improve the design, add a bounded tool, or verify a prepared local implementation. Stop any approved remote forwarding after class and keep evidence private.

**Ask:** What is your next verifiable step?

**Listen for:** One feasible action with a test or design criterion.

**Transition:** Continue to the verification activity and final review.

## S16 project clinic cue
After the deck, review errors and evidence (25–40), demonstrate the reversed comparison in a disposable CP4 and restore the code without weakening tests (40–55), check a clean prepared copy (55–65), optional examples (65–75), private assessment (75–90). Expected 14.2 versus reversed −14.2; label observed PASS/FAIL only after actual execution. Keep Essential learners engaged with prediction and explanation.

### Current S16 route reminder
Days 2 and 4: Essential 40 minutes each (35–45 acceptable); Advanced 180 minutes total each, including Essential. Day 2: adapt two personal read-only tools from CP2 and save a private checkpoint (commit or reviewed ZIP). Day 4: continue the same Day 2 folder, add the third tool, test all three and save a private checkpoint. CP3/CP4 are separate recovery references; never overwrite the personal project.
Use the [current independent instructions](independent.md) and [private checkpoint](../../../web/advanced-checkpoint.txt). This is a facilitation reminder, not an additional slide or extra time.
