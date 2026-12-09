# Instructor roadmap — MCP 2

The 9 December 2026 instructor plan is the baseline. The latest stakeholder brief supersedes weekday labels: all stages use Day 0–Day 5. Do not advance dependent implementation until the preceding technical gate passes. Organisational tasks may proceed in parallel on a conditional basis; the pilot cannot launch without them.

| Sprint | Deliverable | Acceptance gate |
|---|---|---|
| S0 | Scope, organisation, invitation, readiness template | Programme consistent; slots, cohort, rights and support confirmed before launch |
| S1 | Repository, reproducible Python environment | Clean installation, exact lock, dependency/import checks on supported systems |
| S2 | Reference server, synthetic dataset, smoke test | Real stdio discovery and calls; A=22.0, B=7.8, difference=14.2; invalid group rejected |
| S3 | Local web host and direct client | Browser lists and invokes real tools, errors and logs; no model required |
| S4 | Ollama and Groq adapters | Verified real tool-call trace; provider failure does not break direct mode |
| S5 | Automated tests and diagnostics | Unit, protocol, web and provider tests; secret-free continuous integration |
| S6 | Standalone starter and checkpoints | Clean extract/run; recovery without overwriting work |
| S7 | Static learning site | English lessons and downloads; no backend or secrets |
| S8 | Browser playground | Explicit simulation label; deterministic exercises and feedback |
| S9 | Day 1 and Day 2 materials | 90-minute live lesson and self-contained 180-minute practice |
| S10 | Day 3 and Day 4 materials | 90-minute live lesson and self-contained 180-minute practice |
| S11 | Day 5 materials | 90-minute clinic, voluntary demos, submission guidance |
| S12 | End-to-end acceptance | Clean participant journey and negative/recovery tests |
| S13 | Rehearsal | Timed novice rehearsal and failure recovery |
| S14 | Participant readiness | Individual status and supported route, no unresolved blockers |
| S15 | Delivery readiness | Versioned release, backups, meeting access and go/no-go record |

## Sprint protocol
Each sprint records scope, dependencies, changed files, verification commands, actual results (PASS / FAIL / NOT VERIFIED), open risks and next gate. A commit is not proof of runtime correctness. Use short commits on main in this initial empty repository; never force-push. A future contributor should use a branch and pull request for substantial changes.

## Delivery checkpoints
CP0 mcp2-ready; CP1 mcp2-one-tool; CP2 mcp2-two-tools; CP3 mcp2-ai-demo; CP4 mcp2-final-template. These are planned checkpoint names, not existing tags. Publish archives with Secure Hash Algorithm 256-bit (SHA-256) checksums and commit references in S6.
