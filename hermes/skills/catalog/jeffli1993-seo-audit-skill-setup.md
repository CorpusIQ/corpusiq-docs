---
title: "SEO Audit Skill - Beginner and Technical Reports Setup"
description: "jeffli1993/seo-audit-skill: 1.1K combined installs across 2 listings; quick and full technical SEO audit reports from a URL."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jeffli1993-seo-audit-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "seo", "technical seo", "site audit"]
---

# SEO Audit Skill - Setup Guide

**Source:** [jeffli1993/seo-audit-skill](https://www.skills.sh/jeffli1993/seo-audit-skill) via skills.sh - 1.1K combined installs across 2 indexed listings; first seen Dec 15, 2026 (evening sweep)
**GitHub:** 798 stars, MIT license, `main` branch, last pushed 2026-06-17, skill directories at the repo root (`seo-audit/` and `seo-audit-full/`), each with scripts, references and an HTML report template.
**Category:** SEO auditing / single-page site audits
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 5 Pass, 1 Warn, 0 Fail.

`jeffli1993/seo-audit-skill` ships two agent skills for single-page SEO auditing: a quick basic audit and a full technical audit. Give either one a URL and it returns a structured HTML report with actionable findings saved under `reports/`.

The suite runs a Script + LLM two-layer architecture. Python scripts handle the deterministic checks (HTTP status, XML parsing, string matching) while the LLM handles semantic judgment (keyword intent, content quality, page type inference), so factual checks stay exact and semantic checks stay readable.

## Installation

The README documents the skills CLI and a Claude Code plugin path:

```bash
npx skills add JeffLi1993/seo-audit-skill
```

Install a specific tier with `--skill`:

```bash
npx skills add JeffLi1993/seo-audit-skill --skill seo-audit
npx skills add JeffLi1993/seo-audit-skill --skill seo-audit-full
```

Claude Code installs through the plugin marketplace:

```bash
/plugin marketplace add JeffLi1993/seo-audit-skill
/plugin install seo-audit-skill
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| seo-audit-full | 579 | Advanced full audit running its own workflow from local scripts: the basic on-page and site checks plus PageSpeed, social metadata and advanced review modules. |
| seo-audit | 564 | Quick, lightweight default single-page audit with basic on-page and site-level checks, outputting a structured basic SEO audit report. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

SEO audits mix deterministic checks with judgment calls. A skill that splits the two keeps the deterministic parts exact (does the title exceed the recommended length, does robots.txt parse) while leaving semantic judgment (does the H1 match intent, is the content thin) to the model. That division is what makes it reliable for an agent: no hallucinated status codes, no missed intent signals.

The suite encodes a reusable two-layer pattern: scripts emit structured JSON with an llm_review_required flag, and the LLM only intervenes where the script cannot decide. For builders, that is a transferable template for any workflow that combines exact checks with interpretation.

Reports land as standalone HTML under reports/, so an agent can audit a page, hand the findings to a second agent, and work through fixes item by item.

## Usage

| You say | What happens |
|---|---|
| "Audit this page: https://example.com" | seo-audit runs the default single-page audit and saves reports/<hostname>-audit.html. |
| "Run a full technical SEO audit on this URL" | seo-audit-full runs the deep audit with PageSpeed, sitemap inventory, social tags and advanced review. |
| "Check my page SEO" | seo-audit performs basic on-page and site-level checks and returns a structured report. |
| "Deep audit this site" | seo-audit-full is selected instead of the basic skill for advanced and technical coverage. |
| "Is my sitemap and robots.txt correct?" | The site checks cover robots.txt parsing, sitemap validity, canonicalization and E-E-A-T trust pages. |

## Verification

Probe the skills before installing. Both SKILL.md files and the README return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/jeffli1993/seo-audit-skill/main/seo-audit-full/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/jeffli1993/seo-audit-skill/main/seo-audit/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/jeffli1993/seo-audit-skill/main/README.md | head -20
```

Skills live at the repo root as `seo-audit/` and `seo-audit-full/`, each with a SKILL.md, a references/ folder and scripts/ (check-page.py, check-schema.py, check-site.py, fetch-page.py; the full tier adds check-pagespeed.py and check-social.py). Confirm the skill you want exists in the current tree before wiring it in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| seo-audit-full | Pass | Pass | Pass |
| seo-audit | Pass | Pass | Warn |

The sample covers 2 of 2 indexed listings.

## Limitations

- Snapshot data, verified 2026-12-15: 1,143 combined installs across 2 indexed listings; 798 GitHub stars; MIT; last pushed 2026-06-17. Counts drift over time.
- The repo has not been pushed since 2026-06-17, so the suite is stable but not under active development.
- seo-audit-full requires a Google PageSpeed Insights API key (PAGESPEED_API_KEY, GOOGLE_PAGESPEED_API_KEY or --api-key); without one, the full audit stops and asks you to configure it.
- The scripts depend on `pip install requests`; checks are deterministic, so results reflect whatever the page serves at fetch time.
- Reports are static HTML snapshots written to reports/, not a live monitoring service.

## Related

- [SEO Skills - Search Console, Audit and AI Visibility Setup](/hermes/skills/catalog/iannuttall-seo-skills-setup)
- [Ecommerce SEO Audit Skill - Storefront SEO Setup](/hermes/skills/catalog/affilino-ecommerce-seo-audit-skill-setup)
- [Qiaomu SEO - Search Optimization Skill Setup](/hermes/skills/catalog/joeseesun-qiaomu-seo-setup)
- [Semrush SEO Skills - Setup Guide](/hermes/skills/catalog/semrush-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with seo-audit for a first pass, then run seo-audit-full only when the basic report flags deep issues.
- Set PAGESPEED_API_KEY before a full audit so the PageSpeed module runs instead of stopping.
- Review the generated reports/<hostname>-audit.html yourself and hand the top findings to your agent to fix item by item.
- Run audits against a URL you control first; the scripts fetch live pages and results reflect whatever is served at fetch time.
- Install both tiers together with `npx skills add JeffLi1993/seo-audit-skill` instead of managing them separately.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
