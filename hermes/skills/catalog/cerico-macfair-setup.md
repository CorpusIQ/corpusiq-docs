---
title: "Macfair - Mac Setup and Claude Skills Suite"
description: "cerico/macfair: 0.8K combined installs across 44 listings; Ansible Mac setup plus Claude Code skills for design, review, docs and PRs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cerico-macfair-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "dotfiles", "ansible", "code review", "design"]
---

# Macfair - Setup Guide

**Source:** [cerico/macfair](https://www.skills.sh/cerico/macfair) via skills.sh - 0.8K combined installs across 44 indexed listings; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 0 stars, no LICENSE file, `main` branch, last pushed 2026-04-15, skills live at `files/claude/skills/<name>/SKILL.md` inside a 380-file Ansible dotfiles repo.
**Category:** System setup / dotfiles / dev workflow
**Quality Tier:** 🟡 Yellow. 20 of 44 sampled skills, 3 scanners each: 59 Pass, 1 Warn, 0 Fail.

Macfair is an Ansible-based replacement for dotfiles that sets up a Mac (and Debian targets) from scratch, and it doubles as a large bundle of Claude Code skills living at `files/claude/skills/`. The skills.sh index surfaces 44 of those skills as individual listings, spanning design, code review, docs, PRs, estimates, infographics, 3D and data visualization, plus many small workflow helpers.

This is one engineer's personal environment rather than a polished product. The README is a short TLDR of `make` targets for the Ansible roles; each skill's behavior is documented in its own SKILL.md, and a few skills carry their own reference trees and checklists.

## Installation

The README frames the repo as an Ansible setup tool:

```bash
make ansible
make thiscomputer
make setup
```

The README carries no `npx skills add` line; the skills.sh listing command is:

```bash
npx skills add cerico/macfair
```

The skills themselves sit under `files/claude/skills/<name>/SKILL.md`, so they can also be copied directly into an agent skills directory. The Ansible roles and system setup are documented under `docs/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| creative-design | 387 | Distinctive, memorable UI for landing pages, portfolios and marketing sites, not standard app components. |
| infographic | 42 | Generate infographics from text: extract key info, render SVG and export PNG. |
| visx | 39 | Build data visualizations with visx (React plus D3) for charts and interactive exploration. |
| threejs | 21 | Build 3D scenes, animations and interactive experiences with Three.js. |
| prototype | 15 | Create quick React prototypes that bundle to a single HTML file for demos and artifacts. |
| test-review | 14 | Review existing tests for completeness, quality issues and common mistakes. |
| scaffold-route | 14 | Scaffold a new Next.js route with tRPC router, Zod validation and file structure. |
| audit | 14 | Analyze npm audit results and separate actionable fixes from noise. |
| zod-extract | 13 | Find inline Zod schemas and move them to a validations/ directory. |
| review | 13 | Review code changes at configurable depth (levels 1 through 4). |
| refactor | 13 | Grade branch changes A through F and refactor until the quality score reaches 90+. |
| preflight | 13 | Pre-PR check for common issues before pushing. |
| infopage | 13 | Create clean single-file HTML pages for reference, comparisons or lists. |
| doctor | 13 | Check latest package versions from the daily doctor check. |
| ticket | 12 | Create tickets for the agent to work on later; interactive planning and creation. |
| skills | 12 | List available skills and what they do. |
| save | 12 | Save session context and exit, writing tmp/handoff.md for the next session. |
| next | 12 | Suggest what to do next based on current project state. |
| learn | 12 | Deep-dive the current project into a learning document, then generate an infographic. |
| hub | 12 | Manage the current directory as a hub: add, update progress, set next action, archive. |
| documents | 12 | Generate PDF and Word documents programmatically for invoices, reports and exports. |
| debug | 12 | Trace errors and unexpected behavior to root causes. |

The remaining 22 indexed listings range from 2 to 11 installs.

## Why This Matters for Hermes Agents

Macfair is a worked example of environment-as-code: one repo that provisions a whole machine and also ships the skills an agent uses on it. The review cluster is the most transferable part for Hermes: a depth-graded code reviewer, an A-through-F refactor loop with a quality floor, a pre-PR preflight, and three PR-comment fetchers (CodeRabbit, Greptile, and any reviewer).

The creative cluster (prototype, infographic, visx, threejs, creative-design) is a compact toolkit for producing artifacts, from a single-file React prototype to an SVG infographic to a 3D scene. The workflow helpers (save, next, hub, todo, estimate, triage) show how one engineer keeps session context and task state moving across sessions.

Because every skill is a plain SKILL.md under `files/claude/skills/`, the whole bundle is inspectable before install, which matters given the repo runs Ansible with sudo on real machines.

## Usage

| You say | What happens |
|---|---|
| "Set up this Mac from scratch" | The `make ansible` / `make thiscomputer` / `make setup` targets provision the machine. |
| "Review my PR" | review runs at the requested depth, or cr / prc fetch bot and reviewer comments. |
| "Create a quick React prototype" | prototype bundles an interactive prototype to a single HTML file. |
| "Generate an infographic from this text" | infographic extracts the key points, renders SVG and exports PNG. |
| "Scaffold a Next.js route" | scaffold-route creates the route with tRPC and Zod validation. |
| "Save my session context" | save writes tmp/handoff.md and exits for the next session to resume. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/cerico/macfair/main/files/claude/skills/review/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/cerico/macfair/main/files/claude/skills/creative-design/SKILL.md | head -12
```

After installing, confirm the skills directory is present: `ls files/claude/skills/` should list the skill folders shown in the table.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| creative-design | Pass | Pass | Pass |
| infographic | Pass | Pass | Pass |
| visx | Pass | Pass | Pass |
| threejs | Pass | Pass | Pass |
| prototype | Pass | Pass | Pass |
| test-review | Pass | Pass | Pass |
| scaffold-route | Pass | Pass | Pass |
| audit | Pass | Pass | Warn |
| zod-extract | Pass | Pass | Pass |
| review | Pass | Pass | Pass |
| refactor | Pass | Pass | Pass |
| preflight | Pass | Pass | Pass |
| infopage | Pass | Pass | Pass |
| doctor | Pass | Pass | Pass |
| ticket | Pass | Pass | Pass |
| skills | Pass | Pass | Pass |
| save | Pass | Pass | Pass |
| next | Pass | Pass | Pass |
| learn | Pass | Pass | Pass |
| hub | Pass | Pass | Pass |

The sample covers 20 of 44 indexed listings: 59 Pass, 1 Warn and 0 Fail. Every sampled skill passes the Gen Agent Trust Hub and Socket; audit carries the single Warn on Snyk. The repo is a personal Ansible environment, so review any role or script that runs with sudo before applying it.

## Limitations

- Snapshot data, verified 2026-12-19: 819 combined installs across 44 indexed listings; 0 GitHub stars; no LICENSE file; last pushed 2026-04-15. Counts drift over time.
- Zero stars and a personal repo: this is one engineer's environment, not a maintained product.
- The security sample covers only 20 of 44 listings; the other 24 have no scanner verdicts.
- The repo is Ansible-first; the skills are a side collection under `files/claude/skills/`.
- There is no LICENSE file in the repo.
- Several roles and scripts run with sudo as part of system setup; review them before applying on your own machine.

## Related

- [OpenCode Power Pack - Multi-Harness Skills Setup](/hermes/skills/catalog/opencode-power-pack-setup)
- [Secure Agent Playbook - OWASP AI Agent Security Setup](/hermes/skills/catalog/secure-agent-playbook-setup)
- [Adjfks Corner Skills - Xiaohongshu and Debug Skills Setup](/hermes/skills/catalog/adjfks-corner-skills-setup)
- [Better Web UI - Frontend Design Skills Setup Guide](/hermes/skills/catalog/aladicf-better-web-ui-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use review with a depth level (1 quick, 2 standard, 3 deep) to match how much scrutiny a change needs.
- For bot review comments, cr (CodeRabbit) and greptile pull comments from the current branch's PR.
- Run preflight before pushing to catch common issues early.
- Use prototype for one-off demos, not full apps; the skill itself points to Next.js for those.
- Grade and refactor with refactor to move a branch from an A-through-F grade to a 90+ score.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
