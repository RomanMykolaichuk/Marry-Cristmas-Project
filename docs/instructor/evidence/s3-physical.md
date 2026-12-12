# S3 — Instructor physical acceptance

**Report date:** 12 December 2026
**Evidence source:** Instructor-reported physical browser tests (not independently observed).
**Operating system:** Windows
**Browser:** Chrome
**Physically tested commit:** NOT RECORDED. Do not substitute the current repository head or the automated test commit.

## Reported results

| ID | Check | Result |
|---|---|---|
| 01 | Launch | PASS |
| 02 | Discover tools | PASS |
| 03 | get_group_data(A): five records | PASS |
| 04 | calculate_learning_gain(A): 22.0 points | PASS |
| 05 | calculate_learning_gain(B): 7.8 points | PASS |
| 06 | compare_groups(A, B): 14.2 points | PASS |
| 07 | Error handling: invalid group C | PASS |
| 08 | Recovery: subsequent valid request | PASS |
| 09 | Execution trace | PASS |
| 10 | Clear trace | PASS |
| 11 | Connection failure after stopping host | PASS |
| 12 | Restart and responsive design | PASS |

**Functional result: 12/12 PASS (instructor-reported).**

## Open deployment defect — S3-DEP-01

Instructor observation (English translation): "When deploying the project locally, the required libraries are not installed."

- Status: OPEN; local installation is not accepted as reproducible.
- Priority: High for participant readiness; deployment friction threatens independent practical work.
- Exact command, error message, missing package names, Python interpreter and workaround: NOT RECORDED.
- Root cause: NOT VERIFIED. The successful browser checks do not establish a successful clean installation.
- Follow-up: reproduce on a fresh Windows Python 3.12 virtual environment using the documented setup route; capture the failing step and relevant error without credentials; verify interpreter, dependency installation, pip check, preflight and the full test suite. Improve setup/diagnostic scripts or instructions based on the observed cause.
- Closure criterion: a fresh local installation completes without manual package repair, then the application launches and real MCP calls succeed.

If the tested checkout is still available, record its actual commit with `git rev-parse HEAD`; otherwise retain NOT RECORDED.

## Separate automated evidence

[GitHub Actions run 48311739761](https://github.com/RomanMykolaichuk/Marry-Cristmas-Project/actions/runs/48311739761), commit `b865e5929f1b861e33e8ec49c44401d58d9d884b`: Windows and Ubuntu jobs passed. This is a known automated reference commit, not the physical test version.

## Acceptance decision

- S3 automated gate: PASS.
- S3 functional physical checks: PASS (12/12, instructor-reported).
- Exact physical version: NOT VERIFIED.
- Local deployment reproducibility: OPEN.
- Overall S3: functional acceptance with an open deployment defect; not an unconditional release or Day 0 readiness sign-off.
- S4 implementation may proceed if the instructor chooses, but the deployment defect must be resolved and verified before participant release (S6/S12/S14).
