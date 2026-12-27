---
title: "Marmicode Skills - Charted Coding and Angular Testing"
description: "marmicode/skills: 0.6K combined installs across 8 listings; Charted Coding workflow and Angular testing skills for coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/marmicode-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "angular", "tdd", "testing"]
---

# Marmicode Skills - Setup Guide

**Source:** [marmicode/skills](https://www.skills.sh/marmicode/skills) via skills.sh - 0.6K combined installs across 8 indexed listings; first seen Dec 26, 2026 (evening sweep)
**GitHub:** 41 stars, no LICENSE file, `main` branch, last pushed 2026-12-22, one skill per folder under `skills/<name>/SKILL.md`, 87 files.
**Category:** Test-driven development and Angular testing workflows
**Quality Tier:** 🟠 Orange. 8 of 8 sampled skills, 3 scanners each: 21 Pass, 1 Warn, 2 Fail.

Marmicode Skills is a collection of AI agent skills built around one idea: fix trust issues in how agents write code. It ships the Charted Coding workflow, which turns feature ideas into production code through small, reviewable increments (design, review, scaffold, red, green), plus an Angular testing skill following the Pragmatic Angular Testing approach.

The Charted Coding pipeline produces a design document, sends it to expert sub-agents for parallel review, scaffolds the structure, then drives a red-green TDD cycle one test at a time. Small steps mean focused prompts, less review fatigue and less token usage, which is the point of the whole design.

## Installation

```bash
npx skills add marmicode/skills
npx skills add marmicode/skills --skill angular-testing
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| angular-testing | 101 | Write, fix and review Angular tests the Pragmatic Angular Testing way: fakes over mocks, the widest narrow test, through the DOM. |
| charted-design | 99 | Interview the user section by section to produce a design document. |
| charted-review | 93 | Review a design doc with expert sub-agents (accessibility, security, UX, XP). |
| charted-red | 91 | Write the next failing test from the design doc and existing todo tests. |
| charted-green | 90 | Activate todo tests one at a time and write just enough code to pass each. |
| charted-scaffold | 89 | Write work-in-progress code and test stubs from the design doc. |
| charted-continue | 57 | Resume a waypoint by routing to scaffold, red or green based on progress. |
| charted-wip | 1 | Indexed listing with no matching skill directory in the current tree. |

No indexed listings fall below the threshold; all 8 appear above.

## Why This Matters for Hermes Agents

The core failure the suite targets is trust: an agent that writes code before a design exists, or claims done without evidence. Charted Coding forces a reviewable design document first, sends it through four expert sub-agents, and only then writes code, one failing test at a time, so progress is provable at every step.

For a Hermes agent, the workflow maps cleanly onto the definition of done: charted-red writes a test that would fail, charted-green writes the minimum code to make it pass, and charted-continue resumes exactly where work stopped. Each step produces a concrete artifact, so nothing is assumed or lost.

For builders, the Angular testing skill is independently valuable: it targets Vitest (Browser Mode preferred) and applies to Jest, Jasmine, Karma and Angular Testing Library projects, including migrating them to Vitest. It pairs with the charted red-green cycle to shape the content of the tests themselves.

## Usage

| You say | What happens |
|---|---|
| "Turn this feature idea into code" | Runs the Charted Coding workflow: design, review, scaffold, red, green. |
| "Write a design doc for my feature" | Loads charted-design and interviews section by section. |
| "Review my design before I build" | Loads charted-review and dispatches accessibility, security, UX and XP sub-agents. |
| "Write the next failing test" | Loads charted-red and implements the next todo test without enabling it. |
| "Make the test pass" | Loads charted-green and writes the minimum production code, verified by Wallaby. |
| "Fix and review my Angular tests" | Loads angular-testing and applies fakes over mocks through the DOM. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/marmicode/skills/main/skills/angular-testing/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/marmicode/skills/main/skills/charted-design/SKILL.md | head -8
```

Note charted-wip has no SKILL.md in the current tree.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| angular-testing | Pass | Pass | Pass |
| charted-design | Pass | Pass | Pass |
| charted-review | Pass | Pass | Warn |
| charted-red | Pass | Pass | Pass |
| charted-green | Pass | Pass | Fail |
| charted-scaffold | Pass | Pass | Pass |
| charted-continue | Pass | Pass | Pass |
| charted-wip | Fail | Pass | Pass |

All 8 indexed listings carry a sampled verdict, with 21 Pass, 1 Warn and 2 Fail across the three scanners. The two Fail cells are a Snyk finding on charted-green and a Gen Agent Trust Hub finding on charted-wip; charted-review carries the single Warn. Re-check the skills.sh pages before production use.

## Limitations

- Snapshot data, verified 2026-12-26: 621 combined installs across 8 indexed listings; 41 GitHub stars; no LICENSE file; last pushed 2026-12-22. Counts drift over time.
- The README states MIT in its License section, but the tree carries no LICENSE file and the repository metadata reports none.
- charted-wip is indexed (1 install) but has no matching skill directory in the current tree and is not described in the README.
- angular-testing targets Vitest, Jest, Jasmine and Karma unit tests, not Playwright or Cypress end-to-end tests.

## Related

- [Angular Ecosystem Skills - Angular Development Setup](/hermes/skills/catalog/angular-ecosystem-skills-setup)
- [e2e Skills - Agentic End-to-End Testing Setup](/hermes/skills/catalog/e2e-inc-e2e-setup)
- [Snagly - Web QA Testing Skills for Coding Agents Setup](/hermes/skills/catalog/softwaretestingtrends-snagly-setup)
- [testbud Skills - Agent Harness Testing Setup](/hermes/skills/catalog/zernie-testbud-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the full Charted Coding pipeline rather than cherry-picking skills; each step feeds the next.
- Use the single-test option in charted-red to advance one slice at a time.
- Prefer Vitest Browser Mode for angular-testing; jsdom and happy-dom are supported fallbacks.
- Let charted-continue resume a waypoint after a break instead of reconstructing state by hand.
- Treat the design doc as the single source of truth in charted-green; it decides what just enough means.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*