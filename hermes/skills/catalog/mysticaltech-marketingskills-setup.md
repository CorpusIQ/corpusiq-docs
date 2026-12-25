---
title: "Marketing Skills - Conversion, Copy, SEO and Growth Setup"
description: "mysticaltech/marketingskills: 1.4K combined installs across 25 listings; AI marketing skills for conversion, copywriting, SEO and analytics."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mysticaltech-marketingskills-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "marketing", "conversion", "copywriting", "seo"]
---

# Marketing Skills - Setup Guide

**Source:** [mysticaltech/marketingskills](https://www.skills.sh/mysticaltech/marketingskills) via skills.sh - 1.4K combined installs across 25 indexed listings; first seen Dec 25, 2026 (morning sweep)
**GitHub:** 388 stars, MIT license, `main` branch, last pushed 2026-02-10, one skill per folder under `skills/<name>/SKILL.md` with reference docs and pre-built `.skill` archives under `dist/`, 129 files.
**Category:** AI marketing (conversion optimization, copywriting, SEO, analytics, growth engineering)
**Quality Tier:** 🟡 Yellow. 20 of 25 sampled skills, 3 scanners each: 58 Pass, 2 Warn, 0 Fail.

mysticaltech/marketingskills is a fork of coreyhaines31/marketingskills (skills created by Corey Haines) with pre-built `.skill` files for easy installation. The 25 indexed listings cover conversion optimization, copywriting, SEO, analytics and growth engineering for technical marketers and founders using Claude Code or other SKILL.md-compatible assistants.

Skills ship as markdown files under `skills/<name>/SKILL.md`, with pre-built `.skill` zip archives under `dist/` for direct upload to Claude.ai, plus a `tools/` folder of analytics, ads and CRM integration docs. The suite cross-references its skills, so a request to fix signup dropoff follows page-cro's pointer to signup-flow-cro, onboarding-cro and form-cro instead of guessing.

## Installation

The README installs from the upstream coreyhaines31/marketingskills repo (this fork adds the pre-built `.skill` files). Install every skill with the skills CLI, or pick skills by name:

```bash
npx skills add coreyhaines31/marketingskills
npx skills add coreyhaines31/marketingskills --skill page-cro copywriting
npx skills add coreyhaines31/marketingskills --list
```

The skills.sh listing for this fork lives under mysticaltech/marketingskills, so `npx skills add mysticaltech/marketingskills` installs the fork with its `dist/` files. As a Claude Code plugin:

```text
/plugin marketplace add coreyhaines31/marketingskills
/plugin install marketing-skills
```

Cloning and copying the skills folder, or adding a git submodule, also works. The pre-built `.skill` files under `dist/` can be uploaded straight to Claude.ai.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| copywriting | 60 | Write or improve marketing copy for homepages, landing pages, pricing pages and product pages. |
| analytics-tracking | 60 | Set up, improve or audit analytics tracking and measurement, including GA4 and GTM. |
| pricing-strategy | 59 | Make pricing, packaging and monetization decisions with research methods and tier structures. |
| paid-ads | 59 | Plan and run paid campaigns on Google Ads, Meta, LinkedIn and other platforms. |
| launch-strategy | 59 | Plan product launches, feature announcements and release strategy. |
| content-strategy | 59 | Plan a content strategy and decide what topics to cover. |
| social-content | 58 | Create, schedule or optimize social content for LinkedIn, X, Instagram, TikTok and more. |
| signup-flow-cro | 58 | Optimize signup, registration and trial activation flows to cut dropoff. |
| seo-audit | 58 | Audit, review or diagnose SEO issues, including AEO and GEO patterns. |
| referral-program | 58 | Design and analyze referral and affiliate programs. |
| product-marketing-context | 58 | Build the product marketing context document other skills reference. |
| copy-editing | 58 | Edit, review or improve existing marketing copy in focused passes. |
| programmatic-seo | 57 | Generate SEO pages at scale from templates and data. |
| paywall-upgrade-cro | 57 | Optimize in-app paywalls, upgrade screens and upsell modals. |
| page-cro | 57 | Raise conversions on homepages, landing pages, pricing pages and posts. |
| email-sequence | 57 | Create and optimize email sequences, drip campaigns and lifecycle flows. |
| competitor-alternatives | 57 | Build competitor comparison and alternative pages for SEO. |
| ab-test-setup | 57 | Plan, design and implement A/B tests with sample-size guides. |

The remaining 7 indexed listings range from 54 to 56 installs.

## Why This Matters for Hermes Agents

Marketing is easy to ask for and hard to do well, and the failure modes are measurable: flat conversion pages, ad copy that misses the audience, SEO pages nobody indexes. This catalog packages that craft as small task-scoped skills, so a Hermes agent gets the frameworks and templates instead of improvising.

The suite is a full growth stack in one install: conversion (page-cro, signup-flow-cro, onboarding-cro, form-cro, popup-cro, paywall-upgrade-cro), copy and content, SEO and discovery, paid and distribution, measurement and testing, and growth engineering. Skills cross-reference each other, so an agent asked to fix signup dropoff follows page-cro's pointer to signup-flow-cro rather than guessing.

Because the skills are plain markdown plus a shared product-marketing-context document, they work with Claude Code and other SKILL.md-compatible agents, and the pre-built `.skill` files install with no build step.

## Usage

| You say | What happens |
|---|---|
| "Help me optimize this landing page for conversions" | Loads page-cro and walks the page through conversion fixes. |
| "Write homepage copy for my SaaS" | Loads copywriting and drafts page copy from frameworks and references. |
| "Set up GA4 tracking for signups" | Loads analytics-tracking and applies the GA4 and GTM references. |
| "Create a 5-email welcome sequence" | Loads email-sequence and builds the sequence from templates. |
| "Audit our SEO" | Loads seo-audit and reports on-page and technical SEO issues. |
| "Design an A/B test for our pricing page" | Loads ab-test-setup with sample-size and template references. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mysticaltech/marketingskills/main/skills/copywriting/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/mysticaltech/marketingskills/main/skills/seo-audit/SKILL.md | head -8
```

After installing, check the skill is present under `.claude/skills/` and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| copywriting | Pass | Pass | Pass |
| analytics-tracking | Pass | Pass | Pass |
| pricing-strategy | Pass | Pass | Pass |
| paid-ads | Pass | Pass | Pass |
| launch-strategy | Pass | Pass | Pass |
| content-strategy | Pass | Pass | Warn |
| social-content | Pass | Pass | Warn |
| signup-flow-cro | Pass | Pass | Pass |
| seo-audit | Pass | Pass | Pass |
| referral-program | Pass | Pass | Pass |
| product-marketing-context | Pass | Pass | Pass |
| copy-editing | Pass | Pass | Pass |
| programmatic-seo | Pass | Pass | Pass |
| paywall-upgrade-cro | Pass | Pass | Pass |
| page-cro | Pass | Pass | Pass |
| email-sequence | Pass | Pass | Pass |
| competitor-alternatives | Pass | Pass | Pass |
| ab-test-setup | Pass | Pass | Pass |
| schema-markup | Pass | Pass | Pass |
| marketing-psychology | Pass | Pass | Pass |

The sample covers 20 of 25 indexed listings, with 58 Pass, 2 Warn and 0 Fail across the three scanners. The only Warn cells sit in content-strategy and social-content (Snyk). The other 5 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-25: 1,434 combined installs across 25 indexed listings; 388 GitHub stars; MIT; last pushed 2026-02-10. Counts drift over time.
- Only 20 of the 25 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The README install commands point at the upstream coreyhaines31/marketingskills repo; the fork's own skills.sh listing is mysticaltech/marketingskills.
- This is a fork of coreyhaines31/marketingskills, so upstream changes arrive via the sync workflow rather than from this repo's own commits.

## Related

- [AI Business Skills - 147-Skill Marketing Team for Agents](/hermes/skills/catalog/ai-business-skills-setup)
- [Claude Marketing Skills - Marketer Agent Suite Setup](/hermes/skills/catalog/dgtldept-claude-marketing-setup)
- [Marketing Skills - AI Agent Marketing Suite Setup](/hermes/skills/catalog/syntax-syndicate-marketing-setup)
- [Claude Code Marketing Skills - SEO and Ads Suite Setup](/hermes/skills/catalog/claude-code-marketing-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; a short skill list loads faster and routes more reliably.
- The `dist/*.skill` archives can be uploaded straight to Claude.ai without the CLI.
- Start with product-marketing-context so the other skills read a shared context document.
- Pair seo-audit with programmatic-seo and schema-markup for a full SEO pass.
- Ask for the outcome ("optimize this page"), not the skill name, so the agent picks page-cro vs signup-flow-cro correctly.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
