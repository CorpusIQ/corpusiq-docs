---
title: "Testland QA Skills - Quality Engineering Suite Setup"
description: "testland/qa: 1.5K combined installs across 96 listings; curated QA plugin marketplace of test automation, API, load, security and mobile skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/testland-qa-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "qa", "testing", "accessibility"]
---

# Testland QA Skills - Setup Guide

**Source:** [testland/qa](https://www.skills.sh/testland/qa) via skills.sh - 1.5K combined installs across 96 indexed listings; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 70 stars, MIT license, `main` branch, last pushed 2026-12-21, skills under `plugins/<plugin>/skills/<name>/SKILL.md` with role bundles in `packs/`, 12,459 files.
**Category:** Software quality engineering and QA testing (automation, API, load, security, accessibility, mobile)
**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 44 Pass, 14 Warn, 2 Fail.

testland/qa is a curated quality-engineering plugin marketplace for Claude Code whose skills also install into any agent through the skills.sh CLI. It ships plugins scoped to one QA area each, skills that wrap one tool or technique, and task-scoped subagents, all reviewed before merge under a six-dimension quality rubric with a hard reject for uncited claims.

The catalog spans accessibility, async jobs, BDD, bug reproduction, cache testing, defect management, GraphQL, load testing, manual testing, mobile, multi-tenancy, mutation testing, property-based testing, test data and visual regression. Components stay dormant until a matching task activates them, so adding a plugin adds capability without noise.

## Installation

Add the marketplace once in Claude Code, then install the essentials bundle (role bundles pull in their member plugins automatically):

```text
/plugin marketplace add testland/qa
/plugin install qa-starter@testland-qa
```

Stack-specific roles are also available, for example `/plugin install qa-role-security@testland-qa` (AppSec), `/plugin install qa-role-frontend@testland-qa` (web UI) and `/plugin install qa-role-backend@testland-qa` (API and distributed).

On any other agent, install skills through the skills.sh CLI. The CLI installs skills only; the role bundles and agents need Claude Code:

```bash
npx skills add testland/qa
npx skills add testland/qa --skill <skill>
```

You can also clone the repository directly into the Claude Code marketplaces directory.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| bug-report-template | 25 | Turns a complaint or CI failure into a structured, actionable bug report. |
| ci-failure-triage | 23 | Decides what kind of failure a red CI test is before anyone starts fixing it. |
| mutant-survival-triage | 22 | Classifies surviving mutants from StrykerJS, PIT, mutmut or Mull into fixable cases. |
| decision-table-test-design | 22 | Builds manual test cases from a decision table when a spec depends on several conditions. |
| cucumber-testing | 22 | Answers Cucumber and Gherkin questions and sets up Cucumber-JVM, Cucumber-JS or Ruby. |
| cross-tenant-data-leak-tests | 22 | Designs tenant isolation tests and a CI leak gate for multi-tenant apps. |
| load-testing-overview | 21 | Picks the load tool and profile for a service, or finds a live incident cause. |
| k6-load-testing | 21 | Writes HTTP, WebSocket and gRPC load tests in JavaScript with k6. |
| confirmation-testing-workflow | 21 | Proves a claimed defect fix actually reached and works in the build under test. |
| chromatic-visual-regression-testing | 21 | Runs Chromatic visual regression tests for Storybook, Playwright and Cypress. |
| cache-key-discriminator-audit | 21 | Checks cache keys that must separate users, tenants and per-user responses. |
| boundary-value-generator | 21 | Generates boundary-value tests for functions, fields and endpoints with limits. |
| axe-a11y | 21 | Adds axe-core accessibility scanning to existing tests and CI. |
| aria-authoring-patterns | 21 | Gives the W3C ARIA Authoring Practices pattern for custom interactive widgets. |
| appium-testing | 21 | Answers Appium mobile UI test questions for one iOS and Android suite. |
| apollo-server-tests | 21 | Adds in-process and supertest coverage to an Apollo Server v4+ GraphQL service. |
| a11y-violation-gate | 21 | Builds a CI ratchet that fails only on new WCAG violations a PR introduces. |

The remaining 79 indexed listings range from 11 to 20 installs.

## Why This Matters for Hermes Agents

Quality engineering is the area where an agent is most tempted to invent: a load target, a cache key, a tenant boundary or an accessibility rule, each of which fails only in production. These skills replace that guesswork with named tools and techniques, and the marketplace itself enforces a quality bar that rejects uncited claims at review time.

The sampling pattern is what makes the suite useful to builders. Plugins are scoped narrowly, so a Hermes agent installs only the plugins its stack needs, and each skill stays dormant until a request matches its trigger. The multi-tenancy, cache and accessibility skills are the highest risk per install because they catch defects no unit test will.

The two Fail verdicts in the sample (Chromatic visual regression and Appium, both Snyk) are tooling wrappers rather than app code, but they are a reminder to review any skill before it runs in a sensitive project.

## Usage

| You say | What happens |
|---|---|
| "Write load tests for my API" | Loads k6-load-testing and returns VU scripts with checks and staged ramps. |
| "My load test passes but the app still feels slow" | Loads load-testing-overview and picks the tool and profile that find the real cause. |
| "Add accessibility checks to CI" | Loads axe-a11y or a11y-violation-gate and adds scanning that fails on new violations. |
| "A user saw another tenant's data" | Loads cross-tenant-data-leak-tests and builds an isolation test plus a CI leak gate. |
| "Turn this CI failure into a bug report" | Loads bug-report-template and produces a report from JUnit, Allure or Playwright output. |
| "Why did my mutation score drop" | Loads mutant-survival-triage and classifies each surviving mutant. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/testland/qa/main/plugins/qa-load-testing/skills/k6-load-testing/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/testland/qa/main/plugins/qa-bug-repro/skills/bug-report-template/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| bug-report-template | Pass | Pass | Warn |
| ci-failure-triage | Pass | Pass | Pass |
| mutant-survival-triage | Pass | Pass | Pass |
| decision-table-test-design | Pass | Pass | Pass |
| cucumber-testing | Pass | Pass | Pass |
| cross-tenant-data-leak-tests | Pass | Warn | Warn |
| load-testing-overview | Pass | Pass | Pass |
| k6-load-testing | Pass | Warn | Warn |
| confirmation-testing-workflow | Pass | Warn | Warn |
| chromatic-visual-regression-testing | Pass | Pass | Fail |
| cache-key-discriminator-audit | Pass | Warn | Pass |
| boundary-value-generator | Pass | Pass | Pass |
| axe-a11y | Pass | Pass | Warn |
| aria-authoring-patterns | Pass | Pass | Pass |
| appium-testing | Pass | Pass | Fail |
| apollo-server-tests | Pass | Pass | Pass |
| a11y-violation-gate | Pass | Pass | Warn |
| fast-check-testing | Pass | Pass | Pass |
| cron-job-test-author | Pass | Warn | Warn |
| bug-tracker-workflow | Pass | Warn | Warn |

The sample covers 20 of 96 indexed listings, with 44 Pass, 14 Warn and 2 Fail across the three scanners. The two Fail cells are chromatic-visual-regression-testing and appium-testing (both Snyk); the Warn cells cluster around multi-tenancy, load and defect-management skills. The other 76 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2027-01-02: 1,517 combined installs across 96 indexed listings; 70 GitHub stars; MIT; last pushed 2026-12-21. Counts drift over time.
- Only 20 of the 96 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The skills.sh CLI installs skills only; the qa-starter and qa-role-* bundles and the subagents require Claude Code.
- Skills are nested under `plugins/<plugin>/skills/<name>/`, so the raw path is longer than a flat skills/ layout.
- The repository is a marketplace plus docs and evals, so the file count (12,459) reflects far more than the 96 indexed skills.

## Related

- [Awesome QA Skills - Bilingual QA Testing Suite Setup](/hermes/skills/catalog/awesome-qa-skills-setup)
- [TestDino Playwright Skills - 79-Guide Testing Suite Setup](/hermes/skills/catalog/testdino-playwright-skill-setup)
- [Cypress AI Toolkit - E2E Testing Skills](/hermes/skills/catalog/cypress-ai-toolkit-setup)
- [e2e Skills - Agentic End-to-End Testing Setup](/hermes/skills/catalog/e2e-inc-e2e-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with the qa-starter bundle, then add stack-specific roles only for the areas you actually test.
- Install individual plugins one at a time so a long skill list does not crowd the agent.
- Let the agent pick the skill from its description; the trigger wording carries the words people actually use.
- Run the accessibility and cache-key skills together on multi-tenant or consumer apps, where leaks and a11y regressions are hardest to spot.
- Review a plugin's components before installing it into a sensitive project; the quality bar helps but you remain in control of what runs.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
