---
title: "Selofy Shopify Skill Hub - Store SEO Setup"
description: "lvsao/shopify-skill-hub: 0.8K combined installs across 18 listings; preview-first Shopify SEO, audit, feed and operations skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lvsao-shopify-skill-hub-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "shopify", "seo", "google merchant center", "store operations"]
---

# Selofy Shopify Skill Hub - Setup Guide

**Source:** [lvsao/shopify-skill-hub](https://www.skills.sh/lvsao/shopify-skill-hub) via skills.sh - 0.8K combined installs across 18 indexed listings; first seen Dec 16, 2026 (morning sweep)
**GitHub:** 13 stars, MIT license, `main` branch, last pushed 2026-08-21, skill directories at `skills/<name>/SKILL.md`.
**Category:** Shopify SEO, content, feed and operations skills
**Quality Tier:** 🟡 Yellow. 18 of 18 sampled skills, 3 scanners each: 33 Pass, 21 Warn, 0 Fail.

`lvsao/shopify-skill-hub` is the Selofy Shopify Skill Hub, an open-source collection of preview-first AI skills for Shopify SEO, content, store audits, product feeds and operations. Every skill is a reviewable folder with a clear trigger, documented limits and approval-based Shopify writes: a skill reads store context and produces a plan, report or draft, and nothing writes to Shopify until the merchant approves it.

Some skills work on public pages without credentials (the GMC auditor, theme and app detector, image downloader and backlink finder); store-connected skills explain their required access in each SKILL.md. Two of the 18 indexed listings (optimize-shopify-image-alt and shopify-gmc-misrep-auditor) have no counterpart in the current repository tree; the repo ships optimize-shopify-alt-text and shopify-gmc-misrepresentation-auditor covering the same functions.

## Installation

The README documents three install forms through the skills CLI: list the available skills, install one by name, or install the full collection.

```bash
# Browse the available skills
npx skills add lvsao/shopify-skill-hub --list

# Install one skill
npx skills add lvsao/shopify-skill-hub --skill <skill-name>

# Or install the full collection
npx skills add lvsao/shopify-skill-hub
```

Each skill installs individually with `--skill`; the README documents no other package manager path.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| shopify-product-serp-optimizer | 124 | Audit and improve product SERP snippets in five-product batches with evidence-backed metadata, Alt Text checks and one approval bundle for safe writes. |
| shopify-gmc-misrepresentation-auditor | 115 | Audit a live Shopify store or product page for Google Merchant Center Misrepresentation policy risks by crawling public pages. |
| shopify-store-translator | 113 | Translate Shopify store resources into a target language with preview-first review, market checks and approved writes. |
| shopify-theme-apps-detector | 68 | Reveal a public Shopify store's theme and detectable apps without API access, with a visual report and confidence levels. |
| optimize-shopify-image-alt | 62 | No counterpart in the current skills/ tree; the repo ships optimize-shopify-alt-text for image alt text review. |
| shopify-blog-seo-optimizer | 43 | Audit a Shopify Article, research content and E-E-A-T gaps, and produce one audit-plus-storefront-preview report before approved updates. |
| shopify-markets-localization-auditor | 38 | Audit Shopify international setup across Markets, languages, shipping coverage and international SEO with an HTML report and approval-based fixes. |
| optimize-shopify-alt-text | 36 | Audit and safely improve product, collection and article image alt text with approval-based updates. |
| wechat-to-shopify-blog | 33 | Convert an owned or authorized WeChat Official Account article into a Shopify blog draft. |
| shopify-product-images-downloader | 32 | Download product images from any public Shopify store without API access, with optional WebP conversion or renaming. |
| shopify-checkout-payment-connection-check | 29 | Inspect a store's cart-to-checkout path, delivery choices and payment methods without placing an order or changing store data. |
| shopify-broken-link-doctor | 23 | Audit a public storefront for broken URLs, soft 404s and redirect chains, then apply merchant-approved redirect fixes. |
| seo-backlink-opportunity-finder | 22 | Find genuinely new backlink prospects by expanding category language into searches and tracing comparable brands' referring pages. |
| yuntu-yw-shipping | 17 | Track, quote and prepare YunExpress and Yanwen cross-border shipping requests for ecommerce orders. |
| shopify-store-setup-auditor | 15 | Audit Shopify DTC storefront and Markets setup before launch and prepare module-approved fixes. |
| shopify-operations-brief | 13 | Create a read-only store performance overview for a day, week, month or custom period. |
| shopify-barcode-generator | 10 | Generate local GTIN-14 barcode numbers, audit missing variant barcodes and apply approved CSV previews. |
| shopify-gmc-misrep-auditor | 5 | No counterpart in the current skills/ tree; the repo ships shopify-gmc-misrepresentation-auditor for GMC policy audits. |

No indexed listings fall below the threshold; all 18 appear above.

## Why This Matters for Hermes Agents

Shopify store work is mostly small, repeatable checks: is the checkout path intact, are broken links accumulating, is the alt text specific, does the store pass Google Merchant Center policy. Encoding each check as a single-purpose skill means an agent applies it on demand instead of improvising a one-off audit.

The suite's preview-first pattern is its most transferable idea: every store-connected skill reads and previews first, and writes only after explicit merchant approval. That split is exactly what a careful agent pipeline needs, and the public-page skills (theme and app detection, GMC audit, image download, backlink research) need no Shopify credentials at all.

The catalog also separates concerns cleanly: SEO, content, product feed, store setup and operations each have their own skills and their own catalog metadata, so an agent can load only the workflow a given store actually needs.

## Usage

| You say | What happens |
|---|---|
| "Improve my product search snippets" | shopify-product-serp-optimizer audits product SERP performance in five-product batches and produces one approval bundle of metadata, Alt Text and snippet fixes. |
| "Check my store for Google Merchant Center risks" | shopify-gmc-misrepresentation-auditor crawls public store and product pages for Misrepresentation policy risks before submission or appeal. |
| "Translate my store into French" | shopify-store-translator runs a preview-first translation with market checks, then writes only after approval. |
| "What theme and apps is this store using?" | shopify-theme-apps-detector reveals the theme and detectable apps from public pages, with a visual report and confidence levels. |
| "Find and fix broken links on my store" | shopify-broken-link-doctor audits for broken URLs, soft 404s and redirect chains, then applies merchant-approved redirect fixes. |
| "Turn this WeChat article into a blog post" | wechat-to-shopify-blog converts an owned or authorized WeChat Official Account article into a Shopify blog draft. |
| "Audit my store before launch" | shopify-store-setup-auditor checks foundation, trust, SEO, navigation, policies, Markets and shipping and prepares module-approved fixes. |

## Verification

Probe the skills before installing. Both SKILL.md files return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/lvsao/shopify-skill-hub/main/skills/shopify-product-serp-optimizer/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/lvsao/shopify-skill-hub/main/skills/shopify-store-translator/SKILL.md | head -12
```

Skills live under `skills/<name>/SKILL.md`. Two indexed listings, optimize-shopify-image-alt and shopify-gmc-misrep-auditor, have no counterpart in the current `skills/` tree; the repo ships optimize-shopify-alt-text and shopify-gmc-misrepresentation-auditor for those functions. Confirm the skill you want exists in the current tree before wiring it in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| shopify-product-serp-optimizer | Pass | Pass | Warn |
| shopify-gmc-misrepresentation-auditor | Pass | Warn | Warn |
| shopify-store-translator | Pass | Pass | Pass |
| shopify-theme-apps-detector | Pass | Warn | Warn |
| optimize-shopify-image-alt | Pass | Warn | Warn |
| shopify-blog-seo-optimizer | Pass | Pass | Warn |
| shopify-markets-localization-auditor | Pass | Pass | Warn |
| optimize-shopify-alt-text | Warn | Warn | Warn |
| wechat-to-shopify-blog | Pass | Pass | Warn |
| shopify-product-images-downloader | Pass | Pass | Warn |
| shopify-checkout-payment-connection-check | Pass | Pass | Pass |
| shopify-broken-link-doctor | Pass | Pass | Warn |
| seo-backlink-opportunity-finder | Pass | Pass | Warn |
| yuntu-yw-shipping | Pass | Warn | Pass |
| shopify-store-setup-auditor | Pass | Warn | Warn |
| shopify-operations-brief | Pass | Pass | Warn |
| shopify-barcode-generator | Pass | Pass | Warn |
| shopify-gmc-misrep-auditor | Pass | Pass | Pass |

The sample covers 18 of 18 indexed listings.

No skill scored a Fail. Of the 18 sampled skills, 15 carry at least one Warn cell and three are clean across all scanners (shopify-store-translator, shopify-checkout-payment-connection-check and shopify-gmc-misrep-auditor). optimize-shopify-alt-text is the only skill with Warn from all three scanners.

## Limitations

- Snapshot data, verified 2026-12-16: 798 combined installs across 18 indexed listings; 13 GitHub stars; MIT; last pushed 2026-08-21. Counts drift over time.
- Two indexed listings have no counterpart in the current `skills/` tree: optimize-shopify-image-alt (62 installs) and shopify-gmc-misrep-auditor (5 installs). The repo ships optimize-shopify-alt-text and shopify-gmc-misrepresentation-auditor covering the same functions.
- Install counts are small, ranging from 5 to 124 installs per skill across the 18 listings.
- Store-connected skills write to Shopify only after explicit merchant approval; public-page skills stay read-only.
- MIT licensed; the suite targets Shopify merchants, with the backlink finder and a few public-page skills as the exception.

## Related

- [Shopify Admin Skills - Store Operations and Routines Setup](/hermes/skills/catalog/40rty-ai-shopify-admin-skills-setup)
- [Liquid Skills - Shopify Theme Standards and A11y Setup](/hermes/skills/catalog/liquid-skills-setup)
- [Nexscope E-Commerce Skills - Shopify, Etsy, TikTok](/hermes/skills/catalog/nexscope-ecommerce-skills-setup)
- [Shopify Development - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/shopify-development-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill` rather than the whole collection, so an agent loads only the workflows a store actually uses.
- Run the public-page skills (theme and app detector, GMC auditor, image downloader, backlink finder) without Shopify credentials for competitor and prelaunch research.
- Keep the preview step: approve each report or plan before letting any skill write to Shopify.
- Pair shopify-store-setup-auditor with shopify-markets-localization-auditor before a launch to cover foundation, trust, SEO and Markets in one pass.
- Copy `examples/skill-hub.env.example` to a private `skill-hub.env` and never commit merchant credentials or tokens.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
