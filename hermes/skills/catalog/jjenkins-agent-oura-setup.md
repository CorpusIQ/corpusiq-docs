---
title: "Agent Oura - Oura Ring Health Data Skill"
description: "jjenkins/agent-oura: 1.3K combined installs across 1 listing; connect an Oura Ring for sleep, readiness, activity and recovery analysis."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jjenkins-agent-oura-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "wearables", "health data", "oura ring"]
---

# Agent Oura - Setup Guide

**Source:** [jjenkins/agent-oura](https://www.skills.sh/jjenkins/agent-oura) via skills.sh - 1.3K combined installs across 1 indexed listing; first seen Dec 17, 2026 (evening sweep)
**GitHub:** 7 stars, no LICENSE file, `main` branch, last pushed 2026-03-23, a single skill at `.claude/skills/oura/SKILL.md` with Node.js `scripts/`, a vendored `node_modules/` and an OpenAPI spec at `references/openapi-1.28.json` (132 files).
**Category:** Wearable health and wellness data
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

Agent Oura is a skill that connects an agent to an Oura Ring for health data in the terminal: a daily dashboard of readiness, sleep, activity and stress scores, natural-language queries over those metrics, correlation analysis, and workout, session, SpO2 and heart-rate access. The signature feature is recovery-cost analysis, which fits per-workout recovery curves from HRV, resting heart rate, readiness and temperature data and, after enough workouts, builds a personal regression model to predict how a planned workout will affect readiness.

The skill ships as a Claude Code skill at .claude/skills/oura/ with Node.js scripts (auth, client, dashboard, profile, query, recovery, setup), a vendored node_modules tree so the shell-script install needs no npm install, and an Oura OpenAPI spec for reference. Data is fetched directly from the Oura API to the local machine, with credentials stored at ~/.oura/config.json with 0600 permissions.

## Installation

The repo README gives the install command, then the dependency install:

```bash
npx skills add jjenkins/agent-oura
cd .claude/skills/oura/scripts && npm install
```

An alternative shell-script install copies vendored dependencies so no npm install is needed:

```bash
curl -sL https://raw.githubusercontent.com/jjenkins/agent-oura/main/install.sh | bash
```

The skill also ships a .skill file for a Claude Code install. After installing, register an Oura developer application (redirect URI must be exactly http://localhost:8910/callback), then configure and authenticate inside the agent with the setup and auth commands:

```text
/oura setup
/oura auth
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| oura | 1,278 | Connecting an Oura Ring for sleep, readiness, activity, stress and heart-rate data, recovery-cost analysis, and natural-language queries in the terminal. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Personal health data is a natural agent use case: the queries are conversational ("how did I sleep this week?") but the data is structured API responses that an agent should summarize rather than dump. The skill routes plain-English questions to the right Oura endpoints and presents results conversationally, which is the pattern worth copying.

The recovery-cost model is the standout: instead of a static score, the skill fits a per-user regression from workout intensity, duration, current readiness, recent training load and sleep quality. That is the kind of compound feature a thin API wrapper never delivers, and it shows what a skill can add on top of raw endpoint access.

The security posture is also clean by construction: credentials live in a 0600 config file, data flows directly from Oura to the local machine with no intermediary server, and the skill has no cloud component to trust.

## Usage

| You say | What happens |
|---|---|
| "How did I sleep this week?" | Queries sleep data and summarizes the trend. |
| "Show my readiness trend for the last 30 days" | Pulls readiness history and presents it conversationally. |
| "How does pickleball affect my recovery?" | Fits recovery curves from HRV, resting heart rate and temperature data. |
| "If I play hard pickleball for 90 minutes tomorrow, what will it cost me?" | Predicts readiness cost from the personal regression model. |
| "Show my heart rate data for the last 3 days" | Returns heart-rate history for the window. |
| "Should I work out today?" | Combines readiness and recovery signals into a recommendation. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/jjenkins/agent-oura/main/.claude/skills/oura/SKILL.md | head -12
```

After installing, check Node.js 22+ with `node --version`, then run the setup and auth commands; confirm the connection with the status command and confirm the token state before trusting dashboard output.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| oura | Pass | Pass | Pass |

The single sampled skill carries a Pass on all three scanners. Credentials are stored locally with 0600 permissions and sent only to the Oura API; note that any health data you ask about is sent to the model provider as part of the conversation, the same as anything else you paste.

## Limitations

- Snapshot data, verified 2026-12-17: 1,278 combined installs across 1 indexed listing; 7 GitHub stars; no LICENSE file; last pushed 2026-03-23. Counts drift over time.
- GitHub metadata and the repo tree report no LICENSE file, even though the README states MIT; treat the license as unconfirmed until a LICENSE file appears.
- The skill needs an Oura Ring, an Oura account with an active membership for some data, and a registered developer application.
- The redirect URI must be exactly http://localhost:8910/callback; small deviations cause a redirect_uri_mismatch during authentication.
- Health data is personal and sensitive; it leaves the local machine when the agent sends the conversation to its model provider.

## Related

- [Anthropic Healthcare Skills - Clinical Workflow Suite Setup](/hermes/skills/catalog/anthropic-healthcare-skills-setup)
- [HCLS Agent Skills - Healthcare and Life Sciences Suite](/hermes/skills/catalog/awslabs-hcls-agent-skills-setup)
- [Second Brain - Obsidian Vault Maintained by Agents Setup](/hermes/skills/catalog/second-brain-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the shell-script install when you want the vendored node_modules and no npm step.
- Set the redirect URI exactly (no trailing slash, no https, port 8910) before saving the Oura developer app.
- Keep the Client Secret out of chat and version control; the setup command stores it in the 0600 config file for you.
- The recovery model needs about 15 recorded workouts before its predictions are meaningful, so let the data accumulate.
- Prefer environment variables OURA_CLIENT_ID and OURA_CLIENT_SECRET to override the config file when scripting the skill.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
