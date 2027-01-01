---
title: "Mavka Unit Test Skills - Java Testing Setup"
description: "mavka-ai/unit-tests-skills: 0.5K combined installs; agent skills for generating high-quality Java unit tests with JUnit 5, Mockito and AssertJ."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mavka-ai-unit-tests-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "unit testing", "java", "junit"]
---

# Mavka Unit Test Skills - Setup Guide

**Source:** [mavka-ai/unit-tests-skills](https://www.skills.sh/mavka-ai/unit-tests-skills) via skills.sh - 0.5K combined installs across 2 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 79 stars, MIT license, `main` branch, last pushed 2026-09-23, two skills under `skills/<name>/SKILL.md` with `rules/` subfolders, 58 files.
**Category:** Unit testing (Java, JUnit 5, Mockito, AssertJ, Given-When-Then test cases)
**Quality Tier:** 🟢 Green. 2 of 2 sampled skills, 3 scanners each: 6 Pass, 0 Warn, 0 Fail.

mavka-ai/unit-tests-skills gives an agent a testing process instead of a one-shot prompt: plan the cases from the code's branches, generate focused tests, compile them and run them before reporting done. Two skills split the work: generate-test-cases is analysis only (a structured list of Given-When-Then cases), while generate-tests runs the full plan, generate, compile and run workflow.

In a benchmark on a pinned Spring Petclinic target with 12 injected defects, suites generated with the skill killed 10-11 mutants versus 5 without, at the same 100% branch coverage. The rules encode real discipline plus Java specifics (JUnit 5, Mockito, AssertJ, and no @SpringBootTest in unit tests).

## Installation

Install with the skills CLI, then add the AGENTS.md snippet so agents know when to use the skills:

```bash
npx skills add mavka-ai/unit-tests-skills
```

Or install specific skills:

```bash
npx skills add mavka-ai/unit-tests-skills --skill generate-test-cases
npx skills add mavka-ai/unit-tests-skills --skill generate-tests
```

For Claude Code, install as a plugin:

```text
/plugin marketplace add mavka-ai/unit-tests-skills
/plugin install unit-tests-skills@mavka
```

Add the AGENTS.md snippet from `templates/AGENTS-SNIPPET.md` to your project's AGENTS.md. The openskills alternative generates and syncs AGENTS.md automatically.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| generate-test-cases | 278 | Analysis only: list the test cases a code branch needs in Given-When-Then form without generating code. |
| generate-tests | 230 | Full workflow: plan, generate, compile and run focused unit tests (JUnit 5, Mockito, AssertJ). |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

An agent told to "write tests" can stop as soon as the build is green, and a green suite with full branch coverage can still miss real defects. These skills replace that one-shot prompt with a process: plan the cases from the code's branches, generate focused tests, compile them and run them before reporting done.

The benchmark is the concrete payoff: against a pinned Spring Petclinic target with 12 injected defects, suites generated with the skill killed 10-11 mutants versus 5 without, at the same 100% branch coverage. The rules encode real discipline (test behaviors not methods, no logic in tests, public APIs first) plus Java specifics.

The AGENTS.md snippet matters for triggering: skills alone fire 53% of the time, while an AGENTS.md reference lifts that toward 100%.

## Usage

| You say | What happens |
|---|---|
| "Generate tests for OrderService.java" | Runs generate-tests: plans, writes, compiles and runs the unit tests. |
| "List the test cases this class needs" | Runs generate-test-cases and outputs Given-When-Then cases without code. |
| "Review my testing strategy" | Runs generate-test-cases to analyze coverage and list needed cases. |
| "Add unit tests to this controller" | Runs generate-tests with controller rules and mocks. |
| "Check my tests compile and pass" | Runs the compile and run steps before reporting done. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mavka-ai/unit-tests-skills/main/skills/generate-tests/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/mavka-ai/unit-tests-skills/main/skills/generate-test-cases/SKILL.md | head -8
```

After installing, confirm the skills are present in the agent's skills directory and read each SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| generate-test-cases | Pass | Pass | Pass |
| generate-tests | Pass | Pass | Pass |

Both listings were sampled, with 6 Pass, 0 Warn and 0 Fail across the three scanners.

## Limitations

- Snapshot data, verified 2027-01-01: 508 combined installs across 2 indexed listings; 79 GitHub stars; MIT; last pushed 2026-09-23. Counts drift over time.
- Java is the primary target (JUnit 5, Mockito, AssertJ); the general rules apply elsewhere but language-specific rules are Java-only.
- Best triggering needs the AGENTS.md snippet added to the project.
- The benchmark is one fixed scenario; results vary across codebases, tasks and models.

## Related

- [HelpMeTest Skills - Test-First QA Agent Skill Setup](/hermes/skills/catalog/help-me-test-skills-setup)
- [testbud Skills - Agent Harness Testing Setup](/hermes/skills/catalog/zernie-testbud-setup)
- [Coding Skills - Code Quality Principles for Agents Setup](/hermes/skills/catalog/jordancoin-codingskills-setup)
- [Codacy Skills - Code Quality and Coverage Setup](/hermes/skills/catalog/codacy-codacy-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run generate-test-cases first to review the plan before any test code is written.
- Add the AGENTS.md snippet so the skills trigger reliably.
- Install as a plugin for namespaced `/unit-tests-skills:...` commands.
- Use `npx skills update generate-test-cases generate-tests` to stay current.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
