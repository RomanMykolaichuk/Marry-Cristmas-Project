# ARCHIVED — MCP 2 instructor plan (historical reference only)

**Do not use these historical timings, readiness requirements or participant instructions for the current bootcamp.** The operative MCP 3 / S16 programme is [START-HERE](START-HERE.md), [plan.md](plan.md), [S16](s16.md) and [current runbooks](s13.md). Days 2 and 4: Essential 40 minutes each (35–45 acceptable); Advanced 180 minutes total each, including Essential. Day 2: adapt two personal read-only tools from CP2 and save a private checkpoint (commit or reviewed ZIP). Day 4: continue the same Day 2 folder, add the third tool, test all three and save a private checkpoint. CP3/CP4 are separate recovery references; never overwrite the personal project.

---

## Original MCP 2 instructor plan (preserved below)

**Merry Christmas Project · MCP 2 · Revised 12 December 2026 · Planned pilot**

Use this guide to lead six to eight participants through one individual project each. By the deadline, you should be able to take a participant’s exact version, discover three read-only Model Context Protocol (MCP) tools and reproduce their results without a model or paid account.

This English revision follows the 9 December instructor plan and stakeholder brief. The [programme](../workshop.json) defines the schedule, the [decision log](../decisions.md) records open decisions and the [roadmap](roadmap.md) tracks implementation separately.

