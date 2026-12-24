---
title: "Aviary - AI Agent Platform Skills Setup"
description: "lsegal/aviary: 6.1K combined installs across 7 listings; a full AI assistant platform with agent skills for GitHub issue and email workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lsegal-aviary-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "github", "email", "ai assistant"]
---

# Aviary - Setup Guide

**Source:** [lsegal/aviary](https://www.skills.sh/lsegal/aviary) via skills.sh - 6.1K combined installs across 7 indexed listings; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 14 stars, MIT license, `main` branch, last pushed 2026-12-24, gh-* skills under `.agents/skills/<name>/SKILL.md`, plus `.claude/skills/commit` and `skills/<name>/SKILL.md` for gogcli and himalaya, 2,113 files.
**Category:** AI assistant platform skills (GitHub issue workflows, Google Workspace, email)
**Quality Tier:** 🟠 Orange. 7 of 7 sampled skills, 3 scanners each: 13 Pass, 6 Warn, 2 Fail.

Aviary is a full AI assistant platform from lsegal that connects your AI models to Slack, Signal, Discord and other channels. Agents chat by text or voice, run recurring jobs, and turn a chat into a workflow from the terminal or a browser tab.

Its seven indexed skills split into two groups: four gh-* skills that run complete GitHub workflows (issue creation, discussion answers, end-to-end issue fixes, and safe merges of external pull requests), plus three integration skills for git commits, Google Workspace via gogcli, and email via Himalaya.

## Installation

```bash
npx skills add lsegal/aviary
```

That is the skills.sh listing command; the README carries no npx install line of its own. The platform itself installs via Homebrew (`brew tap lsegal/aviary https://github.com/lsegal/aviary` then `brew install aviary`) or the release script:

```bash
curl -fsSL https://github.com/lsegal/aviary/releases/latest/download/install.sh | sh
```

The install script downloads the latest binary, verifies it against the release checksums, installs to ~/.local/bin, then runs `aviary install-skills` to install the gh-* skills (that step needs Node.js for npx). Pass `--skip-skills` or set AVIARY_SKIP_SKILLS=1 to skip the skills step.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| gh-fix | 1,530 | Fix a numbered GitHub issue end to end from an isolated clone: branch, linked draft PR, checkpoints, CI repair and merge. |
| gh-discuss | 1,523 | Answer a numbered GitHub Discussion thread read-only, posting one top-level reply or stopping without commenting. |
| gh-create | 1,520 | File a well-formed GitHub issue from a short request, with labels, assignment, embedded media and private-data scrubbing. |
| gh-safe-merge | 1,513 | Safely merge an unowned external pull request after a safety check for intent, security, supply chain and licensing. |
| commit | 4 | Stage and commit git changes with conventional prefixes. |
| himalaya | 3 | Manage email accounts and mailboxes through the local Himalaya CLI. |
| gogcli | 3 | Access Google Workspace through gogcli: Gmail, Calendar, Drive, Contacts and Tasks. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

Aviary packages complete multi-step GitHub workflows as single skills, so a Hermes agent can run an issue from request to merged pull request without re-deriving the steps each time. The gh-fix skill encodes the full loop: understand the issue, branch, open a linked draft PR, checkpoint progress, repair CI and merge.

The gh-discuss skill is deliberately read-only and never executes code or mutative git commands, which is a useful constraint to import when you want an agent that answers but never changes state. gh-safe-merge wraps a safety review (intent, security, supply chain, licensing) before anything runs.

For teams that keep agents connected to Slack, Signal or Discord, the platform layer matters too: Aviary hosts the agents, schedules recurring jobs and turns chats into workflows, while the skills define what those agents can actually do.

## Usage

| You say | What happens |
|---|---|
| "Fix issue #42 in owner/repo" | gh-fix branches, opens a linked draft PR, implements and tests the fix, repairs CI and merges. |
| "Answer discussion 7 in this repo" | gh-discuss reads the thread and repo, then posts one top-level reply or stops without commenting. |
| "File a GitHub issue from this bug report" | gh-create expands the request, applies labels, assigns it, embeds screenshots and scrubs private data. |
| "Merge this external PR safely" | gh-safe-merge runs its safety check, unblocks CI, makes only finishing changes and merges. |
| "Send this email through my Gmail" | gogcli or himalaya reads and sends through the configured account. |
| "Commit these changes" | commit stages and commits with a conventional prefix. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/lsegal/aviary/main/.agents/skills/gh-fix/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/lsegal/aviary/main/skills/himalaya/SKILL.md | head -12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| gh-fix | Pass | Warn | Fail |
| gh-discuss | Pass | Pass | Warn |
| gh-create | Pass | Pass | Warn |
| gh-safe-merge | Pass | Warn | Fail |
| commit | Pass | Pass | Pass |
| himalaya | Pass | Pass | Warn |
| gogcli | Pass | Pass | Warn |

The sample covers all 7 listings: 13 Pass, 6 Warn, 2 Fail. gh-fix and gh-safe-merge carry a Snyk Fail each, and those two are exactly the skills that create branches and merge on your behalf, so review their skills.sh pages before wiring them into an unattended loop.

## Limitations

- Snapshot data, verified 2026-12-24: 6,096 combined installs across 7 indexed listings; 14 GitHub stars; MIT; last pushed 2026-12-24. Counts drift over time.
- The gh-* skills target GitHub's own tooling and auth; they assume a gh CLI user and an agent that can push branches and open pull requests.
- The commit skill is duplicated in the tree (`.agents/skills/commit` and `.claude/skills/commit`); the .claude copy carries no frontmatter description.
- gogcli and himalaya need the Aviary skill runtime enabled and their own credentials (Google Workspace and email accounts).

## Related

- [Skybridge - MCP Apps Framework Setup](/hermes/skills/catalog/alpic-skybridge-setup)
- [Civitai Skills - Open Source Platform Dev Workflows](/hermes/skills/catalog/civitai-skills-setup)
- [Jess Agent Skills - GitHub Workflow Suite Setup](/hermes/skills/catalog/jssblck-agents-setup)
- [Worktrunk - Git Worktree Management Skill Setup](/hermes/skills/catalog/max-sixty-worktrunk-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install gh-fix and gh-safe-merge only where you also pin their permissions; they create branches, PRs and merges on your behalf.
- Use gh-discuss for read-only answering where you want no mutations at all.
- Pass `--skip-skills` to the Aviary installer if you only want the platform binary without the gh-* skills.
- Keep the install script's checksum verification; it is the release's integrity control.
- Review the gh-fix and gh-safe-merge skills.sh pages before wiring them into an unattended merge loop.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
