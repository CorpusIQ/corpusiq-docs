---
title: "Crawlora Agent Skills - Public Web Data Research"
description: "crawlora-org/crawlora-skills: 4.2K combined installs. Public web data research skills for search, e-commerce, social and finance via the Crawlora API."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/crawlora-skills-setup/"
robots: "index,follow"
last_updated: "2026-11-28"
tags: ["hermes skill", "agent skill", "skill setup", "web research", "public data", "e-commerce"]
---

# Crawlora Agent Skills - Setup Guide

**Source:** [crawlora-org/crawlora-skills](https://www.skills.sh/crawlora-org/crawlora-skills) via skills.sh - 4.2K combined installs across 96 indexed listings; first seen Nov 28 2026 (evening sweep)

**GitHub:** [Crawlora-org/crawlora-skills](https://github.com/Crawlora-org/crawlora-skills) - 1 star, MIT license, branch main, last pushed 2026-11-29; each skill lives under `skills/<name>/SKILL.md` with a `reference/endpoints.md` and a `scripts/crawlora.sh` helper beside it.

**Category:** Structured public web data research - search, e-commerce, social, finance, app stores, media and reviews via the Crawlora REST API

**Quality Tier:** 🟡 Yellow - MIT license but only 1 star, and 19 of the 20 sampled listings carry a Warn on Snyk (crawlora-datasets is the sole all-Pass listing); no Fails across the sample.

Crawlora Agent Skills is a repository of ready-to-install Agent Skills that teach any coding agent (Claude Code, Codex, Cursor, Copilot) how to fetch structured public web data through the Crawlora REST API, getting clean JSON instead of HTML to parse. Each skill is a standalone SKILL.md backed by a small curl helper that hits https://api.crawlora.net/api/v1 with a CRAWLORA_API_KEY, so there is no MCP setup required to install one skill and go. The suite spans search engines, marketplaces, social platforms, finance, maps, app stores, media and reviews.

The skills.sh index lists 96 skills at 4,199 combined installs, while the repository ships 177 installable skills and the Claude Code marketplace bundle carries 139. The three biggest bundles (product-price-research, social-media-research and job-market-research) also ship as narrower per-platform skills covering the same endpoints. Install counts sit in a flat 38 to 56 band because one unit install fetches the set, a shape of the index rather than a defect.

## Installation

The README installs skills with the skills CLI, or adds the repo as a Claude Code, Codex or Cursor plugin. Install one skill, several, or everything straight from the repo:

```bash
# one skill
npx skills add github.com/Crawlora-org/crawlora-skills --skill youtube-research

# several
npx skills add github.com/Crawlora-org/crawlora-skills \
  --skill product-price-research --skill serp-keyword-research \
  --skill topic-demand-validation \
  --skill football-match-performance-analysis \
  --skill reddit-stock-sentiment-research

# everything
npx skills add github.com/Crawlora-org/crawlora-skills --all
```

Then set your key once:

```bash
export CRAWLORA_API_KEY=your-crawlora-api-key
```

Claude Code plugin marketplace:

```text
/plugin marketplace add Crawlora-org/crawlora-skills
/plugin install crawlora-skills@crawlora-skills
```

Codex plugin (bundles every skill under a single crawlora plugin):

```bash
codex plugin marketplace add Crawlora-org/crawlora-skills
codex plugin add crawlora@crawlora
export CRAWLORA_API_KEY=your-crawlora-api-key
```

The repo root is also a Cursor plugin (.cursor-plugin/plugin.json): skills load from skills/, and mcp.json registers the hosted Crawlora MCP server using ${env:CRAWLORA_API_KEY}. A free Crawlora API key (2,000 credits a month, no card) is available at crawlora.net; billing is pay-on-success, so only 2xx responses are charged.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| product-price-research | 56 | Find products, compare prices and sellers, track listings and pull marketplace reviews across Amazon, eBay, AliExpress and other retailers. |
| job-market-research | 56 | Search job postings and hiring signals across Indeed, company career sites and ATS boards (Greenhouse, Lever, Workday and more), plus Upwork and Fiverr gigs. |
| fiverr-research | 55 | Search Fiverr gigs by keyword, compare packages and pricing, and vet a seller's profile and ratings. |
| movie-tv-research | 54 | Pull movie and TV metadata, cast, ratings, reviews, streaming availability and box-office numbers across IMDb, TMDB and more. |
| upwork-research | 53 | Search Upwork job postings and research a freelancer's rate, Job Success Score and feedback. |
| travel-hotel-research | 53 | Search and compare hotels, flights, attractions and live events across Booking.com, Expedia, Airbnb and Ticketmaster. |
| indeed-research | 52 | Search Indeed postings by keyword and location and fetch a specific job's full detail. |
| social-media-research | 51 | Read public profiles, posts and trends across Instagram, TikTok, X, LinkedIn, Facebook, Reddit and more. |
| resale-secondhand-research | 51 | Compare secondhand and resale listings, sellers and sale history on Poshmark, Etsy, StockX and similar marketplaces. |
| restaurant-food-delivery-research | 50 | Pull restaurant reviews, reservations, delivery menus and grocery search via Yelp, OpenTable, DoorDash and Instacart. |
| crawlora | 48 | Umbrella catalog skill: fetch structured public data from Crawlora's hosted API, including broad search, bounded crawls and durable cross-corpus research jobs. |
| x-research | 48 | Read public X profiles, posts and engagement without scraping x.com or the paid X API. |
| facebook-research | 48 | Search Facebook Marketplace listings and look up public Page details and follower counts. |
| app-review-mining | 48 | Mine App Store and Google Play data: app details, reviews, ratings, rankings and similar apps for ASO research. |
| reddit-research | 47 | Read public Reddit posts, comments, communities and trends, with optional buying-intent lead discovery. |
| pinterest-research | 47 | Research Pinterest profiles, boards, pins and keyword search results. |
| finance-markets-research | 47 | Research stocks, crypto, SEC filings, insider and congressional trading, and private-market profiles. |
| anime-manga-research | 47 | Research anime and manga titles: detail, characters, staff, recommendations, rankings and airing schedules. |

The remaining 78 indexed listings range from 38 to 46 installs. The full index stays flat between 38 and 56 installs because one unit install fetches the set, a shape of the index rather than a defect.

## Why This Matters for Hermes Agents

Crawlora Agent Skills is a clean reference for the vendor-API skill pattern: each skill is one SKILL.md plus a generated reference file and a shared curl helper, all regenerated from a vendored endpoint catalog (scripts/tools.json), so a Hermes builder can copy the layout for a suite of its own. The distribution story spans every major runtime through one skills CLI command, a Claude Code plugin marketplace, a Codex plugin and a Cursor plugin, which is a useful multi-agent install matrix to study. The bundle-plus-per-platform structure is instructive too: three broad bundles (product-price-research, social-media-research, job-market-research) ship alongside narrower single-platform skills over the same endpoints, so users can trade breadth against scope. The security posture is a cautionary one, with 19 of 20 sampled listings carrying a Snyk Warn, a reminder to re-check auditors before wiring an API-keyed skill into a production agent. Finally, the flat install band shows how a set-fetch index reads, where the whole catalog is the unit of adoption rather than any single skill.

## Usage

| You say | What happens |
|---|---|
| "Find standing desks under $300 on Amazon and Walmart" | Uses product-price-research to search and compare prices and sellers across marketplaces. |
| "What is this YouTube video's transcript?" | Uses youtube-research to pull a timestamped transcript and video metadata. |
| "Is anyone hiring senior Rust engineers near Austin?" | Uses job-market-research or indeed-research to search postings across Indeed and ATS boards. |
| "What are people saying about our brand on Reddit this week?" | Uses reddit-research or social-media-research to read public posts and trends. |
| "Where can I stream this movie and how is it rated?" | Uses movie-tv-research to pull ratings, reviews and streaming availability. |
| "What does this X account post about?" | Uses x-research to read a public profile's posts and engagement. |
| "Vet this Fiverr freelancer before hiring" | Uses fiverr-research to pull gig detail plus a seller's profile and ratings. |

## Verification

The skills live under skills/<name>/SKILL.md on branch main. Fetch one directly to review its frontmatter and instructions before installing:

```bash
curl -sL https://raw.githubusercontent.com/Crawlora-org/crawlora-skills/main/skills/product-price-research/SKILL.md
```

After a clone, confirm the catalog and a skill's generated reference:

```bash
git clone --depth 1 https://github.com/Crawlora-org/crawlora-skills.git /tmp/crawlora-skills
ls /tmp/crawlora-skills/skills/ | wc -l
cat /tmp/crawlora-skills/skills/product-price-research/reference/endpoints.md
```

The skills directory holds 177 installable skill folders. Each skill's reference/endpoints.md lists the exact endpoints, methods and params it uses, and the scripts/crawlora.sh helper in each skill wraps a GET or POST call to https://api.crawlora.net/api/v1.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| product-price-research | Pass | Pass | Warn |
| job-market-research | Pass | Pass | Warn |
| fiverr-research | Pass | Pass | Warn |
| movie-tv-research | Pass | Pass | Warn |
| upwork-research | Pass | Pass | Warn |
| travel-hotel-research | Pass | Pass | Warn |
| indeed-research | Pass | Pass | Warn |
| social-media-research | Pass | Pass | Warn |
| resale-secondhand-research | Pass | Pass | Warn |
| restaurant-food-delivery-research | Pass | Pass | Warn |
| crawlora | Pass | Pass | Warn |
| x-research | Pass | Pass | Warn |
| facebook-research | Pass | Pass | Warn |
| app-review-mining | Pass | Pass | Warn |
| reddit-research | Pass | Pass | Warn |
| pinterest-research | Pass | Pass | Warn |
| finance-markets-research | Pass | Pass | Warn |
| anime-manga-research | Pass | Pass | Warn |
| crawlora-datasets | Pass | Pass | Pass |
| youtube-research | Pass | Pass | Warn |

This guide is Yellow because 19 of the 20 sampled listings carry a Warn on Snyk and none carries a Fail; crawlora-datasets is the only listing to pass all three auditors. 76 of the 96 indexed listings were not sampled.

## Limitations

- Snapshot data, verified 2026-11-28: 4,199 combined installs across 96 indexed listings; 1 GitHub star; MIT license; last pushed 2026-11-29. Counts drift over time.
- The repository ships 177 installable skills (139 in the Claude Code bundle) but the skills.sh index lists only 96, so the install figures cover a fraction of the catalog.
- Install counts sit flat between 38 and 56 across the index because one unit install fetches the set, so single-skill adoption is not a meaningful signal here.
- Every skill needs a CRAWLORA_API_KEY and calls may consume credits (free tier of 2,000 credits a month, no card; billing is pay-on-success with only 2xx responses charged), so the hosted API is the cost center to watch.
- Only 20 of the 96 indexed listings carry security verdicts; the other 76 were not sampled.

## Related

- [Apify Agent Skills - Web Scraping for Hermes Setup](/hermes/skills/catalog/apify-agent-skills-setup)
- [Bright Data Agent Skills - Web Scraping & Research Setup](/hermes/skills/catalog/brightdata-agent-skills-setup)
- [Ecommerce Skill Catalog - Marketplace Scraper Skills](/hermes/skills/catalog/ecommerce-skill-catalog-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Review a skill's SKILL.md and its reference/endpoints.md before installing: the reference lists the exact endpoints, methods and params the skill uses, so you know what the agent can call.
- Install only what you need. The per-platform skills (amazon-research, ebay-research and the like) cover one platform each, while the bundles span many; both hit the same underlying endpoints.
- Set CRAWLORA_API_KEY once in the environment your agent launches from. Every skill's curl helper reads it, so the key never needs to go into the SKILL.md.
- After the API catalog changes, regenerate the references with node scripts/generate.mjs and lint with node scripts/validate.mjs.
- For agent-native MCP tools instead of skill files, add the hosted server separately (codex mcp add crawlora --url https://mcp.crawlora.net/mcp) from the crawlora-mcp repo.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
