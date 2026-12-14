---
title: "Semrush SEO Skills - Setup Guide"
description: "Setup guide for semrush/skills: 1.5K combined installs across 9 indexed listings; eight SEO playbooks that run on the Semrush MCP server."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/semrush-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-13"
tags: ["hermes skill", "agent skill", "skill setup", "seo", "semrush"]
---

# Semrush SEO Skills - Setup Guide

**Source:** [semrush/skills](https://www.skills.sh/semrush/skills) via skills.sh - 1.5K combined installs across 9 indexed listings; first seen December 2026 (Dec 13, 2026 evening sweep)

**GitHub:** 18 stars, Apache-2.0, `main` branch, last pushed 2026-10-20. Each skill is a self-contained Markdown playbook in its own folder at the repo root; there is no service code, only instructions.

**Category:** SEO workflows (technical audit, keywords, SERP, links, schema)

**Quality Tier:** 🟡 Yellow. 9 of 9 sampled skills, 3 scanners each: 23 Pass, 4 Warn, 0 Fail.

semrush/skills packages reusable SEO workflows as agent skills that run on the Semrush MCP server. The skill defines the workflow and the MCP server supplies the live SEO data, so an agent applies the same repeatable process every time instead of improvising a new approach.

The nine indexed listings cover technical audit, keyword research, SERP analysis, internal links, competitor gaps, backlinks, content briefs, schema markup and AI brand visibility.

## Installation

First connect the Semrush MCP server in your agent, since every skill pulls live Semrush data through it. Setup for Claude, Claude Code, ChatGPT, Cursor, VS Code, Perplexity and others is in the [Semrush MCP documentation](https://developer.semrush.com/api/v4/introduction/semrush-mcp/), and it requires an eligible Semrush subscription with API access.

Install every skill:

```bash
npx skills add semrush/skills
```

Install a single skill:

```bash
npx skills add semrush/skills/technical-seo-audit
```

Or install manually: copy the skill's folder into your agent's skills directory (for example, `.claude/skills/` for Claude Code), then restart the agent so it picks up the new skill.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| technical-seo-audit | 208 | Run a technical SEO audit or site health check and separate confirmed defects from analyst judgment. |
| keyword-research | 187 | Run keyword research: ideas from a seed, intent classification, filters, and topic clustering. |
| serp-analysis | 176 | Analyze the Google top 10 for one keyword: intent, SERP features, format, and the winnable gap. |
| internal-link-audit | 175 | Find orphan pages, broken internal links, crawl-depth problems, and plan a hub-and-spoke fix. |
| competitor-gap | 175 | Identify real search competitors and map keyword, content, backlink, and traffic-channel gaps. |
| backlink-audit | 172 | Audit a backlink profile: anchor distribution, toxicity, and broken-link recovery. |
| content-brief | 169 | Turn one keyword into a writer-ready brief: intent, outline, FAQs, and internal linking plan. |
| schema-markup | 167 | Audit declared structured data and draft validated JSON-LD from verified facts only. |
| ai-brand-visibility | 42 | Audit how a brand is visible in AI-generated answers. |

All 9 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

These skills turn ad-hoc SEO tasks into repeatable workflows a Hermes agent follows the same way every time. Instead of improvising a technical audit or a keyword pass from scratch, the agent loads the matching skill and applies a fixed process on top of live Semrush data.

The technical-audit, keyword and SERP skills cover the highest-volume requests a marketer hands an agent, while backlink-audit and competitor-gap extend the work into authority and competitive positioning. schema-markup keeps structured data grounded in verified facts rather than invented entity claims, and ai-brand-visibility shifts the lens from rankings to how a brand actually surfaces in AI answers.

Because each skill declares when to trigger, a Hermes agent working in SEO picks the right playbook automatically instead of asking which one to run.

## Usage

| You say | What happens |
|---|---|
| "Run a technical SEO audit on example.com" | technical-seo-audit audits crawlability, indexability, Core Web Vitals and canonicals from Semrush Site Audit data. |
| "What keywords should I target?" | keyword-research runs ideas, volume, difficulty, intent and topic clustering. |
| "Who competes with me in search?" | competitor-gap maps keyword, content, backlink and traffic-channel gaps. |
| "Why did my rankings drop for this keyword?" | serp-analysis analyzes the top 10 and the gap you can realistically win. |
| "Audit our backlink profile" | backlink-audit flags toxic patterns and plans broken-link recovery. |
| "Write a content brief for this keyword" | content-brief produces a writer-ready brief with outline, FAQs and a linking plan. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `main` branch before reviewing (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/semrush/skills/main/backlink-audit/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 13, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| technical-seo-audit | Pass | Pass | Pass |
| keyword-research | Pass | Pass | Warn |
| serp-analysis | Pass | Pass | Warn |
| internal-link-audit | Pass | Pass | Pass |
| competitor-gap | Pass | Pass | Pass |
| backlink-audit | Pass | Pass | Pass |
| content-brief | Pass | Pass | Pass |
| schema-markup | Pass | Pass | Warn |
| ai-brand-visibility | Pass | Pass | Warn |

The sample covers 9 of the 9 indexed listings.

## Limitations

- Snapshot data, verified Dec 13, 2026: 1,471 combined installs across 9 indexed listings; 18 GitHub stars; Apache-2.0; last pushed 2026-10-20. Counts drift over time.
- The skills are instruction-only playbooks: they need the Semrush MCP server connected and an eligible Semrush subscription with API access, or nothing runs.
- ai-brand-visibility is indexed on skills.sh but has no SKILL.md in the sampled repo tree (which lists eight skill folders), so its full workflow is not in the snapshot.
- Installs are concentrated in the technical, keyword and SERP skills; ai-brand-visibility sits far below the rest at 42 installs.
- The repo has been quiet since the October 2026 push, so workflows may lag newer Semrush API changes.

## Related

- [SEO Skills - Search Console, Audit and AI Visibility Setup](/hermes/skills/catalog/iannuttall-seo-skills-setup)
- [Claude SEO AI - GEO and AEO Audit Toolkit Setup](/hermes/skills/catalog/soyenriquerocha-claude-seo-ai-setup)
- [GEO Skills - AI Visibility Audit and Fix Suite Setup](/hermes/skills/catalog/cognitic-labs-geoskills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Connect Semrush MCP and confirm the API subscription before installing, since every skill fails without live data.
- Start with technical-seo-audit and keyword-research, the two highest-install skills, for the most common agent tasks.
- Install single skills rather than the whole repo when context budget matters, so the agent loads only the playbook it needs.
- Pair backlink-audit with competitor-gap to turn a competitor's link profile into a recovery plan for your own domain.
- Re-run schema-markup after any content change, since declared JSON-LD drifts when entities change.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
