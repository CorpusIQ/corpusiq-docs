---
title: "Outport - Port Orchestration Skill Setup"
description: "steveclarke/outport: 0.1K combined installs across 3 listings; port orchestration with deterministic ports, .test hostnames and .env wiring."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/steveclarke-outport-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "ports", "dev workflow", "self-hosted", "go"]
---

# Outport - Setup Guide

**Source:** [steveclarke/outport](https://www.skills.sh/steveclarke/outport) via skills.sh - 0.1K combined installs across 3 indexed listings; first seen Dec 28, 2026 (morning sweep)
**GitHub:** 24 stars, MIT license, `master` branch, last pushed 2026-12-21, a `skills/outport/SKILL.md` plus `.claude/skills/` helpers alongside the Go daemon, 249 files.
**Category:** Developer workflow and port orchestration (deterministic ports, .test hostnames, automatic .env wiring)
**Quality Tier:** 🟢 Green. 3 of 3 sampled skills, 3 scanners each: 9 Pass, 0 Warn, 0 Fail.

steveclarke/outport is port orchestration for multi-project development. It allocates deterministic, non-conflicting ports for all your projects, assigns `.test` hostnames with HTTPS, and writes everything to `.env`, so parallel projects and instances stop colliding. The repository is mostly a Go daemon plus three Agent Skills: the main outport skill, an update-docs skill, and a release skill. The project labels itself Alpha.

## Installation

Install the outport CLI, then the agent skill:

```bash
curl -fsSL https://outport.dev/install.sh | sh
npx skills add steveclarke/outport/skills
```

Or install the CLI with Homebrew:

```bash
brew install steveclarke/tap/outport
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| outport | 112 | Port orchestration: deterministic ports, .test hostnames with HTTPS and automatic .env wiring. |
| update-docs | 2 | Audits all documentation for staleness after code changes. |
| release | 2 | Releases a new version of outport and deploys docs after a release. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

Multi-project development breeds port conflicts, cookie collisions and hand-wired `.env` files. Outport gives every project and instance deterministic ports, so agents and developers never memorize numbers or collide across parallel clones. For builders, the skill teaches the agent how to configure ports, while the Go CLI and daemon handle allocation, DNS and HTTPS. The update-docs and release skills keep the repository itself disciplined, which matters for a tool an agent will actually run.

## Usage

| You say | What happens |
|---|---|
| "Set up ports for my project" | Loads outport and runs setup, init and up to allocate ports and write .env. |
| "Start my services" | Runs outport up, assigns deterministic ports and .test hostnames. |
| "Show me my project's ports" | Runs outport ports to list ports with live process info. |
| "Check docs for staleness" | Loads update-docs and audits README, CLAUDE.md and release docs. |
| "Release a new version" | Loads release and tags a release, then deploys docs. |
| "Share my service on mobile" | Runs outport share or qr to tunnel services or show QR codes. |

## Verification

Confirm two skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/steveclarke/outport/master/skills/outport/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/steveclarke/outport/master/.claude/skills/update-docs/SKILL.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| outport | Pass | Pass | Pass |
| update-docs | Pass | Pass | Pass |
| release | Pass | Pass | Pass |

The sample covers all 3 indexed listings, with 9 Pass, 0 Warn and 0 Fail.

## Limitations

- Snapshot data, verified 2026-12-28: 116 combined installs across 3 indexed listings; 24 GitHub stars; MIT; last pushed 2026-12-21. Counts drift over time.
- The project labels itself Alpha; treat it as early-stage infrastructure before relying on it in production.
- The repo uses the `master` branch, not `main`.
- The update-docs and release skills are repo-internal tooling rather than general-purpose skills.
- The outport skill has no frontmatter description; its role is inferred from the README.

## Related

- [Pro Workflow - Developer Workflow Suite Setup](/hermes/skills/catalog/pro-workflow-setup)
- [Devcontainer Template - SDLC Agent Skills Setup](/hermes/skills/catalog/wesleycamargo-devcontainer-template-setup)
- [Coolify Manager - Self-Hosted Deploy Troubleshooting Setup](/hermes/skills/catalog/ajmcclary-coolify-manager-setup)
- [Temps Skills - Self-Hosted Platform Suite Setup](/hermes/skills/catalog/gotempsh-temps-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run outport system start once to enable .test hostnames and local HTTPS.
- Check outport.yml into the repo so every machine gets the same ports.
- Use computed values for cross-service URLs instead of hand-wiring them.
- Pass --json to any command for machine-readable output.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
