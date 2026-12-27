---
title: "Garmin Connect CLI - Fitness Data Skill Setup"
description: "eddmann/garmin-connect-cli: 0.3K combined installs across 1 listing; query Garmin activities, sleep, heart rate, stress and training from terminal."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/eddmann-garmin-connect-cli-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "garmin", "fitness", "health data", "cli"]
---

# Garmin Connect CLI - Setup Guide

**Source:** [eddmann/garmin-connect-cli](https://www.skills.sh/eddmann/garmin-connect-cli) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 27, 2026 (morning sweep)
**GitHub:** 16 stars, MIT license, `main` branch, last pushed 2026-05-20, `SKILL.md` at the repo root plus the Python package under `src/garmin_connect_cli/`, 38 files.
**Category:** Health and fitness data
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 0 Pass, 2 Warn, 1 Fail.

Garmin Connect CLI brings Garmin Connect data into the terminal so it can be piped, scripted and automated: activities, athlete stats, sleep, heart rate, stress, body battery, training status and more. It is a Python 3.12+ CLI designed around the Unix philosophy, with JSON output for scripts, CSV for spreadsheets and human tables for people, and it is composable with jq, pipes and xargs.

The project doubles as an Agent Skill for Claude Code, Cursor and other assistants: a `SKILL.md` at the repo root documents the commands and an install script drops the skill into `~/.claude/skills/` and `~/.cursor/skills/`. It is also an explicit exploration of giving agents well-documented CLI tooling as an alternative to heavier MCP servers.

## Installation

The README carries no `npx skills add` line; `npx skills add eddmann/garmin-connect-cli` is the skills.sh listing command. The README installs the CLI with a script, Homebrew or uv:

```bash
curl -fsSL https://raw.githubusercontent.com/eddmann/garmin-connect-cli/main/install.sh | sh
brew install eddmann/tap/garmin-connect-cli
uvx garmin-connect-cli --help
uv tool install garmin-connect-cli
```

The PyPI package is `garmin-connect-cli`; the CLI command is `garmin-connect`. To install the Agent Skill into Claude Code and Cursor:

```bash
curl -fsSL https://raw.githubusercontent.com/eddmann/garmin-connect-cli/main/install-skill.sh | sh
```

Then authenticate with `garmin-connect auth login` (email and password, MFA supported).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| garmin-connect | 290 | Query Garmin Connect activities, athlete stats, sleep, heart rate, stress, body battery and training data from the terminal. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The interesting design here is not the fitness data, it is the bet that a well-documented CLI is a better tool surface for an agent than a heavyweight MCP server. Give an agent a terminal and a composable CLI, and it can build functionality out of pipes and jq, which is the Unix philosophy applied to agent tooling.

For a Hermes agent, the practical win is a `context` command that returns aggregated data in one call, sized for LLMs, with `--focus` and `--activities` flags to scope it. Instead of walking many commands, the agent pulls profile, stats, health and recent activities at once and reasons over a single JSON payload.

The structured, predictable output is what makes this safe to wire in: every command returns JSON by default, the field units are documented (distance in meters, duration in seconds), and exit codes distinguish a general error from an auth error so the agent can react correctly instead of guessing.

## Usage

| You say | What happens |
|---|---|
| "What did I do this week?" | Runs `garmin-connect activities list --limit 10` and returns recent activities as JSON. |
| "How did I sleep?" | Runs `garmin-connect health sleep` and returns sleep stages and scores. |
| "Give me everything for the model" | Runs `garmin-connect context` and returns an aggregated payload with profile, stats, health and activities. |
| "My resting heart rate trend" | Runs `garmin-connect health rhr` and returns resting heart rate data. |
| "Am I training productively?" | Runs `garmin-connect training status` and returns the current training status. |
| "Total distance this month" | Runs `garmin-connect activities list` piped through jq to sum distance. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/eddmann/garmin-connect-cli/main/SKILL.md | head -8
```

After installing, check the CLI answers `garmin-connect --help`, then run `garmin-connect auth status` to confirm authentication before pulling any data.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| garmin-connect | Fail | Warn | Warn |

The single sampled skill carries a Fail on the Gen Agent Trust Hub scanner and Warn on both Socket and Snyk. The CLI stores Garmin credentials through python-garminconnect in `~/.config/garmin-connect-cli/tokens/` (valid about one year) and also accepts `GARMIN_EMAIL` and `GARMIN_PASSWORD` environment variables. Review the Fail finding before relying on the skill in production.

## Limitations

- Snapshot data, verified 2026-12-27: 290 combined installs across 1 indexed listing; 16 GitHub stars; MIT; last pushed 2026-05-20. Counts drift over time.
- Only one skill is indexed and sampled, and it carries a Fail on the Gen Agent Trust Hub scanner, so the security picture is both thin and mixed.
- Requires Python 3.12+ and depends on the third-party python-garminconnect library for authentication and API access.
- The repo was last pushed 2026-05-20, so it has not seen recent activity; confirm it still works against Garmin's current API before depending on it.

## Related

- [Terra API Skills - Health Data Integration Setup](/hermes/skills/catalog/tryterra-agent-skills-setup)
- [Apple Health Analyst - Health Export Analyzer Setup](/hermes/skills/catalog/ruochenlyu-apple-health-analyst-setup)
- [Agent Oura - Oura Ring Health Data Skill](/hermes/skills/catalog/jjenkins-agent-oura-setup)
- [Health Coach - AI Health Management Skill Setup](/hermes/skills/catalog/h1an1-health-coach-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer `garmin-connect context --focus stats,health` over walking many commands when the agent just needs a scoped summary.
- Pipe to jq for filtering and math; distance is in meters and duration in seconds, so convert before reporting.
- Check `garmin-connect auth status` first and treat exit code 2 as an auth problem, not a data problem.
- Keep credentials out of shell history; prefer a named profile or the config file over inline environment variables.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
