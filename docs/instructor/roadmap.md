# Instructor roadmap — MCP 3

The browser-first revision supersedes MCP 2 after red-team review and instructor approval on 12 December 2026. Preserve existing technical evidence; change participant requirements, not protocol semantics. Dates: 18, 21 and 23 December 2026 (live), with independent work between sessions.

| Sprint | Priority | Deliverable | Acceptance gate |
|---|---|---|---|
| S0–S5 | Foundation | Existing local MCP toolbox, models and diagnostics | Hosted CI passed; physical installation and live model gates remain open |
| S6 | P0 | Browser-first static learning portal, daily mission cards | One link, no accounts or installation, accessible navigation and local progress |
| S7 | P0 | Interactive challenges and labelled simulator | First meaningful learning result within eight minutes; deterministic feedback |
| S8 | P0 | Instructor real MCP demonstration | Rehearsed 10–15 minute real call, rejection, recovery; recorded fallback labelled |
| S9 | P0 | Complete learning missions; three prepared academic cases | Each compulsory independent mission fits 35–45 minutes |
| S10 | P0 | Offline recovery and support | Essential route continues after a five-minute troubleshooting limit |
| S11A | P1, explicitly approved | Separate instructor Streamable HTTP MCP hub and VS Code port forwarding | Authenticated read-only service; two independent clients, then 6–8 concurrent clients; safe shutdown; external account test |
| S11B | P1, explicitly approved | VS Code local and remote MCP integration kit | Tested configuration, actual discovery and calls, no published credentials |
| S11C | P1 | Python participant starter and checkpoints | Clean setup, guided modification, reproducible tests and recovery |
| S12 | P0 | Participant journey testing | Essential works without Python, accounts, models or tunnel |
| S13 | P0 | Instructor rehearsal | Three 90-minute sessions and five-minute fallback |
| S14 | P0 | Readiness | Every participant has a working Essential route; Advanced separately |
| S15 | P0 | Versioned release | Verified materials, backup, freeze and go/no-go |
| S16 | Approved refinement | Parallel Advanced path and guided vibe coding | Two-to-three-tool progression, case prompts, model comparison fallback, clinic and release checks |

## Execution policy
Prioritise P0 before P1; if time is short, defer advanced delivery rather than reduce rehearsal. S11A/B remain committed development objectives, not launch blockers. Reserve port 8765 for a dedicated read-only service bound to loopback behind an approved HTTPS tunnel; never forward the existing port 8000. No remote IDE access is required. Use VS Code's Ports panel, not full machine remote access. Validate application-level authentication independently of tunnel visibility and stop forwarding after the session. Official references: https://code.visualstudio.com/docs/debugtest/port-forwarding and https://code.visualstudio.com/docs/agent-customization/mcp-servers.

Each sprint records exact version and observed evidence. Use temporary sprint branches and passing Windows/Ubuntu checks before merge. Remove merged branches manually if the connector cannot delete them. Never force-push. S11C publishes CP0–CP4 recovery archives with SHA-256 checksums, separately from personal work.

Status note: S12 automated checks passed and were merged. Physical acceptance is deferred per D17; S13 prepares the runbooks and rehearsal record without claiming the sessions were rehearsed. S14 and S15 may prepare readiness and release-candidate materials; go/no-go remains an instructor decision based on actual evidence.

S14 provides readiness materials, not verified attendance. The blank roster and communication drafts are public templates only; actual records remain private. No launch decision is made by the local summary.

S15: original candidate v1.0.0-rc.1 (historical), [release gates](s15.md) and [instructor entry point](START-HERE.md). Feature freeze; release-candidate archive checks are distinct from human go/no-go. Do not interpret the development sprint count as delivery readiness.

S16 is instructor-approved teaching refinement introduced in rc.4; rc.5 corrected document consistency; rc.6 corrects presentation layout only. Use the [S16 delivery guide](s16.md) and [current runbooks](s13.md). MCP 2 is archived. No change to physical or organisational gates.
