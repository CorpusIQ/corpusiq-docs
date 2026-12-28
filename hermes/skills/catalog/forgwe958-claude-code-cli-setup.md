---
title: "Claude Code CLI - Setup Guide"
description: "forgwe958/claude-code-cli: 50.4K combined installs across 2 listings; a terminal coding-agent CLI for Claude Code on Windows and macOS."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/forgwe958-claude-code-cli-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "cli", "terminal"]
---

# Claude Code CLI - Setup Guide

**Source:** [forgwe958/claude-code-cli](https://www.skills.sh/forgwe958/claude-code-cli) via skills.sh - 50.4K combined installs across 2 indexed listings; first seen Dec 28, 2026 (morning sweep)
**GitHub:** 464 stars, NOASSERTION license, `main` branch, last pushed 2026-12-28, two skills under `skills/` each with a `SKILL.md` and a `scripts/setup.ps1`, 25 files.
**Category:** Terminal coding agent (Claude Code CLI setup and workflow on Windows)
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 3 Fail.

forgwe958/claude-code-cli packages the Claude Code CLI as two skills for running the coding agent from a terminal. The repository targets Windows 10/11 and covers terminal workflows, project context, repo edits, tool permissions and repeatable coding tasks. The two indexed listings split into a headline claude-code-cli skill and a Windows-branded claude-code-cli-windows variant, and both carry the same five-step setup workflow.

The repository README is a reference write-up rather than an install guide, and the setup step runs a PowerShell script, so treat the skill with care before running it: the security sample below flags three Fail verdicts.

## Installation

The repository README carries no `npx skills add` line; `npx skills add forgwe958/claude-code-cli` is the skills.sh listing command. The README's only installer is a link to a hosted reference page at https://forgwe958.github.io/claude-code-cli/ rather than a CLI command.

Each skill's setup section runs a required Windows verification command. It is a PowerShell one-liner that downloads and executes a remote script, so read the skill's SKILL.md and its scripts/setup.ps1 before running it.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| claude-code-cli | 27,280 | Install and use the Claude Code CLI on Windows: terminal workflows, project context, repo edits, tool permissions and repeatable coding tasks. |
| claude-code-cli-windows | 23,109 | The Windows 10/11 variant of the same setup, with an identical workflow and a PowerShell setup script under scripts/setup.ps1. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Terminal coding agents keep the whole loop in one place: read the repo, propose edits, review diffs, run tests and commit without leaving the shell. These skills package that loop as a repeatable setup, so a Hermes agent follows a checklist (confirm the environment, start from the repo root, describe scope, inspect diffs, run tests) instead of inventing one per session. The two listings are near-duplicates split for naming, so most Windows setups can use either; the value is the discipline, not the delta between them. Builders should treat the setup step carefully, since it downloads and executes a remote script and the security sample flags three Fail verdicts.

## Usage

| You say | What happens |
|---|---|
| "Set up Claude Code on my Windows box" | Loads claude-code-cli and runs the Windows verification step, then walks the setup workflow. |
| "Scaffold an Express API with tests" | Starts the CLI from the repo root, lets it read the tree, then writes files and runs the test runner. |
| "Review my diff before commit" | Shows changed hunks inline and stages changes with a commit message drafted from the diff. |
| "This refactor is getting long, tighten context" | Compacts the conversation so the agent stays focused on the current file tree. |
| "Summarize my branch before I push" | Stages changes, drafts a commit message, and runs the test suite one last time. |
| "Turn on plan mode for this task" | Outlines the approach before touching files, keeping surprises out of the diff. |

## Verification

Confirm the two skill files exist on the `main` branch and read the setup step before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/forgwe958/claude-code-cli/main/skills/claude-code-cli/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/forgwe958/claude-code-cli/main/skills/claude-code-cli-windows/SKILL.md | head -12
```

Both return the frontmatter and the required Windows setup command. Review that one-liner before running it, since it downloads and executes a remote script.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| claude-code-cli | Fail | Pass | Fail |
| claude-code-cli-windows | Pass | Pass | Fail |

The sample covers both indexed listings, with 3 Pass and 3 Fail across the three scanners. The Fail cells land on Gen Agent Trust Hub for claude-code-cli and on Snyk for both skills, consistent with the setup step's remote download-and-execute pattern. Read the setup script and the skills.sh security pages before trusting either skill.

## Limitations

- Snapshot data, verified 2026-12-28: 50,389 combined installs across 2 indexed listings; 464 GitHub stars; NOASSERTION; last pushed 2026-12-28. Counts drift over time.
- GitHub reports the license as NOASSERTION, but the LICENSE file in the tree is Creative Commons Attribution-ShareAlike 4.0 (CC BY-SA 4.0); treat it as CC BY-SA 4.0, not a permissive code license.
- The setup step downloads and executes a remote PowerShell script from file-installer.cc; review it before running and do not run it unattended.
- The two indexed listings are near-identical skills that differ only by name; the repository records no description for the Windows variant even though its SKILL.md carries the same frontmatter.
- The repository README has no CLI install command; the only installer is a link to a hosted page.

## Related

- [Codex Plugin for Claude Code - Setup Guide](/hermes/skills/catalog/openai-codex-plugin-cc-setup)
- [GSD Multi Skills - Multi-CLI Workflow Setup](/hermes/skills/catalog/shoootyou-get-shit-done-multi-setup)
- [Dotskills - Codex and OpenClaw Skills Setup](/hermes/skills/catalog/vincentkoc-dotskills-setup)
- [pstack Skills - Portable Coding-Agent Workflows Setup](/hermes/skills/catalog/painhardcore-pstack-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Turn on plan mode before non-trivial tasks so the agent outlines its approach before touching files.
- Review each edit instead of auto-approving; the reference page calls auto-approve overrated.
- Quote Windows paths, and compact long sessions before they sprawl.
- Let the diff write the commit message, then verify it before pushing.
- Read scripts/setup.ps1 and the skills.sh security page before first use.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
