---
title: "Ecommerce SEO Audit Skill - Storefront SEO Setup"
description: "affilino/ecommerce-seo-audit-skill: 0.9K combined installs across 1 indexed listing; seven ecommerce SEO audits from technical to competitor."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/affilino-ecommerce-seo-audit-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-08"
tags: ["hermes skill", "agent skill", "skill setup", "ecommerce", "seo", "audit"]
---

# Ecommerce SEO Audit Skill - Setup Guide

**Source:** [affilino/ecommerce-seo-audit-skill](https://www.skills.sh/affilino/ecommerce-seo-audit-skill) via skills.sh - 0.9K combined installs across 1 indexed listing; first seen December 8, 2026 (Dec 8 evening sweep)

**GitHub:** [affilino/ecommerce-seo-audit-skill](https://github.com/affilino/ecommerce-seo-audit-skill), 6 stars, NOASSERTION license (a LICENSE file reading "Copyright (c) 2026 Affilino NZ. All rights reserved."), branch main, last pushed 2026-01-31, not archived. Single SKILL.md at the root plus README.md, package.json, CHANGELOG.md, and a .claude-plugin/marketplace.json.

**Category:** Ecommerce SEO audit skill for product, collection, technical, log-file and competitor analysis.

**Quality Tier:** 🟡 Beta - the single listing passes Gen Agent Trust Hub and Socket while warning on Snyk; NOASSERTION license (all rights reserved).

affilino/ecommerce-seo-audit-skill is a single-skill repo from Affilino NZ (an Auckland Shopify SEO agency) that packages a professional ecommerce SEO audit workflow for AI coding agents. It offers seven audit types: technical, product page, collection page, log file, competitor, keyword research and mapping, and full comprehensive.

The SKILL.md frontmatter describes a comprehensive ecommerce SEO audit for product pages, collection pages, technical SEO, log file analysis, and competitor research. Its body and the README document the workflow: competitor-based benchmarking against the top 5 ranking sites, ecommerce issue detection (thin category pages, duplicate product descriptions, faceted navigation, out-of-stock handling), and a prioritized action plan with expected traffic and revenue impact.

## Installation

The README documents the interactive installer:

```bash
npx skills add https://github.com/affilino/ecommerce-seo-audit-skill
```

The skills.sh listing offers the same install by owner/repo:

```bash
npx skills add affilino/ecommerce-seo-audit-skill
```

Then invoke the skill in any session:

```bash
/ecommerce-seo-audit
/ecommerce-seo-audit technical https://yourstore.com
/ecommerce-seo-audit product https://yourstore.com/products/example
/ecommerce-seo-audit competitor https://yourstore.com "running shoes"
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ecommerce-seo-audit | 867 | Seven ecommerce SEO audits: technical, product, collection, log file, competitor, keyword mapping, and full comprehensive. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Storefront SEO is a concrete, high-value task for agents: a Shopify or WooCommerce owner asks for an audit and expects findings, priorities, and impact, not a generic checklist. This skill packages that into seven named audit types, each with a defined output shape of executive summary, detailed findings, prioritized action plan, and expected impact. Its competitor-based benchmarking is the notable method: content targets are derived from the top 5 ranking sites' averages rather than arbitrary word counts, so recommendations are data-driven. The skill also states its own limits up front (it cannot crawl a whole site automatically; internal-link and orphan analysis need crawl exports), which is the honesty an agent should copy rather than silently overclaiming coverage. For Hermes agents, it is a reusable template for turning a vague audit request into a scoped, evidence-backed deliverable.

## Usage

| You say | What happens |
|---|---|
| Audit my store's technical SEO | /ecommerce-seo-audit technical <url> checks crawlability, indexability, and schema and returns a health score with top critical issues. |
| Audit a product page | /ecommerce-seo-audit product <url> analyzes 5 to 10 products for titles, H1s, images, and thin content. |
| Review my collection pages | The collection audit flags thin category pages and faceted-navigation duplicates. |
| Analyze my top 5 competitors | /ecommerce-seo-audit competitor <url> "keyword" returns a gap analysis and a roadmap to outrank them. |
| Find keyword opportunities | The keyword research and mapping audit finds opportunities and maps them to pages. |
| Analyze my crawl budget | The log-file audit parses Apache/Nginx/IIS logs for Googlebot behavior (needs log access). |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/affilino/ecommerce-seo-audit-skill/main/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/affilino/ecommerce-seo-audit-skill
```

The SKILL.md and the skills.sh source page both resolve (200). The skill is SKILL.md at the repo root on branch main.

## Security

skills.sh verdicts for sampled skills (verified December 8, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ecommerce-seo-audit | Pass | Pass | Warn |

1 of 1 listings sampled: Pass on Gen Agent Trust Hub and Socket, Warn on Snyk. The license field is NOASSERTION and the LICENSE file reads "Copyright (c) 2026 Affilino NZ. All rights reserved."

## Limitations

- Snapshot data, verified December 8, 2026: 867 combined installs across 1 indexed listing; 6 GitHub stars; NOASSERTION license; last pushed 2026-01-31. Counts drift over time.
- The license is NOASSERTION and the LICENSE file states all rights reserved, so the skill is proprietary, not open source.
- The skill cannot crawl an entire site automatically: internal-link counts, orphan discovery, and link depth need crawl exports from Screaming Frog or Sitebulb.
- Log-file analysis needs access to Apache, Nginx, or IIS access logs.
- The skill depends on WebFetch and WebSearch tool access and an internet connection to fetch pages and competitor SERPs.

## Related

- [SE Ranking SEO Skills - 32 SEO Workflow Skills Setup](/hermes/skills/catalog/seo-skills-setup)
- [AFA DTC Skills - Ecommerce Operator Setup](/hermes/skills/catalog/afa-dtc-skills-setup)
- [Claude SEO AI - GEO and AEO Audit Toolkit Setup](/hermes/skills/catalog/claude-seo-ai-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Choose the single audit type that matches the task; the full comprehensive audit is its own seventh type, not the default.
- For internal-link or orphan-page questions, provide a Screaming Frog or Sitebulb crawl export plus the XML sitemap URL first.
- Use competitor mode with a target keyword to get data-driven word-count targets from the top 5 ranking sites.
- Reuse the output shape (health score, prioritized CRITICAL/HIGH/MEDIUM/LOW plan, expected impact) for client-ready reports.
- The interactive installer asks which agents to install to; select your agent and invoke with /ecommerce-seo-audit.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
