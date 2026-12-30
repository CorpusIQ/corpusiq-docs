---
title: "Codex Skills - Engineering, Product and Review Setup"
description: "jmerta/codex-skills: 1.0K combined installs across 30 listings; engineering, product, documentation, review and operations workflows for Codex."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jmerta-codex-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "codex", "git workflow", "code review", "engineering"]
---

# Codex Skills - Setup Guide

**Source:** [jmerta/codex-skills](https://www.skills.sh/jmerta/codex-skills) via skills.sh - 1.0K combined installs across 30 indexed listings; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 132 stars, MIT license, `main` branch, last pushed 2026-08-18, flat one-folder-per-skill layout (`<skill>/SKILL.md`), 120 files.
**Category:** Engineering, product, documentation and review workflows for Codex, with a CLI installer
**Quality Tier:** 🟠 Orange. 20 of 30 sampled skills, 3 scanners each: 51 Pass, 7 Warn, 2 Fail.

jMerta's codex-skills is a catalog of reusable engineering, product, documentation, review and operations workflows for Codex, installed through its own CLI (`npx codex-skills install <name>`) rather than the skills CLI. The repository publishes 20 skills; skills.sh indexes 30 listings.

The index outruns the published catalog. Eight listings (agents-md, coding-guidelines-gen, coding-guidelines-verify, create-cli, plan-work, sessions-to-blog, ui-ux-pro-max and video-transcript-downloader) were retired in the August 2026 catalog refresh, and two more (brave-search, oracle) are also absent from the current tree, though skills.sh still counts them.

## Installation

The CLI requires Node.js 18 or newer:

```bash
npx codex-skills install bug-triage
npx codex-skills install-all
npx codex-skills install bug-triage --dir .agents/skills
```

Run `npx codex-skills list` to browse the catalog or `npx codex-skills help` for the full reference. The README carries no `npx skills add` line; the skills.sh listing command is `npx skills add jmerta/codex-skills`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ui-ux-pro-max | 229 | Design, build or refine frontend UI/UX: layouts, components, visual systems, typography, color and UX patterns. Retired, no longer published. |
| vps-checkup | 184 | Read-only health, security, network, update, backup and Docker audit of an Ubuntu VPS over SSH, with an evidence-based report. |
| release-notes | 47 | Draft release notes and changelog entries from commits, tags, branches or merged PRs, surfacing breaking changes and migrations. |
| bug-triage | 46 | Reproduce, diagnose and root-cause a bug or failing build, isolating the shared cause and the smallest relevant change. |
| regex-builder | 44 | Create, debug, explain and optimize a regular expression, verifying matches, captures and backtracking risk in the target runtime. |
| agents-md | 42 | Create or update root and nested AGENTS.md files documenting scoped conventions, module maps and cross-domain workflows. Retired, no longer published. |
| dependency-upgrader | 39 | Update and migrate Java, Kotlin, Gradle, Maven, Node or TypeScript dependencies and audit them for CVEs. |
| plan-work | 37 | Plan work before coding: repo research, options and risks, then clarifying questions before proposing a plan. Retired, no longer published. |
| commit-work | 36 | Stage changes, split work into logical commits and craft a commit message that follows repo conventions. |
| docs-sync | 35 | Update documentation after code changes, audit doc drift, and prepare README, API, runbook or release docs. |
| ci-fix | 35 | Diagnose and fix failing GitHub Actions checks, using gh for Actions logs and verifying fixes locally. |
| coding-guidelines-gen | 34 | Generate nested AGENTS.md coding guidelines per module and set up missing formatters and linters. Retired, no longer published. |
| branch-cleaner | 33 | List, audit and prune stale, merged or gone-upstream Git branches, deleting only explicitly authorized ones. |
| video-transcript-downloader | 32 | Download videos, audio, subtitles and paragraph transcripts from YouTube and other yt-dlp sites. Retired, no longer published. |
| coding-guidelines-verify | 32 | Verify changes follow nearest-scoped AGENTS.md rules, auto-fix formatting and report violations. Retired, no longer published. |

The remaining 15 indexed listings range from 3 to 30 installs.

Six of the tabled listings (ui-ux-pro-max, agents-md, plan-work, coding-guidelines-gen, coding-guidelines-verify and video-transcript-downloader) are retired; their Use For text is drawn from the last published catalog entry before removal.

## Why This Matters for Hermes Agents

Codex discovers skills in `~/.agents/skills/` and repo-local `.agents/skills/`, so an agent can drop these workflows in and invoke them by name or by describing the task. The review skills are the most distinctive: five evidence-based reviewers (architecture, backend, frontend, security, test coverage) that report only reachable regressions introduced by a diff rather than generic advice.

The catalog also covers the whole change lifecycle, from branch cleanup and commit splitting through PR creation, release notes and dependency upgrades. Each skill verifies its own smallest change and requires explicit authorization before destructive or external actions, which suits a builder gating merges.

## Usage

| You say | What happens |
|---|---|
| "Draft the release notes for this tag" | Loads release-notes and resolves the Git range to surface breaking changes and migrations. |
| "Fix the failing GitHub Actions check" | Loads ci-fix, pulls Actions logs with gh and verifies the fix locally. |
| "Review this backend change before I open a PR" | Loads review-backend-change and reports only reachable regressions across the call chain. |
| "Bump these dependencies and audit for CVEs" | Loads dependency-upgrader and applies small verified upgrades with a vulnerability check. |
| "Split my working changes into logical commits" | Loads commit-work and stages only intended files or hunks, following repo conventions. |
| "Clean up stale branches" | Loads branch-cleaner and prunes only explicitly authorized stale, merged or gone-upstream branches. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/jmerta/codex-skills/main/bug-triage/SKILL.md | head -8
```

After installing, confirm the skill landed in `~/.agents/skills/` (or the `--dir` target) and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ui-ux-pro-max | Pass | Pass | Pass |
| vps-checkup | Pass | Pass | Pass |
| release-notes | Pass | Pass | Warn |
| bug-triage | Pass | Pass | Pass |
| regex-builder | Pass | Pass | Pass |
| agents-md | Pass | Pass | Pass |
| dependency-upgrader | Pass | Pass | Warn |
| plan-work | Pass | Pass | Pass |
| commit-work | Pass | Pass | Pass |
| docs-sync | Pass | Pass | Pass |
| ci-fix | Pass | Pass | Warn |
| coding-guidelines-gen | Fail | Pass | Pass |
| branch-cleaner | Pass | Pass | Warn |
| video-transcript-downloader | Pass | Pass | Warn |
| coding-guidelines-verify | Fail | Pass | Pass |
| rebase-assistant | Pass | Pass | Pass |
| create-pr | Pass | Pass | Warn |
| sessions-to-blog | Pass | Pass | Pass |
| create-cli | Pass | Pass | Pass |
| brave-search | Pass | Pass | Warn |

The sample covers 20 of 30 indexed listings with 51 Pass, 7 Warn and 2 Fail across the three scanners. The two Fail cells land in the Gen Agent Trust Hub column for coding-guidelines-gen and coding-guidelines-verify, both retired skills that no longer ship. The other 10 listings were not sampled.

## Limitations

- Snapshot data, verified 2026-12-29: 1,044 combined installs across 30 indexed listings; 132 GitHub stars; MIT; last pushed 2026-08-18. Counts drift over time.
- The install index outruns the tree: 30 listings are indexed but the repository publishes 20 skills. Eight listings were retired in the 3.0.0 refresh and two more (brave-search, oracle) are absent from the current tree.
- Only 20 of the 30 indexed listings carry a sampled security verdict; the rest are unreviewed here.
- The CLI is the documented installer, not the skills CLI, so the `npx skills add` path is not the README install route.
- Requires Node.js 18 or newer for the installer.

## Related

- [Altair Agent Dev Kit - Skills, Rules and Hooks Setup](/hermes/skills/catalog/nextaltair-altairs-agent-dev-kit-setup)
- [Dot Agent Skills - Coding Agent Workflow Setup](/hermes/skills/catalog/siviter-xyz-dot-agent-setup)
- [Agent Skills Standard - Coding Standards Suite Setup](/hermes/skills/catalog/hoangnguyen0403-agent-skills-standard-setup)
- [Adrian Browning Agent Skills - PR Review and TDD Setup](/hermes/skills/catalog/adrianbrowning-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `npx codex-skills install <name>`; a short list routes more reliably.
- Restart Codex if a new or updated skill does not appear.
- Ask for the outcome, not the skill name; the description is the trigger.
- Prefer the review skills over generic advice when gating a PR; they report only reachable diff regressions.
- Skip the retired listings; they carry install counts but no longer ship in the repository.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
