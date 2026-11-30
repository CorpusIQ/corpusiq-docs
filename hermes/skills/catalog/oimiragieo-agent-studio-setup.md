---
title: "Agent Studio - 96-Skill Agent Toolkit"
description: "oimiragieo/agent-studio: 10.5K combined installs. A 96-skill rules library with experts for Node, Python, Rust, Go, React, Next.js, Tauri and AWS."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/oimiragieo-agent-studio-setup/"
robots: "index,follow"
last_updated: "2026-11-30"
tags: ["hermes skill", "agent skill", "skill setup", "agent tooling", "code rules", "language experts"]
---

# Agent Studio - Setup Guide

**Source:** [oimiragieo/agent-studio](https://www.skills.sh/oimiragieo/agent-studio) via skills.sh - 10.5K combined installs across 96 indexed listings; first seen 2026-11-30 (Nov 30 morning sweep)

**GitHub:** 48 GitHub stars, no license, branch main, last pushed 2026-07-14; skills live under `.claude/skills/` (one SKILL.md per directory), with `diagram-generator` and `test-generator` also mirrored under `.cursor/skills/`.

**Category:** Agent Tooling - a large per-language and per-tool rules and skills library with experts for Node, Python, Rust, Go, React, Next.js, Tauri and AWS, plus workflow helpers.

**Quality Tier:** 🟠 Orange - one sampled listing (arxiv-mcp) fails Snyk while several others carry Warns across Gen Agent Trust Hub, Socket and Snyk.

Agent Studio by oimiragieo is a portable multi-agent ecosystem for Claude Code. The repository packages agents, skills, rules, hooks, schemas and validation tooling into a single repo that runs directly or can be dropped into another project. The skills.sh index surfaces 96 indexed listings totalling 10.5K combined installs.

The suite reads as a per-language and per-tool rules library. It carries dedicated experts for Node, Python, Rust, Go, React, Next.js, Svelte, Tauri and more, alongside cross-cutting workflow helpers such as code search, test generation, context compression, diagram generation and Slack notifications.

## Installation

Runtime is Node >= 22.5.0 with pnpm. Initialize the entire ecosystem (installs dependencies, compiles registries and indexes code):

```bash
pnpm run setup
```

Search works immediately after indexing:

```bash
pnpm search:code "authentication logic"   # hybrid text + semantic search
pnpm search:compress "how routing works"  # search + compress + dedup pipeline
```

Optional API keys for AI-powered skills are configured by copying the example env file:

```bash
cp .env.example .env
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pyqt6-ui-development-rules | 1,187 | PyQt6 desktop GUI rules for signal/slot architecture, QSS theming, QThread concurrency and layout management. |
| filesystem | 732 | File system operations guidance for reading, writing, searching and managing files. |
| chrome-browser | 390 | Browser automation via Chrome DevTools MCP and the Claude-in-Chrome extension. |
| slack-notifications | 289 | Slack messaging, channels and notifications for team communication and incident alerts. |
| context-compressor | 276 | Compresses large context before reasoning to cut token usage while preserving evidence. |
| nodejs-expert | 197 | Node.js backend expert covering Express, NestJS and async patterns. |
| dry-principle | 165 | Enforces the DRY principle to avoid code duplication and improve maintainability. |
| nextjs-expert | 160 | Next.js expert covering App Router, Server Components and API routes. |
| text-to-sql | 159 | Converts natural language queries to SQL for database queries, analysis and reporting. |
| diagram-generator | 146 | Generates architecture, database and system diagrams in Mermaid syntax. |
| docker-compose | 145 | Docker Compose orchestration for multi-container applications, services, networks and volumes. |
| frontend-expert | 138 | Frontend expert covering UI/UX patterns, responsive design and accessibility. |
| code-analyzer | 138 | Static code analysis and complexity metrics. |
| test-generator | 122 | Generates unit, integration and E2E tests from specs, components and API endpoints. |
| project-analyzer | 118 | Brownfield codebase analysis with weighted keyword scoring and design pattern recognition. |
| python-backend-expert | 117 | Python backend expert covering Django, FastAPI, Flask, SQLAlchemy and async patterns. |

The remaining 80 indexed listings range from 43 to 110 installs.

## Why This Matters for Hermes Agents

Agent Studio is a useful reference for how a single repository can organize a large, coherent skills library. The per-language experts encode framework-specific conventions an agent can surface on demand, which matters for multi-language codebases where a general assistant underperforms. The workflow helpers address real agent costs directly: context-compressor trims token spend before reasoning, and the code search skills pair text and semantic ranking for concept-level lookups. Builders wiring their own skill directories can borrow the naming and scoping pattern here without adopting the whole repo. The security sample also shows why review matters, since one of the most-installed skills fails Snyk.

## Usage

| You say | What happens |
|---|---|
| "Set up a Docker Compose stack for this service" | docker-compose guides multi-container orchestration for services, networks and volumes. |
| "Compress this huge file before you reason about it" | context-compressor reduces context while preserving evidence, cutting token usage. |
| "Turn this plain-English question into a SQL query" | text-to-sql converts the request into SQL for database analysis and reporting. |
| "Generate tests for this component" | test-generator produces unit, integration or E2E tests following project conventions. |
| "Analyze this brownfield codebase" | project-analyzer scores keywords and recognizes design patterns to build a project profile. |
| "Send a Slack alert when the build fails" | slack-notifications posts messages, channels and workflow alerts to Slack. |
| "Draw an architecture diagram" | diagram-generator renders architecture, database and system diagrams in Mermaid. |

## Verification

Confirm the skills are present in the agent's skills directory, then review a SKILL.md before trusting it. Fetch one raw from the repo (branch main):

```bash
curl -sL https://raw.githubusercontent.com/oimiragieo/agent-studio/main/.claude/skills/pyqt6-ui-development-rules/SKILL.md
```

Each skill lives at `.claude/skills/<name>/SKILL.md`; swap the path segment to review a different listing before wiring it in.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pyqt6-ui-development-rules | Pass | Pass | Pass |
| filesystem | Pass | Pass | Pass |
| chrome-browser | Pass | Pass | Warn |
| slack-notifications | Warn | Pass | Warn |
| context-compressor | Pass | Warn | Pass |
| nodejs-expert | Pass | Pass | Pass |
| dry-principle | Pass | Pass | Pass |
| nextjs-expert | Pass | Pass | Pass |
| text-to-sql | Pass | Pass | Pass |
| diagram-generator | Warn | Pass | Pass |
| docker-compose | Warn | Pass | Pass |
| frontend-expert | Pass | Pass | Pass |
| code-analyzer | Warn | Pass | Pass |
| test-generator | Pass | Pass | Pass |
| project-analyzer | Pass | Pass | Pass |
| python-backend-expert | Pass | Pass | Pass |
| arxiv-mcp | Pass | Pass | Fail |
| android-expert | Pass | Pass | Pass |
| accessibility | Pass | Pass | Pass |
| interactive-requirements-gathering | Pass | Pass | Pass |

Across the 20 sampled listings (60 cells): 52 Pass, 7 Warn and 1 Fail. The single Fail is arxiv-mcp on Snyk; the Warns sit across chrome-browser, slack-notifications, context-compressor, diagram-generator, docker-compose and code-analyzer.

## Limitations

- Snapshot data, verified 2026-11-30: 10,456 combined installs across 96 indexed listings; 48 GitHub stars; no license; last pushed 2026-07-14. Counts drift over time.
- No license file means reuse terms are unspecified; treat the repository as source-available until one appears.
- The skills.sh index (96 listings) is smaller than the repository's own footprint (476 SKILL.md definitions), so install counts cover only a subset of what the repo ships.
- Installs are concentrated: pyqt6-ui-development-rules leads at 1,187, while the remaining 80 indexed listings sit between 43 and 110 installs.
- The security sample is 20 of 96 listings, not a full audit; one sampled skill fails Snyk.

## Related

- [Agent Toolkit - 44 Skills for Coding Agents Setup](/hermes/skills/catalog/agent-toolkit-setup)
- [agent-sessions - macOS Agent Session Browser Setup](/hermes/skills/catalog/agent-sessions-setup)
- [Agent Context - Shared Skills for Repository Work](/hermes/skills/catalog/agent-context-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `pnpm run setup` once before searching so the semantic index builds; plain text search works even before the full index exists.
- Review a SKILL.md raw before wiring it in; the 20 sampled verdicts are a subset, not a full audit of all 96 listings.
- Use `search:compress` for topics that span many files; it returns a compressed, deduped summary instead of raw hits.
- Start with pyqt6-ui-development-rules if you want a reference for how a well-structured skill reads; it is the most-installed listing.
- Treat the repository as source-available rather than permissively licensed until a license file is added.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
