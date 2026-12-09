# Decision log — Revision MCP 2

## Confirmed design constraints
- D01: English throughout; expand abbreviations on first use in participant-facing documents.
- D02: Use Day 0–Day 5, never fixed weekdays. Three live sessions and two independent practical days.
- D03: One instructor and 6–8 participants; no mandatory final presentations.
- D04: Three real read-only Model Context Protocol (MCP) tools, allowed data, tests and reproducible documentation are required. A simulated call or another person's demonstration does not count.
- D05: Optional large language model (LLM) integration via Ollama or Groq. No paid service or coding assistant is required.
- D06: Separate static GitHub Pages learning product from the local FastAPI host and MCP client/server. Use standard input/output (stdio) for the local MCP transport.
- D07: Use only public or synthetic data; no personal data, credentials, unrestricted file paths, command execution or write tools.
- D08: Preserve recovery checkpoints in separate folders; never destroy participant work. Review final code in isolated environments without secrets.
- D09: Public repository as observed on 9 December 2026; use it for open teaching resources only. Do not change visibility. Participant repositories may be private with approved reviewer access.
- D10: Retain repository identifier Marry-Cristmas-Project; use corrected public-facing name Merry Christmas Project.
- D11: Allow one asynchronous support window of up to 30 minutes on each independent day. This is a planning assumption to confirm before delivery.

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
