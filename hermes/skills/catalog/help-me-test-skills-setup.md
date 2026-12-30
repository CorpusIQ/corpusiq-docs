---
title: "HelpMeTest Skills - Test-First QA Agent Skill Setup"
description: "help-me-test/skills: 0.4K combined installs across 18 listings; a test-first QA agent skill with 30 modes covering TDD, UI review, API and CI testing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/help-me-test-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "testing", "qa", "test automation"]
---

# HelpMeTest Skills - Setup Guide

**Source:** [help-me-test/skills](https://www.skills.sh/help-me-test/skills) via skills.sh - 0.4K combined installs across 18 indexed listings; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 0 stars, no LICENSE file (the README states MIT), `main` branch, last pushed 2026-09-30, one skill folder `helpmetest/` with `SKILL.md`, modes and references, 48 files.
**Category:** Test automation and quality engineering (test-first development, UI review, API and CI testing)
**Quality Tier:** 🟠 Orange. 18 of 18 sampled skills, 3 scanners each: 43 Pass, 7 Warn, 4 Fail.

help-me-test/skills is the official skill set for HelpMeTest, an AI-powered test automation agent. It installs as a single skill (helpmetest) with roughly 30 internal modes, invoked with `/helpmetest <mode>` or routed automatically from natural language. The shipped contract is test-first: existing tests are immutable evidence, and the agent never modifies, skips or deletes one to get green.

skills.sh indexes 18 listings, but the repository ships one skill folder (helpmetest/) whose SKILL.md routes to the internal modes. Several indexed names are skills.sh sub-listings of those modes; a few have no matching mode in the SKILL.md table. The skill follows the Agent Skills open standard and works with Claude Code, Cline, Cursor, Windsurf, GitHub Copilot and 30+ other coding agents.

## Installation

```bash
helpmetest install skills
# or
npx skills add help-me-test/skills
```

Installs as a single skill (helpmetest) with 30 internal modes. Your agent invokes it with `/helpmetest <mode>` (for example `/helpmetest tdd`), or with no mode token at all, and natural language routes to the right mode automatically.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| helpmetest | 114 | The orchestrator (bare /helpmetest): reads the project, probes it live, explains what it finds, and works the fix with you. |
| tdd | 36 | Write new tests for uncovered behaviour; existing tests are immutable evidence. |
| helpmetest-self-heal | 30 | Skills.sh listing with no matching mode in the SKILL.md table; repairs route through the suite's fix mode. |
| helpmetest-validator | 26 | Score existing tests against the R1-R13 quality rules and report an action queue, without rewriting a test. |
| helpmetest-test-generator | 26 | Create tests for previously uncovered behaviour, matching the CLI's test create and the tdd mode. |
| helpmetest-debugger | 26 | Drive a real browser one command at a time to explore pages and debug selectors (interactive mode). |
| helpmetest-visual-check | 24 | Screenshot and visual walkthrough of the app (ui mode). |
| helpmetest-discover | 23 | Map the app or PRD into Feature artifacts (discover mode). |
| helpmetest-proxy | 16 | Tunnel localhost through HelpMeTest cloud browsers (proxy mode). |
| api-testing | 16 | API-level RF tests over REST, GraphQL and endpoints via an authenticated browser session. |
| ui-review | 15 | Visual inspection from a quick look to a full UX audit across pages and viewports. |
| proxy | 15 | Tunnel from HelpMeTest cloud browsers to your localhost dev server. |
| helpmetest-context | 8 | Skills.sh listing with no matching mode in the SKILL.md table; shared context loads via the shared and agent mode files. |
| fix-tests | 8 | Diagnose a red test and repair code, configuration, fixtures or environment without changing the test. |
| helpmetest-troubleshoot | 7 | Skills.sh listing with no matching mode in the SKILL.md table; troubleshooting routes through fix and interactive modes. |
| validate-tests | 7 | Score existing tests against quality rules without rewriting them (validate mode). |

The remaining 2 indexed listings range from 6 to 6 installs.

## Why This Matters for Hermes Agents

Most agent QA tooling trusts the agent to run tests and report green. HelpMeTest inverts that: existing tests are immutable evidence, and the agent must paste literal test output before claiming a pass. That single rule stops the most common failure mode in agent-driven development, where an agent quietly weakens a test to make it green.

The single-skill, many-modes design also matters for builders: one install gives a router that maps a request like "debug my Android app" or "can I push?" to the right workflow instead of a wall of separate tools. And because it follows the Agent Skills open standard, the same skill works across Claude Code, Cursor, Windsurf, Copilot and 30+ other agents.

## Usage

| You say | What happens |
|---|---|
| "Map my project" | Loads discover and turns the app or PRD into Feature artifacts. |
| "Write tests for this feature" | Loads tdd: writes new tests that fail, then implements until green. |
| "This test is red, fix it" | Loads fix-tests and repairs code or environment without touching the test. |
| "Does this page look right?" | Loads ui-review and produces a UIReview artifact from a visual walkthrough. |
| "Test my API endpoint" | Loads api-testing and exercises REST or GraphQL endpoints in an authenticated browser session. |
| "Reach my localhost server from the cloud" | Loads proxy and opens a tunnel to your dev server. |
| "Can I push?" | Loads pre-push: runs priority-critical tests plus changed files, returning CLEAR TO PUSH or BLOCKED. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/help-me-test/skills/main/helpmetest/SKILL.md | head -8
```

After installing, run `helpmetest status` to confirm the CLI is wired, and check that the skill's self-install marker landed in CLAUDE.md or AGENTS.md at the repository root.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| helpmetest | Fail | Pass | Pass |
| tdd | Pass | Pass | Pass |
| helpmetest-self-heal | Pass | Pass | Pass |
| helpmetest-validator | Pass | Pass | Pass |
| helpmetest-test-generator | Pass | Warn | Pass |
| helpmetest-debugger | Pass | Pass | Pass |
| helpmetest-visual-check | Pass | Pass | Warn |
| helpmetest-discover | Pass | Warn | Fail |
| helpmetest-proxy | Pass | Warn | Pass |
| api-testing | Pass | Pass | Warn |
| ui-review | Pass | Pass | Pass |
| proxy | Pass | Pass | Pass |
| helpmetest-context | Pass | Pass | Fail |
| fix-tests | Pass | Pass | Pass |
| helpmetest-troubleshoot | Pass | Warn | Pass |
| validate-tests | Pass | Pass | Pass |
| onboard | Pass | Pass | Warn |
| discover | Pass | Pass | Fail |

The sample covers all 18 indexed listings, with 43 Pass, 7 Warn and 4 Fail across the three scanners. The four Fail cells land in helpmetest (Gen Agent Trust Hub) and helpmetest-discover, helpmetest-context and discover (Snyk). The seven Warn cells split between Socket and Snyk.

## Limitations

- Snapshot data, verified 2026-12-29: 409 combined installs across 18 indexed listings; 0 GitHub stars; no LICENSE file (the README states MIT); last pushed 2026-09-30. Counts drift over time.
- The README's License section states MIT, but the repository has no LICENSE file and GitHub reports no license; treat licensing as unresolved.
- skills.sh indexes 18 listings, but the tree ships one skill folder (helpmetest/) with roughly 30 internal modes; helpmetest-self-heal, helpmetest-context and helpmetest-troubleshoot have no matching mode in the SKILL.md table.
- The mode count differs by source: the README says 30 internal modes and lists 27, while the SKILL.md mode table lists more; treat the SKILL.md table as authoritative.
- The skill self-installs a TDD contract into CLAUDE.md and AGENTS.md on each invocation; check for the helpmetest marker before assuming it is absent.

## Related

- [Snagly - Web QA Testing Skills for Coding Agents Setup](/hermes/skills/catalog/softwaretestingtrends-snagly-setup)
- [Vibium - Verification Layer for Coding Agents Setup](/hermes/skills/catalog/vibiumdev-vibium-setup)
- [Patrol - Flutter E2E Testing Skills Setup](/hermes/skills/catalog/leancodepl-patrol-setup)
- [Android Testing Skills - Compose, ADB and JUnit](/hermes/skills/catalog/skydoves-android-testing-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run bare /helpmetest at the start of anything non-trivial; the orchestrator probes live and presents at each step.
- Name a mode directly (/helpmetest tdd) when you already know what you want.
- Never modify a test to get green: paste literal test output before claiming pass.
- Use helpmetest interactive for "does this work?" checks instead of curl, which only proves the HTTP layer responded.
- Treat the SKILL.md mode table as the authoritative mode list; the README's mode count differs.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
