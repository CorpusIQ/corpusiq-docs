---
title: "Ecommerce Copywriting - Online Store Copy Skill Setup"
description: "vos91/agent-skills: 0.3K combined installs across 1 listing; e-commerce copywriting for product pages, carts, checkout and emails."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/vos91-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "copywriting", "e-commerce", "product descriptions"]
---

# Ecommerce Copywriting - Setup Guide

**Source:** [vos91/agent-skills](https://www.skills.sh/vos91/agent-skills) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 16, 2026 (evening sweep)
**GitHub:** 0 stars, no LICENSE file (README states MIT), `main` branch, last pushed 2026-03-06, a single skill at ecommerce-copywriting/SKILL.md with four reference files.
**Category:** E-commerce copywriting
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

vos91/agent-skills is a single-skill repo for e-commerce copywriting, aimed at Claude Code, Cursor, Windsurf, and other coding assistants. The ecommerce-copywriting skill writes conversion-focused copy for every touchpoint in an online store, from product pages to transactional emails.

The skill covers single and bulk product descriptions, cart and checkout UX copy, trust signals, promotional copy, SEO meta content, and email sequences, with reference files for product descriptions, checkout copy, email templates, and e-commerce SEO. It is positioned as an extension of a separate marketing-copywriting skill, adding e-commerce-specific patterns for Shopify, WooCommerce, Next.js storefronts, or custom platforms.

## Installation

Install the skill with the skills CLI:

```bash
npx skills add Vos91/agent-skills
```

Or install the specific skill:

```bash
npx skills add Vos91/agent-skills/ecommerce-copywriting
```

The README lists the per-skill install path in its available-skills table, and both forms are documented.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ecommerce-copywriting | 327 | Conversion copy for online stores: product descriptions, bulk catalogs, cart and checkout flows, trust signals, SEO meta content, and email sequences. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

E-commerce copy has measurable structure: a product description follows a benefits-before-features arc, checkout copy reduces abandonment at each step, and transactional emails carry the brand through post-purchase moments. A general model produces passable prose but rarely applies the store-specific conventions (size and spec blocks, trust badges, empty-state copy, schema markup) without prompting.

This skill packages those conventions as reusable patterns, so an agent writes consistent copy across a whole catalog instead of one-off descriptions. The bulk-description module matters for stores with 50+ SKUs, where per-product bespoke copy is not economical.

For Hermes specifically, the skill is a compact reference (one SKILL.md plus four files) that activates when a task mentions product descriptions, checkout copy, cart copy, abandoned cart emails, or order confirmations.

## Usage

| You say | What happens |
|---|---|
| `Write product descriptions for my Shopify store` | Applies the product-description templates for single products across common categories. |
| `Generate descriptions for this 50+ product catalog` | Uses the bulk-description modular system for high-volume catalogs. |
| `Improve my checkout flow copy` | Loads the checkout-copy reference for cart, shipping, payment, and confirmation steps. |
| `Draft an abandoned cart email` | Uses the email-templates reference for order, shipping, review, and abandoned cart sequences. |
| `Add trust signals and social proof` | Applies patterns for shipping, returns, security badges, and social proof. |
| `Write SEO title tags and meta descriptions` | Uses the e-commerce SEO reference for products and category pages. |

## Verification

Probe the skill before installing. The SKILL.md at ecommerce-copywriting/SKILL.md returns 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/vos91/agent-skills/main/ecommerce-copywriting/SKILL.md | head -20
```

The skill is self-contained: the SKILL.md references four files under references/ (checkout-copy, email-templates, product-descriptions, and seo-ecommerce).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ecommerce-copywriting | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings. All three scanners pass for the single sampled skill; there are no Warn or Fail cells.

## Limitations

- Snapshot data, verified 2026-12-16: 327 combined installs across 1 indexed listing; 0 GitHub stars; no LICENSE file; last pushed 2026-03-06. Counts drift over time.
- License is unclear: the README states MIT, but the repo has no LICENSE file and GitHub reports no license, so treat it as unlicensed until the owner clarifies.
- Zero stars, a single maintainer-authored skill, and no test suite or CI in the repo.
- Copy-only skill: it produces text and structure, not code; pair it with a storefront or development skill for full store work.
- It extends a separate marketing-copywriting skill, so it does not itself cover marketing landing pages.

## Related

- [Ecommerce Visual Copywriting - Product Image SOP Setup](/hermes/skills/catalog/feichanggege-ecommerce-visual-copywriting-skill-setup)
- [Nexscope E-Commerce Skills - Shopify, Etsy, TikTok](/hermes/skills/catalog/nexscope-ecommerce-skills-setup)
- [Shopify Development - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/shopify-development-setup)
- [Sales Page Copywriting - Hostile Validation Setup](/hermes/skills/catalog/yashaiguy-dev-sales-page-copywriting-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the per-skill path (Vos91/agent-skills/ecommerce-copywriting) to avoid pulling in future skills added to the repo.
- Use the bulk-description modular system for catalogs of 50+ products rather than writing each one bespoke.
- Pair this with a storefront or Shopify skill for end-to-end store build-outs.
- Treat every product page as a benefits-before-features arc, with trust signals placed near the purchase decision.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
