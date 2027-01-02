---
title: "Home Assistant Manager Skill - Setup"
description: "komal-skynet/claude-skill-homeassistant: 0.3K combined installs across 1 listing; Home Assistant config, automation and dashboard management."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/komal-skynet-claude-skill-homeassistant-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "home assistant", "smart home", "automation", "lovelace"]
---

# Home Assistant Manager Skill - Setup Guide

**Source:** [komal-skynet/claude-skill-homeassistant](https://www.skills.sh/komal-skynet/claude-skill-homeassistant) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 988 stars, MIT license, `main` branch, last pushed 2026-07-04, one skill at `skills/home-assistant-manager/SKILL.md`, 11 files.
**Category:** Smart home automation (Home Assistant config, automation development, Lovelace dashboards and deploy workflows)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

komal-skynet/claude-skill-homeassistant encodes Home Assistant expertise as a single Claude Code skill. It covers configuration management, automation development and Lovelace dashboard work, and it doubles as a self-hosted plugin marketplace, so it installs with two slash commands rather than a manual clone.

Its defining idea is procedure over tools: it teaches the agent how to work on a Home Assistant config, not just how to call it. That means modern 2024.10+ automation syntax, a git-plus-scp deploy pipeline, a reload-versus-restart decision, and a verify-from-logs-and-traces loop, all of which generic agents get wrong.

## Installation

The repository is also a plugin marketplace, so install with two slash commands run from anywhere:

```text
/plugin marketplace add komal-SkyNET/claude-skill-homeassistant
/plugin install home-assistant-manager@claude-skill-homeassistant
```

Update later with `/plugin marketplace update claude-skill-homeassistant` followed by `/plugin update home-assistant-manager`. To install by hand, clone into your Home Assistant config repository and symlink the skill:

```bash
cd /path/to/your/homeassistant/config
mkdir -p .claude/skills
cd .claude/skills
git clone git@github.com:komal-SkyNET/claude-skill-homeassistant.git home-assistant-manager-repo
ln -s home-assistant-manager-repo/skills/home-assistant-manager home-assistant-manager
```

The README carries no `npx skills add` line; the skills.sh listing command is `npx skills add komal-skynet/claude-skill-homeassistant`. Prerequisites are Claude Code, a Home Assistant instance with SSH and a git repo at `/config`, `hass-cli` (`pipx install homeassistant-cli`), and `HASS_SERVER` plus `HASS_TOKEN` set.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| home-assistant-manager | 280 | Manage Home Assistant config: edit and deploy YAML, validate, reload vs restart, and build Lovelace dashboards. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The skill solves a problem specific to agentic home automation: an MCP-equipped agent can read entity state and flip lights, but it will still restart Home Assistant on an unvalidated config or emit the deprecated automation syntax most models default to. This skill supplies the procedure and judgment the MCP does not.

The deploy discipline is the practical payoff. Changes deploy via scp for instant testing, are committed to git only when stable, and dashboards deploy with a browser refresh and no restart. The skill always validates before applying, which prevents the downtime a careless restart causes.

The verify loop closes the chain: every automation change is tested by triggering it manually and reading the logs and traces, including the automation.trigger-skips-conditions gotcha. For a Hermes builder, that is a reusable pattern for any stateful integration, not just Home Assistant.

## Usage

| You say | What happens |
|---|---|
| "Create an automation for when the front door stays open 5 minutes" | Writes modern automation YAML, deploys via scp, reloads and verifies from logs and traces. |
| "Build a dashboard for my 11-inch tablet" | Creates a touch-friendly Lovelace dashboard with Mushroom cards and a 3-column grid. |
| "My automation throws a TypeError comparing str and int" | Finds the error in the logs, applies the int filter fix, redeploys and confirms. |
| "Deploy my config change" | Validates first, then deploys via scp and reloads or restarts depending on the change. |
| "Is this change safe to reload?" | Applies the reload-versus-restart decision tree instead of restarting blindly. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/komal-skynet/claude-skill-homeassistant/main/skills/home-assistant-manager/SKILL.md | head -8
```

After installing via the plugin marketplace, run `/plugin` and confirm home-assistant-manager is listed and enabled; with the manual options, the skill appears when you start Claude Code in your Home Assistant repository.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| home-assistant-manager | Pass | Pass | Pass |

The sample covers the single indexed listing, with 3 Pass, 0 Warn and 0 Fail across the three scanners. Every cell passes.

## Limitations

- Snapshot data, verified 2027-01-01: 280 combined installs across 1 indexed listing; 988 GitHub stars; MIT; last pushed 2026-07-04. Counts drift over time.
- The skill assumes an SSH-reachable Home Assistant instance with a git repository at `/config`; setups that manage Home Assistant another way get less benefit.
- It needs `hass-cli` and the `HASS_SERVER` and `HASS_TOKEN` environment variables configured outside the skill.
- The skills.sh source uses lowercase komal-skynet, while the README and marketplace URL use komal-SkyNET casing.
- It complements rather than replaces a Home Assistant MCP server; the skill prefers MCP tools for live state when available.

## Related

- [Home Assistant Skills - Automation Setup Guide](/hermes/skills/catalog/home-assistant-skills-setup)
- [Balloob LLM Skills - Home Assistant and Ollama Setup](/hermes/skills/catalog/balloob-llm-skills-setup)
- [Home Assistant Add-ons Skills - Setup Guide](/hermes/skills/catalog/bradsjm-hassio-addons-setup)
- [AAHL Skills - Smart Home & TTS Setup](/hermes/skills/catalog/aahl-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep the git repo at `/config` and use scp only for rapid iteration, then commit when stable.
- Let the skill decide reload versus restart; most dashboard changes need only a browser refresh.
- Pair the skill with a Home Assistant MCP server so live state reads and service calls use the MCP.
- Verify every automation by triggering it manually and reading logs and traces before calling it done.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
