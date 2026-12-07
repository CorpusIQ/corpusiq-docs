---
title: "Branded Dropshipping Skills - Ecommerce Operator Setup"
description: "branded-dropshipping/skills: 7,255 installs across 15 listings; product research, store teardowns, ad creative, customer research, sourcing and AOV."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/branded-dropshipping-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-06"
tags: ["hermes skill", "agent skill", "skill setup", "dropshipping", "ecommerce", "meta ads"]
---

# Branded Dropshipping Skills - Setup Guide

**Source:** [branded-dropshipping/skills](https://www.skills.sh/branded-dropshipping/skills) via skills.sh - 7.3K combined installs across 15 indexed listings; first seen 2026-12-06 (evening sweep).

**GitHub:** [branded-dropshipping/skills](https://github.com/branded-dropshipping/skills), 75 stars, NOASSERTION license (terms not asserted, so confirm the repository LICENSE before commercial use), branch main, last pushed 2026-11-22, not archived. Fifteen SKILL.md files, one per skill under skills/, each with its own LICENSE and a references/ directory.

**Category:** Ecommerce and Dropshipping Skills - product research, store reverse engineering, ad creative, customer research, sourcing, AOV and payment operations.

**Quality Tier:** 🟠 Orange - the trust and Socket scanners pass every sampled skill, but seven Snyk rows carry Fail (winning-product-research, sourcing-and-fulfillment, increase-average-order-value, checkout-debug, clone-any-store, chargeback-fighter and payment-network); the license field is NOASSERTION, so confirm the repository LICENSE before use.

This is a dropshipping operator skill set: fifteen skills that turn an agent into an ecommerce operator, from finding a product and tearing down a competitor store to producing ad creative, running sourcing and fulfillment, and defending chargebacks. The publisher groups them into research, store and offer building, creative and Meta scaling, and post-sale operations. With 75 stars and a push on 2026-11-22, the repository is small but active.

The skills follow the store lifecycle. winning-product-research and reverse-engineer-any-store cover finding the product and the angle; clone-any-store, increase-average-order-value and checkout-debug build the store and the offer; ai-ad-factory, ai-ugc-factory, viral-hook-formats and ad-campaign-scaling make creative and scale Meta; and sourcing-and-fulfillment, support-automation, chargeback-fighter and payment-network handle fulfillment and money movement.

## Installation

```bash
# Install all 15 skills globally for the agent
npx skills add branded-dropshipping/skills

# Or add one skill at a time
npx skills add branded-dropshipping/skills --skill winning-product-research -g
```

The README install block uses the global `npx skills` command; each skill page documents the per-skill `--skill <name> -g` form.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| winning-product-research | 531 | Discover and shortlist physical products with Foreplay ad search, then check buyer desire, SKU and supply feasibility. |
| reverse-engineer-any-store | 512 | Follow a competitor's ads through the advertorial, product page and cart into a teardown and adaptation notes. |
| viral-hook-formats | 504 | Write, adapt and repair short-form video openings for Reels, TikToks, Shorts and product ads. |
| reddit-customer-research | 504 | Mine Reddit discussions for customer switches, objections and alternatives, turned into traceable insights. |
| sourcing-and-fulfillment | 491 | Find suppliers, draft RFQs, compare quotes and samples, and run order-to-parcel fulfillment and tracking. |
| ai-ad-factory | 490 | Produce complete static and video ad creatives from product evidence, copy, imagery, shot plans and a CTA. |
| increase-average-order-value | 486 | Design and price bundles, upsells, downsells, cross-sells and replenishment offers for higher AOV. |
| ai-ugc-factory | 482 | Direct and revise creator-style UGC video scripts and edits for human, synthetic or hybrid presenters. |
| ad-campaign-scaling | 478 | Diagnose and scale Meta ad campaigns with reports, creative tests and budget, bid and status proposals. |
| abandoned-cart-recovery | 467 | Write and repair abandoned-cart and checkout recovery email or SMS flows in an existing commerce stack. |
| support-automation | 466 | Draft and improve support replies, macros and ticket routing for WISMO, returns and refunds. |
| checkout-debug | 465 | Debug and repair checkout failures in cart state, payment forms, variants and return flows. |
| clone-any-store | 461 | Reconstruct a reference store as an editable Whop Site with design tokens, components and catalog binding. |
| chargeback-fighter | 461 | Prepare truthful chargeback and dispute responses with reason-specific evidence files and timelines. |
| payment-network | 457 | Choose or connect a payment network and troubleshoot Stripe, Shopify Payments, PayPal or Whop setups. |

## Why This Matters for Hermes Agents

A dropshipping operator makes decisions every day that an agent can automate when the workflow is encoded: which product to test, what a competitor's offer actually charges, how to film a hook, and where the next dollar of ad spend should go. This suite turns those into repeatable procedures rather than open-ended prompts. The research skills tie a product lead to a demonstrable SKU and a landed margin instead of a viral screenshot. The creative skills separate the selling argument from the footage, so the agent checks claims against product evidence before writing copy. The operations skills keep the agent honest about money: chargeback-fighter builds representments from the merchant's own records, and checkout-debug refuses to call low conversion a checkout defect. Seven of the fifteen skills carry a Snyk Fail cell, so review the security pages before production use.

## Usage

| You say | What happens |
|---|---|
| "Research winning products for my store" | winning-product-research searches Foreplay and checks desire, SKU and supply. |
| "Tear down this competitor's store" | reverse-engineer-any-store follows the ad to the offer and produces a teardown. |
| "Write hooks for this product video" | viral-hook-formats drafts openings and carries the payoff into the body. |
| "Build the ad from this footage" | ai-ugc-factory and ai-ad-factory assemble the creative from product evidence. |
| "My spend is up but orders are flat" | ad-campaign-scaling compares spend with contribution, then checkout-debug traces the buyer route. |
| "Fight this chargeback" | chargeback-fighter assembles a reason-specific evidence file from merchant records. |
| "Set up payments" | payment-network connects or troubleshoots the processor with fee and reserve comparisons. |

## Verification

```bash
# Confirm the skills are installed
ls ~/.claude/skills/ | grep -E 'winning-product-research|payment-network'
# Read the winning-product-research contract before use
curl -s https://raw.githubusercontent.com/branded-dropshipping/skills/main/skills/winning-product-research/SKILL.md | head -n 20
```

## Security

skills.sh verdicts for sampled skills (verified Dec 6, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| winning-product-research | Pass | Pass | Fail |
| reverse-engineer-any-store | Pass | Pass | Warn |
| viral-hook-formats | Pass | Pass | Warn |
| reddit-customer-research | Pass | Pass | Warn |
| sourcing-and-fulfillment | Pass | Pass | Fail |
| ai-ad-factory | Pass | Pass | Warn |
| increase-average-order-value | Pass | Pass | Fail |
| ai-ugc-factory | Pass | Pass | Warn |
| ad-campaign-scaling | Pass | Pass | Warn |
| abandoned-cart-recovery | Pass | Pass | Pass |
| support-automation | Pass | Pass | Warn |
| checkout-debug | Pass | Pass | Fail |
| clone-any-store | Pass | Pass | Fail |
| chargeback-fighter | Pass | Pass | Fail |
| payment-network | Pass | Pass | Fail |

Of the 45 sampled cells, 31 are Pass, 7 are Warn, and 7 are Fail (all seven Fail cells sit in the Snyk column).

## Limitations

- Snapshot data, verified 2026-12-06: 7,255 combined installs across 15 indexed listings; 75 GitHub stars; NOASSERTION license; last pushed 2026-11-22. Counts drift over time.
- The license field is NOASSERTION, so confirm the actual terms in the repository LICENSE before commercial deployment.
- Seven sampled skills carry a Snyk Fail cell and seven carry a Warn; the Fail set is winning-product-research, sourcing-and-fulfillment, increase-average-order-value, checkout-debug, clone-any-store, chargeback-fighter and payment-network.
- Live store operations and money movements run through the merchant's own tools and authority; several skills assume a supported interface and explicit authorization before changing anything.
- The full workflows depend on external accounts the skills do not provide: a Foreplay account for discovery, Meta access for campaign work, and a Whop connection for store and payment tasks.

## Related

- [Scavio Skills - E-Commerce Data API Skills Setup](/hermes/skills/catalog/scavio-skills-setup)
- [WooCommerce Skills - Store Operations via REST API Setup](/hermes/skills/catalog/woocommerce-skill-setup)
- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time against the workflow you actually need; the fifteen skills span the whole store lifecycle, and loading all of them at once is rarely necessary.
- Run winning-product-research before spending on creative; a demonstrable SKU and landed margin beats a viral screenshot.
- Keep the merchant's own tools as the system of record; the skills draft, compare and specify, but sends and money movements stay under your authorization.
- Re-check the security pages for the seven Fail-carrying skills before production use; the Fail cells are all in the Snyk column.
- Use checkout-debug before raising spend when orders stall; low conversion alone is not a checkout defect.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
