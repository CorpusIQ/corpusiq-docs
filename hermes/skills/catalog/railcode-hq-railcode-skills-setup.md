---
title: "Railcode Skills - Apps, Managed Agents and Org Setup"
description: "railcode-hq/railcode-skills: 1.6K combined installs across 4 listings; Railcode skills for apps, managed agents, org admin and migration."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/railcode-hq-railcode-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "railcode", "deployment", "managed agents"]
---

# Railcode Skills - Setup Guide

**Source:** [railcode-hq/railcode-skills](https://www.skills.sh/railcode-hq/railcode-skills) via skills.sh - 1.6K combined installs across 4 indexed listings; first seen Dec 15, 2026 (morning sweep)
**GitHub:** 1 star, no LICENSE file, `main` branch, last pushed 2026-10-28, four skill directories at the repo root, each with an `agents/openai.yaml` and a `references/` folder.
**Category:** Deployment platform / managed agents
**Quality Tier:** 🟡 Yellow. 4 of 4 sampled skills, 3 scanners each: 10 Pass, 2 Warn, 0 Fail.

`railcode-hq/railcode-skills` packages the Railcode platform's agent skills so they can be installed and versioned on their own, outside the main railcode repo. The four skills span the platform lifecycle: create-railcode-app for building and deploying apps, create-railcode-agent for managed agents, manage-railcode-org for organization administration, and migrate-to-railcode for moving existing projects onto Railcode.

The suite ships through the open skills CLI ecosystem, so the same skills work across Claude Code, Codex, Cursor and other agents. Worked examples live in a separate repo, Railcode-HQ/railcode-examples.

## Installation

Install or update all four skills:

```bash
npx skills add Railcode-HQ/railcode-skills
```

Or install a single skill by name:

```bash
npx skills add Railcode-HQ/railcode-skills --skill create-railcode-app
```

Update it later:

```bash
npx skills update create-railcode-app
```

The repo also ships `onboard.sh`, which runs the full step-by-step onboarding (install the CLI, install the skill, sign in, scaffold a hello-world app, and deploy it). Run `./onboard.sh` for the full flow (login opens your browser) or `./onboard.sh --help` for options such as `--app`, `--dir`, `--api-url`, `--agent`, `--skip-*` and `--no-deploy`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| create-railcode-app | 496 | Build, modify, debug, test and deploy Railcode apps end-to-end: scaffold with the CLI, write the backend worker with @railcode/sdk, test with railcode dev, migrate a legacy v1 app, and deploy. |
| manage-railcode-org | 468 | Administer a Railcode organization through the CLI: app access and ownership, members and roles, granular grants, saved-query publishing, data connections, connectors, analytics and org logs. |
| create-railcode-agent | 463 | Build, test, publish, invoke, schedule and update organization or personal managed agents, including manifests, cron schedules, Slack invocation and single-owner connectors. |
| migrate-to-railcode | 163 | Move an existing project from another host (Vercel, Node server, Docker) onto Railcode: inventory dependencies, map them to primitives, rebuild what has no direct equivalent, port, test and deploy. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

Railcode encodes a lot of platform-specific knowledge in four skills. Instead of an agent guessing how to scaffold an app, author a managed-agent manifest, or map a Vercel deployment to Railcode primitives, it can invoke the skill that already holds those steps.

The migration skill is the standout: it covers inventory-to-primitive mapping, the pieces with no direct equivalent, keeping an existing database, and reporting what Railcode cannot host yet. That is judgment-heavy work a general agent gets wrong, and it is exactly what a Hermes agent should delegate to a vetted skill.

The deliberate split between app authoring, agent authoring and org administration matters too. Each SKILL.md spells out its do-not-use boundaries, so an agent routes to the correct skill rather than blurring three different jobs.

## Usage

| You say | What happens |
|---|---|
| "Create a new Railcode app from my idea" | create-railcode-app scaffolds with the CLI, writes the backend worker and deploys. |
| "Build a managed agent that posts a daily report" | create-railcode-agent builds the manifest, schedules it and wires a Slack or Gmail connector. |
| "Migrate my Next.js app from Vercel to Railcode" | migrate-to-railcode inventories dependencies, maps them to primitives, ports, tests and deploys. |
| "Who has access to this app?" | manage-railcode-org reports app access, ownership, members and roles through the CLI. |
| "Update my managed agent's cron schedule" | create-railcode-agent edits the manifest and updates the schedule. |
| "Publish this saved query for my team" | manage-railcode-org publishes the saved query and manages granular grants. |

## Verification

Probe the skills before installing. The SKILL.md files and README return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/railcode-hq/railcode-skills/main/create-railcode-app/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/railcode-hq/railcode-skills/main/migrate-to-railcode/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/railcode-hq/railcode-skills/main/README.md | head -20
```

Skills live at the repo root as `create-railcode-app/`, `create-railcode-agent/`, `manage-railcode-org/` and `migrate-to-railcode/`, each with a `SKILL.md`, an `agents/openai.yaml` and a `references/` folder.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| create-railcode-app | Pass | Warn | Pass |
| manage-railcode-org | Pass | Pass | Pass |
| create-railcode-agent | Pass | Pass | Warn |
| migrate-to-railcode | Pass | Pass | Pass |

The sample covers 4 of 4 indexed listings.

## Limitations

- Snapshot data, verified 2026-12-15: 1,590 combined installs across 4 indexed listings; 1 GitHub star; no LICENSE file; last pushed 2026-10-28. Counts drift over time.
- The repo has no LICENSE file, so licensing is unclear rather than standard permissive.
- One GitHub star and a small install base: the suite is young and unproven at scale.
- The four skills assume the Railcode platform and its CLI; they are not useful outside it.
- Worked examples live in a separate repo (Railcode-HQ/railcode-examples), not in this one.

## Related

- [Vercel Agent Skills - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/vercel-agent-skills-setup)
- [Herdr Skills - Terminal Workspace Orchestration Setup](/hermes/skills/catalog/herdr-skills-setup)
- [Hostinger MCP - Web Hosting and VPS Operations Setup](/hermes/skills/catalog/hostinger-mcp-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install all four at once with `npx skills add Railcode-HQ/railcode-skills`, or pull a single skill with `--skill <name>`.
- Use `./onboard.sh` for a first-run end-to-end flow; it is idempotent and skips already-done work.
- Read each SKILL.md's do-not-use boundaries before routing: app, agent and org work are deliberately separate.
- For migrations, run `railcode dev` to test before deploying beside the original.
- Reference Railcode-HQ/railcode-examples for copyable apps v2 templates (a static frontend plus a server/index.ts worker).

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
