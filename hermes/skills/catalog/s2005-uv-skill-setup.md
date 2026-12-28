---
title: "UV Skill - Python Environment and Tooling Setup"
description: "s2005/uv-skill: 0.3K combined installs across 1 listing; a skill for working with uv across Python environments, tooling and MCP servers."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/s2005-uv-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "python", "uv", "mcp"]
---

# UV Skill - Setup Guide

**Source:** [s2005/uv-skill](https://www.skills.sh/s2005/uv-skill) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 28, 2026 (morning sweep)
**GitHub:** 9 stars, MIT license, `main` branch, last pushed 2025-11-01, SKILL.md at the repo root with references/, examples/ and docs/, 27 files.
**Category:** Python package and project management (uv, virtual environments, MCP server integration)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skill, 3 scanners each: 1 Pass, 2 Warn, 0 Fail.

s2005/uv-skill is a single Claude Code skill for working with uv, the fast Rust-powered Python package and project manager. It covers Python environment management, tool installs, running MCP servers with uvx, and migrations from pip, pipx and poetry.

The skill is version-aware: it tracks recent uv changes including the Python 3.14 default and free-threaded Python, and it guides the user toward advice that matches the uv release they actually have.

## Installation

The README installs by copying the repo into the Claude Code skills directory:

```bash
cp -r . ~/.claude/skills/uv
```

The README carries no npx skills add line; the skills.sh listing command is npx skills add s2005/uv-skill.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| uv | 299 | Simplifies working with uv: virtual environments, tool installs, uvx for MCP servers, migrations and version-aware guidance. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

uv has become the default Python package and project manager for many builders because it replaces pip, pipx, poetry, pyenv and virtualenv with one fast Rust tool, and because it can run MCP servers through uvx. A Hermes agent that reaches for pip out of habit will produce slower, less reproducible environments than one that knows uv.

This skill packages the practical decisions as guidance: when to use uv tool install versus uvx, how to run an MCP server from a published package or a local project, and how to declare inline-script dependencies with PEP 723. It also tracks version-specific changes, so the agent gives advice for the uv release the user actually has, including free-threaded Python and Python 3.14 defaults.

For a Hermes agent that already shells out to Python for scripts and tools, it closes the gap between "install a package" and "install it the fast, reproducible way".

## Usage

| You say | What happens |
|---|---|
| "How do I install uv?" | Loads the skill and returns cross-platform install and setup guidance. |
| "Set up a Python virtual environment" | Loads the skill and walks through uv venv, activation and package install. |
| "Run mcp-server-sqlite with uvx" | Loads the skill and returns the uvx invocation pattern. |
| "Migrate me from pip to uv" | Loads the skill and converts your workflows step by step. |
| "Should I use uv tool install or uvx for black?" | Loads the skill and applies the tool-versus-uvx decision tree. |
| "I'm getting a spawn uvx ENOENT error" | Loads the skill and diagnoses the PATH issue. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/s2005/uv-skill/main/SKILL.md | head -8
```

After installing, ask Claude Code "How do I install UV?" or "Help me set up a Python virtual environment with UV" and confirm it activates the skill.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| uv | Pass | Warn | Warn |

The sample covers 1 of 1 indexed listing. The skill reports Pass on Gen Agent Trust Hub and Warn on both Socket and Snyk, so read its skills.sh security page before production use.

## Limitations

- Snapshot data, verified 2026-12-28: 299 combined installs across 1 indexed listing; 9 GitHub stars; MIT; last pushed 2025-11-01. Counts drift over time.
- The repository's last push is 2025-11-01, so its version-aware guidance predates the newest uv releases.
- The README installs by copying the repo into ~/.claude/skills/uv and carries no npx skills add line.
- The skill targets Claude Code specifically; other agents need the repo cloned or installed through skills.sh.

## Related

- [Astral Plugins - Python uv, ruff and ty Setup](/hermes/skills/catalog/astral-sh-claude-code-plugins-setup)
- [Python Skills - Engineering Standards Suite Setup](/hermes/skills/catalog/wdm-python-skills-setup)
- [Nathan Gage Python Skills - Engineering Rules Setup](/hermes/skills/catalog/nathan-gage-python-skills-setup)
- [Marimo Pair - Notebook Agent Skill Setup](/hermes/skills/catalog/marimo-team-marimo-pair-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use uv tool install for daily tools and uvx for MCP servers and one-off runs; never the reverse.
- Pin versions in production and avoid @latest.
- Check your uv version first, since the guidance is version-specific.
- Ask a uv question in plain words; the skill activates on uv and uvx keywords.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
