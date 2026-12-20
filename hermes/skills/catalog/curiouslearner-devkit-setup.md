---
title: "DevKit - Claude Code Development Skills Toolkit Setup"
description: "curiouslearner/devkit: 2.2K combined installs across 52 listings; 52 Claude Code skills spanning development, code quality, APIs, and DevOps."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/curiouslearner-devkit-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "development", "code quality"]
---

# DevKit - Setup Guide

**Source:** [curiouslearner/devkit](https://www.skills.sh/curiouslearner/devkit) via skills.sh - 2.2K combined installs across 52 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 30 stars, MIT license, `main` branch, last pushed 2025-10-20, 52 skills at `skills/<name>/SKILL.md` plus slash commands, hooks and a Claude Code plugin manifest (65 files).
**Category:** Development toolkit / code quality
**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 53 Pass, 2 Warn, 5 Fail.

DevKit is a Claude Code plugin by Sanyam Khurana providing 52 development skills across ten categories: code quality, testing, API development, database, security (defensive only), DevOps, productivity, data analytics, language-specific helpers and collaboration. It loads on session start via hooks and exposes skills with `@` invocation plus slash commands.

The catalog ranges from everyday tasks (`@code-formatter`, `@test-generator`, `@commit-helper`) to specialized helpers (`@schema-visualizer`, `@openapi-generator`, `@secret-scanner`). Skills are specialized prompts that guide the agent through tasks with expert-level knowledge and best practices.

## Installation

Recommended (Claude Code plugin system):

```bash
/plugin marketplace add CuriousLearner/devkit-marketplace
/plugin install devkit@devkit-marketplace
```

Manual (symlink into the plugins directory):

```bash
git clone https://github.com/CuriousLearner/devkit.git
ln -s $(pwd)/devkit ~/.claude/plugins/devkit
```

The repo's README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add curiouslearner/devkit
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| csv-processor | 405 | Parse, transform and analyze CSV files with advanced manipulation. |
| report-generator | 183 | Generate markdown and HTML reports from data with charts and tables. |
| dead-code-detector | 92 | Identify unused code, imports, variables and functions for safe removal. |
| java-maven-helper | 47 | Maven build system, dependency management and Java project config. |
| chart-generator | 47 | Generate charts and visualizations from data across charting libraries. |
| api-tester | 45 | Quick API endpoint testing with request and response validation. |
| secret-scanner | 43 | Detect accidentally committed secrets and credentials. |
| resource-monitor | 41 | Monitor CPU, memory, disk and network during development. |
| refactor-assistant | 41 | Automated code refactoring suggestions and implementation. |
| conflict-resolver | 39 | Smart git merge conflict resolution with context analysis. |
| log-analyzer | 37 | Parse application logs to identify errors, patterns and insights. |
| json-transformer | 37 | Transform, manipulate and analyze JSON data structures. |
| code-explainer | 37 | Explain complex code in clear terms for team knowledge sharing. |
| api-documentation | 36 | Auto-generate API documentation with examples and schemas. |
| python-venv-manager | 35 | Python virtual environment management and dependency handling. |
| docker-helper | 33 | Docker Compose generation, optimization and troubleshooting. |
| data-validator | 33 | Validate data against schemas, business rules and quality standards. |
| architecture-documenter | 33 | Document system architecture and design decisions. |

The remaining 34 indexed listings range from 23 to 32 installs.

## Why This Matters for Hermes Agents

DevKit bundles the small, high-frequency development tasks that otherwise fragment an agent's context into dozens of ad-hoc prompts. Having one plugin with 52 skills means the agent consistently applies the same formatting, testing and review conventions instead of improvising each time.

The category spread is the point: a single install covers code quality, APIs, databases, security and DevOps, so a builder gets a coherent toolkit without assembling it skill by skill. The slash commands (`/devkit:quality-check`, `/devkit:pre-deploy`) add repeatable gates for the moments before commit or deploy. The defensive-only security stance is worth noting too: the security skills scan your code, they do not ship offensive tooling.

## Usage

| You say | What happens |
|---|---|
| "Format all TypeScript files in src/" | @code-formatter auto-formats across languages. |
| "Write unit tests for UserService" | @test-generator generates tests from existing code patterns. |
| "Test POST /api/users" | @api-tester sends the request and validates the response. |
| "Find dead code in this module" | @dead-code-detector identifies unused imports and functions. |
| "Review my auth logic" | @code-reviewer runs a best-practices review. |
| "Check my dependencies for CVEs" | @dependency-auditor flags known vulnerabilities. |
| "Run pre-deployment validation" | /devkit:pre-deploy runs the deployment checklist. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/CuriousLearner/devkit/main/skills/csv-processor/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/CuriousLearner/devkit/main/skills/api-tester/SKILL.md | head -12
```

After installing, the plugin loads on session start and prints a confirmation; run `/devkit:list` to enumerate all 52 skills.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| csv-processor | Pass | Pass | Pass |
| report-generator | Pass | Pass | Pass |
| dead-code-detector | Pass | Pass | Pass |
| java-maven-helper | Pass | Pass | Warn |
| chart-generator | Pass | Pass | Pass |
| api-tester | Pass | Pass | Fail |
| secret-scanner | Pass | Pass | Pass |
| resource-monitor | Pass | Pass | Fail |
| refactor-assistant | Pass | Pass | Pass |
| conflict-resolver | Pass | Pass | Pass |
| log-analyzer | Pass | Pass | Pass |
| json-transformer | Pass | Pass | Pass |
| code-explainer | Pass | Pass | Pass |
| api-documentation | Pass | Pass | Pass |
| python-venv-manager | Fail | Pass | Fail |
| docker-helper | Pass | Pass | Warn |
| data-validator | Pass | Pass | Fail |
| architecture-documenter | Pass | Pass | Pass |
| schema-visualizer | Pass | Pass | Pass |
| meeting-notes | Pass | Pass | Pass |

Across the 20 sampled skills the scanners returned 53 Pass, 2 Warn and 5 Fail verdicts. The Fails are Snyk on api-tester, resource-monitor and data-validator plus a Gen Agent Trust Hub and Snyk Fail on python-venv-manager; the two Warns are Snyk on java-maven-helper and docker-helper.

## Limitations

- Snapshot data, verified 2026-12-20: 2,179 combined installs across 52 indexed listings; 30 GitHub stars; MIT license; last pushed 2025-10-20. Counts drift over time.
- The repo has not been pushed since 2025-10-20; treat it as a maintained but dormant toolkit.
- The README documents Claude Code plugin and `@`-invocation mechanics; Hermes and other SKILL.md-capable agents read the skill layer but not the plugin hooks.
- api-tester, resource-monitor, python-venv-manager and data-validator carry Snyk Fails; review those skills before use.
- The index counts 52 listings, matching the README's 52-skill claim; the table above shows the 18 with 33 or more installs.

## Related

- [Awesome Claude Code Toolkit - Setup Guide](/hermes/skills/catalog/awesome-claude-code-toolkit-setup)
- [Rust Skills - Rust Engineering Skills Setup Guide](/hermes/skills/catalog/full-stack-skills-rust-skills-setup)
- [Claude Code Tauri Skills - Tauri v2 Development Setup](/hermes/skills/catalog/claude-code-tauri-skills-setup)
- [Claude Plugins (Bankr) - Web3 Development Toolkit](/hermes/skills/catalog/claude-plugins-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Invoke skills with `@skill-name` plus a concrete instruction for best results.
- Run `/devkit:quality-check` and `/devkit:pre-deploy` as a gate before commit or deploy.
- Use @secret-scanner and @dependency-auditor on every code review to catch leaks and CVEs early.
- A symlink install tracks the repo, so `/plugin update devkit` picks up the latest version.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
