---
title: "Claude Marketing Skills - Marketer Agent Suite Setup"
description: "dgtldept/claude-marketing: 9.3K combined installs across 58 listings; 57 marketing skills spanning ads, SEO, email, analytics, content and reporting."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dgtldept-claude-marketing-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "marketing", "google ads", "seo", "email marketing"]
---

# Claude Marketing Skills - Setup Guide

**Source:** [dgtldept/claude-marketing](https://www.skills.sh/dgtldept/claude-marketing) via skills.sh - 9.3K combined installs across 58 indexed listings; first seen Dec 17, 2026 (evening sweep)
**GitHub:** 264 stars, MIT license, `main` branch, last pushed 2026-12-15, 57 skills at `skills/<name>/SKILL.md` with EXAMPLES.md and REFERENCE.md beside each (581 files).
**Category:** Marketing / paid media / SEO and AI search skills
**Quality Tier:** 🟠 Orange. 20 of 58 sampled skills, 3 scanners each: 43 Pass, 15 Warn, 2 Fail.

claude-marketing is a 57-skill open-source suite from dgtl dept, built for Claude Code but shipped with converted versions for Cursor, GitHub Copilot, Gemini CLI, Aider and Windsurf. It spans paid media (Google, Meta, Microsoft, LinkedIn and TikTok Ads), SEO and AI search (technical SEO, AEO/GEO, schema markup, programmatic SEO), email and lifecycle (Klaviyo, Braze), analytics (GA4, GTM, Looker Studio, Shopify), content, strategy and reporting.

The scored-audit skills are the headline feature: Google Ads (74 checks), Meta Ads (46 checks) and Microsoft Ads (30 checks) each return a 0-100 A-F health grade with evidence coverage and a prioritized action plan, and the cross-platform audit aggregates all three into a budget-weighted score. Every skill follows a three-file layout (SKILL.md, REFERENCE.md, EXAMPLES.md), and the repo also ships standalone agents (GA4 Monitor, GA4 Gap Analyzer, GTM Implementer) plus autonomous n8n workflows.

## Installation

The README documents the `npx skills` path for SKILL.md-reading agents:

```bash
npx skills add dgtldept/claude-marketing
```

The native Claude Code path adds a marketplace once, then installs a category or everything:

```text
/plugin marketplace add dgtldept/claude-marketing
/plugin install marketing-all@claude-marketing
```

Category plugins are `paid-media`, `seo-ai-search`, `content`, `growth-conversion`, `strategy-research`, `email-lifecycle`, `analytics`, `creative-design`, `reporting`, `legal-procurement` and `repo-tools`. For a manual install, clone the repo and copy a skill folder (`cp -r claude-marketing/skills/google-ads ~/.claude/skills/`), or run the interactive installer (`bash claude-marketing/scripts/install.sh`).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| competitor-ads-analyst | 249 | Extract and analyze competitor ads from public ad libraries (Facebook, Google, TikTok, LinkedIn) for messaging, creative and positioning gaps. |
| facebook-ads | 243 | Meta Ads platform expertise: campaign, audience, creative, pixel and CAPI audits for Facebook and Instagram. |
| google-tag-manager | 212 | GTM container audits, tag and trigger architecture, consent mode v2 and server-side tagging. |
| html-report-builder | 206 | Build polished multi-page HTML reports and consulting deliverables with a dark cover page and component library. |
| social-media-strategy | 193 | Platform-specific organic social strategy, content calendars, community building and engagement tactics. |
| looker-studio | 190 | Looker Studio dashboards, data visualization and marketing report building. |
| klaviyo-analyst | 185 | Klaviyo audit across flows, segments, campaigns, deliverability and revenue attribution. |
| google-ads | 184 | Scored Google Ads audits (74 checks) covering keywords, audiences, bidding and conversion tracking. |
| pro-deck-builder | 182 | Polished HTML slide decks and PDF-ready consulting decks using the RRBC design system. |
| copywriting-frameworks | 182 | Framework-driven copy (AIDA, PAS, BAB, StoryBrand) for ads, pages, emails and CTAs. |
| wasted-spend-finder | 178 | Find wasted Google and Meta ad spend and produce themed exclusion lists. |
| brand-dna | 174 | Extract brand identity (voice, colors, typography, audience) from a URL into a structured brand profile. |
| landing-page-optimizer | 172 | Landing page audit and conversion optimization: above-the-fold, value props, CTAs, forms and speed. |
| utm-attribution-strategy | 170 | UTM taxonomy design, attribution modeling and cross-channel spend-to-revenue measurement. |
| tiktok-ads | 170 | TikTok Ads audits: creative strategy, Spark Ads, TikTok Shop and pixel/Events API setup. |
| icp-research | 170 | Ideal customer profiles with pain points, objections, buying triggers and voice-of-customer extraction. |
| google-analytics | 170 | GA4 traffic analysis, channel comparison, conversion funnels and content performance. |

The remaining 41 indexed listings range from 1 to 168 installs.

## Why This Matters for Hermes Agents

Marketing teams run dozens of disconnected platforms, and each one has quirks an agent gets wrong without reference material. This suite encodes that material per platform: Google Ads bid strategies and scripts, Meta pixel and CAPI, Klaviyo flow architecture, GTM consent mode, and Shopify's 12-step store audit.

The scored-audit pattern is worth borrowing even outside marketing: every audit reports its evidence coverage and lists the checks it could not decide, and below 60% coverage it returns a provisional score plus the missing inputs instead of a confident-sounding grade. That is a template for any agent that produces verdicts.

The three-file skill layout (frameworks in SKILL.md, facts and schemas in REFERENCE.md, worked prompts in EXAMPLES.md) is a clean separation to imitate when authoring skills: decision trees stay thin, reference data stays greppable, and examples keep the model calibrated.

## Usage

| You say | What happens |
|---|---|
| "Run a scored audit of my Google Ads account" | The google-ads skill runs 74 checks and returns a 0-100 A-F health grade with quick wins and a prioritized action plan. |
| "Find wasted spend in Meta for the last 60 days" | wasted-spend-finder analyzes the account and produces uploadable exclusion lists grouped by theme. |
| "Extract our brand identity from this URL" | brand-dna writes a structured brand profile with voice, colors, typography and audience for downstream skills. |
| "Compare this GA4 property across the last two periods" | google-analytics reviews traffic, conversions and channel performance and flags what changed. |
| "Audit our Klaviyo account for leaking flows" | klaviyo-analyst runs a four-phase flow, segment and deliverability review with revenue attribution. |
| "Turn these audit findings into a client deck" | pro-deck-builder or pro-report-builder generates a polished HTML deck or report for PDF export. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/dgtldept/claude-marketing/main/skills/google-ads/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/dgtldept/claude-marketing/main/skills/competitor-ads-analyst/SKILL.md | head -12
```

After installing, confirm the skill folders are present in the agent skills directory (for a manual install, `ls ~/.claude/skills/`), and check each skill's frontmatter for its `tested` date before relying on platform facts.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| competitor-ads-analyst | Pass | Pass | Warn |
| facebook-ads | Pass | Pass | Warn |
| google-tag-manager | Pass | Pass | Pass |
| html-report-builder | Pass | Pass | Pass |
| social-media-strategy | Pass | Pass | Warn |
| looker-studio | Pass | Pass | Fail |
| klaviyo-analyst | Pass | Pass | Fail |
| google-ads | Pass | Pass | Warn |
| pro-deck-builder | Pass | Pass | Warn |
| copywriting-frameworks | Pass | Pass | Warn |
| wasted-spend-finder | Pass | Pass | Warn |
| brand-dna | Pass | Pass | Warn |
| landing-page-optimizer | Pass | Pass | Warn |
| utm-attribution-strategy | Pass | Pass | Warn |
| tiktok-ads | Pass | Pass | Pass |
| icp-research | Pass | Pass | Warn |
| google-analytics | Pass | Pass | Warn |
| pro-report-builder | Pass | Pass | Warn |
| aeo-geo-optimizer | Pass | Pass | Warn |
| account-structure-review | Pass | Pass | Warn |

The sample covers 20 of 58 indexed listings. Every sampled skill passes the Gen Agent Trust Hub and Socket; two carry a Snyk Fail (looker-studio, klaviyo-analyst) and fifteen carry Snyk Warn, with three full Passes (google-tag-manager, html-report-builder, tiktok-ads). The platform skills send account data to vendor APIs, so review the scripts before production use.

## Limitations

- Snapshot data, verified 2026-12-17: 9,290 combined installs across 58 indexed listings; 264 GitHub stars; MIT license; last pushed 2026-12-15. Counts drift over time.
- The scored audits report provisional grades below 60% evidence coverage, so results depend on the inputs the agent can reach.
- Platform skills (google-ads, facebook-ads, microsoft-ads, klaviyo-analyst, shopify, google-analytics, looker-studio) expect API keys in a per-skill .env file; without keys the agent works from pasted data or screenshots.
- Fifteen of the 57 skills still have a placeholder REFERENCE.md, so the long tail is thinner than the platform flagships.
- The install index lists 58 entries against 57 skill directories; the gtm listing (1 install) has no matching skills/ directory and overlaps the google-tag-manager skill.
- Two sampled skills carry a Snyk Fail (looker-studio, klaviyo-analyst); read their scripts before running them.

## Related

- [AI Marketing Skills - Growth, SEO and Content Ops Setup](/hermes/skills/catalog/ericosiu-ai-marketing-skills-setup)
- [Email Marketing Bible - Campaign Safety-Gate Setup](/hermes/skills/catalog/cosmoblk-email-marketing-bible-setup)
- [Copywriting Skills - Direct Response Ads and Pages Setup](/hermes/skills/catalog/robpalmer99-claude-code-copywriting-skills-setup)
- [SEO Audit Skill - Beginner and Technical Reports Setup](/hermes/skills/catalog/jeffli1993-seo-audit-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install a category plugin (paid-media, seo-ai-search) rather than marketing-all so the agent loads only the skills it needs.
- Start with the six "Start With These" skills: Google Analytics, Google Tag Manager, Account Structure Review, Klaviyo Analyst, Shopify and Wasted Spend Finder.
- Chain skills for full audits: ICP Research, then Klaviyo Analyst, then Google Analytics, then Pro Deck Builder is the documented DTC account audit flow.
- Use read-only API keys and append ?read-only=true to the Klaviyo MCP address; keep keys in .env files, never in prompts.
- Regenerate the Cursor/Copilot/Gemini exports after editing skills with bash scripts/convert.sh.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
