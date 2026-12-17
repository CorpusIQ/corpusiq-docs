---
title: "Notion CLI - Full Notion API from the Terminal Setup"
description: "4ier/notion-cli: 1.9K combined installs across 1 listing; single-binary Notion CLI covering pages, databases, blocks and search."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/4ier-notion-cli-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "notion", "cli", "productivity"]
---

# Notion CLI - Setup Guide

**Source:** [4ier/notion-cli](https://www.skills.sh/4ier/notion-cli) via skills.sh - 1.9K combined installs across 1 indexed listing; first seen Dec 16, 2026 (evening sweep)
**GitHub:** 247 stars, MIT license, `main` branch, last pushed 2026-07-18, a single SKILL.md at skills/notion-cli/SKILL.md.
**Category:** Notion workspace automation from the terminal
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

4ier/notion-cli is a single-binary command-line client for the full Notion API. The README positions it as "Like gh for GitHub, but for Notion," with 39 subcommands across pages, databases, blocks, comments, users, search and files, while the bundled SKILL.md advertises 50+ commands.

The skill (notion-cli) wraps that CLI for agents: read, create, update, query and manage Notion content programmatically without the browser. It is MIT open source, ships Windows builds, and authenticates with an internal integration token rather than browser OAuth, which the README contrasts with Notion's official ntn CLI (public beta, Linux/macOS only).

## Installation

Package managers and binary releases:

```bash
brew install 4ier/tap/notion-cli
go install github.com/4ier/notion-cli@latest
npm install -g @4ier/notion-cli
```

Windows via Scoop, and Docker:

```powershell
scoop bucket add 4ier https://github.com/4ier/scoop-bucket
scoop install notion-cli
```

```bash
docker run --rm -e NOTION_TOKEN ghcr.io/4ier/notion-cli search "meeting"
```

Or download a binary from GitHub Releases (Linux, macOS, Windows; amd64/arm64). Install the agent skill:

```bash
npx skills add 4ier/notion-cli
```

Authenticate with an internal integration token (stored at ~/.config/notion-cli/config.json, mode 0600) or the NOTION_TOKEN environment variable:

```bash
echo "ntn_xxxxx" | notion auth login --with-token
notion auth status
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| notion-cli | 1,949 | Read, create, update and query Notion pages, databases, blocks, comments, users and files from the terminal, covering the full API with 50+ commands. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

For agents, Notion is one of the most common integration targets, and browser automation is the slow path. notion-cli gives a Hermes agent a single binary that covers the full API with deterministic exit codes, schema-aware properties and JSON-on-pipe output, so pages, databases and blocks become ordinary command invocations.

The agent-friendly design is explicit in the README: JSON output when piped (no parsing layer), auto-detected property types, URL-to-ID resolution and no runtime dependencies. An agent can read a page as Markdown, append blocks from a file, or query a filtered database and pipe the result into jq without writing glue code.

The raw api escape hatch matters too: any Notion API endpoint not yet wrapped by a subcommand is still reachable, so the CLI never caps what the underlying API can do.

## Usage

| You say | What happens |
|---|---|
| `notion search "meeting notes"` | Searches the workspace for pages and databases matching the query. |
| `notion db query <db-id> --filter 'Status=Done' --sort 'Date:desc'` | Queries a database with human-friendly filters and sorting. |
| `notion page create <db-id> --db "Name=Weekly Review" "Status=Todo"` | Creates a page in a database with schema-aware properties. |
| `notion block list <page-id> --depth 3 --md` | Reads a page's content as Markdown. |
| `notion block append <page-id> --file notes.md` | Appends blocks to a page from a Markdown file. |
| `notion api GET /v1/users/me` | Calls the raw Notion API as an escape hatch. |

## Verification

Probe the skill before installing. The SKILL.md returns 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/4ier/notion-cli/main/skills/notion-cli/SKILL.md | head -12
```

JSON is emitted automatically when output is piped, so agent scripts can parse it with jq: `notion db query <id> | jq '.results[].properties.Name'`. On MSYS-based shells (Git Bash, MSYS2), API paths that start with / are rewritten to Windows paths; prefix with `MSYS_NO_PATHCONV=1` to disable the mangling.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| notion-cli | Pass | Pass | Warn |

The sample covers 1 of 1 indexed listings. notion-cli carries Pass on the Gen Agent Trust Hub and Socket, and Warn on Snyk.

## Limitations

- Snapshot data, verified 2026-12-16: 1,949 combined installs across 1 indexed listing; 247 GitHub stars; MIT license; last pushed 2026-07-18. Counts drift over time.
- Uses a long-lived internal integration token rather than OAuth; treat NOTION_TOKEN as a secret (the config file is written mode 0600).
- The README headline says 39 subcommands while the SKILL.md advertises 50+; both claim full Notion API coverage, so confirm the exact command set against the current release.
- Windows Git Bash/MSYS shells need MSYS_NO_PATHCONV=1 for API path arguments.
- Notion's official ntn CLI (public beta) is Linux/macOS only and OAuth-based; notion-cli is the open-source, Windows-capable alternative, but the two differ in API surface (ntn adds Notion Workers).

## Related

- [Notion Plugin - Official Claude Code Integration Setup](/hermes/skills/catalog/notion-plugin-setup)
- [Linear CLI - Issue Tracking from the Terminal](/hermes/skills/catalog/linear-cli-setup)
- [Gog CLI - Google Workspace Terminal Skills Setup](/hermes/skills/catalog/gogcli-setup)
- [gh-axi - Token-Efficient GitHub CLI for Agents](/hermes/skills/catalog/gh-axi-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Pipe output to jq for scriptable JSON; the CLI switches to JSON automatically when not a terminal.
- Paste Notion URLs directly as arguments; the CLI resolves page and database IDs from URLs.
- Use --md and --depth for Markdown round-trips when moving content between Notion and files.
- Set MSYS_NO_PATHCONV=1 in Git Bash before using the api command with slash-prefixed paths.
- Prefer the internal integration token flow (auth login --with-token) so scripts and agents share one long-lived credential.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
