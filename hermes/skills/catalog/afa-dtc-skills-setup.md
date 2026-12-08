---
title: "AFA DTC Skills - Ecommerce Operator Setup"
description: "afadtc/afa-dtc-skills - 2.4K combined installs: 31 DTC ecommerce skills for store diagnostics, branding, paid ads, CRO, retention, and scaling."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/afa-dtc-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-07"
tags: ["hermes skill", "agent skill", "skill setup", "dtc", "ecommerce", "growth"]
---

# AFA DTC Skills - Setup Guide

**Source:** [afadtc/afa-dtc-skills](https://www.skills.sh/afadtc/afa-dtc-skills) via skills.sh - 2.4K combined installs across 31 indexed listings; first seen December 7, 2026 (Dec 7 evening sweep)

**GitHub:** [afadtc/afa-dtc-skills](https://github.com/afadtc/afa-dtc-skills), 201 stars, GitHub reports NOASSERTION (the README states CC BY-NC 4.0), branch main, last pushed 2026-10-08, not archived. 31 skill directories sit under skills/afa*/SKILL.md, with a shared protocol kernel in skills/afa/_system/ and a .claude-plugin/marketplace.json manifest.

**Category:** DTC Ecommerce Growth - store diagnostics, branding, paid advertising, conversion, retention, and scaling.

**Quality Tier:** 🟡 Yellow. 9 Pass, 0 Warn, 0 Fail across 3 sampled skills; all three pass Gen Agent Trust Hub, Socket, and Snyk, but the GitHub license field is NOASSERTION (the README states CC BY-NC 4.0).

afadtc/afa-dtc-skills is a 31-skill DTC ecommerce suite from the AFA author that distills a decade of independent-store operation into a full-funnel growth system: diagnostics, product selection, branding, paid advertising across Meta, Google, and TikTok, conversion, retention, operations, and scaling. The modules are organized as a three-layer router: one Hub (afa), five Supervisors, and 25 Worker-level modules, with 12 preset workflows that chain modules end to end.

Each module carries its own protocol kernel so any single skill works standalone, and the suite ships 11 dependency-free Python scripts for unit economics, A/B sample size, promo breakeven, VAMP dispute-rate checks, and landed-cost modeling. The README and skill documentation are written in Chinese, and every module installs together or individually.

## Installation

The README documents four install paths. The Claude plugin marketplace is the recommended route:

1. In Claude, open Customize, then Plugins, then Add, then Add marketplace, then Add from a repository, and enter `afadtc/afa-dtc-skills`.
2. Find the `afa` plugin in the marketplace and click Add.

Claude Code command line:

```
claude plugin marketplace add afadtc/afa-dtc-skills
claude plugin install afa@afa-dtc-skills
```

npx one-line install for Codex, Cursor, Cline, OpenCode, Gemini CLI, and other Agent Skills tools:

```bash
npx skills add afadtc/afa-dtc-skills
```

Add `-a codex` to target a specific tool. To install manually, download `AFA_DTC_v2.7.7.zip` from Releases (not the Source code zip), extract it, and copy the 31 `afa-*` folders into the agent's skills directory so that each module is one level deep (for example `skills/afa-fb/SKILL.md`).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| afa | 82 | entry Hub: routes any DTC question to the right module and orchestrates the 12 preset workflows |
| afa-ops | 81 | operations and supply chain: six-layer COGS with tariffs, 3PL evaluation, inventory ABC-XYZ, fulfillment |
| afa-email | 81 | email marketing: five core flows, copywriting formulas, deliverability, Gmail and Yahoo sender compliance |
| afa-seo | 80 | SEO and organic search: topic clusters, technical SEO, keyword expansion, PDP and collection page optimization |
| afa-scale | 80 | Supervisor for operations and expansion; routes to ops, expand, and payments |
| afa-organic | 80 | Supervisor for organic growth; routes to seo, social, influencer, pr, and geo |
| afa-influencer | 80 | influencer and affiliate marketing: vetting, 4P compensation, affiliate program buildout, FTC disclosure |
| afa-gg | 80 | Google Ads: PMax and standard shopping, AI Max for Search, feed labels, Merchant Center suspension SOP |
| afa-foundation | 80 | Supervisor for brand and product foundations; routes to explore, compete, brand, product, and launch |
| afa-dashboard | 80 | data dashboard: three-layer board, north-star metric compass, anomaly detection, metrics_snapshot.py |
| afa-convert | 80 | conversion rate optimization: 12-module audit, landing page and PDP playbooks, A/B sample-size script |
| afa-brand | 80 | brand positioning and identity: positioning canvas, 12 archetypes, voice spectrum, visual identity system |
| afa-tt | 79 | TikTok ads: 15 hook formulas, TikTok Shop and GMV Max, Spark Ads, four-stage scaling |
| afa-social | 79 | social content and UGC: content pillars, high-conversion archetypes, UGC management, organic-to-paid pipeline |
| afa-sms | 79 | messaging marketing (SMS, WhatsApp, RCS): flow waterfall, 10DLC and TCPA compliance, channel suppression |
| afa-product | 79 | product strategy: opportunity solution tree, premium tiering, COGS and pricing, sourcing and supply chain |
| afa-monetize | 79 | Supervisor for monetization and retention; routes to convert, cx, retain, aov, email, and sms |
| afa-launch | 79 | product launch and cold start: four-stage plan, PMF scoring, budget calculator, 48-hour testing-store path |
| afa-geo | 79 | AI search visibility and agentic commerce: AI visibility audit, ACP and UCP decision tree, llms.txt, Instant Checkout |
| afa-fb | 79 | Meta ads: signal-integrated account structure, ASC launch and scaling, CAPI tracking, day-zero testing |
| afa-explore | 79 | customer insight and market exploration: VOC mining, market sizing, trend monitoring, winning-product validation |
| afa-diagnose | 79 | full-funnel diagnosis and attribution: three-stage diagnosis, eight dimensions, ICE and RICE priority engine |
| afa-cx | 79 | customer experience and service: journey mapping, ticket deflection scoring, self-service, return engineering |
| afa-aov | 79 | average order value and profit: bundle models, upsell and cross-sell, promo breakeven script, offer engineering |
| afa-retain | 78 | retention and LTV: RFM plus JTBD segments, churn risk scoring, loyalty and win-back programs, cohorts |
| afa-pr | 78 | PR and reputation: CPR cold pitching, UGC and PR flywheel, crisis monitoring and response, media kits |
| afa-paid | 78 | Supervisor for paid acquisition; routes to creative, fb, gg, and tt |
| afa-expand | 78 | channel expansion: MEURO channel assessment, HHI concentration, marketplace entry, international compliance |
| afa-creative | 78 | creative production and testing: ad test matrix, prompt constraints, UGC scripts, dropshipping ad playbook |
| afa-compete | 78 | competitive intelligence: landscape mapping, ad reverse engineering, price monitoring, benchmarking |

The remaining 1 indexed listing is afa-payments (13 installs), payment risk control with VAMP dispute-rate checks, chargeback evidence, and Stripe and PayPal freeze SOPs.

## Why This Matters for Hermes Agents

DTC ecommerce is a domain where a naive agent gives generic advice that wastes ad spend: a broken funnel is not the same as a bad creative, and a retention problem is not the same as an acquisition problem. This suite encodes that judgment into 31 discrete skills with a router that picks the right module from the user's phrasing, so an agent can diagnose a ROAS drop, plan a launch, or audit a landing page without guessing. The 12 preset workflows chain modules the way an operator would, from zero-to-one store launch through Black Friday prep to a testing-store fast product loop. The 11 dependency-free Python scripts make the advice numeric: unit economics with tariffs, A/B sample sizes, promo breakeven, and VAMP dispute-rate warnings are computed rather than asserted. The protocol kernel and four CI gates (dead-link scan, kernel sync check, routing evals, release re-check) show what a self-verifying skill suite looks like. The main adoption cost is language: the documentation is Chinese, so English-first agents should budget for translation.

## Usage

| You say | What happens |
|---|---|
| "I want to build an independent store and have nothing yet" | Runs the zero-to-one workflow: explore, then compete, then brand, then product, then launch |
| "I want to do dropshipping and open a test store to test products fast" | Starts the testing-store fast product loop: winning-product validation, 48-hour launch, day-zero testing |
| "My ROAS dropped from 3 to 1.8" | afa-diagnose runs a full-funnel diagnosis, isolates the leak, and returns prioritized fixes |
| "How do I prepare for Black Friday" | Runs promotion prep: product strategy, ads, landing pages, and email/SMS in parallel |
| "Calculate the real profit of this SKU" | Runs the unit economics script and breaks cost down layer by layer, tariffs included |
| "Stripe froze my payout" | Uses afa-payments: freeze response SOP, chargeback evidence, and a cash-flow plan |
| "How do I get recommended when someone searches my category in ChatGPT" | Runs an AI search visibility audit and evaluates Agentic Commerce (ACP and UCP) integration |

## Verification

```bash
# Confirm the skills directory and read a skill contract before installing
curl -sL https://raw.githubusercontent.com/afadtc/afa-dtc-skills/main/skills/afa/SKILL.md | head -20
curl -sL https://raw.githubusercontent.com/afadtc/afa-dtc-skills/main/skills/afa-ops/SKILL.md | head -20
```

Both URLs return 200.

## Security

skills.sh verdicts for sampled skills (verified December 7, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| afa | Pass | Pass | Pass |
| afa-ops | Pass | Pass | Pass |
| afa-email | Pass | Pass | Pass |

All 3 sampled skills pass all three scanners; only 3 of 31 indexed listings carry a sampled verdict.

## Limitations

- Snapshot data, verified December 7, 2026: 2,393 combined installs across 31 indexed listings; 201 GitHub stars; GitHub reports NOASSERTION while the README states CC BY-NC 4.0; last pushed 2026-10-08. Counts drift over time.
- The README and skill documentation are written in Chinese; English-first agents should expect translation friction.
- Only 3 of 31 indexed listings carry a skills.sh security verdict; the other 28 are unscanned.
- The GitHub API reports NOASSERTION for the license although the repository ships a LICENSE file and the README states CC BY-NC 4.0; commercial use requires separate authorization from the author, so treat it as source-available rather than a standard permissive license.
- The knowledge base is large (277 methodology files across the modules); loading the full suite into a context-heavy session is expensive, so install only the modules a given workflow needs.

## Related

[Branded Dropshipping Skills - Ecommerce Operator Setup](/hermes/skills/catalog/branded-dropshipping-skills-setup) | [Shopify Development - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/shopify-development-setup) | [WooCommerce Skills - Store Operations via REST API Setup](/hermes/skills/catalog/woocommerce-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the whole suite so cross-module references resolve; a partial install keeps each module's own kernel but drops inter-module routing.
- Start with the `afa` Hub for any open-ended request; it routes instead of asking the user to pick a module.
- For a dropshipping test store, use the testing-store workflow (workflow 12), not the brand-first path, so you validate products before branding.
- Let the scripts do the math: unit_economics.py, promo_breakeven.py, and ab_sample_size.py are dependency-free and safer than hand calculations.
- Re-check the CC BY-NC 4.0 commercial-use clause before redistributing any module or using it in a commercial product.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
