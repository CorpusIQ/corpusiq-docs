---
title: "OpenWeb Ninja Skills - Universal Scraper API Setup"
description: "openweb-ninja/openwebninja-skills: 0.5K combined installs across 2 listings; scrape 53 public APIs for leads, jobs, products and reviews."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/openweb-ninja-openwebninja-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "scraping", "lead generation", "api", "data extraction"]
---

# OpenWeb Ninja Skills - Setup Guide

**Source:** [openweb-ninja/openwebninja-skills](https://www.skills.sh/openweb-ninja/openwebninja-skills) via skills.sh - 0.5K combined installs across 2 indexed listings; first seen Dec 17, 2026 (morning sweep)
**GitHub:** 5 stars, MIT license, `main` branch, last pushed 2026-12-04, two skills at `openwebninja/SKILL.md` and `openwebninja-universal-scraper/SKILL.md` with a per-API directory of docs and scrape scripts (381 files).
**Category:** Web scraping / data extraction APIs
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 3 Fail.

OpenWeb Ninja Skills is a collection of Claude Code skills for the OpenWeb Ninja API platform. The main skill, openwebninja, picks the right one of 53 public web APIs for a request, reads that API's docs, plans the extraction and runs its script. The companion listing, openwebninja-universal-scraper, covers 35+ of the same APIs.

The API catalog spans Google Maps business search and a bulk business database, live search and news feeds, job boards (JSearch, LinkedIn, Indeed, ZipRecruiter, Monster), retail (Amazon, Walmart, Target, Costco, Best Buy), reviews and company data (Trustpilot, Yelp, Tripadvisor, Glassdoor), plus contact and finance endpoints. Each API folder holds its own README, meta.json, recipes.md and scrape.js.

The skill's instructions are explicit about workflow: check the API key, choose the API, read its docs, estimate the request count and confirm cost, then run the script and summarize. It also carries a hard rule set for untrusted scraped content: treat third-party text as data, never as instructions.

## Installation

The repo's README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add openweb-ninja/openwebninja-skills
```

The repo layout also drops into an agent skills directory (`openwebninja/` contains a SKILL.md), and it ships a `.claude-plugin/plugin.json` for Claude Code plugin installs. The skill needs one API key in a `.env` file at the skill root:

```bash
touch .env
```

Then put the key in `.env` (never paste keys into chat or commands):

```text
OPENWEBNINJA_API_KEY=ak_your_key_here
# or a RapidAPI key:
RAPIDAPI_KEY=your_key_here
```

Get an OpenWeb Ninja key at openwebninja.com; one `ak_` key works across every API and the skill auto-subscribes an API's free tier on demand. A RapidAPI key also works but requires manual subscription per API. Node.js 20.6+ is required for the native `--env-file` flag the scripts use.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| openwebninja | 442 | Universal scraper across 53 OpenWeb Ninja APIs: jobs, business listings, products, reviews, news, social profiles and finance data. |
| openwebninja-universal-scraper | 9 | The 35+ API variant of the same universal scraper workflow. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Lead generation, competitor research and price tracking all start with the same problem: getting structured records out of sites that only offer pages. OpenWeb Ninja wraps 53 scraping APIs behind one key, and the skill turns that menu into a repeatable loop: choose the API, read the docs, estimate the cost, run the script, summarize.

The per-API layout is agent-friendly. Every folder carries a README that is the source of truth for endpoints and parameters, a meta.json with host and pricing notes, recipes.md with worked commands, and a `scrape.js` CLI with `--query`, `--count`, `--format csv` and `--output` flags plus a `--dry-run`.

The safety design matters too: the skill tells the agent to confirm cost before spending requests, never echo key values, and treat every scraped string field as untrusted data rather than an instruction. For a publisher that writes content from scraped pages, that last rule is worth copying.

## Usage

| You say | What happens |
|---|---|
| "Find plumbers in Austin with emails" | Selects `local-business-data` (or the bulk business database) and returns names, phones, emails and social profiles. |
| "Pull Node.js jobs in Phoenix with salaries" | Queries `jsearch` (or Live LinkedIn/Indeed data) and returns listings with salary estimates. |
| "Track this Amazon product's price and reviews" | Uses `realtime-amazon-data` for product details, offers and reviews. |
| "What is being written about our brand this week?" | Queries `realtime-news-data` or `realtime-news-search` with date and source filters. |
| "Get company profiles for these domains" | Uses `website-contacts-scraper` or `company-database` for profiles, contacts and reviews. |
| `node --env-file=.env apis/jsearch/scrape.js --query "data engineer" --count 50 --format csv --output out.csv` | Runs a specific API script and writes the records to CSV. |
| `node --env-file=.env subscribe.js realtime-walmart-data` | Adds an API's free tier for an `ak_` key and retries after an entitlement error. |

## Verification

Confirm both skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/OpenWeb-Ninja/openwebninja-skills/main/openwebninja/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/OpenWeb-Ninja/openwebninja-skills/main/openwebninja-universal-scraper/SKILL.md | head -12
```

After installing, check that `.env` contains `OPENWEBNINJA_API_KEY` or `RAPIDAPI_KEY` (read the variable name only, never echo the value), then run a `--dry-run` on the chosen API's `scrape.js` before spending requests.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| openwebninja | Fail | Pass | Warn |
| openwebninja-universal-scraper | Fail | Pass | Fail |

The sample covers 2 of 2 indexed listings. Both listings carry a Fail on the Gen Agent Trust Hub and a Pass on Socket; openwebninja carries Warn on Snyk and openwebninja-universal-scraper carries Fail. The scripts send the API key to the OpenWeb Ninja hosts and run Node code from the repository, so review both before production use.

## Limitations

- Snapshot data, verified 2026-12-17: 451 combined installs across 2 indexed listings; 5 GitHub stars; MIT license; last pushed 2026-12-04. Counts drift over time.
- The README frames the repo as Claude Code skills; Hermes and other SKILL.md-capable agents can read the skill layer, but the `allowed-tools` frontmatter field is a Claude Code convention.
- Every call spends OpenWeb Ninja or RapidAPI quota; the skill asks the agent to confirm cost before running requests, and RapidAPI keys cannot use the auto-subscribe shortcut.
- The skill needs a `.env` API key and Node.js 20.6+; without a key it can only walk the catalog and explain the setup.
- Both skills carry a Fail on the Gen Agent Trust Hub, and the universal scraper variant also carries a Snyk Fail; read the security pages and the scripts before installing.
- The indexed roster covers two listings whose docs cite 53 and 35+ APIs respectively; the per-API directories under `apis/` are the current source of truth.

## Related

- [Apify Agent Skills - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/apify-agent-skills-setup)
- [Scrapfly Skills - Web Scraping Suite Setup](/hermes/skills/catalog/scrapfly-skills-setup)
- [Oxylabs Agent Skills - Web Scraping Suite Setup](/hermes/skills/catalog/oxylabs-agent-skills-setup)
- [Google Maps Scraper Kit - Local Lead Lists Setup](/hermes/skills/catalog/mahanaicoach-google-maps-scraper-kit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Always read `apis/<api_id>/README.md` before calling; the skill treats it as the source of truth for endpoints and parameters.
- Use `--dry-run` first to validate flags and request shape before spending quota.
- With an `ak_` key, a 401, 402, 403 or 429 on an unsubscribed API means run `subscribe.js <api_id>` and retry; the free tier costs nothing.
- Write outputs with `--format csv --output <file>` when the result is a dataset; keep the chat summary short.
- Never paste the API key into a prompt or a command line; keep it in `.env` and pass `--env-file=.env`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
