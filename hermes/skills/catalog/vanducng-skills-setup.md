---
title: "vd Skills - Agentic Coding Skill Catalog Setup"
description: "vanducng/skills: 0.5K combined installs across 96 listings; a daily-driver, agent-agnostic catalog of agentic coding skills managed with the vd CLI."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/vanducng-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "agentic coding", "vd cli", "claude code"]
---

# vd Skills - Setup Guide

**Source:** [vanducng/skills](https://www.skills.sh/vanducng/skills) via skills.sh - 0.5K combined installs across 96 indexed listings; first seen Dec 27, 2026 (evening sweep)
**GitHub:** 8 stars, MIT license, `main` branch, last pushed 2026-12-27, one skill per folder under `skills/<name>/SKILL.md`, 2,656 files.
**Category:** Agentic coding workflow (planning, implementation, design, diagramming, browser automation, data and workspace tooling)
**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 43 Pass, 9 Warn, 8 Fail.

vanducng/skills is a daily-driver collection of skills for agentic coding, built to be portable across agents and installed with the vd CLI. It works with Claude Code, Codex and Pi. The catalog spans planning (interview, brainstorm, plan, cook, ship), design (opendesign, marketing-design, uiuxdesign, diagram-design), browser automation, and data and workspace tooling.

Each skill is a self-contained directory under `skills/<name>/` with a SKILL.md. The README documents a shared build pipeline (interview to brainstorm to plan to cook to ship) plus a contributing workflow with automated releases via Release Please.

## Installation

skills.sh lists the catalog as `npx skills add vanducng/skills`, but the README carries no npx line; it installs through the Claude Code plugin marketplace and the vd CLI.

Claude Code plugin:

```text
/plugin marketplace add vanducng/skills
/plugin install vd@vd-skills
```

vd CLI:

```bash
brew install vanducng/tap/vd
go install github.com/vanducng/vd-cli/v2/cmd/vd@latest
vd install codex
vd install pi
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| marketing-design | 95 | Generate brand assets via AI: logos, brand identity, banners, icons, social photos and poster prompts. |
| fastreact | 24 | Scaffold a full-stack app: FastAPI backend and React frontend wired with Docker Compose, auth and S3 uploads. |
| graphify | 8 | Turn code, docs or papers into a persistent knowledge graph with query, path and explain tools. |
| opendesign | 7 | Generate polished single-file HTML design artifacts from the open-design catalog and brand design systems. |
| show-off | 6 | Create self-contained HTML showcase pages and section screenshots for demos and launch posts. |
| cnpg | 6 | Create and operate CloudNativePG Postgres on Kubernetes: manifests, barman WAL archiving, pgvector, PITR and clones. |

The remaining 90 indexed listings range from 3 to 5 installs.

## Why This Matters for Hermes Agents

The daily-driver value here is the pipeline, not any single skill. interview, brainstorm, plan, cook and ship chain into a build loop a Hermes agent can follow, with review gates between phases, so work proceeds in verified steps instead of one big risky jump. The catalog is agent-agnostic, which matters for a Hermes agent that may need the same skill to behave the same way across Claude Code, Codex and Pi.

The design skills cover the most expensive mistakes to make twice: opendesign and marketing-design produce mockups and brand assets before code, and uiuxdesign scores and refactors visual quality. diagram-design and show-off turn architecture and demos into self-contained HTML artifacts.

The long tail is real: 90 of the 96 indexed listings sit at 3 to 5 installs, so most skills are niche but still maintained under one build pipeline and one validation script.

## Usage

| You say | What happens |
|---|---|
| "Design a marketing page for my product" | Loads opendesign and renders a polished single-file HTML page. |
| "Spin up a FastAPI and React app" | Loads fastreact and scaffolds backend, frontend and Docker Compose. |
| "Walk me through what we are building before any code" | Loads interview and asks one question at a time until intent is explicit. |
| "Make a logo and brand identity" | Loads marketing-design and generates raster logo and CIP assets. |
| "De-AI this draft" | Loads unslop and strips AI tells from the prose. |
| "Measure my page's Core Web Vitals" | Loads web-perf and records a performance trace against running Chrome. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/vanducng/skills/main/skills/marketing-design/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| marketing-design | Pass | Pass | Pass |
| fastreact | Pass | Pass | Pass |
| graphify | Fail | Warn | Warn |
| opendesign | Warn | Pass | Fail |
| show-off | Pass | Pass | Fail |
| cnpg | Pass | Pass | Pass |
| web-perf | Pass | Pass | Warn |
| unslop | Pass | Pass | Pass |
| uiuxdesign | Pass | Pass | Warn |
| kaneo | Pass | Pass | Fail |
| interview | Pass | Pass | Warn |
| golang | Pass | Pass | Pass |
| file-browser | Pass | Warn | Fail |
| diagram-design | Pass | Pass | Warn |
| delegating-to-otto | Pass | Pass | Pass |
| dag-factory | Pass | Pass | Pass |
| copywriting | Pass | Pass | Fail |
| cook | Pass | Pass | Warn |
| computer-clean | Pass | Pass | Fail |
| browser-trace | Pass | Pass | Fail |

The sample covers 20 of 96 indexed listings, with 43 Pass, 9 Warn and 8 Fail across the three scanners. The Fail cells land on Gen Agent Trust Hub for graphify and on Snyk for opendesign, show-off, kaneo, file-browser, copywriting, computer-clean and browser-trace. The other 76 listings were not sampled.

## Limitations

- Snapshot data, verified 2026-12-27: 495 combined installs across 96 indexed listings; 8 GitHub stars; MIT; last pushed 2026-12-27. Counts drift over time.
- Only 20 of the 96 indexed listings carry a sampled security verdict; the other 76 are unreviewed here.
- The long tail is real: 90 of the 96 listings sit at 3 to 5 installs.
- Install runs through the vd CLI or the Claude Code plugin marketplace; the README carries no npx skills add line.
- Do not mix a marketplace plugin copy and a `--dev` symlink of the same skill; they shadow each other unpredictably.

## Related

- [Arco Design Skill - React and Vue Component Reference Setup](/hermes/skills/catalog/arco-design-arco-design-skill-setup)
- [Sascha Skills - React, Design and Quality Checklists Setup](/hermes/skills/catalog/saschb2b-skills-setup)
- [Starwind UI Skills - Astro and React Component Setup](/hermes/skills/catalog/starwind-ui-skills-setup)
- [Graphify - Codebase Knowledge Graph Setup](/hermes/skills/catalog/graphify-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Do not mix a marketplace plugin copy and a `--dev` symlink of the same skill.
- Use `vd install codex --scope repo` to scope skills to a single repository.
- Run `bash scripts/check-install-conflicts.sh` to diagnose duplicate installs.
- Ask for the outcome, not the skill name; the agent picks the skill from its description.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
