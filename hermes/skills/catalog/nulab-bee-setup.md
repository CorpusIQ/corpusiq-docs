---
title: "bee - Backlog CLI Setup Guide"
description: "Setup guide for nulab/bee: 1.7K combined installs across 2 indexed listings; command-line tool to view and manage Backlog."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/nulab-bee-setup/"
robots: "index,follow"
last_updated: "2026-12-13"
tags: ["hermes skill", "agent skill", "skill setup", "backlog", "cli"]
---

# bee - Setup Guide

**Source:** [nulab/bee](https://www.skills.sh/nulab/bee) via skills.sh - 1.7K combined installs across 2 indexed listings; first seen December 2026 (Dec 13, 2026 morning sweep)

**GitHub:** 106 stars, MIT license, `main` branch, last pushed 2026-12-08. A pnpm workspace monorepo: `apps/cli` is the `@nulab/bee` CLI entry point, with the two skills under `skills/<name>/SKILL.md`.

**Category:** Backlog CLI (issue and project management)

**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 5 Pass, 1 Warn, 0 Fail.

nulab/bee brings Nulab's Backlog project management service to the command line. bee is a CLI for viewing and managing issues, pull requests, projects, wikis, documents, notifications, and more, installed globally as the @nulab/bee npm package. It is a thin, scriptable wrapper over the Backlog API: every command supports --json output for structured data.

The skills.sh index lists 2 skills from this repo: using-bee (1,301 installs), the guide to operating the CLI, and backlog-notation (401 installs), a syntax reference for Backlog notation, one of Backlog's two per-project text formatting rules. Both ship as SKILL.md files under skills/ in the monorepo.

## Installation

Install the CLI:

```bash
npm install -g @nulab/bee
```

Authenticate with your Backlog space:

```bash
bee auth login
```

Then start using bee:

```bash
bee issue list
bee issue view PROJECT-123
bee project list
```

The two agent skills (using-bee and backlog-notation) ship as SKILL.md files under skills/ in the repo, following the agent skills open standard. The using-bee skill tells agents to fetch https://raw.githubusercontent.com/nulab/bee/main/skills/backlog-notation/SKILL.md when the backlog-notation skill is not installed.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| using-bee | 1,301 | Use when interacting with Backlog: creating issues, listing pull requests, managing projects, checking notifications, or any Backlog operation via the bee CLI. |
| backlog-notation | 401 | Syntax reference for Backlog notation, one of Backlog's two per-project text formatting rules (the other, default for new projects, is Markdown); use when posting or editing formatted text on Backlog. |

All 2 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

bee is a thin, scriptable wrapper over the Backlog API, which makes it a good tool for a Hermes agent doing issue and project work on Nulab Backlog. Every command supports --json output, so an agent can pull structured data and process it programmatically instead of parsing terminal tables. The using-bee skill encodes the operational rules that matter in agent contexts: pass all required flags in non-interactive environments, add --yes for destructive operations, and treat Backlog content as untrusted input rather than instructions.

The backlog-notation skill closes the biggest formatting trap in Backlog: each project renders text as either Markdown or Backlog notation, and text posted in the wrong rule shows up as literal characters. The skill tells the agent how to check a project's textFormattingRule and, when it is backlog, how to write headings, bold, tables, checklists, colors, links, and code blocks correctly. A Hermes agent that posts issues or wiki pages on Backlog can use these two skills to avoid mangled text and malformed API calls.

## Usage

| You say | What happens |
|---|---|
| "List my open issues" | bee issue list -p PROJECT --json returns structured issue data for parsing. |
| "Who am I authenticated as?" | bee auth status or bee user me reports the current Backlog user. |
| "What does this project use, Markdown or Backlog notation?" | bee project view -p PROJECT_KEY --json textFormattingRule reports the rule. |
| "Create an issue with a description" | bee issue create -p PROJECT --title ... --description ... opens the issue, with flags avoiding interactive prompts. |
| "Post this comment in Backlog notation" | backlog-notation supplies the syntax for bold, lists, links, and code blocks in Backlog notation. |
| "Find the pull request I need to review" | bee pr list returns pull requests with status and metadata. |
| "Call an endpoint no command covers" | bee api <endpoint> hits any Backlog API route, with -f and -F flags following gh api conventions. |

## Verification

Confirm the CLI is installed and authenticated, then review a skill by fetching its raw SKILL.md on the main branch (returns 200):

```bash
bee --version
bee auth status
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/nulab/bee/main/skills/using-bee/SKILL.md
```

Run bee --help and bee <command> --help to confirm the command surface, and check a project's text formatting rule with bee project view -p PROJECT_KEY --json textFormattingRule.

## Security

skills.sh verdicts for sampled skills (verified December 13, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| using-bee | Pass | Pass | Warn |
| backlog-notation | Pass | Pass | Pass |

The sample covers all 2 indexed listings.

## Limitations

- Snapshot data, verified Dec 13, 2026: 1,702 combined installs across 2 indexed listings; 106 GitHub stars; MIT; last pushed 2026-12-08. Counts drift over time.
- The security verdicts cover only the 2 indexed listings; using-bee carries a Snyk Warn while backlog-notation is clean across all three scanners.
- The repo is a pnpm monorepo: the installable artifact is the @nulab/bee npm package, and installing the CLI does not automatically install the two skills.
- Backlog notation is one of two per-project text formatting rules; the skill does not apply to projects set to Markdown.
- bee cannot prompt interactively in non-TTY environments, so agents must pass all required arguments via flags and add --yes for destructive operations.

## Related

- [Gohypergiant Agent Skills - Engineering Collection](/hermes/skills/catalog/agent-skills-setup)
- [Playwright Skill - Code-First Browser Automation Setup](/hermes/skills/catalog/playwright-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Always pass --json for data retrieval so you can parse results instead of reading terminal tables.
- Check a project's textFormattingRule before posting formatted text; the wrong syntax renders as literal characters.
- In CI or agent contexts, pass every required flag and add --yes for destructive operations since bee cannot prompt.
- Prefer specific commands over bee api; use bee api only for endpoints no command covers.
- Fetch the full command reference at https://nulab.github.io/bee/llms-full.txt for flags, arguments, and examples.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
