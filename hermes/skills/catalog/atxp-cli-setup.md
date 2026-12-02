---
title: "ATXP CLI - Web Agent OAuth and Payments Setup"
description: "atxp-dev/cli: 3.0K combined installs across 4 indexed listings. CLI skills for building web agents with OAuth and payment capabilities."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/atxp-cli-setup/"
robots: "index,follow"
last_updated: "2026-12-02"
tags: ["hermes skill", "agent skill", "skill setup", "atxp", "oauth", "payments"]
---

# ATXP CLI - Setup Guide

**Source:** [atxp-dev/cli](https://skills.sh/atxp-dev/cli) via skills.sh - 3.0K combined installs across 4 indexed listings; first seen 2026-12-02

**GitHub:** [atxp-dev/cli](https://github.com/atxp-dev/cli), 11 stars, no LICENSE file, branch main, last pushed 2026-04-27, not archived.

**Category:** Web agents - OAuth and payment capabilities for autonomous agents

**Quality Tier:** 🟡 Yellow. 4 of 4 skills sampled: 7 Pass, 4 Warn, 1 Fail verdicts across the three scanners.

atxp-dev/cli is a TypeScript monorepo that ships a command line tool and agent skills for the ATXP ecosystem. The CLI creates ATXP projects and runs interactive demos, while the skills teach an agent to use ATXP tools for web search, image, video and music generation, X/Twitter search, email, SMS and voice calls, contacts, and 100+ LLM models. The core atxp skill is the funding and identity layer for autonomous agents: an agent registers, funds a wallet via Stripe or USDC, then spends that balance on paid APIs.

## Installation

```bash
npx skills add atxp-dev/cli
```

The README also documents a manual copy into the Claude Code skills directory:

```bash
cp -r skills/atxp ~/.claude/skills/
```

## What It Provides

| Skill | Installs |
|---|---|
| atxp | 1,960 |
| atxp-memory | 737 |
| atxp-git | 282 |
| atxp-backup | 23 |

All 4 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

ATXP is one of the few agent skills that gives an agent a real wallet and identity instead of just a prompt. The atxp skill registers the agent and lets it spend a funded balance on paid APIs, so an agent can search the web, generate images and video, send email and SMS, and place voice calls without a human fronting each one. The memory skill turns local .md memory files into a cloud-backed store with local vector search, a concrete pattern for agent memory. The git skill hands the agent authenticated clone and push URLs on code.storage, so an agent can own repositories rather than asking a human to run git. That is a useful reference for giving a Hermes agent durable credentials for the services it already needs to call.

## Usage

| You say | What happens |
|---|---|
| "Create a new ATXP project" | npx atxp create my-app scaffolds an Express or Cloudflare Workers project |
| "Run the demo" | npx atxp demo starts the interactive demo on port 8017 |
| "Search the web" | the atxp skill runs npx atxp search <query> |
| "Generate an image" | the atxp skill runs npx atxp image <prompt> |
| "Search X/Twitter" | the atxp skill runs npx atxp x <query> |

## Verification

After install, confirm the skills registered:

```bash
npx skills list
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/atxp-dev/cli/main/skills/atxp/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| atxp | Pass | Warn | Warn |
| atxp-memory | Pass | Pass | Pass |
| atxp-git | Pass | Pass | Warn |
| atxp-backup | Fail | Pass | Warn |

## Limitations

- Snapshot data, verified 2026-12-02: 3,002 combined installs across 4 indexed listings; 11 GitHub stars; no LICENSE file; last pushed 2026-04-27. Counts drift over time.
- Only 4 skills in a small TypeScript monorepo; the suite is centered on the ATXP platform rather than a general toolbox.
- The README is written in English for Claude Code and the ATXP ecosystem; install and demo commands assume npm and an ATXP account or wallet.
- No LICENSE file in the repo; the README's License section says MIT, so the actual license is unstated.
- Install surface is npx skills add atxp-dev/cli plus a manual cp for Claude Code; only the atxp skill has a documented copy path.

## Related

- [Skybridge - MCP Apps Framework Setup](/hermes/skills/catalog/alpic-skybridge-setup)
- [MCP Ext Apps - Interactive UI Skills Setup](/hermes/skills/catalog/mcp-ext-apps-setup)
- [Skills Catalog](/hermes/skills/catalog)
- [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- The atxp skill is the entry point; the other three skills support it rather than replace it.
- Run npx atxp demo first to see the platform before wiring a wallet.
- Check the atxp skill's security verdicts before letting an agent spend a funded balance.
- Confirm a skill exists in the current tree with npx skills list before depending on it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
