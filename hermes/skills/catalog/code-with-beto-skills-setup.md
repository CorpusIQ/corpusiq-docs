---
title: "Code with Beto Skills - Mobile App Dev Agent Skills Setup"
description: "code-with-beto/skills: 3.5K combined installs across 11 listings; skills and plugins that help mobile devs ship apps faster."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/code-with-beto-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "mobile app", "app icons", "release"]
---

# Code with Beto Skills - Setup Guide

**Source:** [code-with-beto/skills](https://www.skills.sh/code-with-beto/skills) via skills.sh - 3.5K combined installs across 11 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 162 stars, MIT license, `main` branch, last pushed 2026-11-17, one skill per folder under plugins/code-with-beto/skills/<name>/SKILL.md, 18 files.
**Category:** Mobile app development (app icons, local builds, theming, onboarding, monetization, release readiness)
**Quality Tier:** 🟠 Orange. 11 of 11 sampled skills, 3 scanners each: 31 Pass, 0 Warn, 2 Fail.

Code with Beto publishes a public suite of ten mobile-development skills for people building their own apps. The skills work from an idea, screenshots, or existing code, and they run independently of Code with Beto accounts, templates, and the Code with Beto MCP. skills.sh indexes eleven listings; the extra listing, ship, is a project-specific Pro skill for the Platano app rather than a public skill.

The suite spans the mobile shipping lifecycle, from app icons and theming through onboarding, monetization, local builds and release-readiness checks. Most skills are plain instruction files an agent reads; builds and image generation can use a platform toolchain or an external service the developer chooses.

## Installation

Install the whole public suite with the skills CLI, or add it as a plugin in Codex or Claude Code:

```bash
npx skills add Code-with-Beto/skills
```

Codex:

```bash
codex plugin marketplace add Code-with-Beto/skills
codex plugin add code-with-beto@code-with-beto
```

Claude Code:

```text
/plugin marketplace add Code-with-Beto/skills
/plugin install code-with-beto@cwb-plugins
```

The ZIP is also downloadable from the latest GitHub release. The ship skill is not in the public suite; it downloads through a Code with Beto profile with Pro Lifetime Access.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| app-icon | 2,572 | Create, prepare, or integrate a mobile app icon (concepts, iOS asset catalogs, Android adaptive icons, Expo config). |
| local-build | 273 | Produce and verify an installable local mobile build from the project's native toolchain. |
| theming | 230 | Set up semantic color tokens, light and dark appearance, system colors and navigation theming. |
| ship | 226 | Project-specific Pro skill for the Platano app; not in the public suite, downloaded via Pro Lifetime Access. |
| cwb-mobile-ui | 33 | Review or improve a mobile screen, navigation flow, or interaction for usability and native feel. |
| cwb-onboarding | 32 | Design or improve mobile first-run onboarding from first launch to a first useful result. |
| cwb-app-launch | 32 | Check a mobile app's readiness for internal beta, public beta, or store submission. |
| cwb-ai-image-flow | 30 | Design, implement, or debug an image generation or editing feature with validation, progress, retries and cost controls. |
| cwb-local-first | 29 | Design, implement, or review offline-capable mobile features and on-device data. |
| cwb-monetization | 28 | Design or verify mobile paywalls, product choices, and purchase entitlements. |
| cwb-ship-coach | 27 | Turn a mobile app idea into a focused MVP, choose a stack, and plan small implementation milestones. |

No indexed listings fall below the threshold; all 11 appear above.

## Why This Matters for Hermes Agents

The mobile shipping path is full of small, costly mistakes: an icon that breaks in the iOS asset catalog, a paywall that never restores purchases, a release that fails App Review. These skills package that knowledge as task-scoped instructions, so a Hermes agent reaches for a specific checklist instead of improvising per project.

The suite covers the whole lifecycle, not one step. An agent can shape an MVP, then review the screens, set up theming, add offline data and monetization, build locally, and check release readiness, all from the same publisher with a consistent style.

Because the public suite works without any Code with Beto account, MCP or templates, it is useful even for builders who never touch the platform. The one non-public listing, ship, is clearly separated as a Pro skill, so there is no surprise paywall on the core skills.

## Usage

| You say | What happens |
|---|---|
| "Make an app icon for my iOS app" | Loads app-icon and produces an icon brief, platform assets and integration checks. |
| "Review my signup flow" | Loads cwb-onboarding and improves the path from first launch to a first useful result. |
| "Get a local build I can install" | Loads local-build and produces a verifiable iOS or Android build. |
| "Is my app ready for the store?" | Loads cwb-app-launch and checks beta and store release readiness. |
| "Turn my idea into an MVP" | Loads cwb-ship-coach and plans a focused MVP, stack and build milestones. |
| "Fix my paywall restore" | Loads cwb-monetization and verifies purchase, access and restoration flows. |

## Verification

Confirm the app-icon skill file exists on the main branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Code-with-Beto/skills/main/plugins/code-with-beto/skills/app-icon/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| app-icon | Pass | Pass | Pass |
| local-build | Pass | Pass | Pass |
| theming | Pass | Pass | Pass |
| ship | Pass | Pass | Pass |
| cwb-mobile-ui | Pass | Pass | Pass |
| cwb-onboarding | Pass | Pass | Pass |
| cwb-app-launch | Pass | Pass | Pass |
| cwb-ai-image-flow | Pass | Pass | Pass |
| cwb-local-first | Pass | Pass | Fail |
| cwb-monetization | Pass | Pass | Fail |
| cwb-ship-coach | Pass | Pass | Pass |

All 11 listings were sampled. Two Snyk Fail cells land in cwb-local-first and cwb-monetization, while the other nine skills are clean across all three scanners. The Fail findings are worth a closer look before production use, but most of the suite passes.

## Limitations

- Snapshot data, verified 2027-01-01: 3,512 combined installs across 11 indexed listings; 162 GitHub stars; MIT; last pushed 2026-11-17. Counts drift over time.
- The ship listing (226 installs) is a Pro skill for the Platano app, not part of the public suite.
- Builds and image generation can depend on a platform toolchain or an external service the developer supplies.
- Install commands use the Code-with-Beto casing, while the skills.sh source and URL use lowercase code-with-beto.

## Related

- [Mobile App UI Design Skill - Mobile Interface Setup](/hermes/skills/catalog/mobile-app-ui-design-skill-setup)
- [Sleek Design Mobile Apps - AI Mobile App Design Skill Setup](/hermes/skills/catalog/sleek-design-mobile-apps-setup)
- [App Store Connect CLI Skills - Mobile Release](/hermes/skills/catalog/app-store-connect-cli-skills-setup)
- [Argent Skills - Mobile Dev Agent Toolkit Setup](/hermes/skills/catalog/argent-mobile-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with the plugin or CLI so the agent's skill list stays short.
- Pair cwb-ship-coach with cwb-onboarding and cwb-monetization when shaping a new MVP.
- Run cwb-app-launch before any store submission, not after a rejection.
- Keep the Code with Beto MCP disconnected unless a workflow needs it; the public skills work without it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
