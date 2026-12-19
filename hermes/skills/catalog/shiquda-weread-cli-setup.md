---
title: "WeRead CLI - Reading Data Tool and Skill Setup"
description: "shiquda/weread-cli: 0.4K combined installs across 1 listing; WeRead bookshelf, notes and reading stats CLI with agent skill support."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/shiquda-weread-cli-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "weread", "reading", "cli", "notes export"]
---

# WeRead CLI - Setup Guide

**Source:** [shiquda/weread-cli](https://www.skills.sh/shiquda/weread-cli) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 24 stars, no LICENSE file, `main` branch, last pushed 2026-07-21, one skill at `skills/weread/SKILL.md` with reference docs, plus a TypeScript CLI under `src/` (31 files).
**Category:** Reading data and CLI tools
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

WeRead CLI is a command-line tool for WeChat Read (WeRead), built on the officially supported API, for both humans and AI agents. It wraps bookshelf, notes, highlights, reviews, reading statistics and recommendations into a stable local `weread` command, so agents do not hand-write curl calls or memorize interface parameters. A companion skill guides the agent to prefer the CLI and explains field semantics, pagination and error handling.

The CLI is published to npm as `weread-agent-cli`, and the skill lives in the same repo at `skills/weread/`.

## Installation

```bash
npm install -g weread-agent-cli
npx skills add shiquda/weread-cli --yes
```

Confirm the command is available:

```bash
weread --version
weread doctor
```

First use needs an API key from https://weread.qq.com/r/weread-skills, saved with:

```bash
weread config set-key "wrk-..."
```

Credentials are stored in `~/.weread-cli/config.json`; the `WEREAD_API_KEY` environment variable takes precedence.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| weread | 409 | Searching books, inspecting the shelf, exporting notes and highlights, reading stats, reviews and recommendations via the weread CLI. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Personal reading data is a common agent request: find a book, pull highlights, summarize reading time, or export notes. This tool turns that into a stable local command over the official API, and the skill gives the agent the correct CLI abstractions and domain rules so it calls the command rather than improvising curl. The `--json` output mode is designed for agents and scripts, with human-readable output for terminals.

For a builder agent that maintains a knowledge base or summarizes a user's reading, the notes and highlights export is the standout capability: markdown export lands straight into a note store.

## Usage

| You say | What happens |
|---|---|
| "Search WeRead for a book" | weread search returns matches in book scope. |
| "Export my highlights for this book" | weread notes export writes a markdown file. |
| "What is my reading time this month?" | weread readdata summary returns monthly stats. |
| "List my bookshelf" | weread shelf list shows the shelf. |
| "Recommend some books" | weread discover recommend returns suggestions. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/shiquda/weread-cli/main/skills/weread/SKILL.md | head -8
```

After installing, run `weread doctor` to confirm configuration, and `weread --json search` for a live connectivity check.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| weread | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings. All three scanners return Pass. The tool stores the API key locally in `~/.weread-cli/config.json`; keep that file private.

## Limitations

- Snapshot data, verified 2026-12-19: 409 combined installs across 1 indexed listing; 24 GitHub stars; no LICENSE file; last pushed 2026-07-21. Counts drift over time.
- There is no LICENSE file in the repo; treat the code as unlicensed until the author clarifies.
- The CLI and README are Chinese-first; English readers rely on the skill and command help.
- Personal data requires a WeRead API key; setup is a prerequisite for anything beyond search.
- The skill depends on the published npm CLI package `weread-agent-cli`.

## Related

- [belt CLI - Cloud Platform Control for Agents](/hermes/skills/catalog/belt-cli-setup)
- [Groundcover CLI - Observability API Setup Guide](/hermes/skills/catalog/groundcover-cli-setup)
- [Vibe Notion - Notion Agent CLI and Bot Setup](/hermes/skills/catalog/devxoul-vibe-notion-setup)
- [DingTalk Workspace CLI - Setup Guide](/hermes/skills/catalog/dingtalk-workspace-cli-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use `--json` for agent or script parsing; keep human-readable output for terminals.
- Write large exports to a file, then summarize in chat instead of dumping raw output.
- Run `weread doctor` before use to confirm configuration.
- Keep the API key out of prompts; use `weread config set-key` or the environment variable.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
