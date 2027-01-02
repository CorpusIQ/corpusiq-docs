---
title: "OrcaQ Skills - Database Editor Expert Skills Setup"
description: "cin12211/orca-q: 1.8K combined installs across 41 listings; expert agent skills for databases, frontend, testing and DevOps."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cin12211-orca-q-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "database", "frontend", "testing", "devops"]
---

# OrcaQ Skills - Setup Guide

**Source:** [cin12211/orca-q](https://www.skills.sh/cin12211/orca-q) via skills.sh - 1.8K combined installs across 41 indexed listings; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 241 stars, MIT license, `main` branch, last pushed 2026-12-22, skills under `.claude/skills/<name>/SKILL.md`, 3,111 files.
**Category:** Database editor and development expert skills (databases, frontend, testing, DevOps)
**Quality Tier:** 🟠 Orange. 20 of 41 sampled skills, 3 scanners each: 53 Pass, 4 Warn, 3 Fail.

OrcaQ is an open-source, next-generation database editor (desktop and web) for PostgreSQL, MySQL, MariaDB, Oracle, SQL Server, CockroachDB, SQLite, DuckDB, Redis, MongoDB, RabbitMQ and Kafka, with a built-in AI agent and MCP server. The skills.sh index for cin12211/orca-q carries 41 agent skill listings, dominated by a set of "-expert" skills covering databases, frontend, testing and DevOps.

The "-expert" skills were integrated into the OrcaQ collection from another source and no longer ship as directories in the current repository tree, though skills.sh still indexes them. The current tree ships only six skills under `.claude/skills/` (primary-sidebar, settings-flow, shadcn-vue, testing-orcaq, vue-best-practices, vueuse-functions). The indexed skills install through the skills.sh listing; the app itself installs separately.

## Installation

The README is product-level (it documents installing the OrcaQ app, not the skills), so the install command below is the skills.sh listing command:

```bash
npx skills add cin12211/orca-q
```

To install a single skill, pass its name:

```bash
npx skills add cin12211/orca-q --skill mongodb-expert
```

Run the OrcaQ app itself with `npx orcaq` (requires Node.js 18+), via Docker (`docker run -d -p 9432:9432 cinny09/orcaq:latest`), or the desktop build from GitHub Releases.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| github-actions-expert | 147 | GitHub Actions CI/CD pipelines, workflow automation, custom actions and security best practices. |
| mongodb-expert | 143 | MongoDB document modeling, aggregation pipelines, sharding, replica sets and indexing. |
| css-styling-expert | 141 | CSS architecture, responsive design, CSS-in-JS, performance and accessibility. |
| jest-testing-expert | 116 | Jest testing: mocking, snapshot tests, async patterns and TypeScript integration. |
| testing-expert | 108 | Test structure, mocking, async testing and coverage analysis across frameworks. |
| documentation-expert | 82 | Documentation structure, cohesion, flow and information architecture. |
| research-expert | 79 | Parallel information gathering for focused research tasks with structured output. |
| refactoring-expert | 78 | Systematic refactoring, code smell detection and structural optimization. |
| devops-expert | 67 | CI/CD, containerization, orchestration, infrastructure as code and monitoring. |
| refactor | 64 | Surgical refactoring that improves maintainability without changing behavior. |
| playwright-expert | 58 | Playwright E2E testing: cross-browser, visual regression and CI integration. |
| nodejs-expert | 58 | Node.js runtime, async patterns, module systems, performance and filesystem. |
| ui-ux-pro-max | 56 | UI/UX design intelligence: 50 styles, 21 palettes, 50 font pairings, 9 stacks. |
| accessibility-expert | 53 | WCAG 2.1/2.2, WAI-ARIA, screen readers and keyboard navigation. |
| nextjs-expert | 51 | Next.js App Router, Server Components, data fetching and performance. |
| database-expert | 51 | Database performance, schema design, query analysis and ORM integration. |

The remaining 25 indexed listings range from 1 to 50 installs.

## Why This Matters for Hermes Agents

The "-expert" skills are the useful kind of shallow-but-broad: each one packs the conventions, pitfalls and patterns for one technology into a small, load-on-demand reference. For a Hermes agent, that means a database or frontend question routes to a skill with concrete guidance instead of a general model answer.

The database skills (mongodb-expert, database-expert, postgres-expert) line up directly with OrcaQ's own connection surface, so an agent can pair skill knowledge with a running OrcaQ instance through the MCP server.

The index-vs-tree drift is worth knowing before relying on the suite: most of these skills are indexed on skills.sh but no longer ship as directories in the repository, so they install from the skills.sh listing rather than a fetch of the current tree.

## Usage

| You say | What happens |
|---|---|
| "Set up a GitHub Actions pipeline" | Loads github-actions-expert and drafts the workflow with security and caching patterns. |
| "Model this data in MongoDB" | Loads mongodb-expert and recommends document modeling and indexes. |
| "Write an E2E test in Playwright" | Loads playwright-expert and builds a cross-browser test with CI wiring. |
| "Make this UI look better" | Loads ui-ux-pro-max and applies style, palette and font-pairing guidance. |
| "Is this page accessible?" | Loads accessibility-expert and checks WCAG and ARIA compliance. |
| "Refactor this messy function" | Loads refactoring-expert or refactor and applies code-smell fixes. |

## Verification

Confirm a skill file that is present in the current tree on the `main` branch (most indexed "-expert" skills are absent from it):

```bash
curl -fsSL https://raw.githubusercontent.com/cin12211/orca-q/main/.claude/skills/settings-flow/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory. Because the "-expert" skills are not in the current tree, review their descriptions on the skills.sh source page before relying on them.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| github-actions-expert | Pass | Pass | Pass |
| mongodb-expert | Pass | Pass | Pass |
| css-styling-expert | Pass | Pass | Pass |
| jest-testing-expert | Fail | Pass | Pass |
| testing-expert | Pass | Pass | Pass |
| documentation-expert | Fail | Pass | Pass |
| research-expert | Fail | Pass | Warn |
| refactoring-expert | Pass | Pass | Pass |
| devops-expert | Pass | Warn | Warn |
| refactor | Pass | Pass | Pass |
| playwright-expert | Pass | Pass | Pass |
| nodejs-expert | Pass | Pass | Pass |
| ui-ux-pro-max | Warn | Pass | Pass |
| accessibility-expert | Pass | Pass | Pass |
| nextjs-expert | Pass | Pass | Pass |
| database-expert | Pass | Pass | Pass |
| git-expert | Pass | Pass | Pass |
| code-review | Pass | Pass | Pass |
| postgres-expert | Pass | Pass | Pass |
| vite-expert | Pass | Pass | Pass |

The sample covers 20 of 41 indexed listings, with 53 Pass, 4 Warn and 3 Fail across the three scanners. The three Fail cells sit in jest-testing-expert, documentation-expert and research-expert (Gen Agent Trust Hub). The other 21 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2027-01-02: 1,848 combined installs across 41 indexed listings; 241 GitHub stars; MIT; last pushed 2026-12-22. Counts drift over time.
- Most of the indexed "-expert" skills have no counterpart directory in the current repository tree; the current tree ships only six skills under `.claude/skills/`.
- Only 20 of the 41 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The README documents the OrcaQ app, not the skills, so skill install commands come from the skills.sh listing rather than the README.
- The README describes most non-PostgreSQL connections as beta, so database skills for those systems may outpace the app's own support.

## Related

- [Turso Skills - SQLite-Compatible Database Engineering](/hermes/skills/catalog/turso-setup)
- [Neon Postgres Skills - Database Design and Performance](/hermes/skills/catalog/neon-postgres-skills-setup)
- [DuckDB Skills - Local Analytics for Agents](/hermes/skills/catalog/duckdb-skills-setup)
- [CockroachDB Agent Skills - Operational Database Setup](/hermes/skills/catalog/cockroachdb-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the skills a task touches (`--skill mongodb-expert`) to keep the skill list short.
- Pair database-expert with a running OrcaQ MCP server so guidance and data access come from one place.
- Treat the index-vs-tree drift as a signal: verify a skill's current source on skills.sh before relying on it in production.
- Keep accessibility-expert and ui-ux-pro-max loaded for frontend review tasks.
- Use research-expert for bounded parallel lookups with a clear output shape.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
