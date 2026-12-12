---
title: "Fugazi QA Skills - Test Automation Setup"
description: "Setup guide for fugazi/test-automation-skills-agents: 1.8K combined installs across 13 listings; QA automation agents, instructions and skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/fugazi-test-automation-skills-agents-setup/"
robots: "index,follow"
last_updated: "2026-12-12"
tags: ["hermes skill", "agent skill", "skill setup", "qa automation", "playwright", "selenium", "test planning"]
---

# Fugazi QA Skills - Setup Guide

**Source:** [fugazi/test-automation-skills-agents](https://www.skills.sh/fugazi/test-automation-skills-agents) via skills.sh - 1.8K combined installs across 13 indexed listings; first seen Dec 12, 2026 (Dec 12, 2026 morning sweep)

**GitHub:** 278 stars, MIT license, `main` branch, last pushed 2026-12-01. Eleven skill directories under `skills/` (led by playwright-e2e-testing, qa-manual-istqb, a11y-playwright-testing, api-testing and playwright-regression-testing), seven agent definitions under `agents/`, and lean instruction files under `instructions/`; two indexed listings (qa-test-planner, webapp-playwright-testing) have no matching skills/ directory.

**Category:** QA test automation (Playwright, Selenium, accessibility, API and regression testing)

**Quality Tier:** 🟠 Orange - 1 Snyk Fail cell (qa-functional-testing) and 2 Snyk Warn cells (playwright-cli, accessibility-selenium-testing) across 13 sampled verdicts; Gen Agent Trust Hub and Socket Pass on all 13.

fugazi/test-automation-skills-agents is a tool-agnostic library of agents, instructions and skills for QA automation engineers, built to be copied into real testing projects. The skills cover Playwright TypeScript UI specs, Selenium Java suites, accessibility testing with axe-core, API contract testing, regression strategy and manual ISTQB-aligned QA artifacts, while seven specialized agents (QA Orchestrator, Playwright Test Planner, Generator and Healer, API Tester Specialist, Selenium Test Specialist, Test Refactor Specialist) route and execute test work.

The repo is a documentation/knowledge base with no build or test system; its only validation is a dependency-free structural linter (`node scripts/lint-skills.mjs`, 0 errors required, run in CI). It carries an MIT license, 278 stars, and was last pushed 2026-12-01. Security verdicts are mixed: 10 of 13 skills pass all three scanners, while playwright-cli and accessibility-selenium-testing carry a Snyk Warn and qa-functional-testing carries a Snyk Fail.

## Installation

```sh
npx skills add https://github.com/fugazi/test-automation-skills-agents --skill playwright-e2e-testing
```

Install the other skills by name the same way (a11y-playwright-testing, webapp-selenium-testing, qa-manual-istqb, accessibility-selenium-testing, playwright-regression-testing, playwright-cli, api-testing, grill-me-qa, qa-investigation, qa-functional-testing).

For Claude Code, subscribe to the repository as a plugin marketplace and install the plugin:

```
/plugin marketplace add fugazi/test-automation-skills-agents
/plugin install test-automation-skills-agents@fugazi-test-automation
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| playwright-e2e-testing | 663 | Author and maintain versioned Playwright TypeScript UI specs for browser user flows. |
| qa-manual-istqb | 244 | Create QA artifacts from requirements: test plans, cases, bug reports, regression suites and traceability. |
| a11y-playwright-testing | 160 | Accessibility testing with Playwright and axe-core: WCAG 2.2 AA checks, keyboard and focus tests, ARIA validation. |
| api-testing | 125 | Test REST and GraphQL endpoint contracts with the Playwright request fixture or REST Assured. |
| qa-test-planner | 106 | QA test planning; no matching skills/ directory in the current tree (the README documents a separate Playwright Test Planner agent). |
| playwright-regression-testing | 101 | Govern Playwright regression suites: selection, tiers, CI/CD, sharding and flaky-test management. |

The remaining 7 indexed listings range from 6 to 94 installs.

## Why This Matters for Hermes Agents

QA automation is repetitive and pattern-heavy, and this library hands an agent the playbooks: locator priority and stable-locator strategies, Page Object Model patterns, explicit waits instead of sleeps, axe-core accessibility workflows, and ISTQB-aligned test design. A Hermes agent can generate versioned Playwright specs, run WCAG 2.2 AA scans, stabilize a flaky suite, and produce test plans and traceability matrices from requirements, rather than improvising each time.

The tool-agnostic design is the point: the same skill content works whether the harness is Claude Code, Cursor, Copilot, OpenCode or Devin Desktop, and the instructions/ layer enforces cross-cutting conventions such as single-tag test classification and no-hard-waits rules. The linter is the repo's own quality gate, so edits to a skill, agent or instruction are checked the same way in CI.

## Usage

| You say | What happens |
|---|---|
| "Write Playwright E2E tests for checkout" | playwright-e2e-testing authors versioned specs with Page Objects and stable locators. |
| "Add automated a11y scans for our auth pages" | a11y-playwright-testing adds axe-core WCAG 2.2 AA and keyboard-navigation checks. |
| "Create API tests for user endpoints with schema validation" | api-testing writes REST or GraphQL contract tests with schema checks. |
| "Generate a test plan and traceability matrix" | qa-manual-istqb produces ISTQB-aligned QA artifacts from requirements. |
| "Organize our tests into smoke, selective and full tiers" | playwright-regression-testing designs tiered selection and CI/CD. |
| "Find the root cause of this flaky test" | qa-investigation reproduces and diagnoses the failure. |
| "Grill me on our Playwright migration plan" | grill-me-qa runs a guided interview against the plan. |

## Verification

Confirm the skills landed in the agent skills directory, then probe the raw SKILL.md on the `main` branch before reviewing (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/fugazi/test-automation-skills-agents/main/skills/playwright-e2e-testing/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified Dec 12, 2026) - re-check the security pages on skills.sh before production use:

Ten of the 13 skills pass all three scanners; playwright-cli and accessibility-selenium-testing carry a Snyk Warn, and qa-functional-testing carries a Snyk Fail.

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| playwright-e2e-testing | Pass | Pass | Pass |
| qa-manual-istqb | Pass | Pass | Pass |
| a11y-playwright-testing | Pass | Pass | Pass |
| api-testing | Pass | Pass | Pass |
| qa-test-planner | Pass | Pass | Pass |
| playwright-regression-testing | Pass | Pass | Pass |
| playwright-cli | Pass | Pass | Warn |
| webapp-selenium-testing | Pass | Pass | Pass |
| webapp-playwright-testing | Pass | Pass | Pass |
| grill-me-qa | Pass | Pass | Pass |
| accessibility-selenium-testing | Pass | Pass | Warn |
| qa-investigation | Pass | Pass | Pass |
| qa-functional-testing | Pass | Pass | Fail |

The sample covers all 13 indexed listings.

## Limitations

- Snapshot data, verified Dec 12, 2026: 1,824 combined installs across 13 indexed listings; 278 GitHub stars; MIT; last pushed 2026-12-01. Counts drift over time.
- The install index outruns the tree by two listings: qa-test-planner and webapp-playwright-testing carry install counts but have no matching skills/ directory, and the README's 11-skill catalog does not list them.
- qa-functional-testing carries a Snyk Fail and two skills carry a Snyk Warn; re-check the skills.sh security pages before production use.
- This is a documentation/knowledge base with no build or test system; its only validation is the dependency-free structural linter `node scripts/lint-skills.mjs`.
- Skills are loaded progressively by supporting tools, and some frontmatter fields are adapter-specific and may be ignored by a given harness.

## Related

- [TestDino Playwright Skills - 79-Guide Testing Suite Setup](/hermes/skills/catalog/testdino-playwright-skill-setup)
- [Momentic Skills - AI QA Testing Suite Setup Guide](/hermes/skills/catalog/momentic-skills-setup)
- [Cypress AI Toolkit - E2E Testing Skills](/hermes/skills/catalog/cypress-ai-toolkit-setup)
- [Meticulous Agent Skills - Visual Regression Testing Setup](/hermes/skills/catalog/meticulous-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Copy the content into your tool's repo-level rules rather than treating it as a runnable package; it is a knowledge base.
- Install only the skills your stack uses (Playwright TypeScript vs Selenium Java); the README lists all 11 by name.
- Run `node scripts/lint-skills.mjs` after editing any skill, agent or instruction; CI enforces 0 errors.
- If a skill does not trigger automatically, mention it by name in the prompt (for example "use playwright-e2e-testing").
- Re-check the skills.sh security pages for qa-functional-testing and the two Snyk-Warn skills before production use.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
