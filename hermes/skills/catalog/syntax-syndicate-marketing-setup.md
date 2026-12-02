---
title: "Marketing Skills - AI Agent Marketing Suite Setup"
description: "syntax-syndicate/marketing-skills: 3.3K combined installs across 40 indexed listings. CRO, copywriting, SEO and growth skills for marketing agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/syntax-syndicate-marketing-setup/"
robots: "index,follow"
last_updated: "2026-12-01"
tags: ["hermes skill", "agent skill", "skill setup", "marketing", "cro", "seo"]
---

# Marketing Skills - Setup Guide

**Source:** [syntax-syndicate/marketing-skills](https://www.skills.sh/syntax-syndicate/marketing-skills) via skills.sh - 3.3K combined installs across 40 indexed listings; first seen 2026-12-01 (Dec 1 evening sweep)

**GitHub:** [syntax-syndicate/marketing-skills](https://github.com/syntax-syndicate/marketing-skills), 89 stars, MIT license, branch main, last pushed 2026-04-30, not archived. Skills live in skills/<name>/SKILL.md, with shared product context at .agents/product-marketing-context.md. The README credits Corey Haines and its install commands reference the upstream coreyhaines31/marketingskills repo.

**Category:** Marketing - CRO, copywriting, SEO, and growth

**Quality Tier:** 🟡 Yellow. 10 of 40 skills sampled: 10 Pass on Gen Agent Trust Hub and Snyk, 9 Pass and 1 Warn (content-strategy) on Socket.

Marketing Skills is a collection of 40 agent skills for technical marketers and founders, covering conversion optimization, copywriting, SEO, analytics, and growth engineering. It works with Claude Code, OpenAI Codex, Cursor, Windsurf, and any agent that supports the Agent Skills spec. Built by Corey Haines, with links to his Conversion Factory agency and Swipe Files newsletter.

The skills cross-reference each other around a foundation document: `product-marketing-context` creates a shared context file that every other skill reads first, so product, audience, and positioning are stated once. The repo also bundles a `tools/` directory with CLI wrappers and integration notes for over 60 marketing tools, from analytics and ads to email and CRM.

## Installation

The README's primary path is the skills CLI (its commands point at the upstream repo):

```bash
# Install all skills
npx skills add coreyhaines31/marketingskills

# Install specific skills
npx skills add coreyhaines31/marketingskills --skill page-cro copywriting
```

This installs to `.agents/skills/` and symlinks into `.claude/skills/` for Claude Code compatibility. The Claude Code plugin is the alternative:

```bash
/plugin marketplace add coreyhaines31/marketingskills
/plugin install marketing-skills
```

Note: the skills.sh listing for this catalog entry is syntax-syndicate/marketing-skills, while the README's commands reference the upstream coreyhaines31/marketingskills repo.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| copywriting | 107 | Writing and improving marketing copy for landing pages, pricing pages, and product pages |
| content-strategy | 104 | Planning content strategy, topic clusters, editorial calendars, and what to write about |
| social-content | 98 | Creating and scheduling social content for LinkedIn, X, Instagram, TikTok, and Facebook |
| page-cro | 98 | Optimizing conversions on any marketing page, from landing pages to pricing pages |
| product-marketing-context | 97 | Creating the shared product, audience, and positioning document every other skill reads first |
| marketing-psychology | 96 | Applying psychological principles and behavioral science to marketing decisions |
| paid-ads | 95 | Planning and optimizing paid campaigns on Google, Meta, LinkedIn, and other ad platforms |
| email-sequence | 95 | Creating and optimizing email sequences, drip campaigns, and lifecycle email flows |
| copy-editing | 95 | Editing, reviewing, and improving existing marketing copy or refreshing outdated content |
| programmatic-seo | 94 | Creating SEO-driven pages at scale using templates and data |
| pricing-strategy | 94 | Pricing decisions, packaging, and monetization strategy |
| analytics-tracking | 94 | Setting up, improving, and auditing analytics tracking and measurement |
| marketing-ideas | 93 | Marketing ideas, inspiration, and strategies for SaaS and software products |
| popup-cro | 93 | Creating and optimizing popups, modals, overlays, and banners for conversion |
| onboarding-cro | 93 | Optimizing post-signup onboarding, activation, and time-to-value |
| ab-test-setup | 93 | Planning, designing, and implementing A/B tests and growth experimentation |
| referral-program | 92 | Creating, optimizing, and analyzing referral and affiliate programs |
| form-cro | 92 | Optimizing non-signup forms such as lead capture, contact, and checkout |
| competitor-alternatives | 92 | Creating competitor comparison and alternative pages for SEO and sales enablement |
| launch-strategy | 91 | Planning product launches, feature announcements, and release strategy |
| signup-flow-cro | 90 | Optimizing signup, registration, and trial activation flows |
| seo-audit | 90 | Auditing, reviewing, and diagnosing SEO issues on a site |
| schema-markup | 90 | Adding, fixing, and optimizing schema markup and structured data |

The remaining 17 indexed listings range from 63 to 89 installs.

## Why This Matters for Hermes Agents

The suite's most useful design decision is the shared context document. By having `product-marketing-context` own positioning, ICP, and audience, and every other skill read it first, the collection avoids the repeated briefing problem that plagues marketing agents, and it is a pattern worth copying for any multi-skill Hermes setup. The skills also cross-reference each other with an explicit dependency map, so an agent can reason about which skill to invoke for a given request rather than guessing. The bundled tools directory is a second design lesson: instead of baking platform specifics into each skill, the repo keeps CLI wrappers and integration notes for 60-plus marketing tools in one place, which keeps the skills themselves portable. For a Hermes builder the collection is a ready-made marketing layer, but note that the skills.sh listing and the README's install commands point at two different repository names, so pick one source and stay consistent.

## Usage

| You say | What happens |
|---|---|
| "Help me optimize this landing page for conversions" | page-cro applies conversion frameworks to the page |
| "Write homepage copy for my SaaS" | copywriting produces the page copy |
| "Set up GA4 tracking for signups" | analytics-tracking supplies the implementation steps |
| "Create a 5-email welcome sequence" | email-sequence builds the automated flow |
| "Audit my site for SEO issues" | seo-audit reviews technical and on-page SEO |
| "Plan our content for the quarter" | content-strategy maps topics, clusters, and the editorial calendar |

## Verification

After install, confirm the skills landed in the agent skills directory:

```bash
ls .agents/skills/
```

Review a SKILL.md before relying on it:

```bash
curl -sL https://raw.githubusercontent.com/syntax-syndicate/marketing-skills/main/skills/page-cro/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| copywriting | Pass | Pass | Pass |
| content-strategy | Pass | Pass | Warn |
| social-content | Pass | Pass | Pass |
| page-cro | Pass | Pass | Pass |
| product-marketing-context | Pass | Pass | Pass |
| marketing-psychology | Pass | Pass | Pass |
| paid-ads | Pass | Pass | Pass |
| email-sequence | Pass | Pass | Pass |
| copy-editing | Pass | Pass | Pass |
| programmatic-seo | Pass | Pass | Pass |

One sampled skill (content-strategy) carries a Socket Warn; the rest return Pass across all three scanners.

## Limitations

- Snapshot data, verified 2026-12-01: 3,348 combined installs across 40 indexed listings; 89 GitHub stars; MIT license; last pushed 2026-04-30. Counts drift over time.
- The skills.sh listing points at syntax-syndicate/marketing-skills, while the README's install commands and links reference the upstream coreyhaines31/marketingskills repo; treat the two as different sources.
- The bundled tools directory includes integration notes and CLI wrappers for over 60 third-party marketing tools, so some skills depend on external services with their own credentials.
- These are instruction and template skills rather than executable automation; the agent still does the writing and analysis.
- Install counts are skills.sh metrics and may not reflect actual repository usage.

## Related

- [AI Marketing Skills - GTM and Content Suite](/hermes/skills/catalog/brianrwagner-ai-marketing-skills-setup)
- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)
- [PeterHdd Agent Skills - Role-Based Engineering Setup](/hermes/skills/catalog/peterhdd-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `product-marketing-context` first in any new project so every other skill starts from the same positioning and audience.
- Use the `--skill` flag to install only the handful you need rather than all 40 at once.
- Check a skill's own Related Skills section before invoking it; the cross-reference map keeps overlapping skills from stepping on each other.
- Decide once whether you install from syntax-syndicate/marketing-skills or coreyhaines31/marketingskills and stay consistent to avoid drift.
- The tools directory is worth a look even if you skip the skills, since its CLI wrappers cover most of the marketing stack.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
