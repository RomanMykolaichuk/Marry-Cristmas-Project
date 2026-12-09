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

## Current implementation: S1

The repository foundation is available; the reference MCP server is not implemented yet. See [S1 setup and acceptance instructions](docs/instructor/s1.md). Use Python 3.12, clone the repository, then follow the Windows or Ubuntu setup route. The selected Model Context Protocol (MCP) software development kit (SDK) version 2.3.0 is a candidate until clean installation and full dependency locks are verified. See [environment verification](https://github.com/RomanMykolaichuk/Marry-Cristmas-Project/actions) for actual results.
