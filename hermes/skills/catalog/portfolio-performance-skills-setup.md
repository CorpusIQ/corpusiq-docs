---
title: "Portfolio Performance Skills - Portfolio Data API Setup"
description: "portfolio-performance/skills: 0.3K combined installs across 4 listings; agent skills that drive the Portfolio Performance app over its REST API."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/portfolio-performance-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "portfolio", "investing", "performance", "finance"]
---

# Portfolio Performance Skills - Setup Guide

**Source:** [portfolio-performance/skills](https://www.skills.sh/portfolio-performance/skills) via skills.sh - 0.3K combined installs across 4 indexed listings; first seen Dec 25, 2026 (morning sweep)
**GitHub:** 9 stars, MIT license, `main` branch, last pushed 2026-12-19, one skill per `skills/pp-*/SKILL.md`, 16 files.
**Category:** Portfolio data and performance analysis (holdings, valuations, returns, trades)
**Quality Tier:** 🟠 Orange. 4 of 4 sampled skills, 3 scanners each: 11 Pass, 0 Warn, 1 Fail.

portfolio-performance/skills lets an AI agent drive the Portfolio Performance desktop app through its local REST API. The four skills read instruments (with custom attributes) and accounts, edit securities and their attributes, and compute holdings, performance and matched trades. They follow the open Agent Skills format (a SKILL.md with name/description frontmatter), so any agent that supports skills can use them, including Claude Code, Codex, Cursor and GitHub Copilot.

pp-connect is the hub: it pairs with the app and holds a bearer token, and carries the shared reference.md (mental model, vocabulary, error table, conventions) that the other three link back to. The API is loopback-only and off by default, and the running server describes itself at `GET /v1/openapi.yaml`, which the skills point agents at as the drift-free contract.

## Installation

The quickest path is the skills CLI, which detects your installed agents and places the skills for each:

```sh
npx skills@latest add portfolio-performance/skills
```

To install by hand, copy or symlink `skills/pp-*` into your agent's skills directory (for example `~/.claude/skills/` for Claude Code). Install all four together; the other skills link to pp-connect for setup and shared reference material.

Prerequisites: Portfolio Performance running with the REST API enabled and at least one file enabled in Preferences, plus `curl` (jq is nice-to-have for the worked examples).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pp-inspect | 72 | Read files, instruments (securities) with their custom attributes, cash accounts and investment accounts. |
| pp-edit | 71 | Rename, update or clear an instrument's fields and custom attributes, or delete one via JSON Merge Patch. |
| pp-connect | 71 | Pair with the app and hold the bearer token; carries the shared reference.md. |
| pp-analyze | 71 | Statement of assets, performance (TTWROR, IRR) and matched trades with profit and loss. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

Portfolio data is personal, local and usually locked inside a desktop app, which makes it hard for an agent to reach without a connector. This suite bridges that gap with four small skills that talk to the app's own REST API over loopback, so a Hermes agent can answer portfolio questions from live local data instead of from a spreadsheet export.

The design is deliberately minimal and safe: the API is loopback-only and off by default, files must be enabled explicitly, and the token resolves env-first with a dotfile fallback. The live OpenAPI spec is the source of truth, which keeps the skills honest as the app evolves. For builders, this is a clean example of a skill set that wraps an existing local tool rather than reimplementing finance logic.

## Usage

| You say | What happens |
|---|---|
| "What are my top five holdings by value?" | pp-analyze returns the statement of assets with holdings valued at a date. |
| "What is my time-weighted return this year?" | pp-analyze computes TTWROR and IRR over the interval. |
| "Show my realized profit and loss per trade" | pp-analyze lists matched trades with profit, holding period and IRR. |
| "Rename this instrument and add a custom attribute" | pp-edit applies a JSON Merge Patch to the security. |
| "List my investment accounts" | pp-inspect reads the accounts and their instruments. |
| "Pair with the running app" | pp-connect stores the bearer token and loads the shared reference. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/portfolio-performance/skills/main/skills/pp-connect/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/portfolio-performance/skills/main/skills/pp-analyze/SKILL.md | head -8
```

After installing, point the agent at the running app's live spec to confirm the contract:

```bash
curl -fsSL http://127.0.0.1:5712/v1/openapi.yaml | head -8
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pp-inspect | Pass | Pass | Pass |
| pp-edit | Pass | Pass | Pass |
| pp-connect | Pass | Pass | Fail |
| pp-analyze | Pass | Pass | Pass |

The sample covers 4 of 4 indexed listings with 11 Pass, 0 Warn and 1 Fail. The single Fail is pp-connect on Snyk. Since pp-connect holds the bearer token that grants access to your portfolio files, review its Snyk findings page before production use, and keep the token dotfile at mode 600.

## Limitations

- Snapshot data, verified 2026-12-25: 285 combined installs across 4 indexed listings; 9 GitHub stars; MIT; last pushed 2026-12-19. Counts drift over time.
- The app's REST API is loopback-only and off by default; you must enable it and enable at least one file in Preferences before any skill works.
- The token is resolved env-first (PP_TOKEN) with a dotfile fallback; keep the dotfile at mode 600.
- The skills read only what the running app exposes, and the live spec at GET /v1/openapi.yaml is the real contract, not the prose here.
- The suite is four skills scoped to one desktop app, so it is narrow compared to broader finance skill sets.

## Related

- [ML4T Skills - Leakage-Safe Quant ML Workflow Setup](/hermes/skills/catalog/ml4t-skills-setup)
- [Fintech Algorithms - Quantitative Finance Library Setup](/hermes/skills/catalog/islambaraka90-fintech-algorithms-library-setup)
- [UZI Skill - Stock Deep Analysis Setup](/hermes/skills/catalog/wbh604-uzi-skill-setup)
- [Futu Agent Hub Skills - Trading, Quotes and News Setup](/hermes/skills/catalog/futunnopen-futu-agent-hub-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with pp-connect; the other three link back to it for setup and shared vocabulary.
- Set PP_TOKEN and PP_PORT explicitly rather than relying on the dotfile fallback in shared environments.
- Point the agent at GET /v1/openapi.yaml so it works from the live spec instead of stale prose.
- Keep the token dotfile at mode 600; it grants read/write access to your portfolio files.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
