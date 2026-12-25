---
title: "PLG Skills - Product-Led Growth Skill Suite Setup"
description: "skenetechnologies/plg-skills: 0.4K combined installs across 27 listings; product-led growth skills for activation, retention and monetization."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/skenetechnologies-plg-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "product-led growth", "plg", "activation", "monetization"]
---

# PLG Skills - Setup Guide

**Source:** [skenetechnologies/plg-skills](https://www.skills.sh/skenetechnologies/plg-skills) via skills.sh - 0.4K combined installs across 27 indexed listings; first seen Dec 25, 2026 (morning sweep)
**GitHub:** 21 stars, MIT license, `main` branch, last pushed 2026-01-26, one skill per folder under `skills/<name>/SKILL.md`, 35 files.
**Category:** Product-led growth (activation, retention, monetization, growth loops, experimentation)
**Quality Tier:** 🟡 Yellow. 20 of 27 sampled skills, 3 scanners each: 58 Pass, 2 Warn, 0 Fail.

skenetechnologies/plg-skills is a 27-skill product-led growth library built by Mari Luukkainen at Skene, packaging the frameworks of Brian Balfour, Elena Verna, Casey Winters, Phil Carter and Shaun Clowes into plain markdown skills. The listings cover activation, onboarding, retention, monetization, growth loops and experimentation for founders and growth teams using Claude Code or other SKILL.md-compatible assistants.

Skills ship under `skills/<name>/SKILL.md` and cross-reference each other, so an agent asked to fix trial conversion follows trial-optimization's pointers to activation-metrics and feature-gating. Eleven skills include a built-in Codebase Audit section that scans a codebase for signup forms, analytics SDKs, feature gates and pricing configs to ground its recommendations.

## Installation

The README installs with the add-skill CLI, not the skills CLI:

```bash
npx add-skill SkeneTechnologies/plg-skills
```

As a Claude Code plugin:

```text
/plugin marketplace add SkeneTechnologies/plg-skills
```

Manual clone and copy, or a git submodule, also work. The skills.sh listing command is `npx skills add skenetechnologies/plg-skills`, which the README does not carry.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| product-onboarding | 35 | Design onboarding with tours, checklists, empty states and progressive disclosure. |
| trial-optimization | 25 | Optimize trial length, type and expiry with conversion benchmarks. |
| growth-experimentation | 25 | Prioritize and document experiments with ICE/RICE and growth sprints. |
| viral-loops | 24 | Design viral loops with K-factor math, network effects and invite mechanics. |
| retention-analysis | 19 | Analyze retention curves, cohorts, churn and engagement scoring. |
| activation-metrics | 19 | Define the aha moment with the Setup/Aha/Habit framework. |
| usage-based-pricing | 16 | Design consumption and metered pricing with credits and overage handling. |
| engagement-loops | 15 | Build engagement loops with the Trigger-Action-Reward-Investment framework. |
| product-analytics | 14 | Design event taxonomy and set up Mixpanel, Amplitude or PostHog. |
| pricing-strategy | 14 | Apply the 5 Ps, value metrics and Good-Better-Best tiers. |
| paywall-upgrade-cro | 14 | Optimize paywall types, copy frameworks and mobile patterns. |
| growth-modeling | 14 | Model loops with sensitivity analysis, S-curves and unit economics. |
| growth-loops | 14 | Design and model viral, content, paid and sales loops. |
| feature-gating | 14 | Choose gate types and reverse trials, and audit the free tier. |
| plg-metrics | 13 | Build the PLG metrics stack, North Star framework and dashboards. |
| in-product-messaging | 13 | Design tooltips, banners, modals and notification frequency. |
| free-tool-strategy | 13 | Plan engineering-as-marketing tools with ROI projection and SEO. |

The remaining 10 indexed listings range from 12 to 12 installs.

## Why This Matters for Hermes Agents

Product-led growth is a discipline of small compounding levers, and most of them fail when an agent guesses: activation moments, trial length, feature gates and pricing tiers are decisions with real revenue consequences. This library turns an assistant into a PLG practitioner by encoding the frameworks of Balfour, Verna, Winters, Carter and Clowes into task-scoped skills.

The skills are opinionated and cross-linked, so a Hermes agent follows a defined path: readiness first, then the aha moment, onboarding, measurement, modeling, monetization and experimentation. Eleven skills ship a Codebase Audit that scans the actual repo for signup forms, SDKs and gates, grounding recommendations in what already exists instead of generic advice.

That matters for builders who want an audit and an experiment plan without hiring a growth agency, and for agents that need citable, framework-backed answers.

## Usage

| You say | What happens |
|---|---|
| "Help me optimize our trial conversion" | Loads trial-optimization to pick trial length, type and expiry flows. |
| "Design a referral program" | Loads referral-program with reward formulas and a launch playbook. |
| "Define our activation aha moment" | Loads activation-metrics with the Setup/Aha/Habit framework. |
| "Build a PLG metrics dashboard" | Loads plg-metrics with the North Star framework and benchmarks. |
| "Model our viral growth loop" | Loads growth-loops with K-factor and compounding math. |
| "Audit our pricing page" | Loads pricing-strategy with the 5 Ps and Good-Better-Best tiers. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/SkeneTechnologies/plg-skills/main/skills/product-onboarding/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/SkeneTechnologies/plg-skills/main/skills/pricing-strategy/SKILL.md | head -8
```

After installing, check the skill is present under `.claude/skills/` and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| product-onboarding | Pass | Pass | Pass |
| trial-optimization | Pass | Pass | Warn |
| growth-experimentation | Pass | Pass | Pass |
| viral-loops | Pass | Pass | Pass |
| retention-analysis | Pass | Pass | Pass |
| activation-metrics | Pass | Pass | Warn |
| usage-based-pricing | Pass | Pass | Pass |
| engagement-loops | Pass | Pass | Pass |
| product-analytics | Pass | Pass | Pass |
| pricing-strategy | Pass | Pass | Pass |
| paywall-upgrade-cro | Pass | Pass | Pass |
| growth-modeling | Pass | Pass | Pass |
| growth-loops | Pass | Pass | Pass |
| feature-gating | Pass | Pass | Pass |
| plg-metrics | Pass | Pass | Pass |
| in-product-messaging | Pass | Pass | Pass |
| free-tool-strategy | Pass | Pass | Pass |
| plg-strategy | Pass | Pass | Pass |
| plg-mental-models | Pass | Pass | Pass |
| plg-ideas | Pass | Pass | Pass |

The sample covers 20 of 27 indexed listings, with 58 Pass, 2 Warn and 0 Fail across the three scanners. The only Warn cells sit in trial-optimization and activation-metrics (Snyk). The other 7 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-25: 421 combined installs across 27 indexed listings; 21 GitHub stars; MIT; last pushed 2026-01-26. Counts drift over time.
- Only 20 of the 27 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- Install commands use SkeneTechnologies casing; the skills.sh source and URL use lowercase skenetechnologies.
- Eleven skills run a built-in Codebase Audit; the deeper full-stack analysis lives in the separate skene-skills package.

## Related

- [Credyt AI Tools - Usage-Based Billing Setup](/hermes/skills/catalog/credyt-ai-tools-setup)
- [PostHog Instrumentation Skill - Analytics and Feature Flags](/hermes/skills/catalog/posthog-instrumentation-skill-setup)
- [WordPress Agent Skills - Audit and Optimize Setup](/hermes/skills/catalog/agent-skills-wordpress-setup)
- [Agentara Skills - AI Builder Skill Suite Setup](/hermes/skills/catalog/agentara-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with plg-strategy to assess readiness, then activation-metrics to define the aha moment.
- Run the built-in Codebase Audit first so recommendations reference your actual code.
- Install skene-skills separately and generate a growth manifest before deep analysis.
- Ask for outcomes ("cut trial-to-paid dropoff"), not skill names, so the agent picks the right skill.
- The skills are plain markdown; copy individual SKILL.md files into any assistant's knowledge workflow.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
