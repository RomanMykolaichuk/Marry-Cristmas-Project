# Merry Christmas Project

## Model Context Protocol (MCP) for Science & Education

An international hands-on bootcamp for doctoral students, researchers, university teachers and instructors. Build your own verified academic tools for artificial intelligence (AI).

**Status:** planned pilot; implementation in progress. Revision MCP 2. All repository content and instruction are in English.

- 6–8 participants; one instructor; individual projects.
- Three 90-minute live BigBlueButton sessions (Day 1, Day 3, Day 5).
- Two independent 180-minute practical days (Day 2, Day 4), with no compulsory live meetings.
- 630 minutes (10.5 hours) of core learning; Day 0 readiness and finalisation are additional.
- Final submission within seven calendar days after Day 5.
- Core outcome: a real MCP server with three read-only tools, approved demonstration data, reproducible tests and documentation.
- Language-model integration is optional for completion. No paid service is required.

The sequence is independent of weekdays. Dates, time zone, meeting links and participant readiness are pending confirmation.

The instructor plan uses two independent products: a static GitHub Pages learning site with a clearly labelled simulator, and a local Python application with a real MCP client and server. The simulator is not evidence of real protocol execution.

See [the roadmap](docs/instructor/roadmap.md), [decision log](docs/decisions.md), [programme configuration](docs/workshop.json) and [invitation](invitation-en.md). Do not publish credentials, participant records or confidential material.

## Current implementation: S2

The automated S1 foundation passed on Windows and Ubuntu. See [S1 verification evidence](docs/instructor/evidence/s1.md) and [setup instructions](docs/instructor/s1.md). The committed platform locks are now used by the launch scripts.

The [Academic Research Toolbox](reference/README.md) implements three real read-only MCP tools. The reference server and test client use the verified candidate MCP SDK 2.3.0; protocol acceptance is pending the automated S2 test run. See [S2 acceptance checklist](docs/instructor/s2.md) and [GitHub Actions](https://github.com/RomanMykolaichuk/Marry-Cristmas-Project/actions). The local web interface and model integration remain planned.
