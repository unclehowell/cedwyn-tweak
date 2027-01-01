# agent.md — entry point for agents working on Tweak

Tweak is webapp 70 of 71: the attention dashboard for all 71
bucklerfamily.estate webapps. Read `public/agent-instructions.md` first.
Full guide: `docs/tweak-guide-v2.2.1.md`, also served as
`public/guide.html`.

## Change SOP — owner/Muse, 1 January 2027

These rules apply to every change; only the owner can waive them.

- Changes go through a pull request. Update a pending PR in place; never
  open a parallel PR or a parallel preview.
- Present a Cloudflare preview to the owner before deploy. A local render
  is not that preview.
- `CHANGELOG.md`, `README.md` and `agent.md` change in the same PR as the
  code or data.
- Merge first, then release with the semver bump (+0.0.1) already staged
  in the PR. Do not bump again unless the scope changes.
- Auto-merge only after 4 hours with no activity. Any activity resets the
  timer.
- State the rollback in the PR.
- Merged is not live. Verify the deployed apex page and the GitHub Pages
  mirror rendered before calling a change done.

## Agent layer

- `public/agent-instructions.md` — binding rules for agents.
- `public/.well-known/mcp.json`, `public/mcp.json` — WebMCP manifest.
- `public/llms.txt`, `public/join.json` — plain-text and join metadata.
