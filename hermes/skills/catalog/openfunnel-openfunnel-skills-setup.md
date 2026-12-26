---
title: "OpenFunnel Skills - GTM Intelligence Agent Suite Setup"
description: "openfunnel/openfunnel-skills: 0.5K combined installs across 27 listings; GTM skills for account scoring, enrichment and buying-signal research."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/openfunnel-openfunnel-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "gtm", "sales intelligence", "lead gen"]
---

# OpenFunnel Skills - Setup Guide

**Source:** [openfunnel/openfunnel-skills](https://www.skills.sh/openfunnel/openfunnel-skills) via skills.sh - 0.5K combined installs across 27 indexed listings; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 7 stars, no LICENSE file, `main` branch, last pushed 2026-04-23, one skill per folder under `skills/` with `api.sh` and `signup.sh` helpers, 59 files.
**Category:** Go-to-market intelligence (account scoring, enrichment, buying-signal research)
**Quality Tier:** 🟠 Orange. 20 of 27 sampled skills, 3 scanners each: 35 Pass, 23 Warn, 2 Fail.

The openfunnel/openfunnel-skills repository packages OpenFunnel's event-intelligence engine as GTM agent skills. OpenFunnel turns daily market events (new hires, tech-stack changes, job posts) into pipeline: its skills find companies and people with active pain-points, score and tier accounts, and enrich accounts with contacts and emails. Inferred pain-points are leading indicators of buying behavior.

skills.sh indexes 27 listings, but the current tree carries only 12 indexed skill directories; several `find-*` and `spot-*` listings have no matching directory in the tree. The README footer says MIT, but the repository has no LICENSE file.

## Installation

Install all skills, preview the list, or pick specific skills:

```bash
npx skills add openfunnel/openfunnel-skills --all
npx skills add openfunnel/openfunnel-skills --list
npx skills add openfunnel/openfunnel-skills --skill spot-companies-hiring-to-solve-specific-problems --skill enrich-and-research
```

OpenFunnel follows the open SKILL.md standard, so it installs into Cursor, Claude Code, Codex and compatible agents. Before any API call, ensure `.env` has `OPENFUNNEL_API_KEY` and `OPENFUNNEL_USER_ID`; the `npm install openfunnel` package is also supported but `skills/` is the source of truth.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| enrich-and-research | 42 | Look up a company, enrich it with people and signals, and get a recommended attack strategy. |
| enrich-accounts-with-contacts-and-emails | 40 | Turn a list of accounts or domains into contacts with work email coverage. |
| account-scoring | 39 | Score accounts 0-100 with evidence-backed pain-point relevance. |
| score-and-tier | 38 | Score accounts, group them into tiers, and auto-rescore as new signals arrive. |
| enterprise-account-research | 37 | Find which team inside a large account has the pain, who leads it, and why now. |
| advanced-account-setup | 36 | Configure ICP profiles, blocklists and Salesforce, HubSpot and Slack integrations. |
| spot-companies-and-people-with-active-pain-points | 31 | Find companies and people with active pain-points (daily). |
| spot-companies-hiring-to-solve-specific-problems | 31 | Find companies hiring to solve specific problems (daily). |
| spot-companies-using-specific-tech-stack | 29 | Find companies using a specific tech stack (daily). |
| enrich-people-with-email-and-phone | 29 | Enrich OpenFunnel people with work email and phone numbers. |
| spot-people-changing-jobs | 26 | Spot ICP people changing jobs (daily). |
| live-view-alert-webhooks | 21 | Receive signed live-view alert webhooks and act on saved-view insights. |
| find-companies-having-simple-signals | 8 | Find companies with simple buying signals; no matching skill directory in the current tree. |
| find-people-having-simple-signals | 6 | Find people with simple buying signals; no matching skill directory in the current tree. |
| find-icp-companies-with-active-buying-windows-and-the-people-involved | 6 | Find ICP companies in active buying windows with the people involved; no matching skill directory in the current tree. |
| spot-people-posting-about-specific-things | 5 | Spot people posting about a specific topic; no matching skill directory in the current tree. |
| spot-people-engaging-with-competitors | 5 | Spot people engaging with competitors; no matching skill directory in the current tree. |
| spot-competitor-sales-activity | 5 | Spot competitor sales activity; no matching skill directory in the current tree. |
| spot-companies-posting-about-specific-things | 5 | Spot companies posting about a specific topic; no matching skill directory in the current tree. |

The remaining 8 indexed listings range from 1 to 2 installs.

## Why This Matters for Hermes Agents

Outbound GTM fails when the timing is wrong, and timing is exactly what most lead lists cannot see. OpenFunnel frames pain-points as temporal: a job post, a platform migration or a new hire is a leading indicator that a buying window is opening, and these skills let a Hermes agent surface those events instead of serving a static company list.

The scoring and tiering skills close the loop on prioritization: an agent can score accounts 0-100 on pain-point relevance, bucket them into tiers, and re-score as new signals arrive, so outreach effort follows evidence rather than recency. The enrichment skills then turn a domain list into named contacts with email coverage.

For builders, the CLAUDE.md operating rules are the transferable part: relevance over personalization, evidence over inference, and always a recommendation with a reason. An agent that knows the pain before it writes the message is the whole point of the suite.

## Usage

| You say | What happens |
|---|---|
| "Find companies with active pain-points today" | Loads spot-companies-and-people-with-active-pain-points and returns daily inferred pain-points. |
| "Score these accounts" | Loads account-scoring and scores 0-100 with evidence-backed relevance. |
| "Enrich this list of domains" | Loads enrich-accounts-with-contacts-and-emails and returns contacts with email coverage. |
| "Which team at this F500 needs us?" | Loads enterprise-account-research and identifies the team, its leader and why now. |
| "Notify me when a live view alert fires" | Loads live-view-alert-webhooks to verify signed webhook payloads and act on alerts. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/openfunnel/openfunnel-skills/main/skills/enrich-and-research/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/openfunnel/openfunnel-skills/main/skills/account-scoring/SKILL.md | head -8
```

After installing, check the skills directory and confirm `.env` has `OPENFUNNEL_API_KEY` and `OPENFUNNEL_USER_ID` before making any API call.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| enrich-and-research | Pass | Pass | Warn |
| enrich-accounts-with-contacts-and-emails | Warn | Warn | Pass |
| account-scoring | Pass | Pass | Warn |
| score-and-tier | Warn | Pass | Warn |
| enterprise-account-research | Pass | Pass | Warn |
| advanced-account-setup | Pass | Pass | Pass |
| spot-companies-and-people-with-active-pain-points | Pass | Pass | Pass |
| spot-companies-hiring-to-solve-specific-problems | Pass | Pass | Warn |
| spot-companies-using-specific-tech-stack | Pass | Warn | Warn |
| enrich-people-with-email-and-phone | Pass | Pass | Pass |
| spot-people-changing-jobs | Pass | Warn | Warn |
| live-view-alert-webhooks | Pass | Pass | Warn |
| find-companies-having-simple-signals | Pass | Pass | Warn |
| find-people-having-simple-signals | Pass | Pass | Warn |
| find-icp-companies-with-active-buying-windows-and-the-people-involved | Pass | Pass | Fail |
| spot-people-posting-about-specific-things | Pass | Warn | Warn |
| spot-people-engaging-with-competitors | Pass | Warn | Warn |
| spot-competitor-sales-activity | Pass | Warn | Fail |
| spot-companies-posting-about-specific-things | Pass | Warn | Warn |
| find-people | Pass | Pass | Warn |

The sample covers 20 of 27 indexed listings, with 35 Pass, 23 Warn and 2 Fail across the three scanners. The two Fail cells land in find-icp-companies-with-active-buying-windows-and-the-people-involved and spot-competitor-sales-activity (both Snyk). The other 7 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-25: 452 combined installs across 27 indexed listings; 7 GitHub stars; no LICENSE file; last pushed 2026-04-23. Counts drift over time.
- The README footer states MIT, but the repository has no LICENSE file; treat licensing as unresolved until one is added.
- The install index outruns the tree: 15 of the 27 indexed listings have no matching skill directory in the current tree.
- Only 20 of the 27 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- Every API call needs `OPENFUNNEL_API_KEY` and `OPENFUNNEL_USER_ID` in `.env`, so the skills cannot run against OpenFunnel without account setup.

## Related

- [Crustdata Skills - B2B Data Agent Suite Setup](/hermes/skills/catalog/crustdata-skills-setup)
- [GTM System - Outbound Sales Workflow Setup](/hermes/skills/catalog/lagrowthmachine-gtm-system-setup)
- [Swan GTM Skills - Go-to-Market Suite Setup](/hermes/skills/catalog/swan-gtm-skills-setup)
- [Apify Growth Skills - Lead Gen and Brand Monitoring](/hermes/skills/catalog/apify-growth-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install with `--all`, then preview with `--list` to see every discoverable skill before picking a subset.
- Ask for the recommended attack strategy, not just data: `enrich-and-research` returns an attack plan with the enrichment.
- Know the pain before the message: the engine's relevance-over-personalization rule means evidence first, then outreach.
- Keep `skills/` as the source of truth and do not rely on `node_modules/openfunnel` being present.
- Add `.env` to `.gitignore` after writing `OPENFUNNEL_API_KEY` and `OPENFUNNEL_USER_ID`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
