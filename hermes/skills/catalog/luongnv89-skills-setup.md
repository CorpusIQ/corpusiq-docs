---
title: "LuongNV89 Agent Skills - 55 Skill Engineering Suite Setup"
description: "luongnv89/skills: 3.6K combined installs across 86 listings; reusable engineering and product skills for coding agents, from code review to launch."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/luongnv89-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "code review", "engineering workflow", "product launch"]
---

# LuongNV89 Agent Skills - Setup Guide

**Source:** [luongnv89/skills](https://www.skills.sh/luongnv89/skills) via skills.sh - 3.6K combined installs across 86 indexed listings; first seen Dec 30, 2026 (evening sweep)
**GitHub:** 154 stars, MIT license, `main` branch, last pushed 2026-12-30, one skill per folder under `skills/` (`<name>/SKILL.md` with `references/`, optional `agents/` and `scripts/`), 1,071 files.
**Category:** Agent engineering and product workflow skills
**Quality Tier:** 🟠 Orange. 20 of 86 sampled skills, 3 scanners each: 40 Pass, 14 Warn, 6 Fail.

luongnv89/skills is a large, versioned catalog of workflow skills for coding agents. The GitHub README ships 55 skills (catalog release 8.1.0) across code quality, shipping, product planning, frontend and design, documentation, app store and tooling; skills.sh indexes 86 listings. Each skill is a self-contained playbook: frontmatter metadata, instructions, optional scripts and reference docs.

Skills run across Claude Code, Cursor, Windsurf, GitHub Copilot, OpenAI Codex, OpenCode and Google Antigravity. Many skills edit files, commit, push, install tools, call APIs or open issues and PRs, each behind its own approval gate.

## Installation

Install one skill, several, or the whole catalog with the skills CLI, or use agent-skill-manager (`asm`) for a single TUI/CLI across agents:

```bash
npx skills@1.7.0 add https://github.com/luongnv89/skills --skill code-review
npx skills@1.7.0 add https://github.com/luongnv89/skills
npm install -g agent-skill-manager
asm install github:luongnv89/skills
```

You can also clone the repository and run `bash install.sh`, or pipe the remote installer into bash. Install only the skills a job needs; the skills/README.md table lists what each skill runs, sends or fetches.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| logo-designer | 408 | Generate SVG logos from project context: seven brand variants, PNG exports and a showcase page. |
| ollama-optimizer | 313 | Tune Ollama for the current machine and pick models that fit available GPU and RAM. |
| code-review | 154 | Review or improve code in five modes: bug/security, performance, clean-code, slop audit, slop cleanup. |
| idea-validator | 122 | Validate an app or startup idea with market, feasibility and competitor analysis. |
| test-coverage | 107 | Generate unit tests for untested branches and edge cases, or purge slow and flaky tests. |
| code-optimizer | 107 | No counterpart in the current skills/ tree or the GitHub README catalog. |
| agent-config | 106 | Create, update or audit AGENTS.md (or CLAUDE.md) instructions across Claude Code, Codex and Cursor. |
| tasks-generator | 95 | Generate sprint-based development tasks from a PRD. |
| oss-ready | 95 | Add LICENSE, README, contributing, code of conduct, security and issue/PR templates to open-source a project. |
| frontend-design | 94 | Build production-grade frontend interfaces with distinctive aesthetics and working code. |
| devops-pipeline | 92 | Configure pre-commit hooks and lean GitHub Actions for shift-left QA and cheaper CI. |
| prd-generator | 89 | Generate a Product Requirements Document from idea and validate notes. |
| install-script-generator | 89 | Generate a cross-platform install.sh with OS, arch and package manager detection. |
| docs-generator | 89 | No counterpart in the current skills/ tree or the GitHub README catalog. |
| auto-push | 84 | Stage, commit and push after scanning for secrets, large files and protected-branch risks. |
| seo-ai-optimizer | 71 | Audit and optimize a site for technical SEO, content SEO and AI bot accessibility. |

The remaining 70 indexed listings range from 2 to 70 installs.

## Why This Matters for Hermes Agents

Builders spend much of their agent time re-writing the same workflow prompts. This catalog turns those into tested, versioned skills, so a Hermes agent follows the same rigorous steps every run instead of improvising. The coverage spans the whole delivery loop: review and test code, cut CI minutes, plan a product from idea to sprint tasks, and ship with launch and release skills.

The skills are independent and tool-agnostic, so one install works across Claude Code, Cursor, Windsurf, Codex and Copilot, and a Hermes agent can reuse the same skill on any harness. Task skills chain their members for you, which keeps a long catalog usable without hand-holding every step. File-editing and network skills sit behind approval gates, which matters for an agent that commits and pushes on its own.

## Usage

| You say | What happens |
|---|---|
| "Review this PR for bugs and security" | Loads code-review and reports prioritized findings in the default review mode. |
| "Add tests for the untested branches" | Loads test-coverage and generates unit tests for edge cases, or purges flaky ones. |
| "Optimize my Ollama setup for this machine" | Loads ollama-optimizer and tunes model choice against available GPU and RAM. |
| "Turn my idea into sprint tasks" | Loads product-planner, which chains idea-validator, prd-generator, tad-generator and tasks-generator. |
| "Open-source this repo" | Loads oss-ready and adds the license, readme and community files. |
| "Commit and push my changes safely" | Loads auto-push, scans for secrets and large files, then stages, commits and pushes. |
| "Cut a release" | Loads cut-release and bumps versions, changelog, docs and the GitHub release. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/luongnv89/skills/main/skills/code-review/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/luongnv89/skills/main/skills/logo-designer/SKILL.md | head -8
```

After installing, check the skill landed in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| logo-designer | Pass | Pass | Warn |
| ollama-optimizer | Pass | Pass | Fail |
| code-review | Pass | Pass | Fail |
| idea-validator | Warn | Pass | Warn |
| test-coverage | Pass | Pass | Warn |
| code-optimizer | Pass | Pass | Pass |
| agent-config | Pass | Pass | Fail |
| tasks-generator | Pass | Pass | Pass |
| oss-ready | Warn | Pass | Warn |
| frontend-design | Pass | Pass | Pass |
| devops-pipeline | Pass | Pass | Warn |
| prd-generator | Pass | Pass | Pass |
| install-script-generator | Fail | Pass | Fail |
| docs-generator | Pass | Pass | Pass |
| auto-push | Pass | Warn | Warn |
| seo-ai-optimizer | Pass | Pass | Warn |
| dont-make-me-think | Pass | Pass | Fail |
| brand-name-checker | Pass | Pass | Warn |
| opencode-runner | Pass | Pass | Warn |
| system-design | Pass | Warn | Warn |

The sample covers 20 of 86 indexed listings, with 40 Pass, 14 Warn and 6 Fail across the three scanners. The six Fail cells sit in ollama-optimizer, code-review, agent-config, install-script-generator and dont-make-me-think (Snyk), plus a Gen Agent Trust Hub Fail on install-script-generator. The other 66 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-30: 3,565 combined installs across 86 indexed listings; 154 GitHub stars; MIT license; last pushed 2026-12-30. Counts drift over time.
- Only 20 of the 86 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The GitHub README counts 55 skills while skills.sh indexes 86 listings, so the catalog size differs by source.
- Two indexed listings (code-optimizer, docs-generator) carry install counts but have no matching directories in the current tree and no entry in the GitHub README catalog.
- Many skills edit files, commit, push or call APIs, each behind its own approval gate; review the skills/README.md data-handling table before an unattended run.

## Related

- [Awesome Claude Code Toolkit - Setup Guide](/hermes/skills/catalog/awesome-claude-code-toolkit-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [OpenCode Power Pack - Multi-Harness Skills Setup](/hermes/skills/catalog/opencode-power-pack-setup)
- [Simota Agent Skills - 90-Agent Suite Setup Guide](/hermes/skills/catalog/simota-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; a short skill list loads faster and routes more reliably.
- Ask for the outcome, not the skill name; the agent matches the skill by description and trigger.
- Use task skills (product-planner, search-optimizer, design-optimizer) to chain their members instead of calling each step by hand.
- Read skills/README.md for what each skill runs, sends or fetches before letting it commit or call an API.
- Keep file-editing and push skills behind their approval gates for unattended runs.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
