---
title: "Qiaomu SEO - Search Optimization Skill Setup"
description: "Setup guide for joeseesun/qiaomu-seo: 0.5K combined installs across 1 indexed listing; a Chinese-language SEO audit and optimization skill."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/joeseesun-qiaomu-seo-setup/"
robots: "index,follow"
last_updated: "2026-12-13"
tags: ["hermes skill", "agent skill", "skill setup", "seo", "geo", "ai search"]
---

# Qiaomu SEO - Search Optimization Skill Setup

**Source:** [joeseesun/qiaomu-seo](https://www.skills.sh/joeseesun/qiaomu-seo) via skills.sh - 0.5K combined installs across 1 indexed listings; first seen December 2026 (Dec 13, 2026 evening sweep)

**GitHub:** 487 stars, MIT license, `main` branch, last pushed 2026-08-03. A single-skill repository with SKILL.md at the root plus references/, schemas/, scripts/, reports/ and evals/ supporting the audit and knowledge-validation pipeline.

**Category:** SEO workflow (Chinese-language search optimization)

**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

joeseesun/qiaomu-seo is a Chinese-language SEO agent skill: its README, prompts and reference documents are written in Simplified Chinese, so agents that read Chinese get the full intent, while English-only agents should translate the wording before relying on it. It installs as one skill (qiaomu-seo) through skills.sh, currently at 0.5K combined installs.

The skill is organized around the real search pipeline rather than a title-count, H1-count or keyword-density scorer: crawler access and URL discovery, JavaScript rendering and crawling, indexability, canonical and hreflang handling, page relevance and search intent, internal linking and information architecture, and search performance measurement. Every conclusion is labeled as direct observation, reasonable inference or missing evidence, and it does not fabricate search volume, keyword difficulty, rankings, traffic or competitor data.

## Installation

Install into Codex, Claude Code, Cursor or any Agent Skills compatible tool:

```bash
npx skills add joeseesun/qiaomu-seo
```

Confirm the skill was discovered after install:

```bash
npx skills add joeseesun/qiaomu-seo --list
```

Prerequisites:

- Node.js installed (check with `node --version`; get the LTS from nodejs.org if missing).
- npm/npx available (check with `npx --version`; it ships with Node.js).
- A client that supports Agent Skills and can read the local skills directory.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| qiaomu-seo | 460 | Audit, diagnose, research, plan, implement, experiment on and verify website SEO across Google, Bing and AI-search surfaces. |

All 1 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

This skill turns a broad SEO workflow into a structured agent pipeline, so a Hermes agent audits and fixes search problems through the same stages a practitioner would follow instead of improvising a checklist. It separates direct observation from inference and missing evidence, which keeps an agent honest about what it can prove versus what it is guessing. Because it covers Google, Bing and AI-search surfaces in one place, an agent can diagnose indexability, traffic drops and keyword-to-page gaps without stitching together several tools.

Note that the skill's instructions and references are in Simplified Chinese, so a Hermes agent that reads Chinese gets the full intent, while an English-only agent can follow the pipeline but should translate prompts before relying on their wording. The shipped validation scripts (validate_skill.py, validate_knowledge.py, validate_audit.py) give a machine-checkable way to confirm the skill and its knowledge registry stay healthy, which matters as official search rules change.

## Usage

| You say | What happens |
|---|---|
| "Crawl and render this site and find why product pages are not indexed by Google." | Checks robots, status codes, rendering, index directives, canonical, sitemap, internal links and Search Console evidence to locate the blocking layer. |
| "Analyze this Search Console export and locate the cause of the 90-day organic traffic drop." | Slices traffic by page, query, country, device, search type and time, separating technical faults from demand shifts, content decay and migration effects. |
| "Do keyword research and a keyword-to-page map for this SaaS." | Studies search intent and topical relationships, generating a keyword-to-page map and content briefs, marking tool metrics it lacks as unknown. |
| "Fix canonical, sitemap, robots and Product JSON-LD for this Next.js project." | Applies minimal code fixes with change records, test results and rollback notes, then verifies the rendered output. |
| "Generate a URL redirect map for a site migration." | Builds a URL inventory and redirect mapping with canonical, hreflang and sitemap consistency checks plus launch monitoring. |
| "Audit AI-search visibility across Google AI Overviews, ChatGPT Search and Perplexity." | Checks access and vendor boundaries separately without promising citations. |

## Verification

Probe the shipped SKILL.md on the `main` branch (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/joeseesun/qiaomu-seo/main/SKILL.md
```

The repository also ships validate_skill.py, validate_knowledge.py and validate_audit.py for local checks after install.

## Security

skills.sh verdicts for sampled skills (verified December 13, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| qiaomu-seo | Pass | Pass | Pass |

The sample covers 1 of the 1 indexed listings.

## Limitations

- Snapshot data, verified Dec 13, 2026: 460 combined installs across 1 indexed listings; 487 GitHub stars; MIT; last pushed 2026-08-03. Counts drift over time.
- The skill's documentation and prompts are in Simplified Chinese, so agents that cannot read Chinese need translation before the wording is fully actionable.
- The repository has been quiet since the August 2026 push, so its registry of 33 official search sources may lag newer search-engine and AI-search changes.
- Audit, diagnose and compare modes default to read-only; the skill only edits code, index controls or live data after explicit authorization.
- It does not cover paid search, App Store Optimization, spammy backlinks, cloaking, keyword stuffing or ranking guarantees.

## Related

- [SEO Skills - Search Console, Audit and AI Visibility Setup](/hermes/skills/catalog/iannuttall-seo-skills-setup)
- [Claude SEO AI - GEO and AEO Audit Toolkit Setup](/hermes/skills/catalog/soyenriquerocha-claude-seo-ai-setup)
- [GEO Skills - AI Visibility Audit and Fix Suite Setup](/hermes/skills/catalog/cognitic-labs-geoskills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install with `npx skills add joeseesun/qiaomu-seo` and confirm discovery with `--list` before trusting the agent's routing.
- Because the prompts are Chinese, add an English trigger layer (or translate the key phrases) if your agent is English-only, so the skill fires reliably.
- Keep audit and diagnose wording read-only; switch to fix or implement phrasing only after you have authorized code or index changes.
- Treat Search Console URL Inspection as the source of truth for index status rather than a `site:` query, which the skill warns is not a complete index report.
- Run validate_knowledge.py with `--strict-stale` when official search rules change, so stale assertions are blocked.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
