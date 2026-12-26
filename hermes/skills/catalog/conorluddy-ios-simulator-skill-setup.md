---
title: "iOS Simulator Skill - Xcode Build and Simulator Automation"
description: "conorluddy/ios-simulator-skill: 2.7K combined installs across 1 listing; lets AI agents build, run and drive iOS apps with token-efficient output."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/conorluddy-ios-simulator-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "ios", "xcode", "simulator", "mobile testing"]
---

# iOS Simulator Skill - Setup Guide

**Source:** [conorluddy/ios-simulator-skill](https://www.skills.sh/conorluddy/ios-simulator-skill) via skills.sh - 2.7K combined installs across 1 indexed listing; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 1,377 stars, MIT license, `main` branch, last pushed 2026-12-25, one skill under `ios-simulator-skill/skills/ios-simulator-skill/SKILL.md` with 31 helper scripts and reference docs, 105 files.
**Category:** iOS development and simulator automation (Xcode builds, simulator navigation, device lifecycle)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

conorluddy/ios-simulator-skill is a production-oriented skill that lets AI agents build, run, test and drive iOS apps in the simulator. It wraps `xcodebuild` for builds and `xcrun simctl` plus `idb` for simulator interaction, exposing 31 scripts tuned for both human developers and AI agents.

Its core promise is progressive disclosure of output: a build returns a single summary line with an xcresult ID, and the agent drills into errors, warnings or logs only on demand. This keeps agent conversations focused instead of flooding context with Xcode build output, and the skill now also supports iPhone Duo hinge and display readback.

## Installation

Install via the skills CLI (needs Node.js 18+), or as a Claude Code or Codex plugin. The recommended plugin route for Claude Code is `/plugin marketplace add conorluddy/ios-simulator-skill` then `/plugin install ios-simulator-skill@conorluddy`; restart the agent afterwards.

```bash
npx skills add conorluddy/ios-simulator-skill
npx skills add conorluddy/ios-simulator-skill -g
npx skills add conorluddy/ios-simulator-skill -a claude-code
```

Prerequisites: macOS 15 or later, full Xcode 26 or later, Python 3.12+, and idb 1.5.1+ (install with `brew install facebook/fb/idb`). Verify the whole environment with `bash scripts/sim_health_check.sh`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ios-simulator-skill | 2,726 | Build, test and run iOS apps with token-efficient xcodebuild output, then drive the simulator via accessibility-first navigation, gestures and device lifecycle scripts. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

iOS build output is enormous, and raw xcresult plus simctl logs can drown an agent's context in minutes. This skill's progressive disclosure returns a one-line build summary and only fetches errors, warnings or logs when asked, so an agent stays within a token budget while full detail is still available. Navigation is meaning-based rather than pixel-based: scripts find elements through the iOS accessibility tree, which stays correct when the UI changes. The README measures the win, with a screen_mapper summary costing roughly 35 tokens against about 6,700 for raw idb output. For builders, that makes long iOS build-test-fix loops feasible inside an agent without a human babysitting the terminal.

## Usage

| You say | What happens |
|---|---|
| "Build this Xcode project and tell me if it passes" | Runs build_and_test.py and returns a one-line summary with an xcresult ID. |
| "Show me the build errors" | Fetches errors from the xcresult bundle by ID. |
| "Tap the Login button in the simulator" | Finds the button through the accessibility tree and taps it by meaning. |
| "Run the test suite on one simulator" | Runs tests with --no-parallel so parallel clones cannot hide a failure. |
| "Take a screenshot and shrink it before I look" | Captures and resizes the screenshot so the agent sees fewer tokens. |
| "Check the app for accessibility issues" | Runs the WCAG audit script on the current screen. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/conorluddy/ios-simulator-skill/main/ios-simulator-skill/skills/ios-simulator-skill/SKILL.md | head -5
```

After installing, check the skill directory and read the SKILL.md frontmatter for the trigger wording, then run `bash scripts/sim_health_check.sh` to verify Xcode, simctl and idb.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ios-simulator-skill | Pass | Pass | Warn |

The single sampled listing scores 2 Pass and 1 Warn (Snyk) across the three scanners. The skill drives a local simulator over local tooling, but review the scripts before running them against a signed production app.

## Limitations

- Snapshot data, verified 2026-12-25: 2,726 combined installs across 1 indexed listing; 1,377 GitHub stars; MIT; last pushed 2026-12-25. Counts drift over time.
- macOS-only: requires macOS 15 or later, full Xcode 26 or later, Python 3.12+ and idb 1.5.1+, so Linux and Windows hosts cannot use it.
- The raw accessibility tree is still expensive; the token savings come from the summary the skill builds from it, not from reading the tree directly.
- Snyk reports a Warn on the single sampled skill; re-check the skills.sh security page before production use.

## Related

- [gh-axi - Token-Efficient GitHub CLI for Agents](/hermes/skills/catalog/gh-axi-setup)
- [Agent Desktop - Computer Use for Agents Setup](/hermes/skills/catalog/agent-desktop-setup)
- [Agent Slack Skills - Slack Automation CLI for AI Agents](/hermes/skills/catalog/agent-slack-skills-setup)
- [belt CLI - Cloud Platform Control for Agents](/hermes/skills/catalog/belt-cli-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Let build_and_test.py return the summary line first, then pull errors or warnings by xcresult ID only when a build fails.
- Use navigator.py to find elements by text or type instead of tapping raw coordinates.
- Keep idb CLI and companion on matching versions and run `idb kill` after upgrading the companion.
- Set the IOS_SIM_* environment variables to raise timeouts on slow CI and tighten token caps for fast local loops.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
