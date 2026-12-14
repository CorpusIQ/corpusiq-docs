---
title: "Testomatio Skills - Test Management and QA Setup"
description: "Setup guide for testomatio/skills: 4.8K combined installs across 58 listings; test design, automation review and QA workflow skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/testomatio-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "test management", "qa", "test automation"]
---

# Testomatio Skills - Test Management and QA Setup

**Source:** [testomatio/skills](https://www.skills.sh/testomatio/skills) via skills.sh - 4.8K combined installs across 58 indexed listings; first seen December 2026 (Dec 14, 2026 morning sweep)

**GitHub:** 23 stars, no license, `master` branch, last pushed 2026-12-11. Canonical agent-agnostic skills live under `skills/<name>/SKILL.md`, with Claude Code plugin wrappers grouped under `plugins/<category>/skills/`.

**Category:** Test management and QA

**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 49 Pass, 10 Warn, 1 Fail.

testomatio/skills is the official agent-skills suite from Testomat.io, the test-management platform, published as a single repo of 58 indexed skills. It spans the full QA lifecycle: writing and improving test cases, automating manual tests, syncing cases to a TMS, scanning projects, analyzing pull requests and reporting end-to-end test runs.

The suite is organized around the Testomat.io platform. Skills such as sync-test-cases-with-tms, testomatio-mcp and qa-e2e-tests-reporting tie directly into it, while authoring and analysis skills like qa-write-test-cases and pull-request-diff-analyzer run against a local repo or pull request without a platform account.

## Installation

Any agent via the skills CLI:

```bash
npx skills add testomatio/skills
```

Or a single skill:

```bash
npx skills add testomatio/skills --skill qa-write-test-cases
```

Update installed skills with `npx skills update`. The repo also bundles skills as Claude Code plugins grouped by requirements, test-management, test-automation, qa-process and explorbot.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| qa-write-test-cases | 188 | Generate test cases, checklists and QA docs from requirements, tickets or a bare prompt. |
| qa-thinking | 170 | Analyze a feature from a QA angle: edge cases, negative flows, abuses and unobvious scenarios. |
| improve-test-cases | 166 | Analyze and improve existing markdown test cases for clarity and TMS format compliance. |
| detect-duplicate-test-cases | 150 | Find duplicate, near-duplicate and overlapping test cases, with keep/merge/remove recommendations. |
| debug-fix-failed-flaky-autotests | 144 | Diagnose and fix failing or flaky automated tests, including local-pass but CI-fail cases. |
| automate-manual-test-cases | 142 | Convert manual test cases into maintainable automated scripts following framework best practices. |
| testomatio-mcp | 140 | Configure the Testomat.io MCP server for run analysis, failure clustering and defect triage. |
| sync-test-cases-with-tms | 139 | Pull, push and sync markdown test cases between a local project and Testomat.io. |
| qa-e2e-tests-reporting | 137 | Detect a test framework and install the Testomat.io reporter so runs report to the TMS. |
| scan-automation-project | 135 | Inventory a codebase for QA: type, languages, frameworks, tests and Testomat.io access. |
| pull-request-diff-analyzer | 135 | Analyze a PR or branch diff to detect features and fixes and extract acceptance criteria. |
| qa-requirement-reviewer | 133 | Requirement review workflow for qa-requirement-reviewer. |
| qa-lead-strategy-advisor | 133 | Strategic QA advisor: interview and scan, then deliver a prioritized roadmap routing to specialized skills. |
| explorbot-plan | 133 | Write an Explorbot test plan by hand from a feature, requirements, ticket or docs. |
| qa-pr-requirements-analyzer | 131 | Extract requirements and expected behavior linked to a pull request. |
| explorbot-setup | 131 | Install Explorbot into a project with config, AI provider and login knowledge. |
| explorbot-fundamentals | 131 | Run and debug Explorbot from the command line: flags, results and failures. |
| qa-automation-test-consolidation | 130 | Detect redundant tests, duplicated logic and parameterization opportunities across a suite. |

The remaining 40 indexed listings range from 1 to 129 installs.

## Why This Matters for Hermes Agents

QA work is usually a manual, multi-tool job that stalls when test cases have to be written, automated, synced to a TMS and reported on separately. This suite collapses those steps into one source an agent can drive end to end, so a Hermes agent can deliver test cases, automated scripts and run reports rather than a plan or a todo list.

The suite is organized by job, not by tool. An agent asked to "write tests for this feature" reaches for qa-write-test-cases; asked to "review this as QA" it reaches for qa-thinking; asked to "set up test reporting" it reaches for qa-e2e-tests-reporting. That name-level mapping means the agent picks the right skill without re-reading a manual.

For operators the range matters too: the catalog covers authoring, review, automation, TMS sync, PR analysis and Explorbot browser testing, so one source handles most of a recurring QA pipeline. Skills that need the platform are clearly named, so a team without a Testomat.io account can still use the standalone authoring and analysis skills.

## Usage

| You say | What happens |
|---|---|
| "Write test cases for this feature" | qa-write-test-cases generates test cases and checklists from requirements, tickets or a bare prompt. |
| "Review this feature as QA" | qa-thinking analyzes edge cases, negative flows, abuses and unobvious scenarios. |
| "Automate these manual test cases" | automate-manual-test-cases converts them into maintainable automated scripts. |
| "Sync my test cases to Testomat.io" | sync-test-cases-with-tms pushes or pulls markdown cases between the project and the TMS. |
| "Set up test reporting for this project" | qa-e2e-tests-reporting detects the framework and installs the Testomat.io reporter. |
| "Find duplicate tests in this suite" | detect-duplicate-test-cases flags near-duplicate and overlapping cases to keep, merge or remove. |
| "Set up QA for this project" | qa-lead-strategy-advisor interviews and scans, then returns a prioritized QA roadmap. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `master` branch (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/testomatio/skills/master/skills/qa-write-test-cases/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| qa-write-test-cases | Pass | Pass | Warn |
| qa-thinking | Pass | Pass | Warn |
| improve-test-cases | Pass | Pass | Pass |
| detect-duplicate-test-cases | Pass | Pass | Pass |
| debug-fix-failed-flaky-autotests | Pass | Pass | Pass |
| automate-manual-test-cases | Pass | Pass | Pass |
| testomatio-mcp | Pass | Pass | Warn |
| sync-test-cases-with-tms | Pass | Pass | Warn |
| qa-e2e-tests-reporting | Pass | Pass | Fail |
| scan-automation-project | Pass | Pass | Pass |
| pull-request-diff-analyzer | Pass | Pass | Warn |
| qa-requirement-reviewer | Pass | Pass | Warn |
| qa-lead-strategy-advisor | Pass | Pass | Pass |
| explorbot-plan | Pass | Pass | Pass |
| qa-pr-requirements-analyzer | Pass | Pass | Warn |
| explorbot-setup | Pass | Pass | Pass |
| explorbot-fundamentals | Pass | Pass | Warn |
| qa-automation-test-consolidation | Pass | Pass | Pass |
| testing-workflow | Pass | Pass | Warn |
| qa-test-code-coverage | Pass | Pass | Warn |

The sample covers 20 of 58 indexed listings.

## Limitations

- Snapshot data, verified Dec 14, 2026: 4,776 combined installs across 58 indexed listings; 23 GitHub stars; no license; last pushed 2026-12-11. Counts drift over time.
- Security verdicts cover only 20 of 58 listings; qa-e2e-tests-reporting carries one Snyk Fail, and ten sampled skills carry a Snyk Warn (including qa-write-test-cases, qa-thinking and testomatio-mcp).
- The repo has no LICENSE file, so there is no stated reuse license.
- One indexed listing, Testomat Allure Adapter Setup (114 installs), carries spaces in its display name and is reported outside the skill-name table above.
- Several skills (sync-test-cases-with-tms, testomatio-mcp, qa-e2e-tests-reporting) deliver full value only with a Testomat.io account.
- Install counts are concentrated in the top skills; the long tail carries little community signal on its own.

## Related

- [testbud Skills - Agent Harness Testing Setup](/hermes/skills/catalog/zernie-testbud-setup)
- [e2e Skills - Agentic End-to-End Testing Setup](/hermes/skills/catalog/e2e-inc-e2e-setup)
- [Fugazi QA Skills - Test Automation Setup](/hermes/skills/catalog/fugazi-test-automation-skills-agents-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill (for example qa-write-test-cases) to start, then add sync and reporting skills once you have a Testomat.io project.
- Pair qa-lead-strategy-advisor with testing-workflow: the advisor plans the roadmap and testing-workflow executes it.
- Run scan-automation-project before any automation work to get an inventory of frameworks, tests and Testomat.io access.
- Connect a Testomat.io account before running the TMS, MCP and reporting skills, since those deliver full value only with the platform.
- The suite ships a Claude Code plugin marketplace route grouped by requirements, test-management, test-automation, qa-process and explorbot.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
