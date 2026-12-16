---
title: "E2E Skills - Playwright and Cypress Test Truth Setup"
description: "voidmatcha/e2e-skills: 871 combined installs across 6 listings; Playwright and Cypress test review, generation, and scanning skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/voidmatcha-e2e-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "playwright", "cypress", "e2e testing"]
---

# E2E Skills - Setup Guide

**Source:** [voidmatcha/e2e-skills](https://www.skills.sh/voidmatcha/e2e-skills) via skills.sh - 0.9K combined installs across 6 indexed listings; first seen Dec 15, 2026 (evening sweep)
**GitHub:** 31 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-14, three skill directories under `skills/` plus `.claude-plugin/` and `.codex-plugin/` manifests and a bundled scanner.
**Category:** Playwright and Cypress end-to-end test quality skills
**Quality Tier:** 🟡 Yellow. 6 of 6 sampled skills, 3 scanners each: 14 Pass, 4 Warn, 0 Fail.

`voidmatcha/e2e-skills` targets false-green tests: end-to-end tests that keep passing after the behavior they name breaks. The repo documents three open-source skills (e2e-reviewer, e2e-debugger, playwright-test-generator) for Playwright and Cypress with Claude Code, Codex and 50+ other agents, plus a free read-only scanner and a GitHub Action.

The install index lists six skills, but three (playwright-debugger, cypress-debugger, e2e-test-reviewer) have no counterpart in the current skills/ tree, which carries exactly the three skills the README documents. Each finding is written for an agent to act on: the line, the evidence and a fix, drawn from a pipeline the authors report caught 145 of 179 false greens in holdout and led to 16 merged upstream pull requests.

## Installation

The scanner runs with no install and no project changes (read-only, Node.js 22+):

```bash
npx --yes --package=@voidmatcha/e2e-skills-scanner@3.10.4 e2e-skills scan tests/ --format text
```

Install the skills with the pinned skills CLI:

```bash
npx --yes skills@1.5.21 add voidmatcha/e2e-skills#v3.10.4 --skill '*' -g -a claude-code
npx --yes skills@1.5.21 add voidmatcha/e2e-skills#v3.10.4 --skill '*' -g -a codex
```

Review and failing-test fixes work right away. Test generation needs a one-time project setup: `playwright-test-generator` drives Playwright's official test agents, and on first use it stops and tells you to run one command in the Playwright project root:

```bash
npx --no-install playwright init-agents --loop=claude
npx --no-install playwright init-agents --loop=codex
```

Then restart the agent and approve the project's `playwright-test` MCP server.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| playwright-test-generator | 242 | Write or extend Playwright E2E tests for pages, user flows or coverage gaps via official agents/MCP, then scan and run. |
| e2e-reviewer | 241 | Review Playwright or Cypress specs, Page Objects, PRs or diffs for tests that pass while the feature is broken. |
| playwright-debugger | 184 | No counterpart in the current skills/ tree. |
| cypress-debugger | 147 | No counterpart in the current skills/ tree. |
| e2e-debugger | 45 | Debug a failing or flaky Playwright or Cypress E2E test, rerun to catch flakes and repair only real test defects. |
| e2e-test-reviewer | 12 | No counterpart in the current skills/ tree. |

All 6 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

The false-green problem is exactly the kind of silent failure that matters for agent-built test suites: a test that passes while the feature it names is broken gives a team false confidence, and the failure only surfaces in production. voidmatcha's skills turn that into a checkable review, with each finding naming the line, the evidence and the fix so an agent can act on it directly.

The split of responsibilities is clean: e2e-reviewer audits existing specs and diffs for tests that pass while the feature is broken, e2e-debugger fixes a currently failing or flaky test without weakening assertions, and playwright-test-generator writes new tests through Playwright's official agents then scans them. That covers the review, repair and authoring loop.

The free scanner matters for friction: it runs with `npx` in read-only mode on Node.js 22+, so a Hermes agent can triage a suite before installing any skill, and exit code 1 signals a confirmed critical finding.

## Usage

| You say | What happens |
|---|---|
| "Scan my tests for false greens" | The read-only scanner prints confirmed problems first, then candidates, and exits 1 on a critical finding. |
| "Review these Playwright specs" | e2e-reviewer audits the specs for weak, flaky or silently-passing tests. |
| "This Cypress test is flaky" | e2e-debugger reruns it to catch flakes, classifies the cause and repairs only real defects. |
| "Generate a test for the sign-in flow" | playwright-test-generator writes the spec via Playwright's official agents, then scans and runs it. |
| "Set up the skills for Claude Code" | `npx --yes skills@1.5.21 add voidmatcha/e2e-skills#v3.10.4 --skill '*' -g -a claude-code` installs them. |

## Verification

Probe the skills before installing. The three SKILL.md files and the README return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/voidmatcha/e2e-skills/main/skills/e2e-reviewer/SKILL.md | head -20
curl -fsSL https://raw.githubusercontent.com/voidmatcha/e2e-skills/main/skills/e2e-debugger/SKILL.md | head -20
curl -fsSL https://raw.githubusercontent.com/voidmatcha/e2e-skills/main/skills/playwright-test-generator/SKILL.md | head -20
curl -fsSL https://raw.githubusercontent.com/voidmatcha/e2e-skills/main/README.md | head -30
```

The skills live under `skills/<name>/SKILL.md`. After install, confirm `e2e-reviewer`, `e2e-debugger` and `playwright-test-generator` appear in the agent's skill list (for example `/skills` in Claude Code).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| playwright-test-generator | Pass | Pass | Warn |
| e2e-reviewer | Pass | Pass | Pass |
| playwright-debugger | Pass | Pass | Warn |
| cypress-debugger | Pass | Pass | Warn |
| e2e-debugger | Pass | Pass | Warn |
| e2e-test-reviewer | Pass | Pass | Pass |

The sample covers 6 of 6 indexed listings.

## Limitations

- Snapshot data, verified 2026-12-15: 871 combined installs across 6 indexed listings; 31 GitHub stars; Apache-2.0; last pushed 2026-12-14. Counts drift over time.
- The install index outruns the tree: playwright-debugger, cypress-debugger and e2e-test-reviewer carry install counts but have no matching directories in the current skills/ tree, which ships only e2e-reviewer, e2e-debugger and playwright-test-generator.
- Test generation needs a one-time setup: the Playwright project must run `npx --no-install playwright init-agents` and approve the `playwright-test` MCP server, and Codex needs a session-wide entry in its trusted config.
- The scanner requires Node.js 22+ and scans an E2E folder rather than the repository root; scanning the root can produce an INCOMPLETE result.
- A scan alone does not establish behavior coverage; the authors recommend semantic review or explicit runtime proof for a behavior.

## Related

- [e2e Skills - Agentic End-to-End Testing Setup](/hermes/skills/catalog/e2e-inc-e2e-setup)
- [Cypress AI Toolkit - E2E Testing Skills](/hermes/skills/catalog/cypress-ai-toolkit-setup)
- [Fugazi QA Skills - Test Automation Setup](/hermes/skills/catalog/fugazi-test-automation-skills-agents-setup)
- [Playwright Skill - Code-First Browser Automation Setup](/hermes/skills/catalog/playwright-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the scanner before installing anything: it is read-only, needs no project changes, and triages the suite in seconds.
- Pin both the skills release and the CLI (`#v3.10.4`, `skills@1.5.21`) so reviews stay reproducible across installs.
- Avoid `--all` unless you want every agent: it creates a dot-directory per supported agent in your home folder.
- Ask for e2e-reviewer semantic review after generation, since a scan alone does not prove behavior coverage.
- Let the generator stop and prompt for the init-agents command rather than running it yourself, so its effects are visible.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
