---
title: "NestJS Agent Skills - Nest Framework Agent Setup"
description: "nestjs/agent-skills: 3.4K combined installs across 6 listings; build and extend NestJS backends with current APIs, packages and testing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/nestjs-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "nestjs", "node.js", "backend"]
---

# NestJS Agent Skills - Setup Guide

**Source:** [nestjs/agent-skills](https://www.skills.sh/nestjs/agent-skills) via skills.sh - 3.4K combined installs across 6 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 190 stars, MIT license, `master` branch, last pushed 2026-12-09, six skills at `plugins/nestjs/skills/<name>/SKILL.md` each with a `references/` folder (34 files).
**Category:** Backend framework / Node.js agent skills
**Quality Tier:** 🟠 Orange. 6 of 6 sampled skills, 3 scanners each: 14 Pass, 1 Warn, 3 Fail.

These are the official Agent Skills from the NestJS team for building and extending NestJS applications with coding agents. They give an agent what its training data lacks: the current APIs (often newer than the model), Nest's first-party packages, and the mistakes that still pass tests, such as a sign-in that leaks which emails exist, or a rate limiter that never sees the user.

Six skills split the framework into task-sized chunks: the core nestjs skill for starting and extending projects, nestjs-feature for endpoints, nestjs-auth for authentication and authorization, nestjs-data for persistence, nestjs-testing for tests, and nestjs-production for deployment readiness. Every recipe was run on the released packages, and the skills work with any agent that reads the Agent Skills format.

## Installation

Install for one project (committed with the code) or for your user account with the npm installer:

```bash
npx @nestjs/skills add
```

By default this copies every skill into `.agents/skills/` (read by Codex, Cursor and Devin). Choose the target with `--agent` (claude, cursor, all, or agents), install only some skills by name, and add `--global` for `~/.agents/skills/`:

```bash
npx @nestjs/skills add --agent claude
npx @nestjs/skills add nestjs nestjs-auth
```

The skills.sh listing command is:

```bash
npx skills add nestjs/agent-skills
```

For Claude Code as a plugin, add this repository's marketplace and install the plugin:

```bash
claude plugin marketplace add nestjs/agent-skills
claude plugin install nestjs@nestjs
```

For Gemini CLI, install the skills as an extension:

```bash
gemini extensions install https://github.com/nestjs/agent-skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| nestjs-testing | 606 | Unit, service and end-to-end tests with @nestjs/testing, Supertest and test databases. |
| nestjs | 604 | Start a NestJS project non-interactively, learn the layout and module system, and avoid common agent mistakes. |
| nestjs-feature | 583 | Add or change HTTP endpoints: modules, controllers, services, validation, status codes and Server-Sent Events. |
| nestjs-production | 562 | Production setup: config and env validation, logs, observability, health checks, rate limiting and OpenAPI. |
| nestjs-data | 533 | Databases with @nestjs/drizzle and @nestjs/typeorm: registration, schemas, migrations and transactions. |
| nestjs-auth | 532 | Sign-in, sessions, bearer tokens, API keys and permissions with the first-party auth packages. |

No indexed listings fall below the threshold; all 6 appear above.

## Why This Matters for Hermes Agents

NestJS is a framework where the current APIs outrun model training data, and where the differences between a working app and a broken one often do not show up in tests. The nestjs-production skill alone catalogs failures a green test suite will not catch, from request IDs and error bodies to rate limiters that never see the user.

The skills are scoped by task, not by package, so an agent loads only what it needs: persistence work pulls nestjs-data, an endpoint change pulls nestjs-feature. Each skill pairs a short SKILL.md of rules with a references folder of longer recipes, all run against the released package versions.

For a team standardizing on NestJS, the installer is built for consistency: `--agent all` writes to both `.agents/skills/` and `.claude/skills/`, and the installed folders are pinned with a marker so the installer only replaces or removes what it created.

## Usage

| You say | What happens |
|---|---|
| "Start a new NestJS project" | Loads nestjs and scaffolds the project non-interactively with the Nest CLI. |
| "Add a POST /orders endpoint with Zod validation" | Loads nestjs-feature and writes the module, controller, service and validation. |
| "Add sign-in with bearer tokens to this app" | Loads nestjs-auth and wires the authentication and authorization packages. |
| "Wire up the database and a users table" | Loads nestjs-data and registers the database with Drizzle or TypeORM. |
| "Write end-to-end tests for this endpoint" | Loads nestjs-testing and sets up Supertest against the real app. |
| "Prepare this service for production" | Loads nestjs-production and adds config validation, logs, health checks and OpenAPI. |

## Verification

Confirm the core skill exists on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/nestjs/agent-skills/master/plugins/nestjs/skills/nestjs/SKILL.md | head -8
```

After installing, list what is in the package and confirm the folders landed where your agent reads them:

```bash
npx @nestjs/skills list
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| nestjs-testing | Pass | Pass | Pass |
| nestjs | Pass | Pass | Fail |
| nestjs-feature | Pass | Pass | Pass |
| nestjs-production | Pass | Pass | Fail |
| nestjs-data | Pass | Pass | Warn |
| nestjs-auth | Pass | Pass | Fail |

The sample covers 6 of 6 indexed listings. Every skill passes the Gen Agent Trust Hub and Socket scanners; on Snyk, three carry a Fail (nestjs, nestjs-production, nestjs-auth), one a Warn (nestjs-data) and two a Pass. The Snyk Fails are worth a closer look at the auth and production references before deploying anything to production.

## Limitations

- Snapshot data, verified 2026-12-20: 3,420 combined installs across 6 indexed listings; 190 GitHub stars; MIT license; last pushed 2026-12-09. Counts drift over time.
- Written for NestJS 12 (`@nestjs/core` 12.x) on Node.js 20 or later; older projects should check the compatibility section before relying on the recipes.
- The repo's default branch is `master`, not `main`, so raw-file URLs and clones must use `master`.
- The skills tell the agent to check the installed version and the docs before relying on what it remembers; they are guidance, not a substitute for the framework documentation.
- Skills are loaded by description match, so there is nothing to invoke by hand; an agent picks the right one only if its task wording matches the skill descriptions.

## Related

- [Alan Skills - Plan, Test and Review PRs](/hermes/skills/catalog/alan-skills-setup)
- [NestJS Skills - Seven Agent Skills for NestJS Setup](/hermes/skills/catalog/amirtaherkhani-nestjs-skills-setup)
- [TestMu AI Skills - Test Automation Agent Suite Setup](/hermes/skills/catalog/lambdatest-skills-setup)
- [Loom Agent Orchestrator - Rust Swarm of Claude Code Agents](/hermes/skills/catalog/loom-agent-orchestrator-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install with `--agent all` when a team uses both Codex and Claude Code so every editor reads the same skills.
- Pin the version for a team with `npm i -D @nestjs/skills` so every machine installs the same release.
- Use `--global` only for personal defaults; project installs are committed with the code so the whole team gets them.
- The installer only replaces or removes folders it created itself (it leaves a marker in each); use `--force` to overwrite a same-named folder it did not install.
- Keep the skill folders whole: SKILL.md links to its `references/` by relative path.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
