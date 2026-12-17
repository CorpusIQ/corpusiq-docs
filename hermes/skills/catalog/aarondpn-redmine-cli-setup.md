---
title: "Redmine CLI - Issue Tracking from the Terminal Setup"
description: "aarondpn/redmine-cli: 0.3K combined installs across 1 listing; Redmine CLI with agent skill and MCP integration for issues and time entries."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/aarondpn-redmine-cli-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "redmine", "issue tracking", "mcp"]
---

# Redmine CLI - Setup Guide

**Source:** [aarondpn/redmine-cli](https://www.skills.sh/aarondpn/redmine-cli) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 16, 2026 (evening sweep)
**GitHub:** 76 stars, MIT license, `main` branch, last pushed 2026-12-15, SKILL.md at skills/redmine-cli/SKILL.md alongside a built-in MCP server, .claude-plugin, .codex-plugin and a Gemini extension.
**Category:** Redmine issue tracking and project management from the terminal
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 1 Warn, 1 Fail.

aarondpn/redmine-cli is a Go command-line interface for Redmine project management covering issues, epics, subtasks, time entries, wiki pages, versions, memberships, projects, users and groups. It ships an Agent Skill (the open SKILL.md standard, supported by 35+ agents) and a built-in MCP server, both vendor-neutral.

The MCP server exposes the same operations as typed tool calls, read-only by default with per-group and per-tool allow- and deny-lists; the skill teaches the CLI's output formats, name resolution, pagination and common workflows.

## Installation

```bash
brew install aarondpn/tap/redmine
```

Install script (macOS, Linux):

```bash
curl -fsSL https://raw.githubusercontent.com/aarondpn/redmine-cli/main/install.sh | bash
```

PowerShell (Windows):

```powershell
irm https://raw.githubusercontent.com/aarondpn/redmine-cli/main/install.ps1 | iex
```

Or download a binary from GitHub Releases. Update with `redmine update`.

Install the agent skill, or wire the MCP server into a host:

```bash
npx skills add aarondpn/redmine-cli
```

```bash
redmine mcp serve
```

Claude Code: `/plugin marketplace add aarondpn/redmine-cli` then `/plugin install redmine`. Codex CLI: `codex plugin marketplace add aarondpn/redmine-cli` then install Redmine from the added marketplace. Gemini CLI: `gemini extensions install https://github.com/aarondpn/redmine-cli`.

Getting started:

```bash
redmine auth login
redmine issues list
redmine issues view 123
redmine time log
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| redmine-cli | 345 | Drive Redmine from the CLI: create, list, update, close and search issues, epics and subtasks, log time, read and edit wiki pages, and manage versions, memberships, projects, users and groups. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Teams on self-hosted Redmine often lack a programmatic path into their tracker. redmine-cli gives an agent full issue, time entry, wiki and membership coverage from the terminal, with a built-in MCP server that exposes the same operations as typed tool calls.

For Hermes builders, the two integration modes are the point: install the skill for a CLI-teaching agent, or run redmine mcp serve for a host that prefers typed tools. The MCP server is read-only by default with per-group and per-tool allow- and deny-lists, so an agent can be scoped to read issues before it is allowed to write.

Deterministic output also matters: -o json and the built-in --jq filter make issue lists and status fields parseable, and errors arrive on stderr as a single-line JSON envelope with a non-zero exit code, which is exactly the contract a scripted agent needs.

## Usage

| You say | What happens |
|---|---|
| `redmine auth login` | Configures the Redmine server URL and API key. |
| `redmine issues list` | Lists issues for the current project. |
| `redmine issues view 123` | Shows a specific issue. |
| `redmine time log` | Logs a time entry. |
| `redmine issues list --project myproject --jq '.[].id'` | Emits machine-readable JSON filtered by a jq expression. |
| `redmine mcp serve` | Starts the built-in MCP server for a typed-tool host. |

## Verification

Probe the skill before installing. The SKILL.md returns 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/aarondpn/redmine-cli/main/skills/redmine-cli/SKILL.md | head -12
```

Output formats: -o json prints machine-readable JSON and -q/--jq filters it; errors go to stderr as a single-line JSON envelope with a non-zero exit code.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| redmine-cli | Fail | Pass | Warn |

The sample covers 1 of 1 indexed listings. redmine-cli carries Fail on the Gen Agent Trust Hub, Pass on Socket and Warn on Snyk. The Fail cell is on the Gen Agent Trust Hub; review its report on skills.sh before production use.

## Limitations

- Snapshot data, verified 2026-12-16: 345 combined installs across 1 indexed listing; 76 GitHub stars; MIT license; last pushed 2026-12-15. Counts drift over time.
- The Gen Agent Trust Hub returns Fail for this skill; re-check before relying on it.
- The MCP server is read-only by default; write tools must be enabled per group or per tool with allow- and deny-lists.
- Requires a Redmine server and API key; local E2E testing covers Redmine 4.2, 5.1, 6.1 and 7.0.
- The CLI is broad (issues, wiki, time, projects, users, groups); the skill teaches the non-obvious parts rather than replacing the docs.

## Related

- [Linear CLI - Issue Tracking from the Terminal](/hermes/skills/catalog/linear-cli-setup)
- [gh-issue-sync - Local Markdown GitHub Issues Sync](/hermes/skills/catalog/gh-issue-sync-setup)
- [Linear CLI Skills - Linear.app Agent Skills Suite](/hermes/skills/catalog/linear-cli-skills-setup)
- [Gog CLI - Google Workspace Terminal Skills Setup](/hermes/skills/catalog/gogcli-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use --jq to pipe issue lists into scripts; strings print raw, everything else as JSON.
- Keep write tools gated with deny-lists until you trust the agent's issue-editing workflow.
- Paste a Redmine URL like .../issues/123 to trigger the skill automatically.
- Run redmine update to refresh the binary; releases ship signed attestations.
- Check the AI Agent Integration guide for host-specific MCP snippets (Claude Desktop, Cursor, Zed, VS Code).

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
