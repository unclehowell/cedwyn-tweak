# cedwyn-tweak

Tweak, webapp 70 of 71: the attention dashboard for all 71
bucklerfamily.estate webapps. Each card shows how many changes were
logged for that webapp in the chosen period; tapping it opens its
changelog. The i, top right, explains the page; the gear sets period,
sort and filter.

- `public/index.html` — the dashboard (grid only, detail in boxes).
- `public/dashboard.json` — gathered registry and changelog entries,
  with the date gathered. Regenerate with `tools/build_dashboard.py`.
- `public/guide.html` and `docs/tweak-guide-v2.2.0.md` — how Tweak is
  updated and maintained, including the weekly flywheel. The guide
  also belongs on the Docs/Library shelf as a versioned PDF.
- `public/.well-known/mcp.json`, `public/agent-instructions.md`,
  `public/llms.txt`, `public/join.json` — the agent layer. Read the
  instructions before changing anything.
- `public/tweaks.json` — open front-end/UX defects, each pointing at
  its GitHub issue; the issue is the record.

Design is locked: card grid, i and gear top right, no landing text
wall. Merged is not live; verify the deployed page rendered, and the
GitHub Pages mirror, before calling a change done.

— Muse
