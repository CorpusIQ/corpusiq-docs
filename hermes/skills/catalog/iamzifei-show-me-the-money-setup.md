---
title: "Show Me The Money - 24/7 Business Agent Skills Setup"
description: "iamzifei/show-me-the-money: 2.0K combined installs across 28 listings; a skill suite that builds and runs a 24/7 business from idea to revenue."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/iamzifei-show-me-the-money-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "business automation", "solopreneur", "revenue"]
---

# Show Me The Money - Setup Guide

**Source:** [iamzifei/show-me-the-money](https://www.skills.sh/iamzifei/show-me-the-money) via skills.sh - 2.0K combined installs across 28 indexed listings; first seen Dec 28, 2026 (morning sweep)
**GitHub:** 1,182 stars, NOASSERTION license, `master` branch, last pushed 2026-12-07, one skill per folder (`skills/<name>/SKILL.md` with references and scripts), 248 files.
**Category:** Autonomous business operations and revenue generation (idea discovery, strategy, product, marketing, finance)
**Quality Tier:** 🟠 Orange. 20 of 28 sampled skills, 3 scanners each: 41 Pass, 12 Warn, 7 Fail.

iamzifei/show-me-the-money (also named Lai Cai) is a Claude Code skill suite that builds and runs a 24/7 automated business from scratch, from idea discovery to revenue generation. You remember one command, /money, and say what you are stuck on in plain words; it routes to the right one of the twenty-one skills.

The suite is opinionated about checking work with scripts instead of promises: a pre-publish gate fails a site with wrong titles or canonicals, a draft checker blocks invented numbers and fake quotes, and a Stripe attribution script must add up exactly. Saved state and commitments live in local files under ~/.smtm.

## Installation

Install the suite for any agent with one command, then type /money:

```bash
npx skills add iamzifei/show-me-the-money
```

For Claude Code specifically, either run the npm installer or add the plugin marketplace:

```bash
npx @orrisai/show-me-the-money
```

```bash
claude plugin marketplace add iamzifei/show-me-the-money
claude plugin install money@show-me-the-money
```

First run:

```
/money onboarding
```

Codex users paste the install instruction into Codex; the README also covers Doubao and WorkBuddy via a release zip, plus a clone-and-install path with node bin/cli.js install.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| money-discover | 104 | Find profitable business ideas from scratch with market-gap analysis, competitive intelligence and a Blue Ocean grid. |
| money | 100 | The router entry point: work backwards from your goal to pick the right skill, or navigate after one finishes. |
| money-strategy | 95 | Full business strategy: premise deconstruction, one-phrase positioning from real customer quotes, pricing and go-to-market. |
| money-outreach | 94 | Cold email sequences, partnership outreach, lead generation and prospect management as drafts you approve before sending. |
| money-finance | 91 | Revenue tracking and analytics with Stripe integration, unit economics and financial reports. |
| money-social | 88 | Social media calendars, drafted posts and audience building across X, LinkedIn, Reddit and Product Hunt. |
| money-ads | 88 | Campaign structure, ad copy and ROAS monitoring for Google Ads, Meta Ads and other platforms. |
| money-product | 87 | Build the product from landing page to deployed MVP with payments, QA and post-deploy monitoring. |
| money-seo | 86 | SEO and GEO: pick a winnable keyword, audit the top fixes, and track AI-search visibility. |
| money-content | 86 | Content pipeline for posts, emails and scripts with quality diagnosis and an authenticity audit. |
| money-quality | 85 | Code review, QA, performance and security gates before you ship. |
| money-ops | 85 | A 24/7 autonomous operations orchestrator with health scoring, canary monitoring and guardrails. |
| money-diagnose | 85 | Find the root cause of a stalled business before applying any fix. |
| money-upgrade | 83 | Safe in-chat update of the suite. |
| money-panel | 80 | Run investor, customer, operator and skeptic review lenses on a plan and surface only the disagreements. |

The remaining 13 indexed listings range from 28 to 79 installs.

## Why This Matters for Hermes Agents

Show Me The Money packages a complete solo-business operating system as agent skills: find an idea, price it, build the site, get customers, read the money, and decide. The entry point is one command, /money, which routes by your goal rather than by keywords, so a Hermes agent does not need the user to remember twenty-one skill names.

What separates this suite from a bundle of prompts is that the work is checked by scripts instead of promises: a pre-publish gate fails a site with wrong titles or canonicals, a draft checker blocks invented numbers and fake quotes, and a Stripe attribution script must add up exactly. Exit code 1 means not done.

The suite also remembers only what you decided, storing confirmed decisions and dated commitments locally under ~/.smtm. That suits a builder who wants autonomy without losing the audit trail.

## Usage

| You say | What happens |
|---|---|
| "show me the money" | Loads the money router, works back from your goal and hands off to the right skill. |
| "I don't know what to build" | Loads money-discover and returns ideas that pass a demand test and a narrowest-wedge test. |
| "Revenue dropped and I don't know why" | Loads money-finance and attributes the move across customers, volume per customer and price. |
| "Write my cold email sequence" | Loads money-outreach and drafts the sequence for your approval before anything is sent. |
| "Review this plan before I commit" | Loads money-panel and runs investor, customer, operator and skeptic lenses, surfacing only disagreements. |
| "Run this business 24/7" | Loads money-ops and schedules the automated functions with health scoring and guardrails. |
| "What did we ship this week" | Loads money-retro and reads snapshots, learnings and telemetry into a weekly review. |

## Verification

Confirm two skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/iamzifei/show-me-the-money/master/skills/money/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/iamzifei/show-me-the-money/master/skills/money-discover/SKILL.md | head -8
```

After installing, type /money in the agent and confirm the router picks the expected skill, then check ~/.smtm for the saved state.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| money-discover | Pass | Pass | Warn |
| money | Pass | Pass | Fail |
| money-strategy | Pass | Pass | Warn |
| money-outreach | Pass | Pass | Warn |
| money-finance | Pass | Pass | Fail |
| money-social | Pass | Pass | Warn |
| money-ads | Pass | Pass | Fail |
| money-product | Pass | Warn | Fail |
| money-seo | Pass | Pass | Warn |
| money-content | Pass | Pass | Warn |
| money-quality | Pass | Pass | Fail |
| money-ops | Pass | Warn | Fail |
| money-diagnose | Pass | Pass | Warn |
| money-upgrade | Pass | Pass | Fail |
| money-panel | Pass | Pass | Warn |
| money-skillify | Pass | Pass | Warn |
| money-retro | Pass | Pass | Pass |
| money-learn | Pass | Pass | Pass |
| money-report | Pass | Pass | Pass |
| money-review-skeptic | Pass | Pass | Warn |

The sample covers 20 of 28 indexed listings, with 41 Pass, 12 Warn and 7 Fail across the three scanners. The seven Fail cells are all Snyk findings on money, money-finance, money-ads, money-product, money-quality, money-ops and money-upgrade; two of those (money-product, money-ops) also carry a Socket warning. The other 8 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-28: 2,026 combined installs across 28 indexed listings; 1,182 GitHub stars; NOASSERTION; last pushed 2026-12-07. Counts drift over time.
- GitHub reports NOASSERTION; the README states CC BY-NC 4.0 with a separate commercial/OEM license, so treat it as source-available rather than a standard permissive license.
- Only 20 of the 28 indexed listings carry a sampled security verdict; the rest are unreviewed here.
- The install index still lists the v3.0 names (money-save, money-restore, money-report and the money-review skills) that v3.1 folded into money-state and money-panel; the README documents the rename.
- Headless runs are gated by the tiered permissions (draft, publish, spend, charge) you grant in the run configuration.

## Related

- [OPC Methodology - One-Person Business Skills Setup](/hermes/skills/catalog/easychen-opc-methodology-setup)
- [Headcount - Agent Company Skills Suite Setup](/hermes/skills/catalog/cbrock84-headcount-setup)
- [Founder Skills - B2B SaaS Go-to-Market Setup](/hermes/skills/catalog/firatcand-founder-skills-setup)
- [Solo Founder Skills - Bootstrapped SaaS Setup](/hermes/skills/catalog/whawkinsiv-solo-founder-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Say what you are stuck on in plain words; /money routes by goal, not keywords.
- Approve drafts before they send: outreach and social skills draft, nothing goes out without you.
- Use /money onboarding for a zero-input guided demo before committing.
- Read the attribution before acting: money-finance separates customers, volume and price with opposite fixes.
- Keep /money-state due commitments so decisions come back on their date.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
