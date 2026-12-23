---
title: "Adapty Skills - Subscription Monetization Suite Setup"
description: "adaptyteam/adapty-skills: 3.5K combined installs across 22 listings; skills for building and managing subscription apps with Adapty."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/adaptyteam-adapty-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "subscriptions", "paywall", "in-app purchases", "monetization"]
---

# Adapty Skills - Setup Guide

**Source:** [adaptyteam/adapty-skills](https://www.skills.sh/adaptyteam/adapty-skills) via skills.sh - 3.5K combined installs across 22 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 16 stars, MIT license, `main` branch, last pushed 2026-12-22, `plugin/skills/<skill-name>/SKILL.md` layout with 323 files.
**Category:** Subscription app monetization and the Adapty platform
**Quality Tier:** 🟠 Orange. 20 of 22 sampled skills, 3 scanners each: 38 Pass, 7 Warn, 15 Fail.

Adapty Skills hands an app's subscription surface to the agent you already have open: integrate the Adapty SDK on any mobile platform, get the first sandbox purchase through, build and audit Flow Builder paywalls and onboardings, move paywall placements to flows, segment users, run A/B tests, manage Apple Search Ads, read attribution, and answer questions from the Adapty docs. The suite ships as a plugin with manifests for both Claude Code and Codex, with the skills living under `plugin/skills/`.

The top listings are the Flow Builder editing skill flow-generator (334 installs), the paywall conversion advisor paywall-teardown (314) and the SDK integration skill (313). Many skills drive the Adapty CLI, so their instructions encode real dashboard and store operations rather than pure writing guidance.

## Installation

The Adapty CLI installs the `adapty-skills` plugin into your coding agent:

```bash
npx adapty skills install
```

Or install per agent. For Claude Code:

```bash
claude plugin marketplace add adaptyteam/adapty-skills
claude plugin install adapty-skills@adapty
```

Then turn on auto-update under `/plugin` in Claude Code, since it does not update third-party marketplaces on its own. For Codex:

```bash
codex plugin marketplace add adaptyteam/adapty-skills
codex plugin add adapty-skills@adapty
```

Or through the skills CLI for any agentic CLI:

```bash
npx skills add adaptyteam/adapty-skills --all
```

Other routes, including copying the skill directories by hand, are in the plugin README.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| flow-generator | 334 | Edit an Adapty flow by editing its builder config JSON, add locales, reorder screens, and publish it to a placement. |
| paywall-teardown | 314 | Improve, test or critique a subscription or purchase screen, and evaluate a screen you generated without a design reference. |
| adapty-integration | 313 | Integrate the Adapty SDK into a mobile app, set up in-app purchases, and migrate from RevenueCat or Superwall. |
| ads-manager | 288 | Manage Apple Search Ads through the Adapty CLI, from bids and budgets to bulk campaign creation and Autopilot. |
| onboarding-teardown | 266 | Improve or critique a mobile onboarding flow, or evaluate an onboarding you generated with no design reference. |
| migrate-placements | 220 | Move an app from paywall placements to Flow Builder flows and hand back the old-to-new mapping. |
| adapty-docs | 210 | Answer Adapty questions with no linked docs page, or fetch a docs page when you have no URL or got a 404. |
| purchase-testing | 206 | Diagnose why a sandbox or test purchase does not work before sending anyone back to a console. |
| flow-audit | 191 | Decide whether a Flow Builder flow is safe to put in front of paying users, with a verdict and ranked findings. |
| adapty-attribution | 182 | Read ROAS, payback, CPI and revenue by campaign, channel or country in Adapty Attribution. |
| audiences | 163 | Show different users different paywalls or flows by country, platform, revenue or custom attribute. |
| growth-advisor | 146 | Grow subscription revenue from the app's own numbers, backlog and test ideas. |
| adapty-mail | 143 | Work in Adapty Mail, from email campaigns and sequences to deliverability and A/B tests. |
| ab-tests | 138 | Run, check or end A/B tests of paywalls and flows through the Adapty CLI. |
| retention-messaging | 85 | Keep iOS subscribers on Apple's cancel screen with Adapty Retention Messaging. |
| paywall-compliance | 71 | Check whether a paywall or purchase screen will pass App Store or Google Play review. |

The remaining 6 indexed listings range from 21 to 68 installs.

## Why This Matters for Hermes Agents

Subscription apps are a tight loop of build, publish, test and measure, and this suite covers the whole loop against one live platform. Instead of an agent reading docs and guessing at the Adapty CLI, these skills carry the exact commands and workflows for each surface, from SDK call sites to Flow Builder JSON.

The generator and reviewer skills form a self-checking pair: flow-generator writes and publishes flows while flow-audit and paywall-teardown review them, which means an agent can propose a paywall change and have a second skill veto it before users see it.

For a Hermes agent, the value is the write-versus-read discipline the skills encode. Read-only audit skills (flow-audit, paywall-compliance, the teardowns) never mutate a flow, and the write skills own their changes explicitly, so an agent can delegate a monetization change without accidentally editing a live flow.

## Usage

| You say | What happens |
|---|---|
| "Integrate Adapty into my Flutter app" | Loads adapty-integration with the platform references and CLI steps for the SDK and purchases. |
| "Build me a paywall like this one" | Runs flow-generator to edit the flow config and paywall-teardown to critique the result. |
| "Is my flow ready to publish?" | Runs flow-audit to return a verdict and ranked findings before the flow reaches users. |
| "Why did my sandbox purchase not go through?" | Runs purchase-testing to diagnose the cheap checks before pointing at a console. |
| "Which ad campaign pays back best?" | Reads Adapty Attribution for ROAS and payback by campaign, channel and country. |
| "Will Apple reject this paywall?" | Runs paywall-compliance against store guidelines and consumer law. |
| "Set up refund disputes for my app" | Configures Refund Saver and the per-store refund preferences. |

## Verification

Confirm the plugin skills exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/adaptyteam/adapty-skills/main/plugin/skills/flow-generator/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/adaptyteam/adapty-skills/main/plugin/skills/adapty-integration/SKILL.md | head -12
```

After installing, confirm the plugin shows under the agent's plugin list and that `plugin/skills/` carried over into the installed location, then read one `SKILL.md` to confirm its trigger description.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| flow-generator | Pass | Pass | Fail |
| paywall-teardown | Pass | Pass | Warn |
| adapty-integration | Pass | Pass | Fail |
| ads-manager | Pass | Pass | Fail |
| onboarding-teardown | Pass | Pass | Fail |
| migrate-placements | Pass | Pass | Fail |
| adapty-docs | Pass | Pass | Warn |
| purchase-testing | Pass | Pass | Fail |
| flow-audit | Pass | Pass | Fail |
| adapty-attribution | Pass | Pass | Warn |
| audiences | Pass | Pass | Fail |
| growth-advisor | Pass | Pass | Warn |
| adapty-mail | Pass | Pass | Warn |
| ab-tests | Pass | Pass | Fail |
| retention-messaging | Pass | Pass | Fail |
| paywall-compliance | Pass | Pass | Warn |
| refund-saver | Pass | Pass | Fail |
| virtual-currencies | Pass | Pass | Fail |
| health-check | Pass | Pass | Fail |
| adapty-sdk-integration | Fail | Warn | Fail |

The sample covers 20 of 22 indexed listings with 38 Pass, 7 Warn and 15 Fail verdicts. The Fail verdicts are almost all Snyk results, and adapty-sdk-integration also carries a Gen Agent Trust Hub Fail. These skills drive a real CLI that mutates live app configuration, so review the Snyk findings and the repo's SECURITY.md before giving them production write access.

## Limitations

- Snapshot data, verified 2026-12-22: 3,535 combined installs across 22 indexed listings; 16 GitHub stars; MIT license; last pushed 2026-12-22. Counts drift over time.
- The skills lean on the Adapty CLI and an Adapty account, so most workflows require live credentials and platform configuration.
- 15 of the 60 sampled verdicts are Fail, concentrated on Snyk; the repo ships a SECURITY.md and a green-round gate, but review the Fail rows before production use.
- The plugin README is the authoritative usage reference; the repo README points to it for what each skill does and what runs on your machine.
- Two indexed listings (adapty-sdk-integration, store-connection) sit below the table cutoff and are not shown above.

## Related

- [WordPress Agent Skills - Audit and Optimize Setup](/hermes/skills/catalog/agent-skills-wordpress-setup)
- [NextStage Skills - Spec-Driven Development Suite Setup](/hermes/skills/catalog/nextstage-brasil-skills-setup)
- [tldraw Skills - Infinite Canvas SDK Setup](/hermes/skills/catalog/tldraw-skills-setup)
- [Google Tag Manager Automation - Setup Guide](/hermes/skills/catalog/aimonk2025-google-tag-manager-automation-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read the plugin README first; it documents what each skill does, what you can ask, and what runs on your machine.
- Pair flow-generator with flow-audit or paywall-teardown so every proposed change gets a second skill's review.
- Keep Claude Code auto-update enabled for the adapty marketplace, since third-party marketplaces do not update themselves.
- Let purchase-testing run its cheap checks before sending a user back to a console.
- Start integrations with adapty-integration rather than adapty-docs, since docs questions route to the integration skill when a change is involved.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
