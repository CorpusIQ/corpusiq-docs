---
title: "Python Skills - Engineering Standards Suite Setup"
description: "wdm0006/python-skills: 2,618 combined installs across 42 indexed listings, checklist-driven Claude Code skills for Python development and more."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/wdm-python-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-05"
tags: ["hermes skill", "agent skill", "skill setup", "python", "code quality", "security", "testing"]
---

# Python Skills - Setup Guide

**Source:** [wdm0006/python-skills](https://www.skills.sh/wdm0006/python-skills) via skills.sh - 2,618 combined installs across 42 indexed listings; first seen 2026-12-05 (morning sweep).

**GitHub:** [wdm0006/python-skills](https://github.com/wdm0006/python-skills), 122 stars, MIT license, branch main, last pushed 2026-11-29, not archived. 42 SKILL.md files under skills/ in a 128-file tree, including a skills/common/ subtree of 20 language-agnostic skills.

**Category:** Developer Skills - checklist-driven engineering standards for Python development and related languages.

**Quality Tier:** 🟡 Yellow - 20 sampled skills across 3 scanners: 54 Pass, 6 Warn, 0 Fail. Warns sit on reviewing-python-libraries, managing-python-releases, building-python-web-apps, building-python-mcp-servers, and running-github-actions-efficiently.

wdm0006/python-skills is a growing, multi-language set of opinionated, checklist-driven Claude Code skills for professional software development. It began as a Python library-development toolkit based on the guide at mcginniscommawill.com and now also covers Go, Swift/Apple apps, Rust, Scala, and browser extensions. The repository ships 42 SKILL.md files under skills/, including a skills/common/ subtree of language-agnostic practices for configuration, CI permissions, build artifacts, and accessible interfaces.

The skills are installed as Claude Code plugin bundles rather than one at a time. Bundles overlap, and shared procedures such as git hygiene ship inside every language bundle, so the manifest .claude-plugin/marketplace.json is the authority on exact membership. The README notes a planned repo rename because the set has outgrown its Python name; the install slug is @dev-skills.

## Installation

```bash
# Add the marketplace in Claude Code
/plugin marketplace add wdm0006/python-skills

# Install the complete Python library toolkit (setup, quality, testing, packaging, docs)
/plugin install python-library-complete@dev-skills

# Or install a narrower Python bundle
/plugin install python-library-foundations@dev-skills

# Local alternative: clone and copy the skills you need
git clone https://github.com/wdm0006/python-skills.git
cp -r python-skills/skills/python/* .claude/skills/
cp -r python-skills/skills/common/* .claude/skills/
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| auditing-python-security | 211 | Security audits with Bandit, pip-audit, Semgrep and detect-secrets to catch injection flaws and leaked secrets. |
| building-python-clis | 197 | Click and Typer command-line tools: command groups, shell completion and CLI testing. |
| improving-python-code-quality | 195 | Ruff linting, mypy type checking, Pythonic idioms and refactoring. |
| optimizing-python-performance | 149 | Profiling, memory analysis, benchmarking and optimization strategies. |
| designing-python-apis | 149 | API design principles, deprecation, breaking changes and error handling. |
| testing-python-libraries | 148 | Pytest suites, fixtures, parametrization and Hypothesis property-based testing. |
| documenting-python-libraries | 140 | Google-style docstrings, Sphinx setup and ReadTheDocs configuration. |
| setting-up-python-libraries | 120 | Project setup with pyproject.toml, uv, ruff, pytest, pre-commit and GitHub Actions. |
| reviewing-python-libraries | 114 | Comprehensive library reviews across all quality dimensions. |
| packaging-python-libraries | 110 | pyproject.toml, PyPI publishing, trusted publishing and wheel building. |
| managing-python-releases | 101 | Semantic versioning, changelogs, release automation and deprecation workflows. |
| building-python-communities | 99 | CONTRIBUTING.md, issue templates, PR templates and GitHub automation. |
| building-python-web-apps | 70 | Opinionated reference architecture for production web apps: FastAPI, async SQLAlchemy/Postgres, Stripe and Dockerized deployment. |
| keeping-git-repos-clean | 68 | Prevent, detect and remediate committed secrets and dev artifacts; bundled into every language plugin. |
| verifying-external-behavior | 49 | Confirm what a third-party library, remote API or build backend actually does before depending on it. |
| building-python-mcp-servers | 46 | Robust Python MCP servers with FastMCP: tool design, error contracts and prompt-injection awareness. |

The remaining 26 indexed listings range from 9 to 43 installs.

## Why This Matters for Hermes Agents

For a Hermes agent this is a broad, opinionated engineering-standards layer that covers far more than the name suggests. The 42 skills are checklist-driven SKILL.md files, so the agent can read each contract directly before acting rather than guessing at conventions. The Python set is the core: project setup with pyproject.toml and uv, Ruff and mypy code quality, pytest and Hypothesis testing, security audits with Bandit and pip-audit, API design, packaging, and release management. The skills/common/ subtree matters independently of language because it encodes cross-cutting practices such as permissioning CI workflows, guarding destructive operations, rendering untrusted content safely, and building accessible interfaces. Skills ship as Claude Code plugin bundles with overlapping membership, and the manifest .claude-plugin/marketplace.json is the authority on exactly what each bundle installs. Because every language bundle includes keeping-git-repos-clean, secret and artifact hygiene is applied by default no matter which stack the agent is working in.

## Usage

| You say | What happens |
|---|---|
| "Set up a new Python library with tests and linting" | setting-up-python-libraries scaffolds pyproject.toml, uv, ruff, pytest and pre-commit. |
| "Review this library's public API and flag risks" | designing-python-apis and reviewing-python-libraries check API design, deprecation and error handling. |
| "Audit this codebase for security issues" | auditing-python-security runs Bandit, pip-audit, Semgrep and detect-secrets. |
| "Speed up this slow Python function" | optimizing-python-performance profiles with pyinstrument and memray before changing anything. |
| "Wrap this CLI as an MCP server" | building-python-mcp-servers designs FastMCP tools with error contracts and prompt-injection awareness. |
| "Keep secrets out of this repo" | keeping-git-repos-clean prevents and remediates committed secrets and dev artifacts. |

## Verification

```bash
# Confirm a skill landed after a local install
ls ~/.claude/skills/security-audit/SKILL.md

# Fetch the raw SKILL.md at the pinned branch to confirm the contract
curl -s https://raw.githubusercontent.com/wdm0006/python-skills/main/skills/python/security-audit/SKILL.md | head -n 5

# Confirm the README the skills are built on
curl -s https://raw.githubusercontent.com/wdm0006/python-skills/main/README.md | head -n 5
```

## Security

skills.sh verdicts for sampled skills (verified Dec 5, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| auditing-python-security | Pass | Pass | Pass |
| building-python-clis | Pass | Pass | Pass |
| improving-python-code-quality | Pass | Pass | Pass |
| optimizing-python-performance | Pass | Pass | Pass |
| designing-python-apis | Pass | Pass | Pass |
| testing-python-libraries | Pass | Pass | Pass |
| documenting-python-libraries | Pass | Pass | Pass |
| setting-up-python-libraries | Pass | Pass | Pass |
| reviewing-python-libraries | Pass | Pass | Warn |
| packaging-python-libraries | Pass | Pass | Pass |
| managing-python-releases | Pass | Warn | Pass |
| building-python-communities | Pass | Pass | Pass |
| building-python-web-apps | Pass | Warn | Warn |
| keeping-git-repos-clean | Pass | Pass | Pass |
| verifying-external-behavior | Pass | Pass | Pass |
| building-python-mcp-servers | Pass | Pass | Warn |
| building-llm-backed-features | Pass | Pass | Pass |
| guarding-destructive-operations | Pass | Pass | Pass |
| running-github-actions-efficiently | Warn | Pass | Pass |
| running-resumable-sync-jobs | Pass | Pass | Pass |

Of the 60 sampled cells, 54 are Pass, 6 are Warn, and 0 are Fail, so no sampled skill carries a Fail verdict.

## Limitations

- Snapshot data, verified 2026-12-05: 2,618 combined installs across 42 indexed listings; 122 GitHub stars; MIT license; last pushed 2026-11-29. Counts drift over time.
- The name says Python but the set is polyglot: it also covers Go, Swift/Apple, Rust, Scala and browser extensions, and the README flags a planned repo rename.
- Only 20 of the 42 skills carry published security verdicts on skills.sh, so the other 22 are unverified by those scanners.
- Six Warn cells sit across five sampled skills (reviewing-python-libraries, managing-python-releases, building-python-web-apps, building-python-mcp-servers and running-github-actions-efficiently); none carry a Fail.
- Skills require Claude Code Pro, Max, Team, or Enterprise; the free tier does not expose Skills.
- Install commands reference the wdm0006/python-skills repo path and the @dev-skills slug, both of which may change if the repo is renamed.

## Related

- [OpenAI Agents Python Skills - Multi-Agent Setup](/hermes/skills/catalog/openai-agents-python-skills-setup) - Python agent framework skills.
- [Souliane Skills - Python, Django and Codebase Review Setup](/hermes/skills/catalog/souliane-skills-setup) - another Python-focused skill set.
- [Jupyter Live Kernel - Interactive Python REPL Setup Guide](/hermes/skills/catalog/jupyter-live-kernel-setup) - runtime companion for Python work.
- [Skills Catalog](/hermes/skills/catalog)

## Pro Tips

- Install per bundle, not the whole set: pick the row closest to your task (python-library-foundations, python-library-quality, python-web-app, python-mcp-servers).
- Always keep keeping-git-repos-clean, which ships inside every language bundle, so secret and artifact hygiene applies by default.
- For a local install, copy skills/python/* for Python work and skills/common/* for the language-agnostic practices.
- Run /plugin list after installing to confirm the skills are loaded.
- The install slug is @dev-skills; watch for the repo rename the README warns about before scripting the marketplace path.

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
