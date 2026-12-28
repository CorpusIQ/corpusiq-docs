---
title: "TechWithEmma Skills - Expo and Node.js Suite Setup"
description: "techwithemmayt/techwithemma-skills: 0.6K combined installs across 20 listings; Expo and Node.js skills for mobile apps and backend APIs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/techwithemmayt-techwithemma-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "expo", "react native", "nodejs"]
---

# TechWithEmma Skills - Setup Guide

**Source:** [techwithemmayt/techwithemma-skills](https://www.skills.sh/techwithemmayt/techwithemma-skills) via skills.sh - 0.6K combined installs across 20 indexed listings; first seen Dec 27, 2026 (evening sweep)
**GitHub:** 5 stars, no LICENSE file, `main` branch, last pushed 2026-12-17, one skill per folder under `skills/` (each a `SKILL.md` plus `agents/openai.yaml` and `references/`), 100 files.
**Category:** Mobile (Expo / React Native) and Node.js backend skills
**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 57 Pass, 1 Warn, 2 Fail.

techwithemmayt/techwithemma-skills is a set of portable instruction sets for coding agents, one folder per skill under `skills/`. The 20 indexed listings cover Expo and React Native app work, Node.js backends (scaffolding, testing, security, payments, organizations), project and database planning, mobile UI design and motion graphics.

Each skill can be inspected before installation, and the repository also carries Claude Code plugin metadata and a static showcase site.

## Installation

Install every skill, or pick one:

```bash
npx skills add TechWithEmmaYT/TechwithEmma-Skills
npx skills add TechWithEmmaYT/TechwithEmma-Skills --skill motion-graphics
```

The installer discovers every `skills/*/SKILL.md` entry and lets you choose which skills to install. Use `--skill <name>` to install one directly. The repository also includes Claude Code plugin metadata in `.claude-plugin/plugin.json`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| expo-uniwind-theme | 77 | Set up an Expo Uniwind theme with Tailwind CSS v4 tokens, theme switching and toast feedback. |
| plan-project | 73 | Interview in focused batches, resolve ambiguity and produce a validated project specification. |
| expo-native-builder | 72 | Build polished Expo and React Native screens and flows while preserving the user's structure and direction. |
| mobile-ui-design | 63 | Turn a mobile app idea or references into a screen inventory, visual direction and handoff. |
| nodejs-scaffolding | 50 | Build compact TypeScript Express APIs with versioned routes, typed errors, Helmet and rate limiting. |
| nodejs-payments | 43 | Secure Node.js payment and subscription backends with Stripe, Polar or Paddle. |
| expo-nativewind-theme | 29 | Set up a NativeWind v4 design foundation with light and dark tokens, fonts and feedback. |
| expo-better-auth | 29 | Add Better Auth email, Google and Apple sign-in to Expo and React Native apps. |
| expo-app-assets | 28 | Generate and configure Expo app icons, adaptive layers and splash screens. |
| nodejs-organizations | 27 | Secure multi-tenant organizations: memberships, teams, RBAC and tenant isolation. |
| plan-database | 26 | Propose a database diagram, ORM choice, indexes, Redis decision and MVP-to-scale plan. |
| nodejs-security | 25 | Audit Node.js backends for weaknesses, then implement only the fixes the user selects. |
| eve-agent-builder | 24 | Add a production Vercel Eve application agent to an existing Next.js, React or Node.js project. |
| nodejs-testing | 23 | Unit, integration and end-to-end tests for Node.js and TypeScript backends. |
| fullstack-monorepo-setup | 23 | Scaffold a pnpm and Turborepo workspace with API, web admin and Expo mobile app. |
| motion-graphics | 19 | Create product launch videos, UI demos, motion graphics and explainers. |

The remaining 4 indexed listings range from 2 to 12 installs.

## Why This Matters for Hermes Agents

Mobile and backend work is where general models drift fastest: Expo asset and theming rules change version to version, and payment and tenant code fails silently when the security details are wrong. This suite pins each of those to concrete, version-aware references instead of leaving the agent to reconstruct them.

The suite is notable for pairing product planning with implementation. plan-project and plan-database produce a specification and schema before a line of code, then expo-native-builder, nodejs-scaffolding and fullstack-monorepo-setup turn the plan into a working codebase. That sequence keeps an agent from building the wrong thing fast.

The security and payments skills close the highest-risk gap: nodejs-security audits and reports before it changes anything, and nodejs-payments handles webhook verification and idempotency, the two places payment code breaks in production.

## Usage

| You say | What happens |
|---|---|
| "Add Stripe billing to my Node.js API" | Loads nodejs-payments and implements checkout, verified webhooks and subscription state. |
| "Scaffold an Expo app theme" | Loads expo-uniwind-theme and sets up Tailwind CSS v4 tokens and theme switching. |
| "Make a launch video" | Loads motion-graphics and plans and renders a launch film with sound and review. |
| "Audit my backend for holes" | Loads nodejs-security and reports evidence and recommendations, then applies selected fixes. |
| "Plan my database before coding" | Loads plan-database and proposes a diagram, ORM, indexes and a Redis decision. |
| "Design my app screens" | Loads mobile-ui-design and produces a screen inventory and visual direction. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/techwithemmayt/techwithemma-skills/main/skills/motion-graphics/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/techwithemmayt/techwithemma-skills/main/skills/nodejs-scaffolding/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| expo-uniwind-theme | Pass | Pass | Pass |
| plan-project | Pass | Pass | Pass |
| expo-native-builder | Pass | Pass | Pass |
| mobile-ui-design | Pass | Pass | Pass |
| nodejs-scaffolding | Pass | Pass | Pass |
| nodejs-payments | Pass | Pass | Pass |
| expo-nativewind-theme | Pass | Pass | Pass |
| expo-better-auth | Pass | Pass | Pass |
| expo-app-assets | Pass | Pass | Pass |
| nodejs-organizations | Pass | Pass | Pass |
| plan-database | Pass | Pass | Pass |
| nodejs-security | Pass | Pass | Pass |
| eve-agent-builder | Pass | Pass | Pass |
| nodejs-testing | Pass | Pass | Pass |
| fullstack-monorepo-setup | Pass | Pass | Pass |
| motion-graphics | Pass | Pass | Warn |
| techwithemma-ui | Fail | Pass | Fail |
| react-native-motion | Pass | Pass | Pass |
| mobile-ui-blueprint | Pass | Pass | Pass |
| expo-nativewind-design | Pass | Pass | Pass |

The sample covers all 20 indexed listings: 57 Pass, 1 Warn and 2 Fail across the three scanners. The two Fail cells are both techwithemma-ui (Gen Agent Trust Hub and Snyk); the single Warn is motion-graphics on Snyk. No listings were left unsampled.

## Limitations

- Snapshot data, verified 2026-12-27: 649 combined installs across 20 indexed listings; 5 GitHub stars; no LICENSE file; last pushed 2026-12-17. Counts drift over time.
- The README install command uses `TechWithEmmaYT/TechwithEmma-Skills` casing while the skills.sh source is lowercase `techwithemmayt/techwithemma-skills`.
- The README documents two skills (motion-launch, web-ui-design) that are absent from the skills.sh index, and there is no LICENSE file in the tree.
- Four indexed listings (techwithemma-ui, react-native-motion, mobile-ui-blueprint, expo-nativewind-design) sit below the table cutoff.

## Related

- [Expo Skills - React Native App Development Suite](/hermes/skills/catalog/expo-skills-setup)
- [React Native Community Skills - Upgrade and Strict API Setup](/hermes/skills/catalog/react-native-community-skills-setup)
- [Callstack Agent Skills - React Native Skill Suite Setup](/hermes/skills/catalog/callstackincubator-agent-skills-setup)
- [Mobile Taste Skills - Anti-Slop React Native Design](/hermes/skills/catalog/mobile-taste-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Inspect a skill's SKILL.md before installing; every folder is browsable in the repository.
- Use `--skill <name>` to install one skill and keep the skill list short.
- Mind the casing: the README uses `TechWithEmmaYT/TechwithEmma-Skills`, the skills.sh source is lowercase.
- Pair plan-project with plan-database before scaffolding a full-stack monorepo.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
