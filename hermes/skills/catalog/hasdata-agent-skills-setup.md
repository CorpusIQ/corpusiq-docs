---
title: "HasData Agent Skills - Web Data API Skills Setup"
description: "hasdata/agent-skills: 0.1K combined installs across 2 listings; agent skills for HasData web scraping, SERP and structured data APIs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/hasdata-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "web scraping", "serp", "data api"]
---

# HasData Agent Skills - Setup Guide

**Source:** [hasdata/agent-skills](https://www.skills.sh/hasdata/agent-skills) via skills.sh - 0.1K combined installs across 2 indexed listings; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 15 stars, no LICENSE file, `main` branch, last pushed 2026-12-28, two skills under `skills/` each with a SKILL.md and a references/ folder, 24 files.
**Category:** Web data extraction (HasData SERP, scraper and structured data APIs for search, e-commerce, real-estate, travel, jobs, maps and video)
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 2 Warn, 0 Fail.

HasData's official collection of agent skills teaches coding agents how to call the HasData platform (a cloud service for extracting public web data) from real code without guessing endpoints, parameter shapes or response schemas. The two skills cover the API and the CLI respectively.

The hasdata skill wires HasData APIs into Python, TypeScript or Go code, covering scraping, every SERP and scraper API (Google, Bing, Amazon, Zillow, Redfin, Airbnb, Booking, Yelp, Indeed, Glassdoor, Instagram, Shopify, YouTube), and the async scraper job lifecycle. The hasdata-cli skill drives the same APIs from the terminal with subcommand flags and jq.

## Installation

Install both skills with the skills CLI, or install them as a Claude Code plugin:

```bash
npx skills add hasdata/agent-skills
```

```text
/plugin marketplace add https://github.com/HasData/agent-skills
/plugin install hasdata@hasdata-agent-skills
/plugin install hasdata-cli@hasdata-agent-skills
```

A HasData account and API key (stored in `HASDATA_API_KEY`) are prerequisites; the hasdata-cli skill also needs the HasData CLI installed and configured.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| hasdata | 53 | Wire HasData APIs into code (Python, TypeScript, Go): scrape any public page, run SERP and AI-mode search, pull structured data and run async scraper jobs. |
| hasdata-cli | 48 | Real-time data lookups from the terminal via the hasdata CLI with the same APIs, piped through jq. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Web data extraction has a long tail of endpoint paths, parameter shapes and response schemas that agents routinely get wrong. These skills encode that surface so an agent calls HasData from real code instead of guessing, with schemas verified against the live API.

The two-skill split matters for builders: pick hasdata when writing an application or service that calls the API, and hasdata-cli when scripting in bash or doing quick interactive lookups. Progressive references under each skill keep the entry SKILL.md short and let the agent load only the reference a given task needs.

## Usage

| You say | What happens |
|---|---|
| "Scrape this URL and summarize it" | Loads hasdata and calls the scrape endpoint for HTML, markdown or AI-extracted JSON. |
| "Get current prices for these products" | Loads hasdata and pulls Amazon or Shopify data with the scraper APIs. |
| "Find sold comps for this property" | Loads hasdata and queries Zillow or Redfin listings and sold comparables. |
| "What are the reviews for this employer?" | Loads hasdata and pulls Indeed or Glassdoor data. |
| "Watch this price over time" | Loads hasdata and runs an async scraper job with polling. |
| "Quick search from my terminal" | Loads hasdata-cli and runs a subcommand piped through jq. |

## Verification

Confirm both skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/HasData/agent-skills/main/skills/hasdata/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/HasData/agent-skills/main/skills/hasdata-cli/SKILL.md | head -8
```

After installing, check the skills are present in the agent's skills directory and read each SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| hasdata | Pass | Pass | Warn |
| hasdata-cli | Pass | Pass | Warn |

The sample covers both 2 of 2 indexed listings, with 4 Pass, 2 Warn and 0 Fail across the three scanners. Both Warn cells are Snyk findings; Gen Agent Trust Hub and Socket pass on both skills.

## Limitations

- Snapshot data, verified 2026-12-28: 101 combined installs across 2 indexed listings; 15 GitHub stars; no LICENSE file; last pushed 2026-12-28. Counts drift over time.
- The repository carries no LICENSE file, so treat the skills as source without an explicit reuse grant.
- The skills require a HasData account and API key; most API calls are paid and billed through the account.
- The hasdata-cli skill additionally needs the HasData CLI installed and configured.

## Related

- [Scrapfly Skills - Web Scraping Suite Setup](/hermes/skills/catalog/scrapfly-skills-setup)
- [Oxylabs Agent Skills - Web Scraping Suite Setup](/hermes/skills/catalog/oxylabs-agent-skills-setup)
- [Apify Agent Skills - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/apify-agent-skills-setup)
- [OpenWeb Ninja Skills - Universal Scraper API Setup](/hermes/skills/catalog/openweb-ninja-openwebninja-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Set HASDATA_API_KEY before invoking either skill so calls do not fail on the first run.
- Pick hasdata for application code and hasdata-cli for one-off shell lookups.
- Load references only for the vertical you need (e-commerce, real-estate, jobs, travel) to keep context small.
- For long-running crawls, use the async scraper job lifecycle instead of blocking on a synchronous scrape.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
