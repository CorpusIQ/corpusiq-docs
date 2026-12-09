---
title: "Maestro Mobile Testing Skill - E2E Test Setup"
description: "tovimx/maestro-mobile-testing-skill: 1.3K combined installs across 1 indexed listing; Maestro YAML E2E testing patterns for React Native and Expo."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/tovimx-maestro-mobile-testing-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-08"
tags: ["hermes skill", "agent skill", "skill setup", "mobile testing", "maestro", "react native"]
---

# Maestro Mobile Testing Skill - Setup Guide

**Source:** [tovimx/maestro-mobile-testing-skill](https://www.skills.sh/tovimx/maestro-mobile-testing-skill) via skills.sh - 1.3K combined installs across 1 indexed listing; first seen December 8, 2026 (Dec 8 evening sweep)

**GitHub:** [tovimx/maestro-mobile-testing-skill](https://github.com/tovimx/maestro-mobile-testing-skill), 28 stars, no LICENSE file, branch main, last pushed 2026-02-08, not archived. Single-file repo: one SKILL.md at the root, no README.

**Category:** Maestro mobile E2E testing patterns for React Native and Expo apps.

**Quality Tier:** 🟠 Orange - the single sampled listing fails the Gen Agent Trust Hub and warns on Snyk (Socket passes), so review before production use.

tovimx/maestro-mobile-testing-skill is a single-skill repo teaching declarative Maestro E2E testing for React Native and Expo apps. It covers YAML test flows, testID versus text selector strategy, adaptive auth-state handling, optimistic-update verification, GraalJS scripting, CI/CD with Maestro Cloud, and the Maestro MCP server.

The skill is a pattern reference (version 1.1.0): it teaches the agent to write correct YAML flows and pairs with the Maestro MCP server, which executes them. Its frontmatter declares MIT, but the repo ships no LICENSE file and no README beyond the SKILL.md.

## Installation

```bash
npx skills add tovimx/maestro-mobile-testing-skill
```

Install the Maestro CLI itself first (from the SKILL.md quick start):

```bash
curl -Ls "https://get.maestro.mobile.dev" | bash
brew install openjdk@17
export JAVA_HOME=/opt/homebrew/opt/openjdk@17/libexec/openjdk.jdk/Contents/Home
```

The Maestro MCP server ships with the CLI and needs no extra install:

```bash
maestro mcp
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| maestro-mobile-testing | 1,310 | Maestro mobile E2E testing patterns: YAML flows, testID selectors, adaptive auth, optimistic-update verification, GraalJS scripts, CI/CD and MCP. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Mobile E2E testing is where flaky CI gets its reputation, and Maestro addresses the two biggest causes: timing (automatic waiting plus built-in retry replaces manual sleep calls) and state (auth state that races the first render). This skill encodes the patterns that make Maestro tests deterministic: a zero-size auth-loaded marker that tests wait on before touching the UI, adaptive flows that branch on guest versus authenticated state, and short 3 to 5 second timeouts that verify optimistic updates before the server responds. It also collects the gotchas that eat real time: iOS clearState does not clear the Keychain, the XCTest cold-boot crash needs a post-launch swipe, and GraalJS forbids async/await and fetch. The pairing with the Maestro MCP server is the standout idea for agents: the skill teaches correct YAML while the MCP executes it, so an agent can write, run, see the failure, and fix in one loop instead of handing tests to a human. For Hermes agents on React Native or Expo work, this is a compact, opinionated E2E authoring playbook.

## Usage

| You say | What happens |
|---|---|
| Write a smoke test for this Expo app | The agent writes a YAML flow with appId, launchApp, testID selectors, and assertVisible steps. |
| Handle both logged-in and guest states | Adaptive runFlow blocks branch on when: visible "Sign In" versus the tab-home testID, so one test covers both. |
| Verify my optimistic update before the server responds | A 3 second extendedWaitUntil on the undo button confirms the UI flipped before the response. |
| Test OTP sign-in end to end | A GraalJS script pulls the code from Mailpit via http.get, then per-digit otp-input-N taps enter it. |
| Run tests on real devices in CI | GitHub Actions builds the APK and runs mobile-dev-inc/action-maestro-cloud@v2 with include-tags. |
| Let the agent run tests, not just write them | Register the Maestro MCP server (maestro mcp) and drive a write-run-fix loop. |
| Debug a flaky flow | maestro test --debug steps through, and maestro hierarchy shows the element tree. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/tovimx/maestro-mobile-testing-skill/main/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/tovimx/maestro-mobile-testing-skill
```

The single SKILL.md and the skills.sh source page both resolve (200). The skill is SKILL.md at the repo root on branch main.

## Security

skills.sh verdicts for sampled skills (verified December 8, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| maestro-mobile-testing | Fail | Pass | Warn |

1 of 1 listings sampled: the single listing fails the Gen Agent Trust Hub and warns on Snyk (Socket passes). The repo ships no LICENSE file, though the SKILL.md frontmatter declares MIT.

## Limitations

- Snapshot data, verified December 8, 2026: 1,310 combined installs across 1 indexed listing; 28 GitHub stars; no LICENSE file; last pushed 2026-02-08. Counts drift over time.
- The single sampled listing carries a Gen Agent Trust Hub Fail and a Snyk Warn; review the SKILL.md before relying on it in production.
- Single-file repo with no README and no LICENSE file: the SKILL.md frontmatter declares MIT but no license file backs it.
- GraalJS constraints are strict: no async/await and no fetch(); use http.get/http.post and var declarations in scripts.
- iOS-only gotchas: clearState does not clear the Keychain, and cold boot needs a post-launch swipe to avoid the XCTest kAXError crash.
- The skill covers test authoring; execution needs the Maestro CLI locally and Maestro Cloud for iOS in CI (local iOS runs require macOS).

## Related

- [Android Testing Skills - Compose, ADB and JUnit](/hermes/skills/catalog/skydoves-android-testing-skills-setup)
- [Cypress AI Toolkit - E2E Testing Skills](/hermes/skills/catalog/cypress-ai-toolkit-setup)
- [TestMu AI Skills - Test Automation Agent Suite Setup](/hermes/skills/catalog/lambdatest-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Add the zero-size auth-loaded marker and wait on it before any interaction so tests never race auth resolution.
- Pick testID selectors for localized apps and text selectors for single-language apps; prefer relative selectors (below, childOf, rightOf) over index.
- Start a mock API server (npx tsx scripts/mock-api-server.ts) before running backend-dependent tests.
- Add a post-launch swipe and never assert guest-only UI after clearState on iOS.
- Pair the skill with the Maestro MCP server for a write-run-fix loop instead of authoring only.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
