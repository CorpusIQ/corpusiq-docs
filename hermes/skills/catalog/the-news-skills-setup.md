---
title: "The News Skills - Agent Headline API Setup"
description: "sfkislev/the-news: 17.3K combined installs. A newsstand skill giving agents API access to current main headlines across 20 countries."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/the-news-skills-setup/"
robots: "index,follow"
last_updated: "2026-11-29"
tags: ["hermes skill", "agent skill", "skill setup", "news", "headlines", "api"]
---

# The News Skills - Setup Guide

**Source:** [sfkislev/the-news](https://www.skills.sh/sfkislev/the-news) via skills.sh - 17.3K combined installs across 1 indexed listing; first seen 2026-11-29 (Nov 29 evening sweep)

**GitHub:** [sfkislev/the-news](https://github.com/sfkislev/the-news) - 17 stars, MIT license, branch main, last pushed 2026-07-01; a 21-file tree with SKILL.md at the repo root, a ClawHub copy under clawhub/, a screenshot, and an embedding-experiments/ directory of tuning scripts.

**Category:** News - a newsstand skill that gives agents API access to current main headlines across 20 countries

**Quality Tier:** 🟡 Yellow - Gen Agent Trust Hub and Socket pass on the one sampled listing, but Snyk carries a Warn.

The repository ships one skill, the-news, that gives an agent API access to the current main headlines of hundreds of newspapers across 20 countries. skills.sh lists one listing at 17,312 installs. It is the agent-facing version of The Hear (thehear.org), a nonprofit headline dashboard and archive, and the endpoint is public, read-only, and needs no API key. The API has a live mode updated in near real time and an archive mode that fetches the headlines from any past UTC timestamp.

## Installation

The README gives a single install command:

```bash
npx skills add sfkislev/the-news
```

The skill body sits at the repo root as SKILL.md, with a second copy under clawhub/ for the ClawHub platform. No account or API key is required; the endpoint is public and read-only.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| the-news | 17,312 | Give agents API access to current main headlines across 20 countries, with a live mode and an archive mode, timestamped JSON per source, and AI overviews for context. |

Every indexed listing appears in the table above.

## Why This Matters for Hermes Agents

This skill replaces ad-hoc web fetching for news orientation with a single structured call. One request per country returns the front-page lead of each outlet as clean, timestamped JSON, so a Hermes agent gets a consistent multi-source snapshot without scraping scattered articles or inheriting a search engine's selection bias. The two modes are the useful part: live mode for what is happening now, and archive mode for any past UTC timestamp, which turns the API into a micro-historical dataset a research agent can query in retrospect.

The README's reading guidance is worth copying into any news-facing agent prompt: treat raw headlines as the source of truth and the AI overviews as an interpretive layer, remember that a front-page lead is an editorial choice as much as a fact, and treat the whole thing as a multi-source entry point rather than final verification of a claim.

## Usage

| You say | What happens |
|---|---|
| "What's going on in Germany right now?" | Calls the current snapshot for germany and highlights the dominant stories. |
| "What happened yesterday night in Israel?" | Calls the archive endpoint with a UTC timestamp and answers from that snapshot. |
| "How did the story mix in Turkey change over three days?" | Calls daily-overviews for the date range and summarizes the day-by-day movement. |

## Verification

The skill body sits at the repo root as SKILL.md, and the API detail lives in README.md; both return 200 on the main branch:

```bash
curl -sL https://raw.githubusercontent.com/sfkislev/the-news/main/SKILL.md
curl -sL https://raw.githubusercontent.com/sfkislev/the-news/main/README.md
```

The endpoint is public and read-only, so once installed you can confirm it directly with any country key such as germany or us.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| the-news | Pass | Pass | Warn |

The one Warn sits on Snyk for the single sampled listing; Gen Agent Trust Hub and Socket pass. That Warn is the reason the tier above is Yellow rather than Green. The skill itself is a SKILL.md that only calls a public read-only endpoint, so the Warn is worth a re-check rather than a blocker.

## Limitations

- Snapshot data, verified 2026-11-29: 17,312 combined installs across 1 indexed listing; 17 GitHub stars; MIT; last pushed 2026-07-01. Counts drift over time.
- The API is a third-party public endpoint (thehear.org), so availability and source mix are outside the repo's control.
- The skill's archive mode only goes back as far as each country's earliest archive date, which varies by country.
- The AI overviews are model-generated and should not be treated as the source of truth; the raw headlines are.
- The tree carries a handful of stray files alongside the skill and the embedding-experiments scripts, none of which are described in the README.

## Related

- [News Aggregator Skill - Multi-Source News Digest](/hermes/skills/catalog/news-aggregator-skill-setup)
- [Newsjack Skills - Setup Guide](/hermes/skills/catalog/newsjack-setup)
- [Brave Search Skills - Web Grounding for Agents](/hermes/skills/catalog/brave-search-skills-setup)
- [Tavily Search - Official LLM-Optimized Web Search CLI](/hermes/skills/catalog/tavily-search-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer the archive mode with an explicit UTC timestamp when you need a repeatable, citable snapshot.
- Treat the response as a multi-source entry point, not final verification; follow the links for the full articles.
- Remember that raw headlines are the source of truth and the AI overviews are context, not fact.
- No API key is required, so the skill works in restricted environments that block authenticated services.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
