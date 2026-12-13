# Decision log — Revision MCP 3

## Confirmed design constraints
- D01: English throughout; expand abbreviations on first use in participant-facing documents.
- D02: Use Day 0–Day 5, never fixed weekdays. Three live sessions and two independent practical days.
- D03: One instructor and 6–8 participants; no mandatory final presentations.
- D04 (superseded by D12): The original three-tool requirement now applies to Advanced completion only.
- D05: Optional large language model (LLM) integration via Ollama or Groq. No paid service or coding assistant is required.
- D06: Separate static GitHub Pages learning product from the local FastAPI host and MCP client/server. Use standard input/output (stdio) for the local MCP transport.
- D07: Use only public or synthetic data; no personal data, credentials, unrestricted file paths, command execution or write tools.
- D08: Preserve recovery checkpoints in separate folders; never destroy participant work. Review final code in isolated environments without secrets.
- D09: Public repository as observed on 9 December 2026; use it for open teaching resources only. Do not change visibility. Participant repositories may be private with approved reviewer access.
- D10: Retain repository identifier Marry-Cristmas-Project; use corrected public-facing name Merry Christmas Project.
- D11: Allow one asynchronous support window of up to 30 minutes on each independent day. This is a planning assumption to confirm before delivery.

- D12: Essential completion requires browser exercises, evidence interpretation and an individual academic tool design. Advanced also requires three real read-only MCP tools, tests and reproducible documentation. Simulation is never evidence of a real call.
- D13: Browser-first; 35–45 compulsory minutes on each independent day, up to 180 minutes with optional work. Day 0 Essential check takes five minutes. First meaningful learning result targeted within eight minutes.
- D14: Instructor explicitly approved developing a separate Streamable HTTP MCP hub and Visual Studio Code (VS Code) port-forwarding and connection kit (S11A–B). Do not expose the local toolbox, terminal, file system or other services. Require authentication, request bounds and external-account tests before sharing. The Essential path never depends on a tunnel or model account.
- D15: Live dates 18, 21 and 23 December 2026; final submission 30 December (seven calendar days after Day 5). Meeting times and deadline time zone remain unconfirmed.
- D16: Use temporary sprint branches, pull requests and successful hosted checks before merging; delete merged branches where tooling permits.
 
- D17: On 12 December 2026, the instructor requested deferring physical tests for now and continuing development. Preserve NOT CHECKED status, do not waive acceptance gates or claim a live rehearsal took place. Prepare S13–S15 materials with conditional pilot readiness.

- D18: Instructor approved S16: preserve Essential and restore structured Advanced 180-minute independent missions, same personal project from Day 2 (two tools) to Day 4 (three). AI-assisted coding and private GitHub are optional; local archive accepted. Restore Day 3 model comparison only with verified access and Day 5 repair clinic. Physical gates unchanged.

## Open decisions (owner: instructor)
| ID | Decision | Gate |
|---|---|---|
| O01 | Confirm three meeting slots, time zone and seven-day submission deadline | Before invitations are final |
| O02 | Invite candidates and confirm 6–8 participants and installation rights | Day 0 |
| O03 | Agree private support channel, data retention and materials ownership | Before collecting responses |
| O04 | Approve reuse license | Before distributing release |
| O05 | Confirm supported operating systems and exact tested dependency locks | S1 |
| O06 | Confirm optional model identifiers, free quotas and provider access | S4 |
| O07 | Set go/no-go date and confirm BigBlueButton access | S14–S15 |

No invitations have been sent, no meeting has been booked and no participant readiness is verified by this commit. Organisational acceptance remains pending. Do not put completed readiness records into this public repository.
