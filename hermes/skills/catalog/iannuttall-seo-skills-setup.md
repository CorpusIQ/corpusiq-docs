---
title: "SEO Skills - Search Console, Audit and AI Visibility Setup"
description: "Setup guide for iannuttall/seo-skills: 13.4K combined installs across 7 listings; search console, keyword, internal link and site audit skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/iannuttall-seo-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-12"
tags: ["hermes skill", "agent skill", "skill setup", "seo", "search console", "technical audit"]
---

# SEO Skills - Setup Guide

**Source:** [iannuttall/seo-skills](https://www.skills.sh/iannuttall/seo-skills) via skills.sh - 13.4K combined installs across 7 indexed listings; first seen Dec 12, 2026 (Dec 12, 2026 morning sweep)

**GitHub:** 0 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-10. Nine SKILL.md directories under `skills/` (search-console, site-audit, ai-search-visibility, internal-links, keyword-research, programmatic-seo, core-web-vitals, plus technical-seo and backlinks), each with a references/ subdirectory; 27 files in total.

**Category:** SEO workflow skills for search console analysis, keyword research, internal links, AI search visibility and technical audits.

**Quality Tier:** 🟠 Orange - 5 Fail and 2 Warn Snyk cells across 7 sampled skills; re-check the skills.sh security pages before production use.

iannuttall/seo-skills packages the SEO jobs people ask their agents to do most as individually installable skills, each working by hand with the same date windows, thresholds and traps that SEO Skill uses in its reports, drawn from that tool's open-source code. Seven skills are indexed on skills.sh: search-console, site-audit, ai-search-visibility, internal-links, keyword-research, programmatic-seo and core-web-vitals. The repository tree carries two more directories, technical-seo and backlinks, that the index does not list.

Five of the seven indexed skills carry thousands of installs, led by search-console at 2,884; programmatic-seo and core-web-vitals sit at a single install each. When a step needs a site's own data, the agent can hand off to SEO Skill's hosted MCP, and a site crawl runs with no account. The repository is Apache-2.0 licensed, and the skills.sh security verdicts show 5 Fail and 2 Warn Snyk cells, which is why this guide lands in the Orange tier.

## Installation

Install one skill:

```sh
npx skills add iannuttall/seo-skills --skill search-console
```

Or all of them:

```sh
npx skills add iannuttall/seo-skills
```

The skills work by hand; when a step needs a site's own data the agent can connect SEO Skill's hosted MCP at `https://seoskill.dev/mcp` (Google sign-in once). A site crawl runs with no account: `npx -y seo crawl https://example.com`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| search-console | 2,884 | Google Search Console analysis: quick wins, low CTR, striking distance, content decay, cannibalization, traffic drops and AI Mode queries. |
| site-audit | 2,771 | Technical site audit: crawl errors, redirect and canonical conflicts, soft 404s, sitemap and indexing issues, and the 2 MB Googlebot limit. |
| ai-search-visibility | 2,695 | Measure whether ChatGPT, Gemini, AI Mode and AI Overviews cite or mention a business, with share of voice and its margin of error. |
| internal-links | 2,544 | Find orphan and weakly linked pages, vague anchor text and deep click paths, then place new links in real body sentences. |
| keyword-research | 2,543 | Find the searches a business should win: volume, difficulty, GSC zero-volume queries, competitor gaps and clustering into pages. |

The remaining 2 indexed listings range from 1 to 1 installs: programmatic-seo (1) and core-web-vitals (1).

## Why This Matters for Hermes Agents

SEO work reaches an agent as a vague request such as "why did our traffic drop?", and a generic agent answers with guesswork. These skills replace the guesswork with named rules: search-console reads the same Search Console Performance data a human SEO would, site-audit turns a crawl into a prioritized fix list, and ai-search-visibility measures whether ChatGPT or AI Overviews cite a business at all. Because each skill works by hand with documented thresholds, the agent can explain what it did and why rather than assert an answer.

The collection's real value is the fixed decision rules. keyword-research groups searches into pages by how much their Google results overlap, internal-links places new links in real sentences with real anchor text, and site-audit knows the 2 MB Googlebot cutoff and the nosnippet rule that keeps pages out of AI Overviews. A Hermes agent that follows these rules produces an audit a human SEO can act on, and it can hand off to SEO Skill's hosted MCP when it needs the site's own Search Console and Analytics data.

## Usage

| You say | What happens |
|---|---|
| "Why did our Google traffic drop?" | search-console reads the site's GSC data and separates core-update impact from page-level decay and cannibalization. |
| "Which keywords should we target next?" | keyword-research finds the searches to win, including zero-volume GSC queries, and groups them into pages. |
| "Audit the site for technical issues" | site-audit crawls the site and lists broken pages, redirect chains, soft 404s and indexing problems in order. |
| "Which pages should link to this page?" | internal-links finds orphan and weakly linked pages and suggests anchor text in real sentences. |
| "Does ChatGPT or AI Overviews mention us?" | ai-search-visibility measures AI citations and share of voice against competitors. |
| "Which pages fail Core Web Vitals?" | core-web-vitals ranks failing LCP, INP and CLS pages by the search traffic they carry. |

## Verification

Confirm the skills landed in the agent skills directory, and probe one SKILL.md on the `main` branch before reviewing (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/iannuttall/seo-skills/main/skills/search-console/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified Dec 12, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| search-console | Pass | Pass | Fail |
| site-audit | Pass | Pass | Fail |
| ai-search-visibility | Pass | Pass | Fail |
| internal-links | Pass | Pass | Warn |
| keyword-research | Pass | Pass | Fail |
| programmatic-seo | Pass | Pass | Warn |
| core-web-vitals | Pass | Pass | Fail |

The sample covers all 7 indexed listings. Gen Agent Trust Hub and Socket are Pass across the board, but 5 of 7 skills Fail Snyk and 2 Warn, which is why the guide is Orange-tier.

## Limitations

- Snapshot data, verified Dec 12, 2026: 13,439 combined installs across 7 indexed listings; 0 GitHub stars; Apache-2.0; last pushed 2026-12-10. Counts drift over time.
- The skills work by hand from a crawl, sitemap or page HTML; for a site's own Search Console and Analytics data the agent must connect SEO Skill's hosted MCP.
- programmatic-seo and core-web-vitals carry a single install each and sit far below the five main skills.
- The repository tree carries nine skill directories but only seven are indexed: technical-seo and backlinks appear in the README and tree without install counts.
- Five of the seven sampled skills Fail the Snyk security check, so review each skill's Snyk page before production use.

## Related

- [Claude SEO AI - GEO and AEO Audit Toolkit Setup](/hermes/skills/catalog/claude-seo-ai-setup)
- [SE Ranking SEO Skills - 32 SEO Workflow Skills Setup](/hermes/skills/catalog/seo-skills-setup)
- [Claude SEO - 31-Skill Universal SEO Suite Setup](/hermes/skills/catalog/claude-seo-setup)
- [Ecommerce SEO Audit Skill - Storefront SEO Setup](/hermes/skills/catalog/affilino-ecommerce-seo-audit-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install all skills with `npx skills add iannuttall/seo-skills` so the agent can move between console, audit, keyword and link work in one pass.
- Hand off to SEO Skill's hosted MCP (`https://seoskill.dev/mcp`) when a step needs the site's own Search Console and Analytics data.
- Run a free site crawl first with `npx -y seo crawl https://example.com`; it needs no account and feeds the site-audit and internal-links skills.
- Ask "why did our traffic drop?" rather than "do SEO" - the search-console skill is built around that specific diagnosis.
- Check the Snyk page on skills.sh for any skill you plan to install, since five of seven verdicts are Fail.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
