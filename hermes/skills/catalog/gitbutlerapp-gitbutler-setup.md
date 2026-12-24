---
title: "GitButler - Git Client and Agent Skills Setup"
description: "gitbutlerapp/gitbutler: 1.2K combined installs across 9 listings; internal dev skills for the GitButler client, its but CLI, and UI tests."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/gitbutlerapp-gitbutler-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "git", "version control", "cli"]
---

# GitButler - Setup Guide

**Source:** [gitbutlerapp/gitbutler](https://www.skills.sh/gitbutlerapp/gitbutler) via skills.sh - 1.2K combined installs across 9 indexed listings; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 22,133 stars, NOASSERTION license, master branch, last pushed 2026-12-24, skills under .agents/skills/name/SKILL.md plus crates/but/skill/ and crates/but-agentlog/skill/, 5,845 files.
**Category:** Version control client skills (GitButler but CLI and internal dev tooling)
**Quality Tier:** 🟠 Orange. 9 of 9 sampled skills, 3 scanners each: 21 Pass, 0 Warn, 3 Fail.

GitButler is a Git-based version control client with a desktop app and a but CLI, built on Tauri, Rust, and Svelte. Its nine indexed listings are internal development skills for the GitButler repository itself: they document how to drive the but CLI, its Ratatui and GPUI test tooling, design-token sync from Figma, and branch context capture.

The skills sit outside a conventional skills/ root, split between .agents/skills/ and crate-local skill directories. Two listings, lite-screenshots and lite-render-perf, carry install counts but have no matching directory or SKILL.md in the current tree.

## Installation

The README carries no npx skills add line. The skills.sh listing command is:

```bash
npx skills add gitbutlerapp/gitbutler
```

The README documents GitButler itself rather than skill installation, covering the desktop app, the but CLI, stacked and parallel branches, an undo timeline, forge integrations, and AI-assisted commit messages. The skills are developer-facing instructions for working inside the GitButler repo, not a general-purpose user skill collection.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| but | 937 | Commit, push, branch, and manage version control with GitButler. |
| tui-tests | 63 | Add or modify tests for GitButler's Ratatui TUIs. |
| cli-commands | 60 | Add or modify CLI commands (but commands) under crates/but/src. |
| but-performance-tests | 42 | Create, change, run, or debug shell-based but CLI performance scenarios. |
| lite-screenshots | 33 | No counterpart in the current tree; the install index lists it but no directory or SKILL.md exists in the repo. |
| lite-render-perf | 33 | No counterpart in the current tree; the install index lists it but no directory or SKILL.md exists in the repo. |
| gpui-screenshots | 23 | See, click through, screenshot, or measure the GPUI client against throwaway data. |
| design-tokens | 17 | Pull design tokens from Figma into packages/but-ui and regenerate tokens.css. |
| but-agentlog | 3 | Get context for a branch or catch up on prior agent work from but agentlog captures. |

No indexed listings fall below the threshold; all 9 appear above.

## Why This Matters for Hermes Agents

GitButler's skills are a worked example of how a production Rust codebase teaches an agent to operate its own tooling. The but skill encodes commit, branch, and PR workflows as a reusable instruction layer over the CLI, and but-agentlog turns branch context recovery into a first-class agent task.

For builders, the layout is the lesson: skills live where the code they describe lives (.agents/skills/ for repo-level tasks, crate-local skill/ directories for but and but-agentlog), so the skill and the code version together. That keeps agent instructions from drifting away from the tools they document.

The but CLI itself is agent-oriented, with compact status output and explicit guidance to inspect selected hunks with but diff before committing, which is a transferable pattern for any CLI an agent drives.

## Usage

| You say | What happens |
|---|---|
| "Commit these changes" | Loads but and commits, branches, or pushes with GitButler. |
| "What prior work happened on this branch?" | Loads but-agentlog and skims but agentlog captures for context. |
| "Add a new but subcommand" | Loads cli-commands and modifies the command under crates/but/src. |
| "Add a test for the TUI" | Loads tui-tests and writes tests for the Ratatui interfaces. |
| "Show me the GPUI client rendering" | Loads gpui-screenshots and drives the app in a hidden window. |
| "Sync design tokens from Figma" | Loads design-tokens and regenerates tokens.css in packages/but-ui. |
| "Benchmark this CLI scenario" | Loads but-performance-tests and runs a Hyperfine-backed scenario. |

## Verification

Confirm two skill files exist on the master branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/gitbutlerapp/gitbutler/master/crates/but/skill/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/gitbutlerapp/gitbutler/master/crates/but-agentlog/skill/SKILL.md | head -12
```

Note the branch is master, not main. The lite-screenshots and lite-render-perf listings have no counterpart in the current tree, so there is no SKILL.md to fetch for them.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| but | Pass | Pass | Fail |
| tui-tests | Pass | Pass | Pass |
| cli-commands | Pass | Pass | Pass |
| but-performance-tests | Pass | Pass | Pass |
| lite-screenshots | Pass | Pass | Pass |
| lite-render-perf | Pass | Pass | Pass |
| gpui-screenshots | Pass | Pass | Fail |
| design-tokens | Pass | Pass | Fail |
| but-agentlog | not parsed | not parsed | not parsed |

The sample covers 9 of 9 indexed listings. 21 of 27 scanner cells pass with 3 Fail (but, gpui-screenshots, design-tokens), and but-agentlog returned not parsed across all three scanners, so its verdict is a gap rather than a clean result.

## Limitations

- Snapshot data, verified 2026-12-23: 1,211 combined installs across 9 indexed listings; 22,133 GitHub stars; NOASSERTION; last pushed 2026-12-24. Counts drift over time.
- The README describes a Fair Source license that becomes MIT after two years, which is why GitHub reports NOASSERTION rather than a standard SPDX identifier.
- lite-screenshots and lite-render-perf carry install counts and verdicts but have no matching directories in the current tree.
- The skills target GitButler development work and are not a general-purpose user skill collection.
- The skills live across three locations (.agents/skills/, crates/but/skill/, crates/but-agentlog/skill/), so a single top-level listing does not capture the layout.

## Related

- [Browser Control - Local Browser Driver Setup](/hermes/skills/catalog/anomalyco-browser-control-setup)
- [Coding Agent Session Search (cass) - Setup Guide](/hermes/skills/catalog/coding-agent-session-search-setup)
- [Doctrine Skills - Agentic Engineering Workflow Setup](/hermes/skills/catalog/davidlee-doctrine-setup)
- [Rust Skills - Rust Engineering Skills Setup Guide](/hermes/skills/catalog/full-stack-skills-rust-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Remember the branch is master when fetching raw SKILL.md files.
- Use but status -fv when file IDs or per-commit details matter, per the but skill.
- Treat lite-screenshots and lite-render-perf as unverifiable until they reappear in the tree.
- Read the but skill before scripting commits so agent git writes follow the documented flow.
- Treat the Fair Source license as source-available rather than a standard permissive license.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
