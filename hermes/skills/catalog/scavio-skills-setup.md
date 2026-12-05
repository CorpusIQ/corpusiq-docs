---
title: "Scavio Skills - E-Commerce Data API Skills Setup"
description: "scavio-ai/skills: 3,449 combined installs across 96 indexed listings of Scavio web data API skills for structured JSON from 78 platforms."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/scavio-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-05"
tags: ["hermes skill", "agent skill", "skill setup", "web scraping", "e-commerce data", "product data api"]
---

# Scavio Skills - Setup Guide

**Source:** [scavio-ai/skills](https://www.skills.sh/scavio-ai/skills) via skills.sh - 3,449 combined installs across 96 indexed listings; first seen 2026-12-05 (morning sweep).

**GitHub:** [scavio-ai/skills](https://github.com/scavio-ai/skills), 161 stars, MIT license, branch main, last pushed 2026-12-05, not archived. 235 SKILL.md files under skills/<name>/, one per platform, plus 234 platform reference files under skills/scavio/references/ in a 476-file tree.

**Category:** Web Data API Skills - scraper and e-commerce data skills for the Scavio API.

**Quality Tier:** 🟠 Orange - 20 sampled skills carry 12 Snyk Fail cells plus 8 Warn cells.

scavio-ai/skills is a scraper and API skill layer for the Scavio web data API: one API key returns structured JSON from 78 platforms instead of raw HTML. The repository ships 235 SKILL.md files, one per platform (1688, Abercrombie and Hollister, Academy Sports, Ace Hardware, Home Depot, Costco, Target, Walmart and many more), plus an umbrella `scavio` skill that routes to 234 per-platform reference files. Each skill teaches the agent which Scavio endpoints exist for a platform, what parameters they take, what the response looks like, and what each call costs in credits.

Using the skills needs the publisher's API and credentials. The README says every skill reads one environment variable, `SCAVIO_API_KEY`, obtained at scavio.dev; the free tier is 50 credits on signup with no card required, and calls are metered in credits that the skills quote before a paid call.

## Installation

```bash
# Install the umbrella skill (one skill for everything)
npx skills add scavio-ai/skills --skill scavio

# Or pick per-platform skills for the sites you use
npx skills add scavio-ai/skills --skill amazon-product-data --skill google-search-api

# List what is in the repo before installing anything
npx skills add scavio-ai/skills --list

# Set the one API key every skill reads
export SCAVIO_API_KEY=...
```

The README notes that Hermes caps a community skill at 50 files while the umbrella listed 81 at publication, so on Hermes install the per-platform skills instead; its tree now carries 235 files under skills/scavio/.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| scavio | 50 | Umbrella skill covering all 78 platforms through one key; routes each request to the platform reference and quotes the credit cost before a paid call. |
| home-depot-product-data | 47 | Home Depot US and Canada product data: keyword search, item detail with specs, reviews, and per-store prices and stock. |
| target-product-data | 46 | Target.com product data: keyword search, category browsing, TCIN detail, reviews, and in-store stock near a ZIP. |
| costco-product-data | 46 | Costco search and category listings with per-warehouse shelf price and stock, online vs in-warehouse prices, gas, and deals. |
| walmart-product-data | 45 | Walmart search, item detail, reviews, buy-box offers, marketplace storefronts, and store-targeted results. |
| twitch-api | 45 | Twitch channel profile and live status, VODs, stream schedule, and clip-to-MP4 resolution. |
| google-search-api | 45 | Full Google SERP as structured JSON plus a drop-in Google Custom Search JSON API replacement. |
| booking-com-hotel-data | 45 | Booking.com hotel data: destination search, per-property detail with rooms and rates, and guest reviews with subscores. |
| youtube-data-api | 44 | YouTube search, video metadata, comments, transcripts, related videos, and channel info. |
| tiktok-scraper-api | 44 | TikTok scraper: profiles, videos, comments, hashtags, sounds, charts, and follower and following walks. |
| aliexpress-product-data | 44 | AliExpress search, category browse, product detail with SKU variants, and seller storefronts. |
| meta-ad-library-api | 43 | Meta Ad Library search by keyword or page id, returning ad creative, run dates, and spend on political and issue ads. |
| indeed-jobs-api | 43 | Indeed job search by keyword and location, plus full postings, employer profiles, and employee reviews. |
| google-news-api | 43 | Google News headlines by keyword or topic, returning title, source, date, link, and thumbnail. |
| google-maps-api | 43 | Google Maps places, place detail, reviews, and a local-SEO geo-grid for ranking checks. |
| google-hotels-api | 43 | Google Hotels search with nightly rates, ratings, and per-property booking-site vendor prices. |
| glassdoor-salary-data | 43 | Glassdoor salary percentiles, employer profiles, and reviews after resolving a company to an id. |
| ebay-product-data | 43 | eBay live listings, full listing detail, and seller feedback and location. |

The remaining 78 indexed listings range from 23 to 42 installs.

## Why This Matters for Hermes Agents

For a Hermes agent this is a broad structured-data layer: one API key returns clean JSON from 78 platforms instead of raw HTML, so the agent skips writing per-site scrapers. Each skill teaches the agent which Scavio endpoints exist, what parameters they take, what the response looks like, and what each call costs in credits, so the agent can call the API correctly without an integration. The umbrella `scavio` skill keeps a single description in context and loads platform detail only when a platform is used, while the per-platform skills split the same content for projects that touch two or three sites. On Hermes the README recommends the per-platform skills, because Hermes caps a community skill at 50 files and the umbrella listed 81 at publication (the tree now carries 235 files). Every skill reads the same `SCAVIO_API_KEY`, so a single secret unlocks the whole catalog. The skills quote the credit cost before a paid call and handle 402 and 429 responses, which keeps the agent honest about spend.

## Usage

| You say | What happens |
|---|---|
| "Search Google for X and return the full SERP" | google-search-api returns organic results, ads, knowledge graph, AI Overview, and People Also Ask as JSON. |
| "Get the current price of this product at Home Depot" | home-depot-product-data returns search, item specs, reviews, and per-store price and stock. |
| "Pull this TikTok creator's videos and comments" | tiktok-scraper-api reads profiles, videos, comments, hashtags, sounds, and charts. |
| "Find jobs for X in Y" | indeed-jobs-api searches by keyword, location, and radius, and returns full postings and salary. |
| "What is this YouTube video's transcript?" | youtube-data-api returns metadata, comments, transcripts, and related videos. |
| "Compare hotel prices for my trip" | booking-com-hotel-data searches a destination and stay for nightly prices and reviews. |
| "How much will this call cost?" | The scavio umbrella quotes the credit cost before a paid call and handles 402 and 429. |

## Verification

```bash
# Confirm a skill landed
ls ~/.claude/skills/scavio/SKILL.md

# Fetch the raw umbrella SKILL.md at the pinned branch
curl -s https://raw.githubusercontent.com/scavio-ai/skills/main/skills/scavio/SKILL.md | head -n 5

# Confirm the README install and setup contract
curl -s https://raw.githubusercontent.com/scavio-ai/skills/main/README.md | head -n 5
```

## Security

skills.sh verdicts for sampled skills (verified Dec 5, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| scavio | Pass | Pass | Fail |
| home-depot-product-data | Pass | Pass | Warn |
| target-product-data | Pass | Pass | Fail |
| costco-product-data | Pass | Pass | Fail |
| walmart-product-data | Pass | Pass | Fail |
| twitch-api | Pass | Pass | Warn |
| google-search-api | Pass | Pass | Warn |
| booking-com-hotel-data | Pass | Pass | Warn |
| youtube-data-api | Pass | Pass | Fail |
| tiktok-scraper-api | Pass | Pass | Fail |
| aliexpress-product-data | Pass | Pass | Fail |
| meta-ad-library-api | Pass | Pass | Warn |
| indeed-jobs-api | Pass | Pass | Fail |
| google-news-api | Pass | Pass | Warn |
| google-maps-api | Pass | Pass | Warn |
| google-hotels-api | Pass | Pass | Fail |
| glassdoor-salary-data | Pass | Pass | Fail |
| ebay-product-data | Pass | Pass | Fail |
| zillow-property-data | Pass | Pass | Fail |
| twitter-scraper-api | Pass | Pass | Warn |

Of the 60 sampled cells, 40 are Pass, 8 are Warn, and 12 are Fail, with the Fail verdicts on scavio, target-product-data, costco-product-data, walmart-product-data, youtube-data-api, tiktok-scraper-api, aliexpress-product-data, indeed-jobs-api, google-hotels-api, glassdoor-salary-data, ebay-product-data, and zillow-property-data.

## Limitations

- Snapshot data, verified 2026-12-05: 3,449 combined installs across 96 indexed listings; 161 GitHub stars; MIT license; last pushed 2026-12-05. Counts drift over time.
- Every skill needs a Scavio API key (`SCAVIO_API_KEY`) and calls are metered in credits; the free tier is 50 credits on signup with no card required.
- The umbrella skill was 81 files at README publication and its tree now carries 235, both above the Hermes 50-file cap for community skills, so on Hermes install the per-platform skills instead.
- 12 of the 20 sampled skills carry a Snyk Fail verdict, so vet the specific skills you enable before production use.
- The security verdicts sample only 20 of 96 indexed listings; the remaining 76 are not individually scanned here.

## Related

- [Bright Data Agent Skills - Web Scraping & Research Setup](/hermes/skills/catalog/brightdata-agent-skills-setup) - web scraping and research skills.
- [Apify Ultimate Scraper](/hermes/skills/catalog/apify-ultimate-scraper-setup) - scraper platform skills.
- [Nexscope E-Commerce Skills - Shopify, Etsy, TikTok](/hermes/skills/catalog/nexscope-ecommerce-skills-setup) - e-commerce platform skills.
- [Skills Catalog](/hermes/skills/catalog)

## Pro Tips

- Install the umbrella `scavio` skill once to cover all 78 platforms, but on Hermes install per-platform skills instead, since the umbrella exceeds the 50-file cap.
- Set `SCAVIO_API_KEY` once; every skill reads the same key, so a single secret unlocks the whole catalog.
- Run `npx skills add scavio-ai/skills --list` to inspect the repo before installing anything.
- The umbrella quotes credit cost before a paid call and handles 402 and 429, so watch for those responses to stay inside the credit budget.

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
