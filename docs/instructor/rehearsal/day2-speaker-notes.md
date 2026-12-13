# From Data to Results

Day 2 · English speaking / facilitation notes · 4 slides · 5 minutes

[Open the deck](../../../web/day2-presentation.html). Self-guided introduction within the first five minutes of the independent mission; use these notes for support, not an extra lecture. Timings are planned, not a physical rehearsal. Keep Essential independent of coding and accounts. Slide values are expected examples unless actual evidence is separately observed.

## Slide 01 — Anatomy of a tool

**Timing:** 1 min · minutes 0–1.

**Core message:** A tool is an operation with a contract.

### Speaking notes
Recall the opening challenge: A 75→85, B 50→70. The browser activity computes gain rather than guessing it. Input is a pair of scores, processing is subtraction, output is score points. The exercise is a simulation, not an actual MCP call. On Day 3 we will see how a server makes a function discoverable.

**Ask:** What input is needed for a gain?

**Listen for:** Both starting and final scores.

**Transition:** Open the experiment and predict a change.

## Slide 02 — Change the input

**Timing:** 1.5 min · minutes 1–2.5.

**Core message:** Change the data, not the answer.

### Speaking notes
Open the Playground experiment. Keep B fixed and change A's before score to 55. Ask learners to predict which group gains more and by how many points before pressing Calculate and verify. In the notes, the check is A=30, B=20, difference 10. Do not display this answer to learners before their prediction. The original opening scores differ from the ten-record research fixture.

**Ask:** What changes when only A's baseline changes?

**Listen for:** A's gain changes; B's stays fixed.

**Transition:** Test a tie and a missing score.

## Slide 03 — Make the tool fail

**Timing:** 1.5 min · minutes 2.5–4.

**Core message:** An honest error is more useful than an invented number.

### Speaking notes
The tie should produce A=20, B=20. Remove B's starting score and predict the response before computing. Missing data must be rejected, not treated as zero. A negative gain is a valid result if scores decrease. Distinguish invalid input from an unexpected but valid output. All these observations are browser simulation or manual calculation, not MCP execution.

**Ask:** Can missing be silently replaced by zero?

**Listen for:** No; it changes the meaning of the result.

**Transition:** Record the three observations.

## Slide 04 — Your experiment

**Timing:** 1 min · minutes 4–5.

**Core message:** Your evidence belongs in your worksheet, not in the public repository.

### Speaking notes
Use the next 35 minutes following the mission: changed scores, tie and missing data; then explain the result and choose a variable from your work. The deck is included in the 40-minute target, not extra work. Advanced learners start CP2 after Essential; CP0 is only an optional preparatory reference. If JavaScript fails, calculate on paper and label manual evidence. No AI account is required.

**Ask:** Can you distinguish expected from observed?

**Listen for:** Record both, plus the evidence type.

**Transition:** Continue to Day 2 mission.

## S16 Advanced continuation
After the 40-minute Essential mission, use [Day 2 Advanced](../../../web/advanced.html#day2) to extend total time to 180 minutes. Choose CP2, adapt two tools using manual editing or optional AI prompts, run real tests and retain the same personal folder for Day 4. CP0 remains an optional learning reference. Save a private checkpoint with actual two-tool evidence and a version or reviewed ZIP.

### Current S16 route reminder
Days 2 and 4: Essential 40 minutes each (35–45 acceptable); Advanced 180 minutes total each, including Essential. Day 2: adapt two personal read-only tools from CP2 and save a private checkpoint (commit or reviewed ZIP). Day 4: continue the same Day 2 folder, add the third tool, test all three and save a private checkpoint. CP3/CP4 are separate recovery references; never overwrite the personal project.
Use the [current independent instructions](independent.md) and [private checkpoint](../../../web/advanced-checkpoint.txt). This is a facilitation reminder, not an additional slide or extra time.
