---
title: "Oxylabs Agent Skills - Web Scraping Suite Setup"
description: "Setup guide for oxylabs/agent-skills: 1.3K combined installs across 12 listings for proxies, web unblocker, scraper API, browser, and video data."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/oxylabs-agent-skills/"
robots: "index,follow"
last_updated: "2026-12-12"
tags: ["hermes skill", "agent skill", "skill setup", "web scraping", "proxies", "oxylabs"]
---

# Oxylabs Agent Skills - Setup Guide

**Source:** [oxylabs/agent-skills](https://www.skills.sh/oxylabs/agent-skills) via skills.sh - 1.3K combined installs across 12 indexed listings; first seen December 2026 (Dec 12, 2026 evening sweep)

**GitHub:** 865 stars, MIT license, `main` branch, last pushed 2026-12-11. Five skill directories under `skills/` (agent-browser, proxies, video-data, web-scraper-api, web-unblocker), one per product, each with a SKILL.md plus supporting references.

**Category:** Web scraping and proxy tooling (proxies, web unblocker, web scraper API, agent browser, video data)

**Quality Tier:** 🟡 Yellow. 12 sampled skills, 3 scanners each: 22 Pass, 14 Warn, 0 Fail.

Oxylabs ships official agent skills for five of its products: Proxies, Agent Browser, Web Unblocker, Video Data, and Web Scraper API. Each skill is a directory of instructions an agent loads before it writes code, so the connection strings, request payloads, and parameters it emits match what the product API actually accepts instead of an invented one. The skills are instructions in your own workspace: they carry no keys and send nothing anywhere. Skills for the Oxylabs Web API live in a separate repository (oxylabs/web-api-skills) and use a Web API key.

The repository tree carries five skill directories. skills.sh indexes 12 listings; the extra names (oxylabs-web-scraper, oxylabs-proxies, oxylabs-web-unblocker, oxylabs-video-data, oxylabs-headless-browser, headless-browser, oxylabs-unblocking-browser) have no counterpart directory in the current tree.

## Installation

For Claude Code, install all five skills as one plugin from the marketplace:

```
/plugin marketplace add oxylabs/agent-skills
/plugin install oxylabs@oxylabs-agent-skills
```

To update later, run `/plugin marketplace update oxylabs-agent-skills`.

For other agents, add the repository directly:

```bash
npx skills add https://github.com/oxylabs/agent-skills.git
```

All skills authenticate via environment variables in a `.env` file: `OXY_RES_USERNAME`/`OXY_RES_PASSWORD` for Residential and Mobile proxies, `OXY_DC_USERNAME`/`OXY_DC_PASSWORD` for Datacenter and ISP proxies, `OXYLABS_USERNAME`/`OXYLABS_PASSWORD` for Web Unblocker, `OXY_WSA_USERNAME`/`OXY_WSA_PASSWORD` for Web Scraper API and Video Data, `OXY_AB_USERNAME`/`OXY_AB_PASSWORD` for Agent Browser, and `OXY_HB_ENDPOINT` for high-bandwidth video downloads.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| web-scraper-api | 293 | Production-grade scraping with automatic anti-bot bypass, structured JSON parsing for 40+ targets, and geo-targeting. |
| oxylabs-web-scraper | 229 | Indexed on skills.sh but has no counterpart SKILL.md in the current skills/ tree. |
| proxies | 136 | Oxylabs proxy networks (Residential, Mobile, Datacenter, ISP) with geo-targeting, IP rotation, and sticky sessions. |
| web-unblocker | 129 | AI-powered proxy that handles fingerprinting, JavaScript rendering, and CAPTCHAs automatically. |
| video-data | 124 | YouTube metadata, subtitles, search results, and channel data as JSON, plus proxy video/audio downloads. |
| oxylabs-proxies | 80 | Indexed on skills.sh but has no counterpart SKILL.md in the current skills/ tree. |
| oxylabs-web-unblocker | 73 | Indexed on skills.sh but has no counterpart SKILL.md in the current skills/ tree. |
| agent-browser | 70 | Remote agent browsers over CDP with Playwright or Puppeteer; residential proxies, geo-targeting, and persistent sessions. |

The remaining 4 indexed listings range from 2 to 63 installs.

## Why This Matters for Hermes Agents

An agent writing an Oxylabs integration without these skills guesses at endpoints, parameter names, and auth shapes, so the code it produces targets an API that does not exist. The skills replace that guesswork with the product's real connection strings and payload fields. For a Hermes agent routing traffic through proxies, scraping protected pages, or driving a real browser, the value is a first run that authenticates and returns the expected output instead of a debugging session.

The five skills divide cleanly by need. Proxies covers raw geo-targeted proxy traffic with rotation and sticky sessions. Web Unblocker reaches protected pages without browser interactions. Web Scraper API returns structured JSON from 40+ supported targets. Agent Browser drives a full browser over CDP with residential proxies. Video Data pulls YouTube metadata and downloads. Start with the most specific product for the task, validate one small request first, then scale with explicit limits.

## Usage

| You say | What happens |
|---|---|
| "Route this request through residential proxies" | proxies supplies the entry nodes, geo-targeting, IP rotation, and session persistence for a connection string that authenticates. |
| "Scrape this product page for structured data" | web-scraper-api builds the payload fields and custom parsing for the supported target. |
| "Automate a real browser on this site" | agent-browser connects over CDP with fingerprints and Playwright or Puppeteer. |
| "This page blocks plain requests" | web-unblocker applies gateways, custom headers, JavaScript rendering, and SSL handling. |
| "Get this channel's video metadata and subtitles" | video-data runs search and metadata calls plus high-bandwidth proxy downloads. |

## Verification

Confirm the skills landed in the agent skills directory, then probe one shipped SKILL.md on the `main` branch before reviewing (returns 200):

```bash
ls -l .claude/skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/oxylabs/agent-skills/main/skills/web-scraper-api/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 12, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| web-scraper-api | Pass | Pass | Warn |
| oxylabs-web-scraper | Pass | Pass | Warn |
| proxies | Pass | Pass | Warn |
| web-unblocker | Pass | Warn | Warn |
| video-data | Pass | Pass | Warn |
| oxylabs-proxies | Pass | Pass | Pass |
| oxylabs-web-unblocker | Pass | Pass | Warn |
| agent-browser | Pass | Pass | Warn |
| oxylabs-video-data | Pass | Pass | Warn |
| oxylabs-headless-browser | Pass | Warn | Warn |
| headless-browser | Pass | Pass | Warn |
| oxylabs-unblocking-browser | Pass | Warn | Warn |

Across 12 sampled skills the scanners recorded 22 Pass, 14 Warn, and 0 Fail; the Gen Agent Trust Hub Passes on all 12.

## Limitations

- Snapshot data, verified December 12, 2026: 1,323 combined installs across 12 indexed listings; 865 GitHub stars; MIT; last pushed 2026-12-11. Counts drift over time.
- The install index outruns the shipped set: 12 listings are indexed on skills.sh, but the current tree carries five skill directories. Seven indexed names (oxylabs-web-scraper, oxylabs-proxies, oxylabs-web-unblocker, oxylabs-video-data, oxylabs-headless-browser, headless-browser, oxylabs-unblocking-browser) have no counterpart SKILL.md in the tree.
- Web Scraper API is available to existing customers only: the documentation now lists it as Web Scraper API (Classic). New integrations should use the Web API skills in oxylabs/web-api-skills instead.
- Reading the skills needs no account; running what they produce does, since each product authenticates with its own username and password.
- Skills teach an agent how to call a product; they do not provide the product itself or a running process. The Oxylabs MCP server covers direct tool calls and composes with the skills.

## Related

- [Apify Awesome Skills - Lead and Market Intelligence](/hermes/skills/catalog/apify-awesome-skills-setup)
- [Firecrawl Agent - AI-Powered Structured Data Extraction](/hermes/skills/catalog/firecrawl-agent-setup)
- [Instagram Scraper Skill - Social Data Extraction](/hermes/skills/catalog/skillify-instagram-scraper-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Validate one small request first: confirm auth, status, and expected output before scaling to larger jobs with explicit limits.
- Prefer the most specific product for the task instead of defaulting to Web Scraper API for every scrape.
- Keep credentials in `.env` only; the skills read them from there and never hardcode keys.
- For new Web Scraper API integrations, use the Web API skills (oxylabs/web-api-skills) and a Web API key rather than the Classic skill.
- If a page needs browser interactions, use Agent Browser over CDP instead of WebFetch or a local browser.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
