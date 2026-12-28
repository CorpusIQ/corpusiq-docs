---
title: "Kelpi Meta Ads Skills - Setup Guide"
description: "kelpi-ai/meta-ads-skills: 1.6K combined installs across 16 listings; a runnable Meta Ads Growth OS of read-only, honest-number advertising skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kelpi-ai-meta-ads-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "meta ads", "paid social", "media buying"]
---

# Kelpi Meta Ads Skills - Setup Guide

**Source:** [kelpi-ai/meta-ads-skills](https://www.skills.sh/kelpi-ai/meta-ads-skills) via skills.sh - 1.6K combined installs across 16 indexed listings; first seen Dec 28, 2026 (morning sweep)
**GitHub:** 6 stars, MIT license, `main` branch, last pushed 2026-07-02, 16 skills under `skills/<name>/SKILL.md` with a `skill.meta.json` each, 35 files.
**Category:** Meta advertising (paid social): media buying, creative, targeting, optimization and measurement
**Quality Tier:** 🟡 Yellow. 16 of 16 sampled skills, 3 scanners each: 37 Pass, 11 Warn, 0 Fail.

kelpi-ai/meta-ads-skills turns the Meta Ads Growth OS into 16 runnable Claude skills: 12 skills across four pillars plus a Message and Research group that runs before any campaign exists. The skills are read-only by default, report honest numbers, and write nothing without approval, with account access through the Meta Ads MCP.

The suite covers the whole paid-social job: mining buyer language, tearing down competitor angles, writing copy, building campaigns, auditing mornings, pacing budget and reading performance. Start with daily-auditor if you already run ads, or brand-reader if you are starting from zero.

## Installation

Install everything with the skills CLI, or one skill by name:

```bash
npx skills add kelpi-ai/meta-ads-skills --all
npx skills add kelpi-ai/meta-ads-skills --skill daily-auditor
```

By hand, copy a skill folder into ~/.claude/skills/ (or .claude/skills/ for one project). Skills that touch an ad account read or write through the Meta Ads MCP, hosted at meta-ads.mcp.pipeboard.co, or Meta's official Ads MCP.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| media-buyer | 105 | Build the whole campaign as a paused draft: objective, one broad ad set, a $20/day test and one ad per angle, ready for review. |
| fatigue-detector | 104 | Diagnose whether an ad is actually fatigued with the two-condition rule, then recommend refresh or leave alone. |
| performance-analyst | 103 | Read the account without flattering it: real numbers by angle, platform ROAS caveats, and the decisions the data supports. |
| competitor-ad-teardown | 103 | Mine the Meta Ad Library for competitors' proven angles and turn them into angle opportunities for your own offer. |
| pixel-conversions | 101 | Verify the tracking tells the truth: which events fire, which double-fire or died, and whether Meta's numbers reconcile with the store. |
| angle-writer | 101 | Write 5-6 genuinely different ad angles for one offer, each with a different who, pain and promise. |
| daily-auditor | 100 | The read-only morning audit: last 7 days vs the prior 7, wasted budget, fading ads, starved tests, max 5 findings. |
| creative-director | 99 | Turn approved angles into finished, on-brand ad images and stage them in the ad account image library. |
| budget-pacer | 97 | Propose budget rules and schedules as drafts: spend caps, loser pauses, and winner scaling in 20% steps. |
| buyer-language-miner | 95 | Mine reviews, threads and support messages for the verbatim words buyers use, sorted into pains, triggers and objections. |
| audience-builder | 95 | Research targeting options honestly and tell you when broad beats interests and lookalikes. |
| copy-formulas | 94 | Write or fix ad copy with the classic formulas (PAS, AIDA, Before-After-Bridge and friends) matched to the placement. |
| brand-reader | 91 | Read a website into a working brand kit so ads can be written and designed without a creative brief. |
| pain-to-promise | 90 | Turn a mined buyer pain into a specific, algorithm-aimable promise, stress-tested with the one-second recognition test. |
| lead-gen-builder | 89 | Build Meta native lead forms with qualifying friction that filters bots and tire-kickers, drafted for review. |
| catalog-commerce | 89 | Set up product catalogs and product sets so ecom ads can pull live products as dynamic ads. |

No indexed listings fall below the threshold; all 16 appear above.

## Why This Matters for Hermes Agents

Paid social is easy to run badly: creative fatigue, misread dashboards, campaigns built with too much structure. These skills encode the discipline (read-only by default, honest numbers, angles over variations) as small task-scoped skills a Hermes agent picks per job. An agent gets the morning audit as a bounded routine with a max of five findings, not a wall of changes. The read-only default matters for builders who let agents touch spend: analysis and changes stay separate, and nothing writes without approval. Because the skills are plain Claude skill files plus a meta.json, they are agent-agnostic and inspectable.

## Usage

| You say | What happens |
|---|---|
| "Run the morning audit on my account" | Loads daily-auditor and compares the last 7 days with the prior 7, capping findings at five. |
| "Write 6 angles for my offer" | Loads angle-writer and returns genuinely different angles, each with its own who, pain and promise. |
| "Is this ad fatigued or am I impatient?" | Loads fatigue-detector and applies the two-condition rule before recommending refresh or leave alone. |
| "Tear down my competitor's ads" | Loads competitor-ad-teardown and mines the Meta Ad Library for proven angles. |
| "Build my campaign but don't launch" | Loads media-buyer and builds one broad ad set as a paused draft for review. |
| "Are my numbers real?" | Loads pixel-conversions and checks which events fire and whether Meta reconciles with the store. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/kelpi-ai/meta-ads-skills/main/skills/daily-auditor/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/kelpi-ai/meta-ads-skills/main/skills/media-buyer/SKILL.md | head -12
```

Both return the frontmatter and the read-only default. Skills that touch an ad account need the Meta Ads MCP connected.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| media-buyer | Pass | Pass | Warn |
| fatigue-detector | Pass | Warn | Pass |
| performance-analyst | Pass | Pass | Pass |
| competitor-ad-teardown | Pass | Pass | Warn |
| pixel-conversions | Pass | Warn | Pass |
| angle-writer | Pass | Pass | Warn |
| daily-auditor | Pass | Pass | Pass |
| creative-director | Pass | Pass | Pass |
| budget-pacer | Pass | Pass | Warn |
| buyer-language-miner | Pass | Pass | Warn |
| audience-builder | Pass | Warn | Warn |
| copy-formulas | Pass | Pass | Pass |
| brand-reader | Pass | Pass | Pass |
| pain-to-promise | Pass | Pass | Pass |
| lead-gen-builder | Pass | Warn | Pass |
| catalog-commerce | Pass | Warn | Pass |

The sample covers all 16 indexed listings, with 37 Pass, 11 Warn and 0 Fail across the three scanners. No skill carries a Fail verdict; the Warn cells spread across Socket and Snyk. Account-facing skills need the Meta Ads MCP, so grant read or write access only where the skill actually requires it.

## Limitations

- Snapshot data, verified 2026-12-28: 1,556 combined installs across 16 indexed listings; 6 GitHub stars; MIT; last pushed 2026-07-02. Counts drift over time.
- Account-facing skills need the Meta Ads MCP, and some need write access, so scope the connection to what each skill's mcp_access field asks for.
- The skills are doctrine plus prompts, not software; the paid Kelpi product runs the same system on a schedule for $99/mo.
- Five skills carried no frontmatter description in the repository snapshot (buyer-language-miner, copy-formulas, creative-director, fatigue-detector, pixel-conversions); their Use For cells come from the fetched SKILL.md files and README.

## Related

- [NotFair Plugin - Meta Ads Audit and Automation Skills](/hermes/skills/catalog/notfair-meta-ads-skills-setup)
- [Advertising Skills - Direct Response, Paid Ads Setup](/hermes/skills/catalog/realkimbarrett-advertising-skills-setup)
- [Creative Strategy Skills - Paid Social Ads Suite Setup](/hermes/skills/catalog/creative-strategy-skills-setup)
- [Claude Ads - Paid Media Skill Suite Setup](/hermes/skills/catalog/claude-ads-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with daily-auditor if you run ads today, or brand-reader if you are starting from zero.
- Keep every account-facing skill read-only until a job genuinely needs writes; the suite's default is analysis first.
- Approve angles and creatives before any campaign is built, and never judge an angle before enough spend.
- Read each skill's mcp_access field before connecting, so you grant exactly the access it needs.
- Browse examples at kelpi.ai/skills to see what each skill's output looks like.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
