---
title: "Astral Claude Code Plugins - Python uv and ruff Setup"
description: "krubenok/claude-code-plugins: 0.2K combined installs across 2 listings; an Astral plugin adding uv, ruff and ty Python tooling skills to Claude Code."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/krubenok-claude-code-plugins-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "python", "uv", "ruff", "linter"]
---

# Astral Claude Code Plugins - Setup Guide

**Source:** [krubenok/claude-code-plugins](https://www.skills.sh/krubenok/claude-code-plugins) via skills.sh - 0.2K combined installs across 2 indexed listings; first seen Dec 28, 2026 (morning sweep)
**GitHub:** 0 stars, Apache-2.0 license, `main` branch, last pushed 2026-01-11, skills under `plugins/astral/skills/<name>/SKILL.md`, 10 files.
**Category:** Python tooling plugin (uv, ruff and ty) for Claude Code.
**Quality Tier:** 🟢 Green. 2 of 2 sampled skills, 3 scanners each: 6 Pass, 0 Warn, 0 Fail.

This repository republishes the Astral tools as a Claude Code plugin: uv for Python package and project management, ruff for linting and formatting, and ty for the ty LSP. skills.sh indexes two listings (uv and ruff, 101 installs each); the ty skill ships in the tree but is not indexed.

Both sampled skills pass all three scanners, which is a clean record for a skill suite. The plugin registers a marketplace and lets Claude invoke `/astral:uv`, `/astral:ruff` and `/astral:ty`.

## Installation

Add the marketplace, then install the astral plugin (the GitHub README's commands reference astral-sh, the upstream this repository mirrors):

```bash
/plugin marketplace add astral-sh/claude-code-plugins
/plugin install astral@astral-sh
```

Or browse and install interactively with `/plugin`. Invoke skills with `/astral:<skill>`, for example `/astral:uv`. The GitHub README carries no `npx skills add` line; `npx skills add krubenok/claude-code-plugins` is the skills.sh listing command. For teams, add the marketplace and enabled plugin to the project's `.claude/settings.json`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| uv | 101 | The uv Python package and project manager: working with Python projects, scripts, packages and tools. |
| ruff | 101 | The ruff Python linter and formatter: linting, formatting and fixing Python code. |

No indexed listings fall below the table cutoff; all 2 appear above.

## Why This Matters for Hermes Agents

uv and ruff have become the default Python toolchain, and an agent that reaches for pip or flake8 is leaving speed and correctness on the table. These skills keep the agent's invocations aligned with current best practice, and the ty LSP adds editor-grade type feedback.

The clean scanner record (6 Pass across both skills) makes this a low-risk install, and the plugin form means the skills load through Claude Code's own plugin system rather than a separate installer.

The repository is small and mirrors astral-sh/claude-code-plugins; a Hermes agent should prefer the upstream source for the latest changes, since this mirror may lag.

## Usage

| You say | What happens |
|---|---|
| "Set up this Python project" | Invokes /astral:uv to manage the project, virtualenv and dependencies. |
| "Lint my Python code" | Invokes /astral:ruff to lint and format the code. |
| "Fix style violations" | Invokes /astral:ruff with the fix path to auto-correct issues. |
| "Add type checking" | Loads the ty LSP guidance for type-aware editing. |
| "Migrate my project to uv" | Invokes /astral:uv to move off pip or poetry. |
| "Review best practices before I code" | Loads the relevant /astral skill per the CLAUDE.md instruction. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/krubenok/claude-code-plugins/main/plugins/astral/skills/uv/SKILL.md | head -8
```

After installing, run `/plugin` to confirm the astral plugin is present, then invoke `/astral:uv` to test.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| uv | Pass | Pass | Pass |
| ruff | Pass | Pass | Pass |

Both indexed listings pass all three scanners (6 Pass, 0 Warn, 0 Fail), which is a clean record. The repository is dual-licensed (Apache-2.0 or MIT, at your option); the GitHub repository metadata lists Apache-2.0.

## Limitations

- Snapshot data, verified 2026-12-28: 202 combined installs across 2 indexed listings; 0 GitHub stars; Apache-2.0; last pushed 2026-01-11. Counts drift over time.
- The repository is a mirror of astral-sh/claude-code-plugins; its README commands still point at the astral-sh marketplace.
- The ty skill ships in the tree but is not indexed on skills.sh, so only uv and ruff carry install counts.
- The repository is dual-licensed (Apache-2.0 or MIT); the GitHub repository metadata lists Apache-2.0.
- Last pushed 2026-01-11, so it may lag the current Astral tools.

## Related

- [Astral Plugins - Python uv, ruff and ty Setup](/hermes/skills/catalog/astral-sh-claude-code-plugins-setup)
- [Python Skills - Engineering Standards Suite Setup](/hermes/skills/catalog/wdm-python-skills-setup)
- [Nathan Gage Python Skills - Engineering Rules Setup](/hermes/skills/catalog/nathan-gage-python-skills-setup)
- [cc-foundry - Claude Code Discipline Skills Setup](/hermes/skills/catalog/xobotyi-cc-foundry-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer the upstream astral-sh/claude-code-plugins for the latest uv, ruff and ty versions.
- Add the CLAUDE.md instruction so Claude invokes the right /astral skill for Python work.
- The ty LSP needs uvx on PATH; install uv first.
- For teams, add the marketplace and enabled plugin to .claude/settings.json so members are prompted to trust it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
