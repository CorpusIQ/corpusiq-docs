---
title: "cTrader Skills - Agent Skills for the cTrader Platform Setup"
description: "spotware/ctrader-skills: 1.0K combined installs across 2 listings; agent skills for driving the cTrader MCP servers and CLI."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/spotware-ctrader-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "trading", "mcp", "cli"]
---

# cTrader Skills - Setup Guide

**Source:** [spotware/ctrader-skills](https://www.skills.sh/spotware/ctrader-skills) via skills.sh - 1.0K combined installs across 2 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 14 stars, NOASSERTION (the README states the skills are proprietary to Spotware under its End User License Agreement), `main` branch, last pushed 2026-11-30, two skills at `skills/ctrader-cli/` and `skills/ctrader-mcp-servers/` with references and Python helper scripts (38 files).
**Category:** Trading / finance automation
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 2 Warn, 0 Fail.

cTrader Skills gives an AI agent the knowledge to drive the cTrader MCP servers and the cTrader CLI, published by Spotware Systems Ltd. The two skills teach an agent how to tell the Remote and Local MCP servers apart, the units each server uses, the checks before and after every order-changing call, recipes for common trading tasks, and the routes, output and exit codes of the CLI.

The skills hold instructions and helper scripts only; they do not set up a server or the CLI. Connect the agent to the Remote or Local cTrader MCP server, or install the cTrader CLI, before using them.

## Installation

Install with the skills CLI for the current project:

```bash
npx skills add spotware/ctrader-skills --skill '*' --yes
```

For all projects, or for one agent only:

```bash
npx skills add spotware/ctrader-skills --skill '*' --yes --global
npx skills add spotware/ctrader-skills --agent claude-code --skill '*' --yes --global
```

As a Claude Code plugin:

```bash
claude plugin marketplace add spotware/ctrader-skills
claude plugin install ctrader-skills@ctrader-skills
```

Or clone and run the bundled installer (`./install.sh`, with `--deepagents` for Deep Agents Code and `--yes` to skip prompts).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ctrader-mcp-servers | 643 | Drive any cTrader MCP server (Remote or Local): quotes, positions, orders, charts and cBots. |
| ctrader-cli | 361 | Drive the cTrader CLI from a shell: accounts, symbols, orders, indicators and cBots. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Trading tools are a place where a wrong unit or a missing pre-check costs real money, so the skills are built around precision instead of speed. ctrader-mcp-servers bundles five standard-library Python scripts for pip math, position sizing, conversion-rate chains, tiered margin and units encoding, and it forces checks before and after every order-changing call. That is a template for any Hermes skill that mutates state with money attached.

The two-skill split maps cleanly onto how the agent is driving the platform: MCP servers for the connected session, CLI for the shell. The skills need no API key and connect through the user's cTrader account, so the credential model is delegated to the cTrader Help Centre rather than reimplemented.

## Usage

| You say | What happens |
|---|---|
| "What is my current balance and exposure?" | ctrader-mcp-servers reads balance and positions through the server. |
| "Place a stop-limit order on EURUSD" | The skill runs the pre-call checks, places the order and re-checks the result. |
| "Close my open positions in this account" | The skill walks the guarded close sequence and verifies each change. |
| "Backtest this cBot" | ctrader-cli scaffolds, builds, backtests and optimizes the cBot. |
| "Calculate the pip value for this position" | The bundled pip-math script returns the precision-critical number. |

## Verification

Confirm the SKILL.md files resolve on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/spotware/ctrader-skills/main/skills/ctrader-mcp-servers/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/spotware/ctrader-skills/main/skills/ctrader-cli/SKILL.md | head -12
```

After install, start your agent in the directory where the skills were installed (or anywhere after a global install) and confirm it loads the matching skill when you name cTrader or a cTrader MCP server.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ctrader-mcp-servers | Pass | Pass | Warn |
| ctrader-cli | Pass | Pass | Warn |

The sample covers 2 of 2 indexed listings. Both skills pass the Gen Agent Trust Hub and Socket and carry a Warn on Snyk. The skills themselves hold instructions and standard-library scripts only, but they drive tools that can trigger real trades, so treat every order-changing call as supervised.

## Limitations

- Snapshot data, verified 2026-12-19: 1,004 combined installs across 2 indexed listings; 14 GitHub stars; NOASSERTION license; last pushed 2026-11-30. Counts drift over time.
- GitHub reports NOASSERTION, and the README states the skills are proprietary to Spotware Systems Ltd under the Spotware End User License Agreement, not an open-source licence.
- The skills are instructions and helper scripts only; they do not install the cTrader CLI or set up an MCP server, which must be connected first.
- Python 3.11+ must be on PATH for the bundled scripts, and Node.js is required for the npx install.
- The cTrader MCP servers and CLI are AI-assisted trading tools and do not provide financial, investment, legal or tax advice; AI-generated actions may trigger real trades and losses.

## Related

- [GitNexus - Code Intelligence Engine Skills Setup](/hermes/skills/catalog/abhigyanpatwari-gitnexus-setup)
- [Agent Skills for Vibe Coding CLI - Setup Guide](/hermes/skills/catalog/agent-skills-4-vibe-coding-cli-setup)
- [belt CLI - Cloud Platform Control for Agents](/hermes/skills/catalog/belt-cli-setup)
- [CaffeineLabs Extension Skills - Agent Platform Extensions](/hermes/skills/catalog/caffeinelabs-extension-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Always load ctrader-mcp-servers before the first call to any cTrader MCP tool, even when the user only says "cTrader".
- Let the bundled scripts do the math (pip, position sizing, margin) rather than computing in-chat.
- Run the CLI skill's session preflight before the first authenticated call; it gives the wording for a user whose setup needs fixing.
- Keep secrets in environment variables so they stay off the command line.
- The Local server unlocks charts, indicators, drawings and watchlists that the Remote server cannot, so pick the server by what the task needs.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
