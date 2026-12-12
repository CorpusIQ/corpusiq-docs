---
title: "GEO Skills - AI Visibility Audit and Fix Suite Setup"
description: "Setup guide for cognitic-labs/geoskills: 1.4K combined installs across 8 listings; GEO skills to audit, fix, and monitor AI search visibility."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cognitic-labs-geoskills-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "GEO", "SEO", "AI visibility"]
---

# GEO Skills - Setup Guide

**Source:** [Cognitic-Labs/geoskills](https://www.skills.sh/cognitic-labs/geoskills) via skills.sh - 1.4K combined installs across 8 indexed listings; first seen Dec 11, 2026 (Dec 11, 2026 evening sweep)
**GitHub:** 36 stars, Apache-2.0 license, `main` branch, last pushed 2026-10-01. Eight skills under `skills/`, each a SKILL.md with a README; most add `references/` and three add `evals/`, and seo-analytics ships GA4, Search Console, and Bing Webmaster fetch scripts under `scripts/`.
**Category:** GEO (Generative Engine Optimization), AI visibility, and AI search analytics
**Quality Tier:** 🟡 Beta - Apache-2.0 license; no Fail cells, but 7 of 8 sampled skills carry a Snyk Warn.

cognitic-labs/geoskills is an open-source Agent Skills suite that audits, fixes, and monitors a website's visibility across AI-powered search engines. It scores four dimensions (technical accessibility, content citability, structured data, and entity and brand signals), produces a composite GEO Score, and pairs each finding with a fix skill. The suite runs in Claude Code, OpenCode, OpenClaw, Codex, and Cursor, and works with any AgentSkills-compatible agent.

The six GEO skills form a loop: geo-audit diagnoses why AI systems cannot discover, cite, or recommend a site; the fix skills generate the missing llms.txt, JSON-LD schema, and citable content; and geo-compare and geo-monitor benchmark and track the score over time. Two analytics skills round out the suite: seo-analytics reads Google Search Console, Bing Webmaster Tools, and GA4 exports, and bing-ai-analytics reads Bing AI Performance exports.

## Installation

```bash
# Install all skills (recommended)
npx skills add Cognitic-Labs/geoskills
```

Install a single skill via skills.sh, or clone manually:

```bash
npx skills add Cognitic-Labs/geoskills --skill geo-audit
```

```bash
# Claude Code
git clone https://github.com/Cognitic-Labs/geoskills.git ~/.claude/skills/geoskills
```

OpenClaw users can run `clawhub install geoskills` instead.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| geo-audit | 245 | Comprehensive GEO audit: score technical, content, schema, and brand dimensions and return a prioritized fix plan for why AI systems cannot discover, cite, or recommend a site. |
| geo-fix-llmstxt | 221 | Generate llms.txt and llms-full.txt files for a website to improve AI discoverability. |
| geo-fix-schema | 218 | Analyze a site's structured data and generate ready-to-use JSON-LD schema markup for AI discoverability. |
| geo-fix-content | 217 | Rewrite content for AI citability: remove hedge language, add data support, improve self-containment, and optimize structure. |
| geo-monitor | 213 | Re-audit a site and compare scores against a previous GEO audit baseline to track improvement over time. |
| geo-compare | 211 | Compare GEO scores across 2-3 competing sites side by side to find where competitors lead and where to focus. |
| bing-ai-analytics | 63 | Analyze Bing Webmaster Tools AI Performance CSV/JSON exports for citations, grounding queries, topics, intents, and citation share. |
| seo-analytics | 59 | Analyze GSC, Bing Webmaster Tools, and GA4 SEO data for queries, landing pages, CTR, rankings, and Organic Search events. |

No indexed listings fall below the threshold.

## Why This Matters for Hermes Agents

Traditional SEO tools measure backlinks and rankings, but when a user asks a model for a recommendation, those signals do not decide who gets cited. Content structure, schema markup, and AI accessibility do. A Hermes agent that only runs classic SEO checks will miss the fixable reasons a site stays invisible in AI answers.

geoskills gives the agent a concrete, scored target instead of vague advice. geo-audit returns a composite score with sub-dimension breakdowns and severity-ranked issues, then the fix skills act on the highest-weight dimension first. That turns "improve our AI visibility" from a goal into a sequenced task list.

The suite is also credential-light by design. The GEO skills and export analysis need no API key, so an agent can run an audit on any site without provisioning access. Only the optional seo-analytics live-fetch scripts require read-only credentials, which keeps the failure surface small.

## Usage

| You say | What happens |
|---|---|
| "Run a GEO audit on https://example.com" | geo-audit scores technical, content, schema, and brand dimensions and returns a prioritized fix plan. |
| "Fix the schema on my site" | geo-fix-schema generates ready-to-use JSON-LD structured data markup. |
| "Create an llms.txt for my site" | geo-fix-llmstxt generates llms.txt and llms-full.txt files. |
| "Rewrite this post so AI engines quote it" | geo-fix-content removes hedge language, adds data support, and improves self-containment. |
| "Compare my site with two competitors" | geo-compare benchmarks GEO scores side by side and flags where competitors lead. |
| "Track my GEO score over time" | geo-monitor re-audits the site and compares against the previous baseline. |
| "Analyze my Bing AI Performance export" | bing-ai-analytics reads citations, grounding queries, topics, intents, and citation share. |

## Verification

Confirm skills landed in the agent skills directory after install, and probe one SKILL.md on the `main` branch before reviewing (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/Cognitic-Labs/geoskills/main/skills/geo-audit/SKILL.md
```

Then run a full audit on your site:

```bash
/geo-audit https://example.com
```

## Security

skills.sh verdicts for sampled skills (verified Dec 11, 2026) - re-check the security pages on skills.sh before production use:

Seven of the 8 sampled skills carry a Snyk Warn cell; none carries a Fail, and bing-ai-analytics passes all three auditors.

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| geo-audit | Pass | Pass | Warn |
| geo-fix-llmstxt | Pass | Pass | Warn |
| geo-fix-schema | Pass | Pass | Warn |
| geo-fix-content | Pass | Pass | Warn |
| geo-monitor | Pass | Pass | Warn |
| geo-compare | Pass | Pass | Warn |
| bing-ai-analytics | Pass | Pass | Pass |
| seo-analytics | Pass | Pass | Warn |

The sample covers all 8 indexed listings.

## Limitations

- Snapshot data, verified Dec 11, 2026: 1,447 combined installs across 8 indexed listings; 36 GitHub stars; Apache-2.0 license; last pushed 2026-10-01. Counts drift over time.
- Seven of the 8 sampled skills carry a Snyk Warn cell, so re-check those skills.sh pages before production use.
- The optional seo-analytics live-fetch scripts require your own read-only credentials (Google OAuth for Search Console and GA4, an API key or OAuth for Bing Webmaster Tools); the GEO skills and export analysis need no API key.
- geo-audit checks access for 10 AI crawlers, so its results are a snapshot that can change as crawler rules evolve.

## Related

- [Claude SEO AI - GEO and AEO Audit Toolkit Setup](/hermes/skills/catalog/claude-seo-ai-setup)
- [GEO SEO Claude - Generative Engine Optimisation](/hermes/skills/catalog/geo-seo-claude-setup)
- [SEO GEO Claude Skills - 20-Skill SEO & Generative](/hermes/skills/catalog/seo-geo-claude-skills-setup)
- [Ecommerce SEO Audit Skill - Storefront SEO Setup](/hermes/skills/catalog/affilino-ecommerce-seo-audit-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with geo-audit and use its prioritized fix plan to decide which fix skill to run first.
- Fix the highest-weight dimension first: Content Citability is 35 percent of the composite score.
- Run geo-monitor after fixes; it parses the GEO-AUDIT-META block from the baseline report to compare scores.
- Re-check the Snyk Warn pages on skills.sh before relying on a skill in production.
- The GEO skills need no API key; only the optional seo-analytics live-fetch scripts require credentials.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