| Stage | Format and minutes | What to collect privately |
|---|---|---|
| [Day 0](#day-0) | Asynchronous, 45–90 extra | Verified route or named blocker |
| [Day 1](#day-1) | BigBlueButton, 90 | One real call, an error and a saved change |
| [Day 2](#day-2) | Independent, 180 | Two personal tools with expected and actual values |
| [Day 3](#day-3) | BigBlueButton, 90 | Annotated trace with its source and a proposed third tool |
| [Day 4](#day-4) | Independent, 180 | Three tools, tests, English README and clean-run record |
| [Day 5](#day-5) | BigBlueButton, 90 | Individual fixes, version and submission plan |
| [Final review](#final-review) | Within seven calendar days after Day 5 for submission | Independent decision and private feedback |

**Core time** is 270 live minutes plus 360 independent minutes, or 10.5 hours. Preparation and final revisions are additional. Confirm dates, time zone, meeting access and the exact deadline before issuing the schedule. No compulsory calls on independent days or mandatory presentations.

## Before opening the bootcamp

- Confirm the cohort, installation rights, permitted data, reuse licence, private support and submission channel, retention period and reviewer access. Keep participant records out of this repository.
- Check the [S2 evidence](evidence/s2.md) and [S3 acceptance procedure](s3.md). At revision time S2 has automated evidence. The local browser workflow still needs acceptance. Model adapters, downloadable checkpoints, lessons and playground are planned. This guide does not certify their availability.
- Follow S0–S15 in order for dependent work. Before release, run the [checks below](#verification), rehearse a clean installation on each supported system and time both independent worksheets with a novice. Test meeting access, screen sharing, larger text and reconnection. Record the release commit, results and unresolved issues.
- Prepare separate folders for the untouched reference, live edits and recovery. Verify each planned archive against its published commit and SHA-256 checksum. CP0 is the ready environment, CP1 one tool, CP2 two tools, CP3 the model demonstration and CP4 the final template. Never unpack over a participant’s work.
- Keep a local copy of the instructions, synthetic data, expected results, a genuine saved trace and a worked repair. Label each example by origin. A static playground can teach tool selection during an outage. Only an actual client call can verify execution.
- Make the launch decision after rehearsal and Day 0. Resolve blocking defects and practical access for every participant, or postpone the affected delivery. A provider outage alone need not stop a rehearsed direct session.

**One-instructor routine.** Ask for a brief status at each transition. When several people report the same error, demonstrate one fix. For an isolated problem, save the last working copy and move to the agreed recovery route. Track unresolved work privately with an owner and next check. On Days 2 and 4, confirm one asynchronous support window of up to 30 minutes each. Ask for the version, step, expected result and smallest redacted error.

## Day 0

### Technical readiness · 45–90 minutes

Send the tested release and private reporting form three to four days before Day 1. Ask participants to work on the machine they will use during the bootcamp.

| Elapsed minutes | Participant action | Instructor check |
|---|---|---|
| 0–10 | Open the meeting test, locate the starter and check installation rights. | Confirm audio, browser and access. |
| 10–25 | Open a fresh copy, identify the version and set up Python 3.12 with the supplied lock. | Confirm the interpreter and operating system. |
| 25–40 | Run the baseline tests, discover tools and call a known input. | Check the actual returned value and connection evidence. |
| 40–45 | Save a checkpoint and send the readiness record. | Check repository access or approved archive route. |
| 45–90 if needed | Retry from a clean CP0 folder or use the approved alternative. | Recheck the failed step and agree the next action. |

For the current reference checkout use the [local launch guide](../../app/README.md) from the repository root. Recheck these commands against the participant release before distribution.

| System | Setup and tests | Start local host |
|---|---|---|
| Windows PowerShell | `.\scripts\run.ps1 -Setup` | `.\scripts\start_web.ps1` |
| Ubuntu | `bash scripts/run.sh --setup` | `bash scripts/start_web.sh` |

Open `http://127.0.0.1:8000`. Discover tools, call `get_group_data` for A and count five records in the **reference** data. Save a redacted observation before closing the browser. Stop the host with Ctrl+C. A loaded page alone leaves the MCP connection unverified.

**Private record** — participant code, system, Python version, release commit, smoke result, browser or command-line result, Git push or archive, blocker, next check. Mark **READY** after a real call on a verified route, **RECOVERY** for an agreed fallback awaiting recheck, or **BLOCKED** when no practical route exists. Resolve outstanding cases before launch. Leave optional provider setup outside this check.

## Day 1

### From Python Functions to MCP Servers · 90 minutes live

Open the complete reference in one window and CP0 in another. Keep [the calculation](../../reference/research.py), [server registration](../../reference/server.py) and [client](../../reference/client.py) visible. Start with “How many observations are in group A, and what would convince you?”

| Minutes | Lead the session | Look for |
|---|---|---|
| 0–5 | Poll readiness and explain the final personal project. | Everyone identifies a working route. |
| 5–15 | Ask for a prediction without data. Retrieve group A and inspect the result. | Participants point to five records. |
| 15–25 | Trace browser → local host → client → server → fixed dataset. Explain standard input/output (stdio). | Ask who requests the tool and where the calculation runs. |
| 25–35 | Read the synthetic rows and run the retrieval function directly. | The same five records are visible before adding MCP. |
| 35–50 | Register the retrieval function as a tool. Discover it and inspect its name, description and group argument. | Each participant locates the tool in their own client. |
| 50–65 | Call A, then C, then A again. Inspect the result after each call. | Success, controlled rejection, successful recovery. |
| 65–75 | Ask everyone to improve the tool description and rediscover it. | A visible change with unchanged results. |
| 75–85 | Review the change, save the version and capture redacted evidence. | A personal checkpoint or a specific blocker. |
| 85–90 | Ask “What will your first tool retrieve, and what will your second calculate?” | One question and a proposed data source. |

At minute 50, move stalled participants to a clean CP1 copy or a labelled simulation. At minute 75, freeze edits. Record simulated work as pending until the participant reproduces a real call. Before closing, distribute Day 2 instructions and the support window.

## Day 2

### My First Academic MCP Tools · 180 minutes independent

**Send before the session** — “Start from your Day 1 copy or CP1. Pick one academic question. Use 5–10 synthetic or public records. Calculate a known answer by hand before you write the tool.”

| Minutes | Independent work | Evidence to inspect |
|---|---|---|
| 0–15 | Choose the question, user and unit of measurement. | One sentence describing the intended decision. |
| 15–30 | Restore the baseline and repeat discovery and a call. | Working copy or recovery request. |
| 30–60 | Prepare a small fixed dataset and compute expected results. | Source, allowed values and manual calculation. |
| 60–90 | Adapt the retrieval function and register tool one. | Only the requested subset is returned. |
| 90–120 | Implement and register a summary calculation. | Tool two agrees with the manual result. |
| 120–150 | Test functions, discover both tools, call each and try an invalid input. | Expected and actual results with status. |
| 150–170 | Update README and evidence, inspect changes and save the version. | Commit or approved archive. |
| 170–180 | Send the checkpoint and one question privately. | Two tools or the exact step that failed. |

**Small worked alternative.** For a synthetic reading list, give topic A three papers of 4, 6 and 8 pages and topic B two papers of 3 and 5 pages. Retrieve A and calculate its mean length of 6 pages. Reject unknown topic C. On Day 4 compare A with B to obtain 2 pages. Ask learners to explain why length alone cannot measure quality.

**During the support window** prioritise failed discovery, then incorrect results. If the function works alone, compare the registered name and arguments with the discovered schema. If the number is wrong, check the filtered rows and denominator. Offer CP2 in a separate folder for comparison. Before Day 3, select two anonymised issues and flag any missing personal calls for follow-up.

## Day 3

### Connecting MCP Servers to AI · 90 minutes live

Prepare CP3, two clean conversations, the direct client and a redacted trace from a verified model run. Use a rehearsed Ollama or Groq route when available. No participant needs a model account. Keep personal Day 2 projects unchanged during this lesson.

**Use the same question twice.** “Which group had the larger mean paired gain? Give both gains, the difference in points and the evidence for your answer.” First withhold the dataset and tools. Then make the reference tools available. Ask participants to predict the calls before showing the trace.

| Minutes | Lead the session | Look for |
|---|---|---|
| 0–10 | Collect Day 2 status and ask how each expected value was obtained. | Identify missing calls or calculations. |
| 10–20 | Repair two anonymised issues, one at a time. | Participants identify which layer failed. |
| 20–30 | Read the schema and map the question to tool names and arguments. | A and B appear in the correct order. |
| 30–45 | Show the model request, host validation, client call, server result and final wording. | A trace connects the requested arguments to the returned result. |
| 45–55 | Repeat directly. Show a response with no call and ask what can be verified. | Participants distinguish generated text from execution. |
| 55–70 | Let participants run a verified model route or make a direct call and annotate the saved model trace. | Each record identifies who ran it and how. |
| 70–80 | Compare both answers with the manual calculation. | A gained 22.0 points, B gained 7.8, and A minus B equals 14.2. |
| 80–85 | Ask about group C and whether the observed difference proves causation. | No invented group and no causal claim. |
| 85–90 | Collect the proposed third tool and one test that could expose an error. | A concrete Day 4 test case. |

**If the provider fails**, record the timeout, quota response or missing call. Switch to direct execution and the saved trace. If no verified trace exists, label the model step unverified. Never present a manually selected tool as a model decision. Capture the result before clearing the browser’s in-memory trace.

## Day 4

### My Academic MCP Server · 180 minutes independent

**Send before the session** — “Start from your saved two-tool version. Add a third tool that answers a different question. Write down its expected result and an input it should reject. Someone else should be able to repeat your work using only your README.”

| Minutes | Independent work | Evidence to inspect |
|---|---|---|
| 0–15 | Restore Day 2 and call both tools. | Known results reproduced. |
| 15–45 | Add the third function and register it. | Three distinct names and a correct third result. |
| 45–70 | Check types, unknown values, bounds and empty data. | Controlled errors without stale output. |
| 70–100 | Automate function and protocol tests. | Valid and invalid cases run against the real server. |
| 100–130 | Extend direct tests or try optional model integration. | Reversed inputs, repeat calls or a verified model trace. |
| 130–155 | Document setup, data source, tool examples, tests and limitations in English. | A reader can follow the instructions without guessing. |
| 155–170 | Start from a clean saved copy, install pinned dependencies and repeat tests. | Exact version and fresh-run result. |
| 170–180 | Send the version, evidence and a clinic question. | Remaining work listed explicitly. |

**During the support window** first check failures that prevent independent reproduction. If tool three is missing, check registration and which server the client launched. If only the original folder works, inspect undocumented files and paths. Compare with CP4 separately. Preserve partial work and record missing checks. Prepare one faulty reference copy for Day 5.

## Day 5

### MCP Project Clinic · 90 minutes live

Prepare two anonymised issues, a clean checkout and a deliberately faulty copy that reverses the comparison. Keep the known-good version separate. Ask “What test would catch this even if both group averages were correct?”

| Minutes | Lead the session | Look for |
|---|---|---|
| 0–10 | Poll three-tool readiness, clean runs and blockers. | A priority for each participant. |
| 10–25 | Compare anonymised evidence with the code and README. | Identify a missing test and an undocumented step. |
| 25–40 | Predict A minus B, run the failing test, inspect the subtraction, fix it and rerun both orders. | A minus B gives 14.2 and B minus A gives −14.2 points. |
| 40–55 | Repeat setup, discovery and calls in a clean copy. | The documented steps work without local leftovers. |
| 55–65 | Review automated results, the rubric and a final check for secrets. | Each participant identifies unverified criteria. |
| 65–75 | Allow two voluntary four-minute demos plus transitions. If nobody volunteers, inspect the reference trace together. | One result, one test and one limitation per example. |
| 75–82 | Discuss a next academic use and what data it would require. | A feasible extension outside the assessed scope. |
| 82–87 | Show the submission form and repeat the exact date, time zone and private channel. | Participants confirm reviewer access. |
| 87–90 | Collect an exit ticket and feedback. | Each person names a remaining fix, its test and a target date. |

If time slips, shorten voluntary demos and extensions. Preserve the repair, clean run and submission briefing. After the session, share the agreed deadline privately and follow up on blockers.

## Verification

Run these checks on the teaching release before delivery. Participants adapt T1–T9 and T12 to their own data and tools. T10 applies when using the browser. T11 is optional for participants. Keep expected values separate from observations.

| ID | Check | Expected reference behaviour |
|---|---|---|
| T1 | Connect a real stdio client | Session opens and discovery succeeds. |
| T2 | Inspect `tools/list` | The three names below and their argument schemas appear. |
| T3 | `get_group_data(group="A")` | Five synthetic records. |
| T4 | `calculate_learning_gain` for A and B | Mean of paired post-test minus pre-test scores gives 22.0 and 7.8 points. |
| T5 | `compare_groups(group_a="A", group_b="B")` | First mean minus second gives 14.2 points. |
| T6 | Request C, then A | Controlled error followed by a valid result. |
| T7 | Use empty and malformed test fixtures | Each fails clearly without fabricated records. |
| T8 | Compare A with A or supply out-of-range scores | Invalid inputs rejected. |
| T9 | Request an unknown tool or a file path as a group | Rejected. Only the fixed dataset is read. |
| T10 | Run directly without credentials, stop the host, retry and restart | Success, visible failure, recovery. |
| T11 | Inspect model call, no-call and provider failure examples | Each status is explicit and direct mode remains usable. |
| T12 | Repeat from a clean copy and restore a checkpoint separately | Version, locked setup, test results and recovery recorded. |

**Evidence row** — test ID · date · commit · source (own direct, own model, instructor replay or simulation) · input · expected · actual · PASS / FAIL / NOT VERIFIED · redacted evidence location. Rerun affected checks after code, data or dependency changes. Keep results associated with the exact version tested.

## Final review

**Submission within seven calendar days after Day 5.** Request the project title, repository link, final commit, reviewer access, data provenance, setup and test commands, three tool names, expected and observed results, automated run link if available, one personal change, one limitation and known issues. Accept a ZIP with checksum through the agreed alternative route if necessary. A model trace is optional.

**Reserve about 23 minutes per project** or 138–184 minutes for six to eight first reviews. Allow extra time for revisions.

1. **3 min** — Confirm access, version, purpose and README.
2. **5 min** — Inspect code, dependencies and data before running anything. Stop on suspicious actions, secrets or private records and request a corrected submission privately.
3. **3 min** — Recalculate a known result independently and compare it with the submitted evidence.
4. **8 min** — Use a disposable, resource-limited environment without secrets or host mounts. Install reviewed pins, disconnect external networking and run the tests. Use an independent client to discover and call all three tools, then try an invalid input and a valid retry.
5. **4 min** — Record the decision and send private feedback. If a check takes longer, mark it unverified until completed.

| Required criterion | Evidence for Pass |
|---|---|
| Academic relevance | A specific user, question and defensible use of the result. |
| Real MCP execution | Independent discovery and real calls on the submitted version. |
| Personal contribution | Three meaningfully adapted or original read-only tools. |
| Data and correctness | Public or synthetic data with independently matched results. |
| Testing | Repeatable unit and protocol tests with positive and negative cases. |
| Reproducibility | Clean start from documented steps and pinned dependencies. |
| Safety | No private data, secrets, write tools, arbitrary commands or unrestricted paths. |
| Understanding | Explanation of one personal change and one limitation, in writing or orally. |

Give **Pass** only when all eight criteria are verified. Otherwise give **Revision required**, identifying failed or unverified checks. Record optional model integration separately. Screenshots, automated reports and fluent answers alone cannot establish a real call.

**Private feedback template**

> I reviewed version ___. I reproduced ___ with input ___ and observed ___. The expected result was ___. Your strongest design choice was ___. The remaining check is ___. Please change ___ and rerun ___. Decision ___.

Agree a separate deadline for one revision cycle if needed. Recheck the new version and related tests. Close with aggregate completion counts, recurring blockers and one change to the next rehearsal. Follow the agreed retention policy for individual records.
