# Changelog

## 2.2.1 — 31 Dec 2026
- Fix stale webapp slugs: dashboard entries for slot 19 (Research Library) and slot 30 (Virtual Tour · Wales) now carry the live registry paths (/research/parcel-chain/ and /wales-3d/) instead of /research/ and /wales/. The builder resolves the repo by registry route or previous id when a slug moves, so a refresh keeps the repo link and entries. Version strings aligned (join.json, manifest, guide). Added `agent.md` entry point and the README change SOP note; rollback stated in PR #12. No design change; grid, bars, i and gear lock untouched. — Muse

## 2.2.0 — 29 Dec 2026
- Info icon top right: tap the i to read what Tweak is, how to read the cards, and the date the counts were gathered. Data refreshed from every webapp changelog. Agent manifest (.well-known/mcp.json), agent instructions and a maintenance guide (guide.html, docs/tweak-guide-v2.2.0.md) added, including the weekly flywheel. Last good data kept on the device if a refresh fails. No-JavaScript explanation added. — Muse

## 1.0.0 — 11 Nov 2026
- First release: register page, tweaks.json seeded from 19 open UX issues, join.json, llms.txt. — Sion's Tab agent

## 2.1.0 — 18 Dec 2026
- Stripped UI slop (owner instruction 18 Dec 2026): grid only, settings gear opens modal with period/sort/filter, Apply applies and closes. Changelog modal unchanged. — Muse

## 2.0.0 — 18 Dec 2026
- Rebuilt as dashboard for all 71 webapps (owner instruction 18 Dec 2026): number/name cards, day/week/month/all analytics of logged changes, most/least tweaks ranking with bars and badges, search, and a modal per webapp with its changelog in chronological order, entries collapsed by default. Data: public/dashboard.json (573 entries) generated from the live 71-slot registry and per-repo CHANGELOG.md files, commits where a repo has no changelog. One runtime request (dashboard.json). — Muse
