---
title: "PPC AI Skills - Google Ads Agent Toolkit Setup"
description: "fourteenwm/ppc-ai-skills: 0.9K combined installs across 42 listings; Google Ads PPC skills for GAQL queries, mutation safety, diagnostics and ad copy."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/fourteenwm-ppc-ai-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "google ads", "ppc", "ad copy", "search query"]
---

# PPC AI Skills - Setup Guide

**Source:** [fourteenwm/ppc-ai-skills](https://www.skills.sh/fourteenwm/ppc-ai-skills) via skills.sh - 0.9K combined installs across 42 indexed listings; first seen Dec 29, 2026 (morning sweep)
**GitHub:** 82 stars, MIT license, `main` branch, last pushed 2026-08-25, one folder per skill at the repo root (`<skill>/SKILL.md` with a README, rules and scripts), 309 files.
**Category:** Google Ads PPC operations (GAQL queries, mutation safety, diagnostics, ad copy, budgets and search-query management)
**Quality Tier:** 🟠 Orange. 20 of 42 sampled skills, 3 scanners each: 49 Pass, 10 Warn, 1 Fail.

fourteenwm/ppc-ai-skills is a free, open-source set of AI skills for Google Ads practitioners, built by Kurt Henninger for Claude Code but usable with any AI harness. Each skill is a structured set of rules, frameworks or workflows; some ship executable Python scripts, others are pure knowledge that works with any AI setup.

The suite is engineered around guardrails: mutation-safety forces a two-step dry-run-then-approve gate before any live change, and ad-copy-verification-standard blocks hallucinated copy by requiring every claim to be sourced from the business website. The author runs 85-plus skills in production and publishes these 42 as the portable layer.

## Installation

The GitHub README documents a curl loop that fetches each skill's SKILL.md, and a clone-and-copy approach for tool-backed skills whose `scripts/` folder the curl one-liner misses:

```bash
git clone https://github.com/fourteenwm/ppc-ai-skills.git
mkdir -p .claude/skills
cp -r ppc-ai-skills/mutation-safety .claude/skills/
```

`npx skills add fourteenwm/ppc-ai-skills` is the skills.sh listing command; the GitHub README carries none. Prefer clone-and-copy over curl for skills with a `scripts/` folder.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| gaql-query-patterns | 118 | Reusable GAQL query templates for the Google Ads API. |
| sqr-classifier | 117 | Classifying search terms by intent: high-intent, low-intent, informational or off-brand. |
| impression-share-diagnostics | 116 | Interpreting Search IS, Budget Lost IS and Rank Lost IS to diagnose underspend or auction issues. |
| mutation-safety | 17 | Two-step dry-run-then-approve gate for all Google Ads mutations and destructive Sheets writes. |
| neg-conflict-finder | 15 | Finding negative keyword conflicts across an MCC at every level. |
| ga4-campaign-cross-reference | 15 | Cross-referencing GA4 behavioral data with Google Ads campaign settings. |
| conversion-tracking-health | 15 | Auditing conversion tracking across portfolios for stale or unfired conversions. |
| ad-copy-verification-standard | 15 | Forcing every ad copy claim to be sourced from the business website. |
| underspending-investigation | 14 | Six-framework root-cause diagnosis for accounts pacing under tolerance. |
| non-serving-keyword-scanner | 14 | Finding enabled keywords with zero impressions over 180 days and writing review verdicts. |
| lead-quality-pattern-analysis | 14 | Five red-flag frameworks for bot traffic, form spam and low-intent leads. |
| investigation-methodology | 14 | Hypothesis-driven framework for diagnosing Google Ads performance issues. |
| ga4-cross-analysis | 14 | Collecting and structuring GA4 plus Google Ads data for cross-platform analysis. |
| competitor-analysis-v2 | 14 | Competitive intelligence with a 22-attribute ad copy framework and automated screenshots. |
| budget-recommendation-calculator | 14 | Conservative budget recommendations with 5-10% increase caps and performance safeguards. |
| budget-guardian | 14 | MCC budget overrun monitoring with Slack alerts, alert-only and never pausing campaigns. |

The remaining 26 indexed listings range from 11 to 13 installs.

## Why This Matters for Hermes Agents

Paid-search work is exactly the kind of task where a fast agent can do real financial damage. This suite bakes the guardrails in: every mutation passes a two-step approve gate, every ad claim must trace to the business website, and every recommendation carries a conservative increase cap. For a Hermes agent pointed at Google Ads, that is the difference between a suggestion and a safe action.

The knowledge-heavy skills carry method rather than data, which makes them portable: the author points them at his own credentials and account lists in production, so a builder can point the same frameworks at their own MCC. Query patterns, diagnostic frameworks and safety protocols transfer across accounts unchanged.

For anyone managing multiple accounts, the triage skills (portfolio-health-prioritization, budget-guardian, account-diagnostic) answer the daily question of where to look first, with read-only reporting where a wrong move is costly.

## Usage

| You say | What happens |
|---|---|
| "Set up spend alerts for my MCC" | Loads budget-guardian to alert at budget thresholds without pausing campaigns. |
| "Add negative keywords to this account" | Loads mutation-safety first, then applies the two-step approve gate. |
| "Write ad copy for this client" | Loads ad-copy-verification-standard and sources every claim from the site. |
| "Why is this account underspending?" | Loads underspending-investigation for a six-framework diagnosis. |
| "Find dead keywords" | Loads non-serving-keyword-scanner and writes Pause/Keep/Investigate verdicts. |
| "Analyze my competitors" | Loads competitor-analysis-v2 for a structured competitive report. |
| "Query my campaigns" | Loads gaql-query-patterns for ready GAQL templates. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/fourteenwm/ppc-ai-skills/main/mutation-safety/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/fourteenwm/ppc-ai-skills/main/gaql-query-patterns/SKILL.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| gaql-query-patterns | Pass | Pass | Pass |
| sqr-classifier | Pass | Pass | Pass |
| impression-share-diagnostics | Pass | Pass | Pass |
| mutation-safety | Pass | Pass | Pass |
| neg-conflict-finder | Pass | Pass | Pass |
| ga4-campaign-cross-reference | Pass | Pass | Warn |
| conversion-tracking-health | Pass | Pass | Warn |
| ad-copy-verification-standard | Pass | Pass | Warn |
| underspending-investigation | Pass | Pass | Pass |
| non-serving-keyword-scanner | Pass | Pass | Warn |
| lead-quality-pattern-analysis | Pass | Pass | Warn |
| investigation-methodology | Pass | Pass | Pass |
| ga4-cross-analysis | Pass | Pass | Pass |
| competitor-analysis-v2 | Pass | Pass | Warn |
| budget-recommendation-calculator | Pass | Pass | Pass |
| budget-guardian | Pass | Pass | Warn |
| pmax-builder | Pass | Pass | Warn |
| google-ads-query | Pass | Pass | Pass |
| google-ads-api-setup | Pass | Warn | Fail |
| geo-conflict-analyzer | Pass | Pass | Warn |

The 20-listing sample returns 49 Pass, 10 Warn and 1 Fail. The single Fail is a Snyk finding on google-ads-api-setup, which also carries the one Socket Warn; the remaining Warn cells are all Snyk. The other 22 indexed listings were not sampled, and the author flags mutation skills as use-at-your-own-risk, so test any mutation script against a sandbox first.

## Limitations

- Snapshot data, verified 2026-12-29: 862 combined installs across 42 indexed listings; 82 GitHub stars; MIT; last pushed 2026-08-25. Counts drift over time.
- Only 20 of the 42 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- Several skills mutate live Google Ads accounts; the author advises testing against a sandbox and assumes no liability for ad spend impact.
- Tool-backed skills ship a `scripts/` folder that the README's curl one-liner does not fetch; clone and copy instead.
- The most-installed skill (gaql-query-patterns at 118) is still small in absolute terms, so treat the install counts as niche-community scale.

## Related

- [Google Ads Skills - Paid Search Playbooks for Agents](/hermes/skills/catalog/google-ads-skills-setup)
- [Ads Skills - Meta, Google and Multi-Platform Ad Ops Setup](/hermes/skills/catalog/adkit-ads-skills-setup)
- [Advertising Skills - Direct Response, Paid Ads Setup](/hermes/skills/catalog/realkimbarrett-advertising-skills-setup)
- [Kelpi Meta Ads Skills - Setup Guide](/hermes/skills/catalog/kelpi-ai-meta-ads-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install mutation-safety before anything else; it gates every live change behind an approval.
- Clone instead of curl for tool-backed skills so the `scripts/` folder comes along.
- Read the risk note first: mutation skills change live accounts, so test against a sandbox.
- Pair ad-copy-verification-standard with any copy task to stop hallucinated claims.
- Start with the GitHub README's five-skill shortlist (mutation-safety, ad-copy-verification-standard, investigation-methodology, non-serving-keyword-scanner, portfolio-health-prioritization).

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
