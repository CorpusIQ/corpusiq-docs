---
title: "Shopify Admin Skills - Store Operations and Routines Setup"
description: "40rty-ai/shopify-admin-skills: 1.0K combined installs across 96 listings; Shopify admin skills and routines for store operations."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/40rty-ai-shopify-admin-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "shopify", "ecommerce", "store operations"]
---

# Shopify Admin Skills - Setup Guide

**Source:** [40rty-ai/shopify-admin-skills](https://www.skills.sh/40rty-ai/shopify-admin-skills) via skills.sh - 1.0K combined installs across 96 indexed listings; first seen Dec 15, 2026 (evening sweep)
**GitHub:** 210 stars, MIT license, main branch, last pushed 2026-12-13, skill directories under skills/<category>/<name>/SKILL.md with a root SKILL.md router and a routines/ folder of scheduled tasks.
**Category:** Shopify store operations / ecommerce admin skills
**Quality Tier:** 🟡 Yellow. 20 of 20 sampled skills, 3 scanners each: 55 Pass, 5 Warn, 0 Fail.

40rty-ai/shopify-admin-skills is a community-maintained suite of AI agent skills and scheduled routines for operating a Shopify store. The README describes 116 skills across 11 categories plus 21 always-on routines that monitor inventory, fraud, fulfillment, finance, customer health, and AI-agent readiness on a schedule.

Each skill is a SKILL.md file teaching the agent a complete workflow against the Shopify Admin GraphQL API: query the store, preview mutations with dry_run: true, execute on confirmation, and report exactly what changed. Routines combine skills into autonomous workflows that fire on a cron schedule through Claude Code's infrastructure, reporting back via Slack or file output.

## Installation

The README documents npx skills add for any agent (Cursor, Cline, Copilot, Gemini CLI, Codex), plus a Claude Code plugin marketplace install:

```bash
npx skills add 40RTY-ai/shopify-admin-skills
```

Claude Code via the plugin marketplace:

```text
/plugin marketplace add 40RTY-ai/shopify-admin-skills
/plugin install shopify-admin-skills@shopify-admin-skills
```

Routines install separately through a smart installer (routines/INSTALL.md) that profiles the store, asks 3 questions, and installs only the routines that fit.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| shopify-admin-skills | 339 | Master skill collection for Shopify store operators: access to all merchandising, marketing, support, and operations sub-skills. |
| shopify-store-skills | 16 | Indexed listing with no counterpart in the current skills/ tree. |
| shopify-admin-url-redirect-audit | 9 | Read-only: list all URL redirects, flag redirect chains (A to B to C) and duplicate targets. |
| shopify-admin-seo-metadata-audit | 9 | Read-only: scan products, collections, and pages for missing SEO titles or meta descriptions. |
| shopify-admin-product-image-audit | 9 | Read-only: flag products and variants with missing images or fewer than a minimum number of images. |
| shopify-admin-page-content-audit | 9 | Read-only: list all pages and blog posts, flag empty or short content and missing SEO fields. |
| shopify-admin-publication-channel-audit | 9 | Read-only: show which products are published to which sales channels and flag unpublished active products. |
| shopify-admin-product-data-completeness-score | 9 | Read-only: score each product on data completeness across description, images, SEO, weight, barcode, cost, and metafields. |
| shopify-admin-duplicate-sku-barcode-detector | 9 | Read-only: find duplicate SKUs or barcodes across all product variants. |
| shopify-admin-multi-location-inventory-audit | 9 | Audit inventory levels across all active locations, flagging variants where Available quantity is negative or Committed exceeds On Hand, a signal of inventory sync drift. |

The remaining 86 indexed listings range from 3 to 8 installs.

## Why This Matters for Hermes Agents

Shopify store operations are a long tail of small, repeatable workflows: redirect audits, SKU deduplication, refund analysis, order-risk review, inventory reconciliation. Each one is simple enough to get right by hand and tedious enough to re-derive every time. This suite names each workflow as a skill, so a Hermes agent invokes a known sequence against the Admin GraphQL API instead of improvising queries.

The dry_run: true preview pattern is the important safety property: mutations are previewed before execution and confirmed explicitly, which is what keeps an agent from silently bulk-editing a live store. The same discipline is baked into the routines, which package the most valuable recurring checks into scheduled, autonomous jobs.

For builders, the layout is a useful pattern: a root SKILL.md acts as a router, category sub-skills live under skills/<category>/<name>/, and routines live in a separate folder with their own installer. It is a clean example of a large skill suite that stays navigable as it grows past 100 entries.

## Usage

| You say | What happens |
|---|---|
| "Audit my store for missing SEO metadata" | shopify-admin-seo-metadata-audit scans products, collections, and pages for missing SEO titles or meta descriptions. |
| "Flag products with missing images" | shopify-admin-product-image-audit flags products and variants with missing images or fewer than a minimum number of images. |
| "Find duplicate SKUs or barcodes" | shopify-admin-duplicate-sku-barcode-detector finds duplicates across all product variants. |
| "Check inventory across all locations" | shopify-admin-multi-location-inventory-audit flags variants where Available is negative or Committed exceeds On Hand. |
| "Clean up stale draft orders" | shopify-admin-draft-order-cleanup finds draft orders older than N days and optionally deletes them. |
| "Issue a gift card to a customer" | shopify-admin-gift-card-issuance issues store credit as a goodwill gesture, post-return incentive, or loyalty reward. |
| "Set up scheduled store monitoring" | the routines smart installer profiles the store and installs only the routines that fit, firing on a cron schedule. |

## Verification

Probe the README, the root router skill, and one category skill before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/40rty-ai/shopify-admin-skills/main/README.md | head -20
curl -fsSL https://raw.githubusercontent.com/40rty-ai/shopify-admin-skills/main/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/40rty-ai/shopify-admin-skills/main/skills/store-management/shopify-admin-url-redirect-audit/SKILL.md | head -12
```

Skills live under skills/<category>/<name>/SKILL.md, with the root SKILL.md as the master router. Confirm the skill you want exists in the current tree before wiring it in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| shopify-admin-skills | Pass | Pass | Warn |
| shopify-store-skills | Pass | Pass | Pass |
| shopify-admin-url-redirect-audit | Pass | Pass | Pass |
| shopify-admin-seo-metadata-audit | Pass | Pass | Pass |
| shopify-admin-product-image-audit | Pass | Pass | Pass |
| shopify-admin-page-content-audit | Pass | Pass | Pass |
| shopify-admin-publication-channel-audit | Pass | Pass | Pass |
| shopify-admin-product-data-completeness-score | Pass | Pass | Pass |
| shopify-admin-duplicate-sku-barcode-detector | Pass | Pass | Pass |
| shopify-admin-multi-location-inventory-audit | Pass | Pass | Pass |
| shopify-admin-tracking-update-bulk | Pass | Pass | Pass |
| shopify-admin-return-initiation | Pass | Pass | Warn |
| shopify-admin-repeat-purchase-rate | Pass | Pass | Pass |
| shopify-admin-refund-rate-analysis | Pass | Pass | Pass |
| shopify-admin-refund-and-reorder | Pass | Pass | Warn |
| shopify-admin-order-risk-report | Pass | Pass | Warn |
| shopify-admin-inventory-adjustment | Pass | Pass | Pass |
| shopify-admin-gift-card-issuance | Pass | Pass | Warn |
| shopify-admin-draft-order-cleanup | Pass | Pass | Pass |
| shopify-admin-discount-ab-analysis | Pass | Pass | Pass |

The sample covers 20 of 96 indexed listings.

## Limitations

- Snapshot data, verified 2026-12-15: 961 combined installs across 96 indexed listings; 210 GitHub stars; MIT; last pushed 2026-12-13. Counts drift over time.
- The install index outruns the tree: shopify-store-skills (16 installs) has no matching directory in the current skills/ tree.
- The suite is a long tail: only the two top listings (339 and 16 installs) break into double digits, while the rest range from 3 to 9 installs each.
- Routines run on Claude Code's scheduled infrastructure, so the always-on behavior is tied to that runtime.
- Skills mutate a live Shopify store; the dry_run: true preview and explicit confirmation mitigate this, but review before running against production data.

## Related

- [Shopify Hydrogen Skills - Weaverse Storefront Agent Skills](/hermes/skills/catalog/shopify-hydrogen-skills-setup)
- [WooCommerce Skills - Store Operations via REST API Setup](/hermes/skills/catalog/woocommerce-skill-setup)
- [WooCommerce Agent Skills - Store Development](/hermes/skills/catalog/woocommerce-agent-skills-setup)
- [AFA DTC Skills - Ecommerce Operator Setup](/hermes/skills/catalog/afa-dtc-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the whole suite once with npx skills add 40RTY-ai/shopify-admin-skills, then let the root SKILL.md router dispatch to the right sub-skill by intent.
- Use the routines smart installer instead of installing all 21 routines; it profiles the store and installs only what fits.
- Preview destructive bulk operations with dry_run: true before confirming.
- Review a skill's SKILL.md on the main branch before wiring it into a live store.
- Keep the root SKILL.md loaded so the agent can route across merchandising, support, marketing, and operations categories.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
