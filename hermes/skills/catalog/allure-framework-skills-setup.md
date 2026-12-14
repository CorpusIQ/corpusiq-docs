---
title: "Allure Skills - Test Reporting Setup Guide"
description: "Setup guide for allure-framework/skills: 0.6K combined installs across 5 indexed listings; Allure test reporting and agent-mode configuration."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/allure-framework-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-13"
tags: ["hermes skill", "agent skill", "skill setup", "test reporting", "allure", "qa"]
---

# Allure Skills - Test Reporting Setup Guide

**Source:** [allure-framework/skills](https://www.skills.sh/allure-framework/skills) via skills.sh - 0.6K combined installs across 5 indexed listings; first seen December 2026 (Dec 13, 2026 evening sweep)

**GitHub:** 1 stars, Apache-2.0 license, `main` branch, last pushed 2026-10-08. Installable skills live under `skills/<name>/SKILL.md` with per-skill references and small agent compatibility files.

**Category:** Test reporting (Allure reporting, agent-mode configuration)

**Quality Tier:** 🟢 Green. 5 of 5 sampled skills, 3 scanners each: 12 Pass, 0 Warn, 0 Fail.

allure-framework/skills packages Allure Report as the evidence layer for agent-driven test work. The five indexed listings cover configuring Allure reporting, wiring agent workflow guidance into a repository, and running day-to-day test work through Allure agent mode, so a coding agent stops relying on raw console output and a final pass/fail status.

The skills are intentionally version-light: durable workflow guidance lives in the skills, while exact Allure CLI commands and supported options are discovered from the project and local Allure help. That keeps the suite stable as Allure releases change flags.

## Installation

The recommended cross-agent installer is the `skills` CLI. List the available skills first:

```bash
npx -y skills add allure-framework/skills --list --full-depth
```

Install all skills for Codex:

```bash
npx -y skills add allure-framework/skills --agent codex --skill '*' --yes --full-depth
```

Install all skills for Claude Code:

```bash
npx -y skills add allure-framework/skills --agent claude-code --skill '*' --yes --full-depth
```

Install all skills for Cursor:

```bash
npx -y skills add allure-framework/skills --agent cursor --skill '*' --yes --full-depth
```

Install a single skill:

```bash
npx -y skills add allure-framework/skills --agent codex --skill allure-agent-mode --yes --full-depth
```

`skills add` installs at project scope when run inside a project; add `--global` to install for the current user instead. Restart or reload the agent after installation so the new skills are discovered.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| allure-configure-reporting | 215 | Configuring Allure reporting in existing projects: adapters, result directories, local Allure installs, CI report publishing and evidence integrations. |
| allure-agent-mode | 190 | Writing, reviewing, debugging and improving tests through Allure agent mode: scope planning, per-run expectations, targeted runs and runtime evidence review. |
| allure-configure-agent-workflow | 189 | Setting up project guidance so AI/coding agents use Allure agent mode during test work, via root agent routers and docs/allure-agent-mode.md. |
| allure-test-agent | 15 | Indexed test-agent listing; the repository tree carries no SKILL.md for it, so verify its content on skills.sh before relying on it. |
| allure-test-agent-setup | 2 | Indexed test-agent-setup listing; the repository tree carries no SKILL.md for it, so verify its content on skills.sh before relying on it. |

All 5 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

Agents working near tests fail in predictable ways: they treat a green command as proof even when the wrong tests ran, they read raw console output and miss structured runtime context, and they weaken or delete assertions because that is the shortest path to a passing build. Allure agent mode turns test execution into an evidence loop, so the agent can make trustworthy claims about quality instead of guessing.

For a Hermes agent, the three main skills map directly to a workflow. allure-configure-reporting gets a project emitting Allure results and publishing reports; allure-configure-agent-workflow records local test commands, result paths and evidence conventions once so later agents stop rediscovering them; allure-agent-mode guides everyday authoring and review with scope planning, per-run expectations and runtime evidence inspection before source code.

Because the agent reads markdown manifests, findings and per-test evidence instead of raw logs or a generated HTML report, it spends less context and produces conclusions a human can audit. The final answer names what ran, what was checked and what evidence supports it, which is the difference between a claim and a verified one.

## Usage

| You say | What happens |
|---|---|
| "Add Allure reporting to this project" | allure-configure-reporting picks adapters, result paths, report scripts and CI publishing for the project's frameworks. |
| "Review my tests with Allure" | allure-agent-mode plans scope, runs targeted tests and inspects Allure results or dumps before touching source. |
| "Set up agent guidance for test work here" | allure-configure-agent-workflow creates root agent routers and docs/allure-agent-mode.md with local commands and conventions. |
| "Why did this flaky test fail?" | allure-agent-mode inspects runtime evidence, parameters and findings to pinpoint the failure instead of re-reading logs. |
| "Publish the report from CI" | allure-configure-reporting wires CI artifact or report handling so runs land in a reviewable Allure report. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `main` branch (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/allure-framework/skills/main/skills/allure-agent-mode/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 13, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| allure-configure-reporting | Pass | Pass | Pass |
| allure-agent-mode | Pass | Pass | Pass |
| allure-configure-agent-workflow | Pass | Pass | Pass |
| allure-test-agent | Pass | Pass | Pass |
| allure-test-agent-setup | not parsed | not parsed | not parsed |

The sample covers 5 of the 5 indexed listings.

## Limitations

- Snapshot data, verified Dec 13, 2026: 611 combined installs across 5 indexed listings; 1 GitHub stars; Apache-2.0; last pushed 2026-10-08. Counts drift over time.
- allure-test-agent and allure-test-agent-setup carry install counts and security verdicts but no SKILL.md of their own in the repository tree; treat their behavior as unverified until you read their pages on skills.sh.
- The suite is small and quiet: a single-star repo pushed in October 2026, so the skills may lag newer Allure releases.
- The skills require Node.js 18 or newer for the `npx skills` installer and a target project with tests.
- Exact Allure CLI flags and selectors are intentionally not stored in the skills; they are discovered from the project and local Allure help at runtime.

## Related

- [Awesome QA Skills - Bilingual QA Testing Suite Setup](/hermes/skills/catalog/awesome-qa-skills-setup)
- [AvdLee Swift Testing Skill - XCTest Migration Setup](/hermes/skills/catalog/avdlee-swift-testing-agent-skill-setup)
- [BMad Test Architecture - Enterprise QA Skills Setup](/hermes/skills/catalog/bmad-test-architecture-enterprise-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- If Allure reporting is not configured yet, run allure-configure-reporting first; use allure-configure-agent-workflow once per project, then allure-agent-mode for everyday test work.
- Keep `--global` handy for a per-user install so the skills are visible across every project you touch.
- Restart or reload the agent after install, or the newly added skills will not be discovered.
- Let the agent review runtime artifacts before source code; the manifest, findings and per-test evidence are cheaper and more reliable than re-reading long logs.
- Use `--report auto` (or another supported mode) for final review runs so you can share the report as a clickable absolute link.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
