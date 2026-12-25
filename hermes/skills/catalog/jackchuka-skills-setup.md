---
title: "Jackchuka Skills - GitHub Chores and Daily Loop Setup"
description: "jackchuka/skills: 0.4K combined installs across 34 listings; agent skills for GitHub chores, code review and the daily work loop."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jackchuka-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "github", "code review", "productivity"]
---

# Jackchuka Skills - Setup Guide

**Source:** [jackchuka/skills](https://www.skills.sh/jackchuka/skills) via skills.sh - 0.4K combined installs across 34 indexed listings; first seen Dec 25, 2026 (morning sweep)
**GitHub:** 15 stars, MIT license, `main` branch, last pushed 2026-12-14, one flat `SKILL.md` per skill at the repo root with references and helper scripts, 116 files.
**Category:** GitHub chores, code review and the daily work loop (dependency triage, releases, meetings, Slack and calendar).
**Quality Tier:** 🟡 Yellow. 20 of 34 sampled skills, 3 scanners each: 49 Pass, 11 Warn, 0 Fail.

jackchuka/skills is a "lazy engineer's toolkit" that turns repeatable workflows into one prompt. Each folder is a self-contained `SKILL.md` with the procedure, the tools it needs and the points where it must stop and ask before acting. Skills install into Claude Code, Copilot, Cursor, Codex and Gemini CLI.

The suite clusters around prefixes: `claude-` (config and skill auditing), `dev-` (design and code quality), `gh-` (GitHub repos, PRs, issues, releases), `git-` (local commits), `gws-` (Google Workspace via the gws CLI) and `p-` (personal productivity: Slack, calendar, notes, blog). Some skills ship helper scripts, and the `p-*` skills read personal values like your name or Slack channel from `~/.config/skillctx/config.json`.

## Installation

With the GitHub CLI (`gh` v2.90.0 or later):

```bash
gh skill install jackchuka/skills
gh skill install jackchuka/skills gh-dep-pr-triage
gh skill install jackchuka/skills --all --agent claude-code --scope user
```

With the skills CLI:

```bash
npx skills add jackchuka/skills
npx skills add jackchuka/skills --skill gh-dep-pr-triage
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| restaurant-search | 224 | Search Japanese restaurants via the `hpp` CLI (HotPepper Gourmet API). |
| dev-code-quality | 14 | Systematic codebase quality scan for duplication, redundancy and refactoring targets. |
| claude-skill-spec-audit | 14 | Audit SKILL.md files against the agentskills.io spec and house conventions. |
| claude-skill-prereq-audit | 14 | Scan skills for required CLIs, MCP servers and auth; check the environment. |
| claude-permissions-audit | 14 | Review and reorganize Claude Code permission settings across config files. |
| git-conventional-commit | 13 | Create Conventional Commits v1.0.0 compliant commit messages. |
| gh-oss-release-prep | 13 | OSS release preparation checklist before making a repo public. |
| gh-oss-release | 12 | Create GitHub releases across multiple repos with semver recommendations. |
| dev-new-tool | 12 | End-to-end workflow from a new tool idea to a working MVP. |
| project-namer | 11 | Name a project, repo or tool with a memorable, unique name. |
| software-design | 10 | Index-only listing; no counterpart in the current tree. |
| gws-meeting-scheduler | 10 | Schedule meetings between people via the `gws` CLI (Google Calendar). |
| dev-cli-consistency-audit | 9 | Review a CLI tool's argument naming, flags, help text and README alignment. |
| gh-dep-pr-triage | 6 | Triage and fix dependency update PRs (Renovate, Dependabot). |
| p-news-briefing | 4 | Aggregate recent news and build a briefing on any topic. |
| p-ego-search | 4 | Search mentions of you across Slack, Fireflies and GitHub. |
| gh-issue-report | 4 | Investigate and file GitHub bug reports, deduplicating first. |
| dev-software-design | 4 | Software design principles and architecture patterns (SOLID, DDD, coupling). |
| claude-skill-orchestration-audit | 4 | Audit skills for agentic orchestration quality and subagent dispatch. |

The remaining 15 indexed listings range from 1 to 3 installs.

## Why This Matters for Hermes Agents

Engineering chores repeat: triage a dependency PR backlog, cut releases across a dozen repos, check a repo before making it public, write a standup from yesterday's activity. Explaining those steps to an agent every session is slow and varies from run to run; these skills pin the procedure, the required tools and the confirmation points.

The design is unusually disciplined for a personal toolkit: every SKILL.md follows the agentskills.io spec, is validated in CI, states its prerequisites in a `compatibility` field, and lists the side effects that need confirmation before acting. That makes the suite a good fit for a Hermes agent that must stop and ask before destructive or outward-facing actions.

The `p-*` skills keep personal values out of the skill by reading a config file, so the same skill works across machines without hard-coding a name or Slack channel. Builders adopting these patterns get production-grade hygiene (spec compliance, prereq checks, confirmation points) alongside the workflows themselves.

## Usage

| You say | What happens |
|---|---|
| "Triage the open Renovate PRs" | Loads gh-dep-pr-triage and reviews which dependency PRs are mergeable. |
| "Commit my changes" | Loads git-conventional-commit and writes a Conventional Commits message. |
| "Prepare this repo for open source" | Loads gh-oss-release-prep and runs the OSS release checklist. |
| "Schedule a 1:1 with Alice" | Loads gws-meeting-scheduler and finds a time via the gws CLI. |
| "What did I do today" | Loads p-daily-report and assembles a status update. |
| "Find a restaurant in Shibuya" | Loads restaurant-search and queries the HotPepper Gourmet API. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/jackchuka/skills/main/restaurant-search/SKILL.md | head -8
```

After installing, run `claude-skill-prereq-audit` to check that the CLIs, MCP servers and auth each installed skill needs are present.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| restaurant-search | Pass | Pass | Warn |
| dev-code-quality | Pass | Pass | Pass |
| claude-skill-spec-audit | Pass | Pass | Pass |
| claude-skill-prereq-audit | Warn | Warn | Pass |
| claude-permissions-audit | Pass | Pass | Pass |
| git-conventional-commit | Pass | Pass | Pass |
| gh-oss-release-prep | Pass | Pass | Pass |
| gh-oss-release | Pass | Pass | Warn |
| dev-new-tool | Pass | Pass | Warn |
| project-namer | Pass | Pass | Pass |
| software-design | Pass | Pass | Pass |
| gws-meeting-scheduler | Pass | Pass | Warn |
| dev-cli-consistency-audit | Pass | Pass | Pass |
| gh-dep-pr-triage | Pass | Pass | Warn |
| p-news-briefing | Pass | Pass | Warn |
| p-ego-search | Pass | Pass | Warn |
| gh-issue-report | Pass | Pass | Warn |
| dev-software-design | Pass | Pass | Pass |
| claude-skill-orchestration-audit | Pass | Pass | Pass |
| p-slack-triage | Pass | Pass | Warn |

The sample covers 20 of 34 indexed listings with 49 Pass, 11 Warn and 0 Fail across the three scanners. The Warn cells are mostly Snyk results, with claude-skill-prereq-audit carrying the only Gen Agent Trust Hub and Socket Warns; no Fail verdicts are recorded. The other 14 listings were not sampled, so check their skills.sh pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-25: 435 combined installs across 34 indexed listings; 15 GitHub stars; MIT; last pushed 2026-12-14. Counts drift over time.
- The software-design listing (10 installs) has no directory in the current tree; dev-software-design is the prefixed equivalent.
- The README header counts 32 skills while skills.sh indexes 34 listings and the repo carries 33 skill directories.
- Many skills need external CLIs and MCP servers (gh, gws, Slack MCP); run claude-skill-prereq-audit after installing.
- Only 20 of 34 listings carry a sampled security verdict above; the rest are unreviewed here.

## Related

- [Fandhe Agent CLI Skills - Commit and PR Workflows](/hermes/skills/catalog/fandhe-agent-cli-skills-setup)
- [AI Marketing Skills - 24-Skill Operator Toolkit](/hermes/skills/catalog/ai-marketing-claude-code-skills-setup)
- [Claude Night Market - Claude Code Plugin Marketplace Setup](/hermes/skills/catalog/athola-claude-night-market-setup)
- [ClaudeKit Skills - Full Stack Agent Toolkit](/hermes/skills/catalog/claudekit-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the skills you need; `gh skill install` without a name prints the catalog for interactive picking.
- Run claude-skill-prereq-audit first on a fresh machine to surface missing CLIs, MCP servers and auth.
- The p-* skills resolve personal values from `~/.config/skillctx/config.json`; set them once and the skills work everywhere.
- Call a skill by slash command (for example /gh-oss-release-prep) or by plain language; both route from the description.
- Confirm side effects before running gh-oss-release or any skill that posts to Slack; the metadata.confirms field lists them.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
