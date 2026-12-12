---
title: "e2e Skills - Agentic End-to-End Testing Setup"
description: "Setup guide for e2e-inc/e2e: 2.6K combined installs across 6 listings; agent-driven end-to-end testing skills for web, mobile and desktop apps."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/e2e-inc-e2e-setup/"
robots: "index,follow"
last_updated: "2026-12-12"
tags: ["hermes skill", "agent skill", "skill setup", "e2e testing", "playwright", "test automation"]
---

# e2e Skills - Setup Guide

**Source:** [e2e-inc/e2e](https://www.skills.sh/e2e-inc/e2e) via skills.sh - 2.6K combined installs across 6 indexed listings; first seen Dec 12, 2026 (Dec 12, 2026 morning sweep)

**GitHub:** 15,056 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-12. The framework skills live under `skills/<name>/SKILL.md` (with a `plugins/e2e/skills/` copy), while unslop and unbox-ai live under `.claude/skills/`; the repo also carries development skills under `.dev/skills/`.

**Category:** Agentic end-to-end testing for web, mobile and desktop

**Quality Tier:** 🟠 Orange - 1 Fail cell and 5 Warn cells across 6 sampled verdicts.

e2e-inc/e2e is the repository for e2e, a next-generation end-to-end testing framework where a test describes a goal in natural language and an agent drives the app to reach it, checked with locators and assertions in the same test. The six listings indexed on skills.sh cover the framework skill itself, a migration path from Playwright, Cypress, Selenium and other suites, a generator for project-local verification skills, desktop control, and two writing helpers.

The e2e skill leads at 1,604 of the 2,565 combined installs, followed by create-verification-skill (641) and migrate-to-e2e (308); the remaining three listings sit at 10 installs or fewer. The web engine runs Chromium, Firefox and WebKit through Playwright, while the mobile engine drives iOS and Android simulators and emulators.

## Installation

The skills ship in the e2e repository under `skills/` and are indexed on skills.sh. Install them all with the skills CLI:

```sh
npx skills add e2e-inc/e2e --all
```

Install just the framework skill:

```sh
npx skills add e2e-inc/e2e --skill e2e
```

The framework is then driven with its own CLI: `npx e2e init` scaffolds a config and an example test, and `npx e2e mcp` starts the MCP server that gives a coding agent a live session on your app.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| e2e | 1,604 | Write, run and debug web, mobile and desktop end-to-end tests, mixing agent.act goals with locator assertions, and drive apps live over the e2e MCP server. |
| create-verification-skill | 641 | Generate a project-local verify-<app> skill on top of e2e so any coding agent can launch, drive and bug bash an app. |
| migrate-to-e2e | 308 | Move an existing Playwright, Cypress, Selenium, Appium, Detox, Maestro, XCUITest or TesterArmy suite to e2e one slice at a time. |

The remaining 3 indexed listings range from 1 to 10 installs.

## Why This Matters for Hermes Agents

e2e makes end-to-end testing agent-native: a test states a goal in natural language, an agent drives the app, and locator assertions verify the result in the same file. For a Hermes agent writing or reviewing tests, that collapses the gap between "describe the behavior" and "prove the behavior". The e2e skill mixes agent.act goals with deterministic locator assertions, so a suite can run with no model call in CI when recordings are committed and replayed with `--strict-cache`.

migrate-to-e2e matters most to teams already invested in Playwright, Cypress, Selenium, Appium, Detox, Maestro, XCUITest or TesterArmy: it ports suites one slice at a time, keeps the old suite running beside the new one, and tracks progress in a MIGRATION.md file. create-verification-skill extends the same idea by generating a project-local skill that proves UI behavior on repos that have no scripted way to do so. The MCP server needs no model, so a coding agent can open and act on a live app without extra setup.

## Usage

| You say | What happens |
|---|---|
| "Add an end-to-end test for checkout" | The e2e skill writes a test that drives the app with agent.act and asserts with locators. |
| "Migrate our Playwright suite to e2e" | migrate-to-e2e ports tests one slice at a time, tracking progress in MIGRATION.md. |
| "Make a verification skill for this repo" | create-verification-skill generates a verify-<app> skill and proves it once. |
| "Open the calculator and press 2 + 2" | desktop-computer-use drives a native desktop app through the e2e MCP server. |
| "Run the suite with no model calls in CI" | e2e replays committed recordings under --strict-cache, failing any step that no longer matches. |
| "Give me a live session on the app" | npx e2e mcp starts the MCP server over stdio for a coding agent. |

## Verification

Confirm the skills landed in the agent skills directory after install, and probe the framework skill's SKILL.md on the `main` branch before reviewing (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/e2e-inc/e2e/main/skills/e2e/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified Dec 12, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| e2e | Pass | Pass | Warn |
| create-verification-skill | Pass | Pass | Warn |
| migrate-to-e2e | Pass | Pass | Warn |
| desktop-computer-use | Pass | Pass | Fail |
| unslop | Pass | Pass | Pass |
| unbox-ai | Warn | Pass | Warn |

The sample covers all 6 indexed listings.

## Limitations

- Snapshot data, verified Dec 12, 2026: 2,565 combined installs across 6 indexed listings; 15,056 GitHub stars; Apache-2.0; last pushed 2026-12-12. Counts drift over time.
- The framework is pre-1.0 and in active development; APIs and config can change between minor releases.
- desktop-computer-use carries a Snyk Fail verdict, and unbox-ai carries a Gen Agent Trust Hub Warn; re-check both before production use.
- The web engine runs browsers through Playwright, so deterministic suites still depend on Playwright's browser stack.
- The README's CLI commands (init, mcp, run) drive the framework, not the skills.sh install; install the skills separately with the skills CLI.

## Related

- [Maestro Mobile Testing Skill - E2E Test Setup](/hermes/skills/catalog/tovimx-maestro-mobile-testing-skill-setup)
- [Playwright Skill - Code-First Browser Automation Setup](/hermes/skills/catalog/playwright-skill-setup)
- [TestDino Playwright Skills - 79-Guide Testing Suite Setup](/hermes/skills/catalog/testdino-playwright-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Commit `.e2e/cache/` recordings so CI can replay agent.act steps with no model call; `npx e2e run --strict-cache` fails any step that no longer matches.
- Use migrate-to-e2e for legacy suites; it keeps the old suite running beside the new one until each ported test is proven.
- Pair the MCP server (`npx e2e mcp`) with a coding agent to open and act on a live app before writing any test.
- Check the desktop-computer-use and unbox-ai security pages on skills.sh before relying on them.
- Read the framework docs offline in `node_modules/e2e/docs`; the package ships every page.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
