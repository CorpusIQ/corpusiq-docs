---
title: "Webshare Proxy Skills - Proxy and Scraping Suite Setup"
description: "webshare-proxy/skills: 1.0K combined installs across 4 listings; agent skills for Webshare proxy management, scraping and spend auditing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/webshare-proxy-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "proxies", "scraping", "playwright"]
---

# Webshare Proxy Skills - Setup Guide

**Source:** [webshare-proxy/skills](https://www.skills.sh/webshare-proxy/skills) via skills.sh - 1.0K combined installs across 4 indexed listings; first seen Dec 26, 2026 (morning sweep)
**GitHub:** 8 stars, MIT license, `main` branch, last pushed 2026-12-16, four skills under `skills/<name>/` each with a SKILL.md plus references and scripts, 30 files.
**Category:** Webshare proxy management and web scraping (proxy provisioning, proxy optimization, Playwright scraping, spend auditing)
**Quality Tier:** 🟠 Orange. 4 of 4 sampled skills, 3 scanners each: 7 Pass, 1 Warn, 4 Fail.

Webshare publishes the official agent skills for its proxy platform: provisioning and ops, per-IP replacement, Playwright scraping and a read-only spend audit. They work with Claude Code, Cursor and any agent that supports the open Agent Skills standard.

The skills drive the official `webshare` CLI where there is a shell and the hosted Webshare MCP server (https://mcp.webshare.io/) where there is not, so they also work in Claude apps without a shell. Accounts start with 10 free proxies, no card required.

## Installation

Install the catalog interactively or one skill by name with the skills CLI:

```bash
npx skills add webshare-proxy/skills
npx skills add webshare-proxy/skills --skill proxy-manager
```

Or install the whole catalog as a Claude Code plugin, which also connects the hosted Webshare MCP server:

```
/plugin marketplace add webshare-proxy/skills
/plugin install webshare@webshare
```

The skills need one of the `webshare` CLI or the Webshare MCP. Install and sign in to the CLI with:

```bash
brew install webshare-proxy/tap/webshare
webshare login
webshare whoami
```

The scraper skill additionally needs the Playwright MCP server and a Python or Node runtime.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| proxy-manager | 740 | Manage a Webshare account: list and download proxies, build proxy URLs, IP allowlists, config, usage and buying more. |
| proxy-optimizer | 121 | Test proxies against a target site, find blocked IPs by country, ASN or subnet, and replace exactly those. |
| scraper | 100 | Build production-ready Playwright scrapers in Python or Node.js with proxy support and CSV, JSON or database storage. |
| spend-audit | 70 | Read-only audit of what you pay for vs. what you use, with dollar-quantified right-sizing recommendations. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

Proxy work fails in predictable, avoidable ways: burned IPs, credentials pasted into chat, a whole pool refreshed when one IP was blocked, and scrapers that hammer a site. These skills encode the safer patterns: confirm before mutations, never echo credentials, replace only the blocked IPs, and add delays plus an X-Webshare-Source header to generated scrapers.

The read-only spend-audit skill is a useful guard for cost-aware agents: it pre-approves only read-only commands and blocks account-changing tools while it runs, so an agent can answer "what do I pay for vs. what I use" without the ability to spend or misconfigure.

## Usage

| You say | What happens |
|---|---|
| "List my proxies and save them" | Loads proxy-manager and downloads the proxy list to a file. |
| "Build five sticky US proxy URLs" | Loads proxy-manager and builds connection URLs with country targeting and sessions. |
| "Too many of my proxies are blocked" | Loads proxy-optimizer and replaces exactly the blocked IPs. |
| "Scrape product names and prices" | Loads scraper and generates a Playwright scraper with proxy support and storage. |
| "What do I pay for vs. what I use" | Loads spend-audit and audits the account read-only with right-sizing recommendations. |
| "Buy 100 more proxies" | Loads proxy-manager and opens a pre-filled checkout page; you finish the purchase. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/webshare-proxy/skills/main/skills/proxy-manager/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/webshare-proxy/skills/main/skills/scraper/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md for the prerequisites and what it will not do.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| proxy-manager | Pass | Pass | Fail |
| proxy-optimizer | Pass | Pass | Fail |
| scraper | Fail | Pass | Fail |
| spend-audit | Pass | Pass | Warn |

The sample covers all 4 indexed listings with 7 Pass, 1 Warn and 4 Fail across the three scanners. Snyk fails three skills (proxy-manager, proxy-optimizer and scraper) and Gen Agent Trust Hub fails scraper; Socket passes all four.

## Limitations

- Snapshot data, verified 2026-12-26: 1,031 combined installs across 4 indexed listings; 8 GitHub stars; MIT; last pushed 2026-12-16. Counts drift over time.
- proxy-optimizer always uses the MCP server for per-IP replacement; without the CLI it tests a sample of up to 25 proxies an hour instead of the whole pool.
- The scraper skill needs a local Python or Node runtime and the Playwright MCP server, and will not bypass CAPTCHAs, logins or a site that refuses automated access.
- Generated scrapers send an X-Webshare-Source header with every request, naming the skill and the model that wrote the scraper.
- spend-audit is read-only and blocks account-changing tools while it runs in Claude Code.

## Related

- [ScraperAPI Skills - Web Scraping and Proxy Suite](/hermes/skills/catalog/scraperapi-skills-setup)
- [OpenWeb Ninja Skills - Universal Scraper API Setup](/hermes/skills/catalog/openweb-ninja-openwebninja-skills-setup)
- [OpenClaw Web Scraper - Playwright Search and Read Setup](/hermes/skills/catalog/liranudi-openclaw-web-scraper-setup)
- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Confirm before mutations: refreshes replace the whole list and consume credits; ask in chat, then pass --yes.
- Never echo credentials or proxy passwords into commands; the CLI keeps login in the system keychain.
- Split duties: use proxy-manager for account ops and scraper for scraping only.
- Start with the 10 free proxies to test a workflow before paying for more.
- Prefer --json on CLI commands when you need to parse the output.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
