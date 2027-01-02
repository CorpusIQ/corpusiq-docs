---
title: "XCrawl Skills - Web Data API Skill Suite Setup"
description: "xcrawl-api/xcrawl-skills: 1.4K combined installs across 5 listings; API-first web data skills for search, scraping, URL mapping and crawling."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/xcrawl-api-xcrawl-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "web scraping", "crawling", "search", "data extraction"]
---

# XCrawl Skills - Setup Guide

**Source:** [xcrawl-api/xcrawl-skills](https://www.skills.sh/xcrawl-api/xcrawl-skills) via skills.sh - 1.4K combined installs across 5 indexed listings; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 442 stars, no LICENSE file, main branch, last pushed 2026-03-20, one skill per folder under `skills/` with a shared README in English and Chinese, 8 files.
**Category:** Web data infrastructure skills for search, scraping, URL mapping and site crawling
**Quality Tier:** 🟡 Yellow. 5 of 5 sampled skills, 3 scanners each: 10 Pass, 5 Warn, 0 Fail.

XCrawl is a web data infrastructure product for search, scraping, URL mapping and site crawling. This repository provides production-oriented skill definitions that help agents call the XCrawl API consistently, with request and response parameter documentation, cURL and Node examples, and a shared cross-agent contract for multi-agent runtimes.

The five skills map one-to-one to the XCrawl endpoints: an entry skill plus scrape, map, crawl and search. Each skill reads `XCRAWL_API_KEY` from a local `~/.xcrawl/config.json`, and all requests go to `https://run.xcrawl.com`.

## Installation

The README carries no `npx skills add` command; the skills.sh listing command is `npx skills add xcrawl-api/xcrawl-skills`. To use the skills you configure an API key and open the skill you need:

1. Register at `https://dash.xcrawl.com/` and activate the free 1000-credit plan.
2. Create `~/.xcrawl/config.json` with `{"XCRAWL_API_KEY": "<your_api_key>"}`.
3. Open one of `skills/xcrawl/SKILL.md`, `skills/xcrawl-scrape/SKILL.md`, `skills/xcrawl-map/SKILL.md`, `skills/xcrawl-crawl/SKILL.md` or `skills/xcrawl-search/SKILL.md`.

Each skill lists applicable scenarios, request parameters, response parameters, and cURL or Node examples you can run directly.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| xcrawl | 428 | Default XCrawl entry point for direct requests: single-URL fetch, format selection, sync or async, JSON extraction. |
| xcrawl-scrape | 252 | Single-URL extraction and structured data workflows with prompt or json_schema output. |
| xcrawl-search | 231 | Keyword search requests with location and language controls, result analysis, and crawl or scrape follow-up. |
| xcrawl-map | 225 | Site URL discovery, regex filtering, scope estimation and crawl planning before full-site crawling. |
| xcrawl-crawl | 224 | Bulk site crawling, crawler rule design, async status polling and crawl output for downstream workflows. |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

Web data tasks fail for predictable reasons: an agent guesses the endpoint shape, misses the auth header, or polls a job the wrong way. These skills replace that guessing with a fixed contract, so a Hermes agent sends a well-formed request the first time instead of iterating against a live API.

The async pattern matters for long crawls: the crawl and scrape skills document how to start a job, poll its status and read the result, which keeps an agent from blocking on a job that finishes minutes later. The map skill also encourages scoping a crawl before starting it, which saves credits and wall-clock time on large sites.

For builders wiring several agents together, the repository documents a cross-agent contract: inputs normalize to `goal`, `inputs`, `constraints`, `credentials_ref` and `runtime_context`, and outputs normalize to `status`, `request_payload` and `raw_response` (or an async pair). Default behavior is raw passthrough of the upstream API body.

## Usage

| You say | What happens |
|---|---|
| "Scrape this page in sync mode and return markdown plus links" | Loads xcrawl-scrape and issues a single-URL scrape with the chosen format. |
| "Map only the /docs/ URLs under this domain" | Loads xcrawl-map, discovers URLs and applies the scope limit before crawling. |
| "Start a bounded crawl, depth 2, limit 100, and poll until done" | Loads xcrawl-crawl, starts the job and polls its status to completion. |
| "Search in US English for the top 20 results" | Loads xcrawl-search and sends a keyword query with location and language set. |
| "Get this URL as structured JSON" | Loads the xcrawl entry skill and extracts with a prompt or json_schema. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/xcrawl-api/xcrawl-skills/main/skills/xcrawl/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/xcrawl-api/xcrawl-skills/main/skills/xcrawl-scrape/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md for the request and response parameter list.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| xcrawl | Pass | Pass | Warn |
| xcrawl-scrape | Pass | Pass | Warn |
| xcrawl-search | Pass | Pass | Warn |
| xcrawl-map | Pass | Pass | Warn |
| xcrawl-crawl | Pass | Pass | Warn |

The sample covers all 5 indexed listings, with 10 Pass, 5 Warn and 0 Fail across the three scanners; every Snyk cell reads Warn. The repository has no LICENSE file, so confirm licensing before commercial reuse, and remember the skills call a paid API with your key.

## Limitations

- Snapshot data, verified 2027-01-02: 1,360 combined installs across 5 indexed listings; 442 GitHub stars; no LICENSE file; last pushed 2026-03-20. Counts drift over time.
- The repository has no LICENSE file, so the terms of reuse are unspecified.
- All requests need an XCrawl API key from `dash.xcrawl.com`; the skills are read-only wrappers over a paid API.
- The README documents the API contract but no skills CLI install command; install via the skills.sh listing instead.
- The repository has not been pushed since March 2026, so the skill text may lag the live XCrawl API.

## Related

- [Firecrawl Skills - Setup Guide](/hermes/skills/catalog/firecrawl-skills-setup)
- [Firecrawl Workflows - Growth & Research Automation](/hermes/skills/catalog/firecrawl-workflows-setup)
- [Apify Ultimate Scraper](/hermes/skills/catalog/apify-ultimate-scraper-setup)
- [Agent Browser - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/agent-browser-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Configure `~/.xcrawl/config.json` once; every skill reads the same key, so you do not repeat setup per skill.
- Map before you crawl; a scoped crawl costs fewer credits and finishes faster.
- Use async mode for bulk crawls and poll the status instead of blocking on the request.
- Read the response parameters in the skill before parsing, so field names match the live API.
- Keep the raw passthrough default unless a downstream step needs a normalized shape.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
