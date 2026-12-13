---
title: "Scrapfly Skills - Web Scraping Suite Setup"
description: "Setup guide for scrapfly/skills: 4.0K combined installs across 12 listings for scraping, extraction, screenshots, crawling, and browser automation."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/scrapfly-skills/"
robots: "index,follow"
last_updated: "2026-12-12"
tags: ["hermes skill", "agent skill", "skill setup", "web scraping", "extraction", "crawling"]
---

# Scrapfly Skills - Setup Guide

**Source:** [scrapfly/skills](https://www.skills.sh/scrapfly/skills) via skills.sh - 4.0K combined installs across 12 indexed listings; first seen December 2026 (Dec 12, 2026 evening sweep)

**GitHub:** 5 stars, MIT license, `main` branch, last pushed 2026-12-05. Skills ship under `plugin/skills/` (11 directories); the `plugin/` directory also carries Claude Code, Cursor, and Grok plugin manifests plus an `.mcp.json` for the hosted MCP server.

**Category:** Web scraping, extraction, crawling, screenshots, and cloud browser automation

**Quality Tier:** 🟠 Orange. 12 sampled skills, 3 scanners each: 24 Pass, 6 Warn, 6 Fail.

Scrapfly ships agent skills for web scraping, extraction, screenshots, crawling, browser automation, the `scrapfly` CLI, and the Scrapfly MCP toolset. The skills are compatible with Claude Code, Cursor, Cline, Codex, Windsurf, Gemini, GitHub Copilot, Roo, Goose, Antigravity, and 50+ other agents via the open `skills` CLI. The `scrapfly/skills` shorthand clones the GitHub repository directly, with no Scrapfly account or registry call required at install time.

skills.sh indexes 12 listings; 11 have a matching SKILL.md under `plugin/skills/`. The twelfth, scrapfly-rpa (103 installs), has no counterpart SKILL.md in the current tree.

## Installation

Install every Scrapfly skill into every detected agent:

```bash
npx skills add scrapfly/skills --all
```

Pick specific skills with the canonical `--skill <name>` form:

```bash
npx skills add scrapfly/skills --skill scrapfly-scraper
npx skills add scrapfly/skills --skill scrapfly-cli --skill scrapfly-agent-rules
```

Target specific agents, install globally, or list what is available:

```bash
npx skills add scrapfly/skills --all -a claude-code -a cursor
npx skills add scrapfly/skills --all --global
npx skills add scrapfly/skills --list
```

Claude Code can install the skills as a plugin, which adds the hosted MCP server alongside them:

```
/plugin install scrapfly --marketplace scrapfly/skills
```

Gemini CLI can install the latest release as an extension with the same MCP server:

```bash
gemini extensions install https://github.com/scrapfly/skills
```

For the Python SDK skills, install the package and set your API key:

```bash
pip install scrapfly-sdk
export SCRAPFLY_API_KEY="scp-live-..."
```

For the other-language SDK skills and the CLI skill, install the matching package or the CLI:

```bash
npm install scrapfly-sdk
go get github.com/scrapfly/go-scrapfly
cargo add scrapfly-sdk
curl -fsSL https://scrapfly.io/scrapfly-cli/install | sh
```

Get your API key at scrapfly.io.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| scrapfly-scraper | 410 | Web scraping with the Scrapfly Scraper API and the Python SDK. |
| scrapfly-browser | 376 | Automate cloud browsers with the Cloud Browser API and Python Playwright, including streaming large file downloads. |
| scrapfly-crawler | 373 | Crawl entire websites with the Crawler API and the Python SDK. |
| scrapfly-extraction | 365 | Extract structured data from web content with the Extraction API and the Python SDK. |
| scrapfly-screenshot | 358 | Capture web page screenshots with the Screenshot API and the Python SDK. |
| scrapfly-agent-rules | 357 | Cross-tool golden rules for an agent connected to the Scrapfly MCP server. |
| scrapfly-cli | 355 | Drive the scrapfly CLI to scrape, screenshot, extract, crawl, and run a cloud browser over CDP. |
| scrapfly-sdk-typescript | 341 | Web scraping from TypeScript or JavaScript (Node.js, Deno, Bun) with the scrapfly-sdk package. |
| scrapfly-alerting | 333 | Threshold-based alerting on Scrapfly account metrics via REST API, MCP tools, or the CLI. |
| scrapfly-sdk-go | 321 | Web scraping from Go with the go-scrapfly module. |
| scrapfly-sdk-rust | 318 | Web scraping from async Rust with the scrapfly-sdk crate. |
| scrapfly-rpa | 103 | Indexed on skills.sh but has no counterpart SKILL.md in the current plugin/skills/ tree. |

All 12 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

A Hermes agent asked to scrape a page, extract structured data, or drive a browser benefits from skills that pin the exact API shapes, parameters, and SDK imports for each Scrapfly product instead of reconstructing them from memory. The suite splits cleanly across the Scraper, Extraction, Screenshot, Crawler, and Cloud Browser APIs, with per-language SDK skills for TypeScript, Go, and Rust, a CLI skill for shell-tool agents, and cross-tool rules for agents connected to the MCP server.

The agent-rules skill is the coordination layer: it tells an LLM agent when to choose stateless scraping over a stateful Cloud Browser session, when to call browser_unblock, and how to coordinate multi-tool flows. The alerting skill turns account health into rules ("alert me when scrape success rate drops below 95% for 10 minutes") delivered by email, webhook, or in-app.

## Usage

| You say | What happens |
|---|---|
| "Scrape this URL" | scrapfly-cli or scrapfly-scraper runs a scrape with proxy rotation, anti-bot bypass, and JS rendering. |
| "Extract structured data from this page" | scrapfly-extraction pulls fields from HTML or markdown using LLM prompts or templates. |
| "Crawl this entire site" | scrapfly-crawler walks the site with link discovery and depth control. |
| "Screenshot this page" | scrapfly-screenshot captures the page with JS rendering and anti-bot bypass. |
| "Drive a cloud browser over CDP" | scrapfly-browser automates a Cloud Browser session with Playwright and fingerprinting. |
| "Alert me when my scrapes start failing" | scrapfly-alerting wires a success-rate rule to email, webhook, or in-app. |

## Verification

Confirm the skills landed in the agent skills directory, then probe one shipped SKILL.md on the `main` branch before reviewing (returns 200):

```bash
ls -l .claude/skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/scrapfly/skills/main/plugin/skills/scrapfly-scraper/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 12, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| scrapfly-scraper | Pass | Pass | Warn |
| scrapfly-browser | Pass | Pass | Fail |
| scrapfly-crawler | Pass | Pass | Fail |
| scrapfly-extraction | Pass | Pass | Fail |
| scrapfly-screenshot | Pass | Pass | Fail |
| scrapfly-agent-rules | Pass | Pass | Warn |
| scrapfly-cli | Pass | Warn | Fail |
| scrapfly-sdk-typescript | Pass | Pass | Warn |
| scrapfly-alerting | Pass | Pass | Fail |
| scrapfly-sdk-go | Pass | Pass | Warn |
| scrapfly-sdk-rust | Pass | Pass | Warn |
| scrapfly-rpa | Pass | Pass | Pass |

The 12 sampled skills carry six Snyk Fail cells and a single Socket Warn (scrapfly-cli); the Gen Agent Trust Hub Passes on all 12.

## Limitations

- Snapshot data, verified December 12, 2026: 4,010 combined installs across 12 indexed listings; 5 GitHub stars; MIT; last pushed 2026-12-05. Counts drift over time.
- scrapfly-rpa is indexed with 103 installs and a Pass/Pass/Pass verdict but has no counterpart SKILL.md in the current plugin/skills/ tree.
- The scraper, extraction, screenshot, crawler, and browser skills assume the Python SDK; the other three languages have dedicated SDK skills.
- The agent-rules skill has nothing to install on the agent side; it assumes your agent is already connected to a Scrapfly MCP server.
- Alerting is in open beta and available to all accounts, per the skill description.
- The CLI install script and SDK packages pull from scrapfly.io and package registries; the skill repository itself is MIT-licensed.

## Related

- [Apify Ultimate Scraper](/hermes/skills/catalog/apify-ultimate-scraper-setup)
- [Firecrawl Workflows - Growth & Research Automation](/hermes/skills/catalog/firecrawl-workflows-setup)
- [X/Twitter Scraper - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/x-twitter-scraper-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `npx skills add scrapfly/skills --list` first to see what is available before installing everything.
- Pick specific skills with `--skill <name>` instead of `--all` when you only need one or two.
- The Claude Code plugin installs the hosted MCP server alongside the skills; the generic CLI flow installs skills only.
- Set `SCRAPFLY_API_KEY` before running the SDK or CLI; the skills assume it is present in the environment.
- Route stateless scraping through the scraper skill and only reach for the Cloud Browser when the page needs a real session.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
