---
title: "Google Maps Scraper Kit - Local Lead Lists Setup"
description: "mahanaicoach/google-maps-scraper-kit: 0.8K combined installs across 1 listing; local Google Maps lead scraper with CSV output."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mahanaicoach-google-maps-scraper-kit-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "google maps", "lead generation", "web scraping", "local data"]
---

# Google Maps Scraper Kit - Setup Guide

**Source:** [mahanaicoach/google-maps-scraper-kit](https://www.skills.sh/mahanaicoach/google-maps-scraper-kit) via skills.sh - 0.8K combined installs across 1 indexed listing; first seen Dec 16, 2026 (morning sweep)
**GitHub:** 2,844 stars, AGPL-3.0 license, `master` branch (not `main`), last pushed 2026-12-04, skill at `.claude/skills/google-maps-scraper/SKILL.md`; the engine and CLI scripts ship in the same repo.
**Category:** Google Maps lead generation and local data scraping
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

`mahanaicoach/google-maps-scraper-kit` is a free, open-source Google Maps scraper for lead generation that runs entirely on your own machine. Name a business type and a city and it returns an outreach-ready CSV of local businesses: name, phone, email, website, category, address, rating and review count, plus social profile links. No API key, no SaaS credits, and scraped data never leaves the machine.

The repo ships a Claude Code skill (plus four slash commands) that teaches an agent to run the kit's own engine and CLI instead of hand-building API calls. The same engine is driven from the terminal or Docker, exposing a REST API on localhost:8080.

## Installation

Requires Python 3.9 or newer and Google Chrome (or Chromium, Edge or Brave). Clone the repo, start the engine, then run a scrape:

```bash
git clone https://github.com/Mahanaicoach/google-maps-scraper-kit.git
cd google-maps-scraper-kit
python3 scripts/engine.py start
python3 scripts/scrape.py "coffee shops in Austin TX" 30.2672 -97.7431 --depth 2
```

Prefer Docker? Replace the third line with `docker compose up -d`. On Windows, type `py` instead of `python3`. Stop the engine with `python3 scripts/engine.py stop`.

To let an agent drive the kit, install the skill into any Agent Skills-compatible tool:

```bash
npx skills add mahanaicoach/google-maps-scraper-kit
```

This installs the skill file only; the engine and `scripts/scrape.py` ship with the kit, so the agent first asks you to install it (per the Quick start) and then works from its folder.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| google-maps-scraper | 807 | Turns a business type and a place into a clean CSV of local businesses by driving the kit's own Google Maps engine locally (Python plus a headless Chrome, or Docker) as a REST API on localhost:8080. Returns 8 lead fields plus social profiles by default, row filters, or all 36 raw fields. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The skill is a complete operating manual for a real scraping engine rather than a prompt that asks a chat model to scrape. A chat AI asked to scrape Google Maps hits a consent wall and JavaScript-rendered pages and returns near zero structured rows; this skill points the agent at the kit's local engine and CLI, which return structured CSV.

The engine is agent-native: it exposes a REST API bound to 127.0.0.1, the agent runs `scripts/scrape.py` in the background and reports row counts and file paths, and the skill bakes in rate-limit and data-handling guardrails. Social and tech enrichment run in code with zero AI tokens, which matters for cost-conscious agent pipelines.

Because the kit runs locally with no API key and no data egress, lead-generation agents can operate without SaaS credits or sending prospect data off the machine.

## Usage

| You say | What happens |
|---|---|
| "Scrape gyms in Miami and give me phones, emails and websites" | The agent checks the engine is up, starts it if not, runs scripts/scrape.py, and returns a clean table of the 8 lead fields plus the CSV file. |
| "/scrape dentists in Denver CO --depth 5" | Runs one scrape and returns a clean table and CSV. |
| "/scrape-batch keywords.txt --city Denver, CO" | Runs many keyword queries as one job into one CSV. |
| "/scrape-setup" | Starts the engine and runs a health check. |
| "Find businesses without a website" | Runs with --no-website to list businesses that still need a site. |
| "Scrape restaurants in Manhattan past Google's 120 cap" | Runs with --grid 3 (or --deep-scan) to split the city into tiles and dedupe on place_id. |

## Verification

Probe the skill before installing. The SKILL.md returns 200 on the `master` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/Mahanaicoach/google-maps-scraper-kit/master/.claude/skills/google-maps-scraper/SKILL.md | head -20
```

The skill file lives under `.claude/skills/google-maps-scraper/` and the engine under `engine/` and `scripts/`. Confirm the engine CLI is present in the current tree before wiring the skill in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| google-maps-scraper | Pass | Pass | Fail |

The sample covers 1 of 1 indexed listings.

The single sampled skill passes the Gen Agent Trust Hub and Socket scanners but carries a Fail from Snyk; that Fail cell is what drops this suite to Orange rather than Green. Re-check the Snyk verdict on skills.sh before production use.

## Limitations

- Snapshot data, verified 2026-12-16: 807 combined installs across 1 indexed listing; 2,844 GitHub stars; AGPL-3.0; last pushed 2026-12-04. Counts drift over time.
- AGPL-3.0 is a network-copyleft license: if you run or offer the kit as a hosted or shared service, you must publish your changes under the same license. A commercial license (COMMERCIAL.md) exists for closed, hosted or white-label use.
- The repo's default branch is `master`, not `main`; keep `master` in any raw fetch or clone URL.
- Scraping Google Maps is against Google's Terms of Service, and phone numbers and emails are personal data; follow GDPR, CCPA and LGPD before outreach, and expect temporary IP rate limits on heavy use.
- Google caps a search at roughly 120 results; going past it needs `--grid` or `--deep-scan`, which are slower and more likely to trip rate limits.
- Installing the skill via skills.sh brings only the skill file; the engine and CLI must be installed separately from the repo.

## Related

- [Apify Ultimate Scraper](/hermes/skills/catalog/apify-ultimate-scraper-setup)
- [Apify Growth Skills - Lead Gen and Brand Monitoring](/hermes/skills/catalog/apify-growth-skills-setup)
- [ScraperAPI Skills - Web Scraping and Proxy Suite](/hermes/skills/catalog/scraperapi-skills-setup)
- [Instagram Scraper Skill - Social Data Extraction](/hermes/skills/catalog/skillify-instagram-scraper-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start at `--depth 5` and raise only when needed; run one job at a time to avoid rate limits.
- Use `--no-socials` and `--no-email` for a fast skeleton run, then re-run with enrichment on the leads you keep.
- Add `--tech` to flag who already pays for Meta or Google ads and rank leads by intent_score.
- Add `--exclude earlier.csv` on weekly re-runs so only new leads come back.
- Keep `master` as the branch in clone, raw fetch and update commands; the README links all point at `master`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
