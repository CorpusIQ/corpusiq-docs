---
title: "Appium Skills - Mobile Test Automation Agent Suite Setup"
description: "appium/skills: 0.5K combined installs across 23 listings; agent skills for Appium driver setup, real-device config and mobile test troubleshooting."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/appium-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "appium", "mobile testing", "test automation"]
---

# Appium Skills - Setup Guide

**Source:** [appium/skills](https://www.skills.sh/appium/skills) via skills.sh - 0.5K combined installs across 23 indexed listings; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 24 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-26, grouped skill layout (`skills/setup`, `skills/automation`, `skills/troubleshooting`, `skills/utilities`, `skills/configuration`, `skills/development`), 178 files.
**Category:** Mobile test automation (Appium driver setup, real-device configuration, troubleshooting)
**Quality Tier:** 🟠 Orange. 20 of 23 sampled skills, 3 scanners each: 49 Pass, 9 Warn, 1 Fail.

The appium/skills repository packages Appium automation knowledge as agent skills, covering environment setup, real-device configuration and troubleshooting. It is repository-first: each `SKILL.md` is a focused workflow entry point with a selection boundary, inputs, safety rules, loading instructions and completion criteria, while shared knowledge lives in top-level `contexts/` and deterministic checks in `tools/`.

skills.sh indexes 23 listings. The current tree is a grouped layout served by a `setup` router skill plus per-driver setup skills (UiAutomator2, XCUITest, Espresso, Chromium, Gecko, Safari, Mac2, Flutter, WinCore). Several older `environment-setup-*` listings carry install counts but have no matching directory in the current tree.

## Installation

The README carries no `npx skills add` install line; it documents a repository-first layout where each `SKILL.md` is a workflow entry point. The skills.sh listing command is `npx skills add appium/skills`:

```bash
npx skills add appium/skills
```

Start at the `setup` skill to select an Appium MCP or driver setup workflow; it hands off to a per-driver skill. For clients that scan only one level, register individual skill directories and keep the repository root available for shared references and tools.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| appium-troubleshooting | 76 | Diagnose existing UiAutomator2, Espresso and XCUITest session, startup and locator failures. |
| setup-uiautomator2 | 55 | Prepare and verify Appium UiAutomator2 and Android prerequisites. |
| xcuitest-real-device-config | 50 | Continue from XCUITest setup to prepare a real iOS/tvOS device. |
| setup | 42 | Route Appium MCP or driver setup to the right dedicated setup skill. |
| setup-xcuitest | 37 | Prepare and verify Appium XCUITest for iOS or tvOS on macOS. |
| prepare-development-environment | 28 | Prepare this repository for local development and contribution. |
| setup-chromium | 26 | Prepare and verify Appium Chromium for Chrome, Chromium or Edge desktop automation. |
| setup-espresso | 25 | Prepare and verify Appium Espresso and Android prerequisites. |
| setup-safari | 24 | Prepare and verify Appium Safari on macOS. |
| setup-mac2 | 24 | Prepare and verify Appium Mac2 for native macOS automation. |
| setup-gecko | 24 | Prepare and verify Appium Gecko for Firefox desktop automation. |
| environment-setup-uiautomator2 | 7 | No skill directory in the current tree; UiAutomator2 environment checks now live under tools/appium/setup/scripts. |
| environment-setup-node | 7 | No skill directory in the current tree; Node environment checks now live under tools/appium/setup/scripts. |
| environment-setup-android | 7 | No skill directory in the current tree; Android SDK checks now live under tools/appium/setup/scripts. |
| environment-setup-xcuitest | 6 | No skill directory in the current tree; XCUITest environment checks now live under tools/appium/setup/scripts. |
| environment-setup-chromium | 6 | No skill directory in the current tree; Chromium environment checks now live under tools/appium/setup/scripts. |

The remaining 7 indexed listings range from 1 to 5 installs.

## Why This Matters for Hermes Agents

Mobile test automation has a long prerequisite chain: Node, the right Android SDK and Java, a driver, a device or simulator, and only then a session. A generic agent skips steps and produces a smoke check that proves nothing. These skills encode that chain per driver, each with a doctor-style verification step and server smoke evidence, so a Hermes agent can stand up a working environment instead of approximating one.

The routing design is the part worth copying: a single `setup` skill decides which per-driver skill owns the request and hands off, so driver-specific procedures stay isolated and loadable one at a time. The same pattern separates first-time setup from troubleshooting, which is why a failing session is routed to `appium-troubleshooting` rather than back through setup.

For builders, the honest boundaries matter: skills state what they do not cover (for example, XCUITest setup stops short of real-device signing, which a separate config skill owns), so an agent is less likely to claim a device is ready when provisioning is still open.

## Usage

| You say | What happens |
|---|---|
| "Set up Appium for Android" | Loads setup, selects UiAutomator2 and hands off to setup-uiautomator2 to verify prerequisites. |
| "Set up Appium on my iPhone" | Loads setup-xcuitest for simulator or device prerequisites, then xcuitest-real-device-config for a real device. |
| "My session won't start" | Loads appium-troubleshooting and diagnoses the failing driver path with the smallest reproduction. |
| "Configure Appium MCP in Cursor" | Loads setup-appium-mcp and verifies tool discovery and mode selection. |
| "Run a quick mobile task" | Loads appium-automation to perform a bounded task and check the resulting UI state. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/appium/skills/main/skills/setup/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/appium/skills/main/skills/troubleshooting/appium-troubleshooting/SKILL.md | head -8
```

After installing, confirm the `setup` skill is present and read its `renma.continues-with` list to see which driver skills it routes to.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| appium-troubleshooting | Pass | Pass | Warn |
| setup-uiautomator2 | Pass | Pass | Warn |
| xcuitest-real-device-config | Pass | Pass | Fail |
| setup | Pass | Pass | Pass |
| setup-xcuitest | Pass | Pass | Pass |
| prepare-development-environment | Pass | Pass | Pass |
| setup-chromium | Pass | Pass | Pass |
| setup-espresso | Pass | Pass | Warn |
| setup-safari | Pass | Pass | Pass |
| setup-mac2 | Pass | Pass | Pass |
| setup-gecko | Pass | Pass | Pass |
| environment-setup-uiautomator2 | Pass | Pass | Warn |
| environment-setup-node | Pass | Pass | Pass |
| environment-setup-android | Pass | Pass | Warn |
| environment-setup-xcuitest | Pass | Pass | Warn |
| environment-setup-chromium | Pass | Pass | Warn |
| environment-setup-ffmpeg | Pass | Pass | Pass |
| environment-setup-espresso | Pass | Pass | Pass |
| environment-setup-bundletool | Pass | Pass | Warn |
| appium-session-validation | None | Pass | Warn |

The sample covers 20 of 23 indexed listings, with 49 Pass, 9 Warn and 1 Fail across the three scanners. The single Fail cell is xcuitest-real-device-config (Snyk); appium-session-validation has no Gen Agent Trust Hub verdict (None). The other 3 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-25: 464 combined installs across 23 indexed listings; 24 GitHub stars; Apache-2.0; last pushed 2026-12-26. Counts drift over time.
- The install index outruns the tree: eight `environment-setup-*` listings carry install counts but have no matching skill directories in the current grouped layout; their checks now live as `tools/appium/setup/scripts/check-*-env.mjs`.
- Only 20 of the 23 indexed listings carry a sampled security verdict above; the other 3 are unreviewed here.
- Troubleshooting routes for Chromium, Gecko, Safari and Mac2 are not implemented yet, so those driver failures are not covered by appium-troubleshooting.
- Run skills one at a time in the order each skill's body states; Renma declaration order is not execution order.

## Related

- [TestMu AI Skills - Test Automation Agent Suite Setup](/hermes/skills/catalog/lambdatest-skills-setup)
- [UiPath Skills - RPA and Agent Automation Setup](/hermes/skills/catalog/uipath-skills-setup)
- [ADLC Team Skills - Agentic SDLC Skills Setup](/hermes/skills/catalog/adlc-team-skills-setup)
- [JS Mastery Skills - Agentic Development Workflow](/hermes/skills/catalog/jsmastery-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start at the `setup` skill; it routes to the correct per-driver setup skill instead of running driver setup itself.
- Treat Appium doctor as the source of truth for pass/fail (`0 required fixes needed`).
- Run one skill at a time in the order its body states, and rerun only the failing step to collect logs.
- Use `appium-troubleshooting` for existing failures only, never for first-time setup or real-device provisioning.
- Keep the repository root available for shared `contexts/` and `tools/` references, not just the skill directories.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
