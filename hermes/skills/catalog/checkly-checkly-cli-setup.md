---
title: "Checkly CLI Skills - Monitoring as Code Setup"
description: "checkly/checkly-cli: 0.4K combined installs across 2 listings; a monitoring-as-code skill for the Checkly CLI, checks and Playwright suites."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/checkly-checkly-cli-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "monitoring", "synthetic monitoring", "playwright"]
---

# Checkly CLI Skills - Setup Guide

**Source:** [checkly/checkly-cli](https://www.skills.sh/checkly/checkly-cli) via skills.sh - 0.4K combined installs across 2 indexed listings; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 98 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-30, skill under `skills/checkly/` (`SKILL.md` + `README.md`) inside a large CLI monorepo, 2,017 files.
**Category:** Synthetic monitoring and monitoring as code (API checks, browser checks, alerting and status pages)
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 5 Pass, 0 Warn, 1 Fail.

checkly/checkly-cli is the official Checkly CLI repository, a JavaScript/TypeScript-native workflow for coding, testing and deploying synthetic monitoring at scale, which Checkly calls monitoring as code. The skill is published from the CLI repo and gives AI coding assistants the documentation, best practices and examples to manage API checks, browser checks, alert channels and more.

The indexed listings are the checkly skill itself and a monitoring listing that shares the same workflow. Monitoring constructs are written as TypeScript (ApiCheck constructs and standard Playwright *.spec.ts files), run locally with `npx checkly test`, and deployed to the Checkly cloud with `npx checkly deploy`.

## Installation

Install the skill with the skills CLI:

```bash
npx skills add checkly/checkly-cli
```

Set up the Checkly CLI itself with `npm create checkly@latest` (which scaffolds a working example project) or `npm install --save-dev checkly` to start from scratch. You need a Checkly account first: sign up at app.checklyhq.com or run `npx checkly login` from the terminal.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| checkly | 329 | Set up, create, test and manage monitoring checks with the Checkly CLI: API Checks, Browser Checks, URL Monitors, Playwright suites, alert channels, dashboards and status pages. |
| monitoring | 43 | The monitoring-as-code workflow the CLI implements: code, test and deploy synthetic monitoring from your code base. |

No indexed listings fall below the table cutoff; all 2 appear above.

## Why This Matters for Hermes Agents

Monitoring as code means the entire setup lives in TypeScript files, which is exactly the surface an agent already reads, writes and reasons about. A Hermes agent can author an ApiCheck or a Playwright spec, run it locally, and deploy it through the same PR-to-CI path as application code, instead of clicking through a monitoring console.

For builders, the skill closes a real gap: it gives the agent the check types, alert channels and account operations the CLI supports, plus a generic `checkly api` pass-through for endpoints without a dedicated command. Alerting is baked in, so a check that fails can page Slack or SMS without a separate integration.

## Usage

| You say | What happens |
|---|---|
| "Add an uptime check for our API" | Loads checkly and writes an ApiCheck asserting status 200 on the endpoint. |
| "Write a browser check for the signup flow" | Loads checkly and writes a Playwright spec that walks the flow and asserts the title. |
| "Alert the team when the homepage is slow" | Loads checkly and configures an alert channel (Slack, SMS and more) on the check. |
| "Run my checks before I deploy" | Runs `npx checkly test` locally to confirm the checks pass. |
| "Push these checks to production monitoring" | Runs `npx checkly deploy` to ship the project to the Checkly cloud. |
| "What does our account allow?" | Loads checkly and reads plan, entitlements, feature limits and members. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/checkly/checkly-cli/main/skills/checkly/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory, and confirm the CLI works with `npx checkly --version` or `npx checkly login`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| checkly | Pass | Pass | Fail |
| monitoring | Pass | Pass | Pass |

The sample covers both indexed listings, with 5 Pass, 0 Warn and 1 Fail across the three scanners. The single Fail cell is checkly (Snyk); monitoring scores clean.

## Limitations

- Snapshot data, verified 2026-12-29: 372 combined installs across 2 indexed listings; 98 GitHub stars; Apache-2.0; last pushed 2026-12-30. Counts drift over time.
- The skill and CLI need a Checkly account: sign up for free or run `npx checkly login`.
- The pushed date (2026-12-30) is a UTC timestamp that lands on the evening of Dec 29 in Mountain time, so it reads one day ahead of the snapshot date.
- The repository is a large CLI monorepo (2,017 files); the skill itself is a single folder under `skills/checkly/`.

## Related

- [Traceway - OpenTelemetry Observability Setup](/hermes/skills/catalog/tracewayapp-traceway-setup)
- [Observability Agent Skill - Swift Telemetry Setup](/hermes/skills/catalog/n0an-observability-agent-skill-setup)
- [Oodle Agent Skills - Observability for Agents Setup](/hermes/skills/catalog/oodle-ai-agent-skills-setup)
- [bitdrift Skills - Mobile Observability Agent Skills Setup](/hermes/skills/catalog/bitdriftlabs-bd-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Sign up for a free Checkly account or run `npx checkly login` before your first deploy.
- Write browser checks as standard Playwright *.spec.ts files; there is no proprietary lock-in.
- Run `npx checkly test` locally before `npx checkly deploy` so failures surface in CI, not in production.
- Use `checkly api` as a generic pass-through for endpoints without a dedicated command.
- Set `CHECKLY_NO_ERROR_REPORTING=1` to turn off crash reporting if your environment requires it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
