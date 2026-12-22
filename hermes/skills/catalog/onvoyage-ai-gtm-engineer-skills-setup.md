---
title: "GTM Engineer Skills - AEO and GEO Toolkit Setup"
description: "onvoyage-ai/gtm-engineer-skills: 1.1K combined installs across 12 listings; Claude Code skills for improving AEO and GEO scores."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/onvoyage-ai-gtm-engineer-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "seo", "aeo", "geo"]
---

# GTM Engineer Skills - Setup Guide

**Source:** [onvoyage-ai/gtm-engineer-skills](https://www.skills.sh/onvoyage-ai/gtm-engineer-skills) via skills.sh - 1.1K combined installs across 12 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 1,390 stars, MIT license, `main` branch, last pushed 2026-10-11, skills at top-level `<name>/SKILL.md` with per-skill READMEs, examples, and scripts (75 files).
**Category:** SEO / AEO / GEO marketing
**Quality Tier:** 🟡 Yellow. 12 of 12 sampled skills, 3 scanners each: 27 Pass, 9 Warn, 0 Fail.

GTM Engineer Skills is a toolkit for the shift from ranked blue links to AI answers. The playbook that won on Google does not win on ChatGPT, Claude, or Perplexity, and this repo turns the new work into repeatable agent workflows.

Each skill is a focused workflow that ships a concrete artifact: a Brand DNA doc, a keyword or GEO prompt cluster, a content architecture, AI-citable charts, an AEO audit, a backlink plan, or code-level website fixes. Outputs are files an operator can review, publish, test, or hand to the next skill in the pipeline.

The 12 skills are designed to run as a pipeline, from `research-brand` at the top through `write-seo-geo-content` and `create-geo-charts` to `audit-content` and `improve-aeo-geo` at the end. The repo also ships zero-dependency Node scripts for the AEO crawler and keyword exploration, plus an eval suite that covers CSV contract validation and deterministic AEO crawler regressions.

## Installation

The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add onvoyage-ai/gtm-engineer-skills
```

The README's own install path is a git clone plus symlinks into your agent's skill directory:

```bash
git clone https://github.com/onvoyage-ai/gtm-engineer-skills.git
cd gtm-engineer-skills
```

For Codex:

```bash
mkdir -p ~/.codex/skills
ln -s "$PWD/research-brand" ~/.codex/skills/research-brand
ln -s "$PWD/research-keywords" ~/.codex/skills/research-keywords
ln -s "$PWD/geo-content-planning" ~/.codex/skills/geo-content-planning
ln -s "$PWD/audit-website-aeo" ~/.codex/skills/audit-website-aeo
```

For Claude Code the same symlinks go under `~/.claude/skills`. Each skill folder holds a SKILL.md and, when useful, a README, examples, scripts, or schemas.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| improve-aeo-geo | 118 | Audit a website codebase and make code changes so AI engines can discover, parse, and cite it. |
| write-seo-geo-content | 114 | Write product-led content pages optimized for both search engines and AI citations. |
| build-backlinks | 104 | Find free backlink and brand mention opportunities across Hacker News, Quora, GitHub, and directories. |
| research-keywords | 99 | Find high-value SEO and GEO keywords and produce a validated keywords.csv. |
| reddit-opportunity-research | 94 | Research Reddit for pain-point discussions, subreddits, and user language. |
| geo-content-planning | 90 | Produce a schema'd content architecture (plan.csv) telling the pipeline what to build. |
| audit-website-aeo | 88 | Crawl a live site, run 16 deterministic checks plus a 6-dimension content evaluation, and score it A-F. |
| research-brand | 86 | Research a company URL and produce a Brand DNA file. |
| geo-content-research | 85 | Research prompts people ask AI engines and produce a prompts.csv. |
| audit-content | 85 | Verify truthfulness, accuracy, and link integrity of content before publishing. |
| create-geo-charts | 82 | Create data visualizations with text summaries, tables, and JSON-LD for AI citation. |
| build-resource-pages | 78 | Build production-final resource center pages in a client codebase. |

No indexed listings fall below the threshold; all 12 appear above.

## Why This Matters for Hermes Agents

AEO and GEO are the replacement for SEO in an answer-engine world: pages need direct answers, clear structure, quotable passages, and technical signals that crawlers and AI systems can parse. That is a long list of moving parts, and this repo turns each part into a deterministic agent workflow with a file-shaped output.

The pipeline design is the part a builder should copy. Each stage produces files that become context for the next stage, so a long GTM workflow composes instead of turning into one giant prompt. The outputs are also reviewable artifacts, not prose, which means an operator can gate them before they ship.

The audit and chart skills encode concrete engineering discipline: 16 foundational AEO checks, a 6-dimension content evaluation, and JSON-LD plus text summaries so AI engines can quote the data. That is far more specific than generic "write SEO content" guidance.

For a Hermes-style agent that already has web access and code-editing tools, the skills plug straight in: research the brand, find opportunities, plan content, draft it, chart it, and audit the claims before publishing, all as file-producing steps.

## Usage

| You say | What happens |
|---|---|
| "Use research-brand on https://example.com and create brand_dna.md" | Researches positioning, audience, competitors, voice, and messaging into a Brand DNA file. |
| "Find SEO and GEO keyword clusters for this category" | Runs research-keywords and writes a validated keywords.csv for the next pipeline step. |
| "Audit example.com for AI discoverability with a 20 page crawl" | Crawls the site, runs 16 checks plus a content evaluation, and writes a scored A-F report. |
| "What prompts are people asking AI engines about this product?" | Runs geo-content-research and writes a prioritized prompts.csv. |
| "Draft the first two resource pages and audit the claims" | Chains write-seo-geo-content into audit-content to verify sources before publishing. |
| "Create an AI-citable chart from this CSV" | Runs create-geo-charts and emits inline SVG/HTML with tables and JSON-LD. |

## Verification

Confirm a skill file and its README exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/onvoyage-ai/gtm-engineer-skills/main/improve-aeo-geo/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/onvoyage-ai/gtm-engineer-skills/main/audit-website-aeo/SKILL.md | head -12
```

After installing, run the eval suite to confirm the CSV contracts and AEO crawler regressions pass:

```bash
npm run test:evals
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| improve-aeo-geo | Pass | Warn | Pass |
| write-seo-geo-content | Pass | Pass | Warn |
| build-backlinks | Pass | Pass | Warn |
| research-keywords | Pass | Pass | Warn |
| reddit-opportunity-research | Pass | Pass | Warn |
| geo-content-planning | Pass | Pass | Pass |
| audit-website-aeo | Pass | Pass | Warn |
| research-brand | Pass | Pass | Warn |
| geo-content-research | Pass | Pass | Warn |
| audit-content | Pass | Pass | Warn |
| create-geo-charts | Pass | Pass | Pass |
| build-resource-pages | Pass | Pass | Pass |

The sample covers all 12 indexed listings. Every skill passes the Gen Agent Trust Hub; improve-aeo-geo carries a Socket Warn and seven others carry a Snyk Warn. No skill carries a Fail. The Node scripts crawl live sites and read external pages, so review network behavior in the scripts before production use.

## Limitations

- Snapshot data, verified 2026-12-22: 1,123 combined installs across 12 indexed listings; 1,390 GitHub stars; MIT license; last pushed 2026-10-11. Counts drift over time.
- Reddit access differs by environment: ChatGPT has native Reddit access in-product while Claude generally does not, so research outputs can vary.
- The skills depend on external web search and optional paid tools such as Ahrefs or Semrush for the richest keyword data.
- The README's platform note is explicit: do not fabricate data, and every statistic, benchmark, and third-party claim should have a source.
- The AEO crawler and keyword scripts are Node-based; Python is not required for the skill layer itself.

## Related

- [GEO Skills - AI Visibility Audit and Fix Suite Setup](/hermes/skills/catalog/cognitic-labs-geoskills-setup)
- [GEO SEO Claude - Generative Engine Optimisation](/hermes/skills/catalog/geo-seo-claude-setup)
- [Claude SEO AI - GEO and AEO Audit Toolkit Setup](/hermes/skills/catalog/claude-seo-ai-setup)
- [Ecommerce SEO Audit Skill - Storefront SEO Setup](/hermes/skills/catalog/affilino-ecommerce-seo-audit-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run research-brand first; every downstream skill consumes the Brand DNA it produces.
- Treat the pipeline outputs as review gates, not publishable artifacts, and run audit-content before anything ships.
- Use the built-in Node scripts (aeo-audit.mjs, keyword-explorer.mjs, serp-analyzer.mjs) for deterministic crawls and SERP analysis instead of ad hoc scraping.
- Keep SEO keywords as short phrases and GEO prompts as complete user questions; the skills are built around that distinction.
- Verify all statistics and citations against primary sources; the skills enforce a no-fabrication rule but do not replace your review.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
