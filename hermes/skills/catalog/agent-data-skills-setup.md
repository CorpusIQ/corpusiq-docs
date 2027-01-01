---
title: "Agent Data Skills - Website Data API Suite Setup"
description: "agent-data/skills: 0.6K combined installs across 5 listings; skills for discovering, building, extending, and monitoring website data APIs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/agent-data-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "website data", "web apis", "monitoring"]
---

# Agent Data Skills - Setup Guide

**Source:** [agent-data/skills](https://www.skills.sh/agent-data/skills) via skills.sh - 0.6K combined installs across 5 indexed listings; first seen Dec 31, 2026 (evening sweep)
**GitHub:** 1 star, no LICENSE file, `main` branch, last pushed 2026-12-29, five skills at `skills/<name>/SKILL.md` each paired with an `agents/openai.yaml`, 15 files.
**Category:** Website data APIs and recurring data workflows
**Quality Tier:** 🟡 Yellow. 5 of 5 sampled skills, 3 scanners each: 10 Pass, 5 Warn, 0 Fail.

agent-data/skills is a five-skill set for working with agent-data, a platform that turns websites into callable APIs. The skills cover the whole lifecycle: search for an existing API, build a new one, extend one that is missing capabilities, monitor a site for changes, and drive the shared command-line tool. skills.sh indexes five listings, one per skill, each pointing at `skills/<name>/SKILL.md` on the `main` branch.

The five skills are designed to install together and link to one another: search hands off to extend when a data source is missing a capability, and monitor delegates source selection to search. The repository is a single contributor's toolkit with 1 star and no LICENSE file, so treat it as a small, reference-grade package rather than a maintained product.

## Installation

The README installs through Vercel's skills CLI and requires Node.js 22.20.0 or later:

```bash
npx skills add agent-data/skills --global --agent codex
```

Select all five skills; they link to one another. Use `--agent claude-code`, `--agent openclaw`, or `--agent hermes-agent` for other hosts, or pass multiple names after `--agent`. Omit `--global` to install into the current project, and for a NanoClaw project run the project-scope install from its repository with `--agent claude-code`.

CLI 0.13.0 and later can install the skills while configuring authentication:

```bash
npx --yes agent-data@latest init --codex
```

Earlier CLI releases install a legacy single skill; use the standalone Vercel command above for this five-skill set. Skill files and references live in the repository, so the CLI carries no separate copy. Restart the coding agent after install or update.

To refresh:

```bash
npx skills update agent-data-cli agent-data-search agent-data-build agent-data-extend agent-data-monitor --global
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| agent-data-monitor | 120 | Monitor website data and run recurring workflows: price and availability tracking, job alerts, social listening, competitive intelligence and research digests, with source selection, change detection, scheduling and delivery. |
| agent-data-build | 119 | Build an agent-data API to turn a website into an API when existing APIs cannot supply the data: describe the workflow, submit the build, and validate the published API. |
| agent-data-cli | 119 | Install, authenticate, update and troubleshoot the agent-data CLI: command syntax, typed API requests, account inspection, notify, output handling and error recovery. |
| agent-data-extend | 119 | Extend an existing agent-data API when it lacks a capability: inspect the current API, describe the missing behavior, submit an extension or owner revision, and validate the result. |
| agent-data-search | 119 | Get current data from any website through agent-data's catalog of ready-made APIs (listings, prices, posts, papers, profiles, odds), before web search or page fetch, especially after a fetch fails. |

No indexed listings fall below the table cutoff; all 5 appear above.

## Why This Matters for Hermes Agents

For a Hermes agent doing research or data work, the recurring failure is the web page that does not cooperate: a 403, an empty JavaScript shell, a timeout, or a CAPTCHA. agent-data-search reframes that class of work as "is there an existing API for this site, before I reach for a browser or a scraper", and its catalog of ready-made APIs covers listings, prices, availability, posts, papers, profiles and odds across many sites.

The build and extend skills close the gap when the catalog does not: an agent can describe the intended workflow and get a new API, or describe a missing capability and get an existing API extended, then validate the result. monitor turns those reads into recurring jobs (price tracking, job alerts, competitive intelligence) with change detection and delivery, so an agent can set a watch instead of polling by hand, and cli owns the shared mechanics the other four lean on. The caveat is maturity: 1 star, no LICENSE file, and a single publisher, so treat the set as a small, reference-grade toolkit and review the SKILL.md files before relying on it in production.

## Usage

| You say | What happens |
|---|---|
| "Get current prices for these products" | agent-data-search checks the catalog for a ready-made API and returns the listing data before trying a page fetch. |
| "Watch this page and tell me when the price drops" | agent-data-monitor sets up change detection, scheduling and delivery for a recurring price or availability watch. |
| "Turn this website into an API" | agent-data-build describes the intended workflow, submits the build, and validates the published API. |
| "This API is missing a field I need" | agent-data-extend inspects the current API, describes the missing behavior, and submits an extension or owner revision. |
| "Why is the agent-data CLI failing?" | agent-data-cli walks through command syntax, authentication, output handling and error recovery. |
| "Set up agent-data on this machine" | agent-data-cli installs and authenticates the CLI, then refreshes the five skills when they update. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/agent-data/skills/main/skills/agent-data-search/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/agent-data/skills/main/skills/agent-data-monitor/SKILL.md | head -8
```

Each skill directory also carries `agents/openai.yaml`, and three of them add a `references/` file (build-lifecycle, api-brief, hacker-news-polling, saved-request). Review a skill's SKILL.md before relying on it, and keep all five directories together so the cross-links between skills resolve.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| agent-data-monitor | Warn | Pass | Warn |
| agent-data-search | Pass | Pass | Warn |
| agent-data-extend | Pass | Pass | Pass |
| agent-data-cli | Pass | Pass | Warn |
| agent-data-build | Pass | Pass | Warn |

The sample covers 5 of 5 indexed listings, with 10 Pass, 5 Warn and 0 Fail across the three scanners. The single Warn on Gen Agent Trust Hub sits on agent-data-monitor, and four skills carry a Snyk Warn. The repository also ships no LICENSE file, so reuse terms default to the copyright holder.

## Limitations

- Snapshot data, verified 2026-12-31: 596 combined installs across 5 indexed listings; 1 GitHub star; no LICENSE file; last pushed 2026-12-29. Counts drift over time.
- The repository has no LICENSE file, so reuse terms default to the copyright holder rather than a stated license.
- A very small, single-publisher package (1 star); treat it as a reference rather than a maintained toolkit.
- The five skills link to one another, so install all five together and keep the directories adjacent or the cross-links will not resolve.
- Requires Node.js 22.20.0 or later for the CLI; earlier CLI releases install a legacy single skill rather than this five-skill set.

## Related

- [HasData Agent Skills - Web Data API Skills Setup](/hermes/skills/catalog/hasdata-agent-skills-setup)
- [mdapi.io - Content Transformation Layer Setup](/hermes/skills/catalog/mdapiio-mdapi-io-setup)
- [Ketch - Stateless Web Research CLI Setup](/hermes/skills/catalog/1broseidon-ketch-setup)
- [OpenClaw Web Scraper - Playwright Search and Read Setup](/hermes/skills/catalog/liranudi-openclaw-web-scraper-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install all five skills together; they link to one another and keep sibling links resolved when the directories stay adjacent.
- Try agent-data-search before reaching for a browser or a scraper; it checks the catalog for an existing API first.
- On CLI 0.13.0 and later, `npx --yes agent-data@latest init --codex` installs the skills while configuring authentication in one step.
- Restart the coding agent after install or update so the new skills are picked up.
- Review each SKILL.md and its references before production use; the package is small and carries no LICENSE file.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
