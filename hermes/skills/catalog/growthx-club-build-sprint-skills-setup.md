---
title: "Build Sprint Skills - Full-Stack Agent Suite Setup"
description: "growthx-club/build-sprint-skills: 2.5K combined installs across 15 listings; a full-stack Build Sprint skill bundle for Codex and Claude Code."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/growthx-club-build-sprint-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "full-stack", "convex", "frontend", "build sprint"]
---

# Build Sprint Skills - Setup Guide

**Source:** [growthx-club/build-sprint-skills](https://www.skills.sh/growthx-club/build-sprint-skills) via skills.sh - 2.5K combined installs across 15 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 0 stars, no LICENSE file, `main` branch, last pushed 2026-09-25, 15 vendored skills at `skills/<name>/SKILL.md` plus a sync script, `skills.tsv` and `SOURCES.md` (112 files).
**Category:** Full-stack app building / Build Sprint bundle
**Quality Tier:** 🟠 Orange. 15 of 15 sampled skills, 3 scanners each: 40 Pass, 3 Warn, 2 Fail.

Build Sprint Skills is a one-command bundle of every skill a Build Sprint project needs, targeting Codex and Claude Code. The skills are vendored from their upstream repos so an upstream rename or restructure cannot break an install mid-sprint; `SOURCES.md` records where each came from and `scripts/sync-skills.sh` re-copies them from a `skills.tsv` manifest. The bundle spans the whole build loop: scoping (`grill-me`), visual direction (`art-direction`, `frontend-design`, `impeccable`, `clearshot`), copywriting, Convex backend work, browser verification (`playwright`), git safety (`checkpoint`, `keep-it-working`) and the Agentation feedback toolbar.

Five skills are the publisher's own and are never overwritten by the sync script: `grill-me`, `art-direction`, `checkpoint`, `keep-it-working` and `playwright`. The README notes skills load only when a session starts, so a fresh Codex or Claude Code session is required after install.

## Installation

From inside your project folder, for both Codex and Claude Code:

```bash
npx --yes skills add GrowthX-Club/build-sprint-skills --skill '*' -a codex -a claude-code -y
```

Then restart Codex or Claude Code, since skills only load when a session starts. Re-running the same command overwrites the vendored copies in place and picks up anything new.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| art-direction | 186 | Give the project one visual point of view, then generate images against it. |
| grill-me | 183 | Interview the user until the plan is clear, before any code gets written. |
| convex-auth | 176 | Add authentication (passkeys/OAuth) to a Convex app, including auth.config.ts. |
| impeccable | 176 | Design, critique, audit, polish or otherwise improve a frontend interface. |
| copywriting | 176 | Write or improve marketing copy for any page. |
| convex-expert | 176 | Specialist for any code inside a convex/ directory. |
| convex-agent | 176 | Add an AI agent or RAG backend to the Convex app. |
| frontend-design | 175 | Distinctive, intentional visual design for new or reshaped UI. |
| clearshot | 174 | Structured screenshot analysis for UI implementation and critique. |
| playwright | 173 | Drive the running app in a real browser to prove a flow works. |
| agentation | 173 | Add the Agentation visual feedback toolbar to a Next.js project. |
| keep-it-working | 172 | Decide how much proof a piece of work needs, from a glance to a test. |
| checkpoint | 172 | Save work to git whenever the app works and recover when something breaks. |
| convex-dev-static-hosting | 171 | Host static React/Vite apps on Convex HTTP actions and file storage. |
| vercel-react-best-practices | 4 | No counterpart in the current tree or README; see Limitations. |

No indexed listings fall below the threshold; all 15 appear above.

## Why This Matters for Hermes Agents

The vendoring model is the standout idea. Instead of linking to upstream skills that can rename or restructure, Build Sprint copies them into the repo and tracks provenance in SOURCES.md, so a mid-sprint install never breaks because an upstream moved. That resilience pattern is worth copying for any multi-skill bundle.

The coverage is genuinely full-stack: the loop goes from an unscoped idea, through a plan, visual direction, marketing copy, a Convex backend, browser verification and finally a git checkpoint that rolls you back when something breaks. A Hermes builder gets one installable command that carries a project from idea to working feature.

The Convex cluster is especially tight: `convex-expert` covers any `convex/` code, `convex-auth` handles sign-in, `convex-agent` adds an AI/RAG backend, and `convex-dev-static-hosting` puts the frontend live.

## Usage

| You say | What happens |
|---|---|
| "I have a new idea but I'm not sure what to build" | `grill-me` interviews you until the scope is clear. |
| "Add sign-in to my Convex app" | `convex-auth` wires passkeys or OAuth with the auth.config.ts. |
| "Make this page convert better" | `copywriting` rewrites the landing page or headline. |
| "Paste this screenshot and match the design" | `clearshot` reads hex values, spacing and a component inventory. |
| "Walk this flow end to end" | `playwright` drives the app in a real browser to prove it works. |
| "This worked before and now it's broken" | `checkpoint` gets you back to the last working commit. |
| "Should I write a test for this?" | `keep-it-working` decides how much proof the change needs. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/GrowthX-Club/build-sprint-skills/main/skills/art-direction/SKILL.md | head -12
```

After installing, restart Codex or Claude Code and confirm the skills load in a fresh session. The README's `What's inside` table lists the expected skills and their triggers.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| art-direction | Pass | Pass | Pass |
| grill-me | Pass | Pass | Pass |
| convex-auth | Pass | Pass | Pass |
| impeccable | Fail | Warn | Warn |
| copywriting | Pass | Pass | Pass |
| convex-expert | Pass | Pass | Pass |
| convex-agent | Pass | Pass | Pass |
| frontend-design | Pass | Pass | Pass |
| clearshot | Fail | Warn | Pass |
| playwright | Pass | Pass | Pass |
| agentation | Pass | Pass | Pass |
| keep-it-working | Pass | Pass | Pass |
| checkpoint | Pass | Pass | Pass |
| convex-dev-static-hosting | Pass | Pass | Pass |
| vercel-react-best-practices | Pass | Pass | Pass |

The sample covers 15 of 15 indexed listings. Two skills carry a Gen Agent Trust Hub Fail (impeccable and clearshot); impeccable also carries Socket and Snyk Warns and clearshot a Socket Warn. The other 13 skills pass all three scanners.

## Limitations

- Snapshot data, verified 2026-12-21: 2,463 combined installs across 15 indexed listings; 0 GitHub stars; no LICENSE file; last pushed 2026-09-25. Counts drift over time.
- The repo has no top-level LICENSE file; the vendored skills keep their own `UPSTREAM-LICENSE` files next to each skill, so each skill's terms come from its upstream.
- The install index lists `vercel-react-best-practices` at 4 installs, but it has no matching directory in the current tree and no README row, so treat it as a stale or externally-sourced listing.
- The publisher's five own skills (grill-me, art-direction, checkpoint, keep-it-working, playwright) are never overwritten by the sync script; re-running sync skips them by design.
- Two of the sampled skills carry a Gen Agent Trust Hub Fail; review the skills.sh security pages before relying on the bundle in production.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)
- [PinMe Skills - One-Command Frontend Deploy Setup](/hermes/skills/catalog/glitternetwork-pinme-setup)
- [KV0906 CC Skills - Design and Diagram Agent Suite Setup](/hermes/skills/catalog/kv0906-cc-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Re-run the same install command to refresh vendored copies in place after an upstream change; it overwrites and picks up anything new.
- If `convex-expert` does not kick in automatically, name it explicitly; the README calls that out for Convex work.
- Run `checkpoint` the moment a feature works end to end, before any risky change, so a break is one rollback away.
- Use `/agentation` once to set up pointing at things on your running app instead of describing them.
- Edit `skills.tsv` and run `scripts/sync-skills.sh` to add or update skills; it keeps upstream licenses next to each one and rewrites SOURCES.md.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
