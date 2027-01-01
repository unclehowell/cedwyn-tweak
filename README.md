# cedwyn-tweak

Tweak, webapp 70 of 71: the attention dashboard for all 71
bucklerfamily.estate webapps. Each card shows how many changes were
logged for that webapp in the chosen period; tapping it opens its
changelog. The i, top right, explains the page; the gear sets period,
sort and filter.

- `public/index.html` — the dashboard (grid only, detail in boxes).
- `public/dashboard.json` — gathered registry and changelog entries,
  with the date gathered. Regenerate with `tools/build_dashboard.py`.
- `public/guide.html` and `docs/tweak-guide-v2.2.1.md` — how Tweak is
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

## Change SOP (owner/Muse, 1 Jan 2027)

- Changes go through a pull request. Update a pending PR; never open a
  parallel PR or a parallel preview.
- Keep `CHANGELOG.md`, `README.md` and `agent.md` in the same PR.
- Present a Cloudflare preview to the owner before deploy. A local render
  is not that preview.
- Merge first, then release with the semver bump (+0.0.1) already staged
  in the PR. Do not bump again unless the scope changes.
- Auto-merge only after 4 hours with no activity; any activity resets the
  timer.
- State the rollback in the PR.

— Muse
