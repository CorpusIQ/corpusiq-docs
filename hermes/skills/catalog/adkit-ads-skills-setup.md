---
title: "Ads Skills - Meta, Google and Multi-Platform Ad Ops Setup"
description: "adkit/ads-skills: 2.6K combined installs across 12 listings; strategy and AdKit MCP skills to plan, draft, and run ads on 8 ad platforms."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/adkit-ads-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-10"
tags: ["hermes skill", "agent skill", "skill setup", "advertising", "google ads", "meta ads", "marketing", "adkit"]
---

# Ads Skills - Setup Guide

**Source:** [adkit/ads-skills](https://www.skills.sh/adkit/ads-skills) via skills.sh - 2.6K combined installs across 12 indexed listings; surfaced in the December 10, 2026 sweep

**GitHub:** [adkit/ads-skills](https://github.com/adkit/ads-skills), 52 stars, MIT, branch main, last pushed 2026-11-28, not archived. Twelve skills under skills/<name>/SKILL.md split between strategy playbooks and AdKit MCP platform connectors.

**Category:** Paid advertising: strategy frameworks and draft-first ad operations across Meta, Google, TikTok, LinkedIn, Microsoft, Reddit, X, and Pinterest.

**Quality Tier:** 🟠 Community. 12 of 12 listings sampled; Gen Agent Trust Hub and Socket both Pass on all 12, Snyk reports Warn on the nine strategy and copy skills and Fail on the three executable connector skills (adkit, meta-ads, reddit-ads); MIT licensed and actively maintained.

This suite separates ad strategy from ad operations, which is the right line to draw for an agent. The strategy skills (`meta-ads-strategy`, `google-ads-strategy`) are self-contained playbooks: keyword mining, account structure, ad copy, negative keywords, campaign structure, budgets, and ROAS tracking, with step files that walk the whole loop from preparation to results. The platform skills (`meta-ads`, `google-ads`, `tiktok-ads`, `linkedin-ads`, `microsoft-ads`, `reddit-ads`, `x-ads`, `pinterest-ads`) do the actual work through the AdKit MCP connector or CLI, and every change is saved as a draft the user approves before it goes live. An `ad-brief` skill and the `adkit` router tie them together.

The draft-first design is the important safety property: the connector skills write campaigns, ad sets, ads, and creative as drafts, not live changes, so an agent can prepare a full campaign and a human approves the publish. For an operator running paid acquisition, that is the difference between an agent that assists and an agent that spends money unsupervised.

## Installation

The suite installs through skills.sh. Install all twelve skills at once, or one platform's skills:

```bash
npx skills add adkit/ads-skills --skill '*'
npx skills add adkit/ads-skills --skill meta-ads-strategy --skill meta-ads
```

The strategy skills are pure reference. The connector skills call the AdKit MCP server or CLI, so they also need AdKit connected and an authorized ad account before they can draft anything.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| meta-ads-strategy | 679 | Run Facebook and Instagram ads end to end: creative, copy, structure, targeting, budgeting, ROAS, and Pixel setup, with an ad-brief workflow. |
| google-ads-strategy | 641 | Run Google Search Ads end to end: keyword mining, account structure, ad copy, negatives, and performance analysis for B2B SaaS and app makers. |
| adkit | 561 | The routing skill: run actual ad operations across eight platforms through the AdKit CLI or MCP, draft first. |
| meta-ads | 91 | Create, edit, and report on Meta ads through the AdKit MCP connector, saved as drafts. |
| pinterest-ads | 82 | Read and change Pinterest ads through the AdKit MCP connector (Pinterest API v5), saved as drafts. |
| tiktok-ads | 81 | Create, edit, and report on TikTok ads, including Spark Ads and media upload, as drafts. |
| reddit-ads | 81 | Create, edit, and report on Reddit ads, including carousels and account defaults, as drafts. |
| google-ads | 81 | Create, edit, and report on Google Ads, including Search and Performance Max, through AdKit, as drafts. |
| x-ads | 80 | Create, edit, and report on X (Twitter) ads, including promoted posts, as drafts. |
| microsoft-ads | 80 | Read and change Microsoft Advertising (Bing Ads) campaigns through AdKit, as drafts. |
| linkedin-ads | 79 | Create, edit, and report on LinkedIn ads, including targeting search and media upload, as drafts. |
| ad-brief | 17 | Build a structured ad brief before creative or campaign work begins. |

All 12 indexed skills appear in the table above.

## Why This Matters for Hermes Agents

Two failure modes dominate agent-side ad work: hallucinated platform settings, and changes going live without review. This suite attacks both. The strategy skills replace guesswork with real frameworks (how to mine keywords, how to structure an account, how to build negative-keyword architecture), so a plan starts from a working method rather than a plausible-sounding one. The connector skills route through AdKit and save every change as a draft, so the agent produces a reviewable campaign instead of a live spend decision. For CorpusIQ operators, that combination is directly useful: draft a campaign with grounded strategy, review it, then approve publishing per platform.

## Usage

| You say | What happens |
|---|---|
| Plan a Google Search campaign for our SaaS | google-ads-strategy runs the keyword-mining and account-structure loop. |
| Write Meta ad copy for this offer | meta-ads-strategy uses its ad-brief and copy steps. |
| Build the Meta campaign as a draft | meta-ads creates campaign, ad sets, and ads through AdKit, all saved as drafts. |
| Set up a TikTok Spark Ad | tiktok-ads drafts the Spark Ad campaign and media upload. |
| Check how our LinkedIn campaigns are doing | linkedin-ads reports results through the AdKit connector. |
| Draft ads for Bing too | microsoft-ads drafts Microsoft Advertising campaigns through AdKit. |
| Write the ad brief first | ad-brief builds a structured brief before any creative work. |

## Verification

```bash
ls skills | grep ads
curl -sL https://raw.githubusercontent.com/adkit/ads-skills/main/skills/meta-ads-strategy/SKILL.md | head -12
```

The raw SKILL.md path returns 200 (probed 2026-12-10). The connector skills need AdKit connected and an authorized ad account before they can draft a campaign.

## Security

skills.sh verdicts for the 12 sampled skills (verified 2026-12-10); re-check the security pages on skills.sh, especially the connector skills, before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| meta-ads-strategy | Pass | Pass | Warn |
| google-ads-strategy | Pass | Pass | Warn |
| adkit | Pass | Pass | Fail |
| meta-ads | Pass | Pass | Fail |
| pinterest-ads | Pass | Pass | Warn |
| tiktok-ads | Pass | Pass | Warn |
| reddit-ads | Pass | Pass | Fail |
| google-ads | Pass | Pass | Warn |
| x-ads | Pass | Pass | Warn |
| microsoft-ads | Pass | Pass | Warn |
| linkedin-ads | Pass | Pass | Warn |
| ad-brief | Pass | Pass | Warn |

All 12 sampled listings carry real verdicts (12 of 12 sampled). The three Snyk Fails are the connector skills that hold network and write capability (adkit, meta-ads, reddit-ads); the pure strategy skills only Warn.

## Limitations

- Snapshot data, verified 2026-12-10: 2,553 combined installs across 12 indexed listings; 52 GitHub stars; MIT; last pushed 2026-11-28. Counts drift over time.
- The connector skills require AdKit connected with an authorized ad account; the strategy skills work without it.
- Snyk reports Fail on the three executable connector skills (adkit, meta-ads, reddit-ads); review those reports and scope the AdKit credential before granting an agent write access to live ad accounts.
- Draft-first is a behavior of the skills, not a platform guarantee; confirm each change is saved as a draft before assuming nothing went live.
- Strategy coverage is deepest for Meta and Google; the other platforms ship operations skills more than full strategy playbooks.

## Related

- [Claude Ads - Paid Acquisition Skills Setup](/hermes/skills/catalog/claude-ads-setup/)
- [Google Ads Skills - Campaign Management Setup](/hermes/skills/catalog/google-ads-skills-setup/)
- [Claude Code Marketing Skills - SEO and Ads Suite Setup](/hermes/skills/catalog/claude-code-marketing-skills-setup/)
- [Elias Stravik GTM Skills - Go-to-Market Playbook Setup](/hermes/skills/catalog/eliasstravik-gtm-skills-setup/)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the strategy skills even if you run ads by hand; they are the part that stops the agent from inventing settings.
- Pair every connector skill with its strategy skill (meta-ads with meta-ads-strategy) so planning and execution share one model of the account.
- Keep draft-first on and review each draft per platform; do not hand an agent a live publishing path without a review step.
- Use ad-brief before any creative request so copy and structure come from a stated brief rather than ad hoc.
- Audit the three Snyk Fail connector skills and scope the AdKit token to the accounts you intend to touch.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
