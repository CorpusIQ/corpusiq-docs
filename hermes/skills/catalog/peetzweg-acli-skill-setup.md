---
title: "Atlassian aCLI Skill - Jira and Confluence Setup"
description: "peetzweg/acli-skill: 0.2K combined installs across 1 listing; Atlassian CLI reference for Jira Cloud work items and org administration."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/peetzweg-acli-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "atlassian", "jira", "confluence", "cli"]
---

# Atlassian aCLI Skill - Setup Guide

**Source:** [peetzweg/acli-skill](https://www.skills.sh/peetzweg/acli-skill) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 25, 2026 (morning sweep)
**GitHub:** 11 stars, no LICENSE file, `main` branch, last pushed 2026-04-21, a single SKILL.md at the repo root with a references directory, 4 files.
**Category:** Atlassian CLI reference for Jira Cloud work items, projects, boards, sprints and organization administration.
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

peetzweg/acli-skill is a single reference skill for the Atlassian CLI (acli), covering Jira Cloud work items, projects, boards, sprints, filters, dashboards and Atlassian organization administration. It documents 58 commands with flags and examples so an agent can construct the right `acli` invocation from a natural-language request.

The skill does not bundle the acli binary; it requires acli installed and authenticated (via OAuth, API token or admin API key). It also carries explicit safety guidance for destructive operations and org-wide admin commands. The repo has no LICENSE file.

## Installation

The README carries no `npx skills add` line and installs by cloning; the skills.sh listing command is `npx skills add peetzweg/acli-skill`. To install manually, clone into your agent's skills directory:

```bash
git clone https://github.com/peetzweg/acli-skill.git ~/.claude/skills/acli
git -C ~/.claude/skills/acli pull
```

OpenCode and GitHub Copilot use `~/.config/opencode/skills/acli` and `~/.copilot/skills/acli`. Install and authenticate the `acli` binary first (see the Atlassian install guide), then verify with `acli jira auth status`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| acli | 243 | Reference for the Atlassian CLI: Jira work items, projects, boards, sprints, filters, dashboards, admin and Rovo Dev. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Jira operations are exactly the kind of work an agent gets asked to do in natural language, and the failure mode is a wrong or half-recalled command that mutates the wrong work item. This skill converts "create a bug in project TEAM" into the correct `acli jira workitem create` flags, and "deactivate this user" into an org-wide operation with a mandated confirmation step.

The skill's safety model is its strongest asset for a Hermes agent: destructive commands are enumerated (workitem delete, project delete, admin user delete), bulk targeting is expected to be shown before applying, and org-admin commands require fresh confirmation in the current turn. An agent loading these rules is far less likely to blow through a destructive Jira or admin operation unattended.

It also captures the mechanical patterns agents otherwise relearn every session: output formats (`--json`, `--csv`), bulk targeting (`--key`, `--jql`, `--from-file`), pagination (`--limit`, `--paginate`) and JSON template round-trips for create and edit commands.

## Usage

| You say | What happens |
|---|---|
| "Create a bug in project TEAM" | Builds `acli jira workitem create` with the right flags. |
| "Find my in-progress issues" | Runs `acli jira workitem search` with a JQL query. |
| "Transition KEY-123 to Done" | Runs the workitem transition command after confirming. |
| "List sprints on board 42" | Runs `acli jira board list-sprints`. |
| "Bulk assign these issues" | Targets items via `--key` or `--from-file`. |
| "Deactivate a managed user" | Flags the org-wide blast radius and confirms first. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/peetzweg/acli-skill/main/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory, then verify the acli binary is available with `acli --help`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| acli | Warn | Pass | Pass |

The single sampled listing carries 2 Pass, 1 Warn and 0 Fail across the three scanners, with the Warn in the Gen Agent Trust Hub column. Treat it as a thin reference layer over an already-authenticated acli binary rather than a source of executable code.

## Limitations

- Snapshot data, verified 2026-12-25: 243 combined installs across 1 indexed listing; 11 GitHub stars; no LICENSE file; last pushed 2026-04-21. Counts drift over time.
- The skill does not bundle the acli binary; you must install and authenticate it before the skill is useful.
- No LICENSE file means reuse terms are unspecified; treat it as source-available until you confirm otherwise.
- Destructive acli commands (delete, deactivate) are documented, and the skill instructs the agent to confirm before running them.
- The repo is small (4 files) and updated infrequently, so command coverage tracks the acli version it was written against.

## Related

- [Atlassian MCP Server - Official Remote MCP Setup](/hermes/skills/catalog/atlassian-atlassian-mcp-server-setup)
- [Anti-Slop - AI Copywriting Quality Skill](/hermes/skills/catalog/anti-slop-setup)
- [Arco Design Skill - React and Vue Component Reference Setup](/hermes/skills/catalog/arco-design-arco-design-skill-setup)
- [Auth0 Agent Skills - Identity and OAuth Setup](/hermes/skills/catalog/auth0-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Authenticate with OAuth (`acli jira auth login --web`) for interactive use; reserve API tokens for CI.
- Never inline a token; use `$API_TOKEN` or `$API_KEY` environment variables.
- Prefer `--json` output to verify targets before applying destructive changes.
- Do not combine `--yes` with destructive bulk operations unless explicitly requested.
- Treat `acli admin` commands as a separate tier: enumerate targets and re-confirm each turn.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
