# Browser-first learning portal — S6

Open index.html directly in a modern browser or serve this folder as static files. No build, account, Python, model or network request is needed for the page itself. For local preview from the repository root: `python -m http.server 8080 --bind 127.0.0.1 --directory web` (optional). Progress uses browser storage when available, falls back to the current tab when unavailable. It is self-reported completion, not assessment. No analytics or remote data collection.

GitHub Pages workflow deploys only web/ from main, after portal checks. Select GitHub Actions as Pages source in repository settings if not enabled. Verify the resulting URL and offline access before distribution. S7 adds interactive challenges; later sprints replace mission summaries with full materials. The remote MCP hub and VS Code kit are planned S11A/B, not available yet.
