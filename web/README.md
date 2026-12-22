# Browser-first learning portal — S6

Open index.html directly in a modern browser or serve this folder as static files. No build, account, Python, model or network request is needed for the page itself. For local preview from the repository root: `python -m http.server 8080 --bind 127.0.0.1 --directory web` (optional). Progress uses browser storage when available, falls back to the current tab when unavailable. It is self-reported completion, not assessment. No analytics or remote data collection.

GitHub Pages workflow deploys only web/ from main, after portal checks. Select GitHub Actions as Pages source in repository settings if not enabled. Verify the resulting URL and offline access before distribution. S7 adds four offline interactive challenges in playground.html; S9 expands the summaries with detailed daily missions, three academic cases and a downloadable worksheet. The instructor HTTP hub is implemented in S11A. Remote access is not yet physically verified; S11B covers the VS Code kit.

## Playground checks
Run `node --test web/test-playground.cjs`. The opening challenge uses group averages 75→85 and 50→70. The ten-record tool simulation is a distinct fixed fixture matching the reference server data at S7. No simulation constitutes real protocol evidence. Open playground.html directly for offline use, keeping the web folder intact. Browser visual and usability acceptance remains separate.

## S9 learning materials
Open missions.html for the full programme, cases.html for the three prepared datasets and tool designs, and worksheet.txt for individual evidence. The literature and planner cases also have standalone implemented S11C servers, not deployed in the central research toolbox. The research CSV is a copy of the reference fixture at S9; keep it synchronized with the local server. All compulsory tasks are browser-first. No submission is collected by the portal.

## S10 recovery
Open help.html for the five-minute recovery rule and fallback.html for manual/printable exercises. The online-only ZIP and checksum links are created by the Pages build. To generate them locally run `python -m scripts.package_portal --output _site` from the repository root (use a new or empty directory). Distribute only the generated archive, not a copy of the whole repository. `python -m scripts.check_offline` verifies archive content, checksum and internal links. Real MCP and model evidence are not included in the offline learning pack.

## S11B optional VS Code lab
vscode-lab.html and config/ contain public, credential-free examples for the current Copilot and deprecated Local formats. Included in the offline pack for reference only. Actual HTTP access and host tool calls need a verified server and appropriate account. No configuration is activated by opening the portal.

## S11C starter lab
The staged site includes fifteen standalone CP0–CP4 archives and individual SHA-256 checksums under downloads/starters/. The Essential offline archive contains the guide only. Each ZIP contains its own data, setup, probe and constraints. CP0 is plain Python; CP1–CP4 are actual MCP stdio. The model demo is optional and unverified until observed. Never overwrite personal work with a recovery archive.

## S12 journey checks
CP0 runs ordinary Python without installing MCP. The portal provides direct no-JavaScript recovery links. Automated browser and fresh-starter checks run in the Participant journey workflow; novice timings and actual meeting/VS Code access remain physical acceptance items.

## S14 readiness
get-ready.html and readiness-reply.txt are included in the public and offline portal. They do not collect or send data; participants reply privately. No actual readiness records are published. The meeting access check remains independent of offline learning access.

## Release candidate v1.0.0-rc.6
See ../docs/instructor/s15.md for versioned backups and deferred acceptance gates. The public site contains participant learning materials only; the instructor kit and actual recorded evidence are separate artifacts. No live access is promised by the release version.

## Day 1 presentation
Open day1-presentation.html for ten English slides (30 min), keyboard/buttons, fullscreen and Print / PDF. Works in the offline pack; without JavaScript all ten slides are visible. Instructor notes: docs/instructor/rehearsal/day1-speaker-notes.md.

## Course presentation sequence
All five dayN-presentation.html pages reuse day1-presentation.css and day1-presentation.js, with local assets only. 33 slides / 75 planned minutes; Days 2 and 4 are self-guided five-minute introductions included in the independent missions. Speaker notes live in docs/instructor/rehearsal/dayN-speaker-notes.md. No separate installation.

## S16
advanced.html provides the full parallel technical path (180 minutes total on each independent day including Essential 40 minutes; 35–45 acceptable). Day 2 personal CP2: two tools and private checkpoint. Day 4: continue the same Day 2 folder, add third tool and save private checkpoint; CP3/CP4 separate recovery references. vibe-coding.html provides case-specific prompts, also bundled in every technical archive. The public/offline pages have no external dependency; downloads require the hosted site. Essential progress stays unchanged.

## rc.6 layout checks
Typography scales with the actual slide container rather than the viewport; content can expand rather than overlap. The browser journey checks all 33 slides at 1920×1080, 1366×768, 1280×720, 1024×600 and 390×844, captures screenshots and verifies 16:9 PDF page count. Human BBB viewing remains a separate physical check.

## Day 3 live opening

Open `day3-live.html` from Day 3 for the 60-minute Research Data Analyst option. The existing 90-minute route remains available. Use 1–3 or the arrow keys to navigate. The plot uses the original ten paired Research scores. For the poll, collect letters in the meeting chat before revealing the answer. Choices are local, with no storage or transmission. Switch between the example model request and the direct check to compare the evidence. These are explanatory slides. Run the actual demonstration in VS Code.

## Day 4 Essential

Launch [the course](day4-mcp.html), then [the final assessment](day4-test.html). Both run offline. Browser attempts start over on refresh. Results are local self-checks and each can be saved as a text file. This static site provides no authenticated grading or protected answer bank.

The course comes from the [English MCP example in ContentCreator Studio 1.3](https://github.com/DrRomanMykolaichuk/ContentCreator/tree/c4cf3a5ca1b14a103cf770aa5b1f6587a672acaf/studio/examples). The workshop assessment uses three Q2 sections. Edit [the assessment project](../docs/instructor/rehearsal/day4-test.json) with Studio’s course import. Run the pedagogical review before exporting. Keep the HTML activity JSON, the printable questions and the corresponding SCORM export in sync. Both portal pages share the Studio reader with a local result panel and workshop navigation.

The [course ZIP](day4-mcp-scorm12.zip) and [test ZIP](day4-test-scorm12.zip) are separate SCORM 1.2 imports. Configure the LMS to require a pass in both. Neither the offline portal archive nor the starter downloads are LMS packages.

Run `python scripts/check_portal.py` for package and content checks, `python -m scripts.check_offline` for the offline pack and `python -m scripts.check_journey_browser` with Playwright Chromium for learner journeys.

## Day 5 Christmas finale

Open [the closing slides](day5-closing.html) in the last three minutes of Day 5.
The five slides are separate from the six discussion slides. Use the arrow keys,
Home, End, Fullscreen or Print / PDF. All slides remain readable without JavaScript.
Both illustrations ship with the offline pack. The deck collects no responses.
See [the three-minute script](../docs/instructor/rehearsal/day5.md#8790--christmas-finale).
