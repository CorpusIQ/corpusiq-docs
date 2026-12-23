---
title: "Lusor - Phone App Scraping and Control Setup"
description: "lusor-ai/lusor: 494.0K combined installs across 34 listings; skills that turn iPhone and Android apps into agent-ready data for scraping and control."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lusor-ai-lusor-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "mobile automation", "app scraping", "phone agents"]
---

# Lusor - Setup Guide

**Source:** [lusor-ai/lusor](https://www.skills.sh/lusor-ai/lusor) via skills.sh - 494.0K combined installs across 34 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 468 stars, AGPL-3.0 license, `main` branch, last pushed 2026-12-23, core phone skills under `plugins/lusor/skills/` and per-app skills under `skills/`, 2,709 files.
**Category:** Mobile app automation / phone data (scraping, crawling, and agent control of iOS and Android apps)
**Quality Tier:** 🟠 Orange. 20 of 34 sampled skills, 3 scanners each: 40 Pass, 13 Warn, 7 Fail.

Lusor (lusor-ai/lusor) turns mobile apps into agent-ready data, describing itself as "the Firecrawl for phones". It lets an agent scrape, crawl, and interact with real iOS and Android apps, on your own phone or on a hosted Lusor Cloud phone, through deterministic `page.*` scripts, an AI agent fallback, or Playwright over Chrome DevTools Protocol.

The 34 indexed listings split into a small core of phone-control skills (lusor, phone-tasks, phone-setup, phone-app-data) and a large set of per-app skills for Gmail, Instagram, WhatsApp, TikTok, Uber, Walmart, Spotify, LinkedIn, and around twenty more. The suite runs on the Pi coding-agent runtime, with a local CLI, a remote MCP endpoint, and Python and TypeScript SDKs.

## Installation

Install the skills from the skills.sh listing:

```bash
npx skills add lusor-ai/lusor
```

The skills are thin instruction layers over Lusor itself, so you also need a way to run it. The README lists three entry points: the local CLI (`npx lusor-ai`), a remote MCP endpoint (`https://mcp.lusor.ai/mcp`), and the SDKs. For a guided setup, the README offers a one-prompt onboarding for Claude Code, Codex, Cursor, and others that points the agent at `https://lusor.ai/agent-onboarding/SKILL.md` and asks it to connect a phone, then verify by reading one screen in Settings.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| instagram | 15,413 | Navigate and automate Instagram; browse profiles, like, follow, search users, view stories and reels. |
| google-account | 15,413 | Add or sign in to a Google account on the Android phone. |
| gmail | 15,413 | Read and search email in the Gmail app on Android and iPhone. |
| instacart | 15,412 | Open Instacart and handle its sign-in wall for stores, groceries and prices. |
| google-maps | 15,412 | Search places and read place details in Google Maps. |
| lusor | 15,175 | Control an iPhone or Android phone and pick the right lusor_* MCP tool for the task. |
| lyft | 15,174 | Open Lyft and handle its sign-in wall for rides, prices and pickup times. |
| linkedin | 15,174 | Open LinkedIn and handle its sign-in wall for profiles, jobs and posts. |
| phone-tasks | 14,927 | Hand multi-step jobs to Lusor's autonomous phone agent, or combine agent runs with screen checks. |
| phone-setup | 14,927 | Pair or connect a phone to Lusor, or clear an offline, paused, or disconnected state. |
| phone-app-data | 14,927 | Extract text, JSON, screenshots, videos and listings from real apps. |
| settings | 14,679 | Navigate the phone Settings app for Wi-Fi, Bluetooth, battery, storage, display and permissions. |
| spotify | 14,678 | Open Spotify to find and play music and podcasts. |
| slack | 14,678 | Open Slack and handle workspace sign-in for channels, messages and threads. |
| reddit | 14,678 | Open and read Reddit for posts, comments, votes and subreddits. |
| whatsapp | 14,427 | Read chats, contacts and status in WhatsApp on Android and iPhone. |

The remaining 18 indexed listings range from 13,438 to 14,426 installs.

## Why This Matters for Hermes Agents

Most agent tooling stops at the web; real user behavior lives inside phone apps that block scraping with sign-in walls, native screens, and no public API. Lusor gives an agent a phone it can actually drive, so mobile workflows that previously meant hand-rolled adb scripts or manual testing become a structured skill the agent can load and run.

The split between a small core and per-app skills matters: the core skills own the transport and tool routing, while each app skill encodes that app's specific screens and sign-in walls. A Hermes agent can load only the app skills it needs instead of carrying thirty unrelated capabilities in context.

For builders shipping mobile-automation products, the per-app skills are a working map of how to interact with each app's UI, which is transferable knowledge even if you wire Lusor to your own stack rather than their MCP endpoint.

## Usage

| You say | What happens |
|---|---|
| "Read the latest email in my Gmail" | Loads gmail and reads the inbox through the Lusor phone connection. |
| "Connect my phone to Lusor" | Loads phone-setup and walks through pairing or clears an offline state. |
| "Scrape this listing in the Walmart app" | Loads walmart and returns product, price, rating and delivery data. |
| "Run this multi-step task on my phone" | Loads phone-tasks and hands the job to Lusor's autonomous phone agent. |
| "What Wi-Fi am I on?" | Loads settings and reads the phone's network state. |
| "Check an Uber price for this route" | Loads uber and reads ride options, prices and arrival times. |
| "Extract structured data from this app" | Loads phone-app-data and returns text, JSON or screenshots via lusor_scrape and lusor_crawl. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/lusor-ai/lusor/main/plugins/lusor/skills/lusor/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/lusor-ai/lusor/main/skills/gmail/SKILL.md | head -12
```

After installing, read a skill's frontmatter `description` to confirm the trigger wording, and verify a phone is connected (or a Lusor Cloud phone is provisioned) before relying on any app skill.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| instagram | Pass | Pass | Warn |
| google-account | Pass | Pass | Warn |
| gmail | Pass | Pass | Fail |
| instacart | Pass | Pass | Fail |
| google-maps | Pass | Pass | Warn |
| lusor | Pass | Pass | Warn |
| lyft | Pass | Pass | Warn |
| linkedin | Pass | Pass | Fail |
| phone-tasks | Pass | Pass | Warn |
| phone-setup | Pass | Pass | Fail |
| phone-app-data | Pass | Pass | Warn |
| settings | Pass | Pass | Warn |
| spotify | Pass | Pass | Warn |
| slack | Pass | Pass | Fail |
| reddit | Pass | Pass | Warn |
| whatsapp | Pass | Pass | Warn |
| web-browser | Pass | Pass | Fail |
| tiktok | Pass | Pass | Fail |
| walmart | Pass | Pass | Warn |
| uber | Pass | Pass | Warn |

The sample covers 20 of 34 indexed listings. Every skill passes Gen Agent Trust Hub and Socket; the flags are Snyk-only, with 7 Fail (gmail, instacart, linkedin, phone-setup, slack, web-browser, tiktok) and 13 Warn. These are prompt-and-config skills over the Lusor MCP tools rather than shipped dependencies, so the risk is low, but re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 494,013 combined installs across 34 indexed listings; 468 GitHub stars; AGPL-3.0; last pushed 2026-12-23. Counts drift over time.
- The README badge shows a dual "AGPL-3.0 / MIT" license while the repository metadata reports AGPL-3.0; confirm the LICENSE file before redistributing.
- Full control needs a connected device or a Lusor Cloud phone ($40/month per phone); local iPhone control also requires a Mac with Xcode for the WebDriverAgent runner.
- The skills are instruction layers over Lusor's tools, so they do nothing useful without Lusor running behind them.
- Local CLI recordings are opt-in (`--record`), but cloud phones route app data through Lusor's hosted devices; review their data handling before production use.

## Related

- [WebMCP Tools Skills - Agent-Ready Web Setup](/hermes/skills/catalog/googlechromelabs-webmcp-tools-setup)
- [Revnu Plugin - Go-to-Market Agent Suite Setup](/hermes/skills/catalog/revnu-plugin-setup)
- [Mobile App Design Standards - iOS and Android UI Setup](/hermes/skills/catalog/awesome-skills-mobile-app-design-setup)
- [Core Data Agent Skill - Expert Core Data Guidance Setup](/hermes/skills/catalog/core-data-agent-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the app skills you use rather than the whole 34-skill suite.
- Connect a phone or provision a Lusor Cloud phone before running any app skill.
- Use phone-setup first when nothing is paired, then phone-tasks for multi-step jobs.
- Prefer deterministic `page.*` scripts via `npx lusor-ai` for known flows and fall back to the agent when screens change.
- Read each SKILL.md frontmatter `description` before relying on a skill, since the trigger wording is what loads it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
