---
title: "Travel Hacking Toolkit - Award Travel Setup"
description: "Setup guide for borski/travel-hacking-toolkit: 4.8K combined installs across 54 indexed listings; award flights, points and trip planning."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/borski-travel-hacking-toolkit-setup/"
robots: "index,follow"
last_updated: "2026-12-13"
tags: ["hermes skill", "agent skill", "skill setup", "travel hacking", "award flights", "points and miles"]
---

# Travel Hacking Toolkit - Setup Guide

**Source:** [borski/travel-hacking-toolkit](https://www.skills.sh/borski/travel-hacking-toolkit) via skills.sh - 4.8K combined installs across 54 indexed listings; first seen December 2026 (Dec 13, 2026 evening sweep)

**GitHub:** 1112 stars, MIT license, `main` branch, last pushed 2026-12-08. Skills live under `plugins/travel-hacking-toolkit/skills/`, with shared lookup data in `data/` and MCP configs in `mcp.json` plus per-tool files.

**Category:** Travel research (award flights, points, trip planning)

**Quality Tier:** 🟠 Orange. 20 of 54 sampled skills, 3 scanners each: 46 Pass, 12 Warn, 2 Fail.

borski/travel-hacking-toolkit is an AI-powered travel hacking suite: drop-in skills and MCP servers for searching flights, hotels and award space with cash, points and miles. The 54 indexed listings cover orchestration (trip-planner, compare-flights, compare-hotels), flight and hotel sources, credit-card portals, loyalty and points, and destination research.

Six MCP servers run keyless out of the box (Skiplagged, Kiwi, Trivago, Ferryhopper, Airbnb, Seats.aero); a seventh (LiteAPI) needs an API key. Five browser-automated skills run as Docker images for sites without public APIs. The repo ships plugins for Claude Code, Codex, Hermes Agent and Google Antigravity, plus a clone path for OpenCode.

## Installation

Install via plugin for each tool:

```bash
# Claude Code
/plugin marketplace add borski/travel-hacking-toolkit
/plugin install travel-hacker@borski

# Codex
codex plugin marketplace add borski/travel-hacking-toolkit

# Hermes Agent
hermes plugins install borski/travel-hacking-toolkit
hermes plugins enable travel-hacker

# Google Antigravity
agy plugin install https://github.com/borski/travel-hacking-toolkit
```

Or clone and run the setup script (OpenCode, Antigravity or contributors):

```bash
git clone https://github.com/borski/travel-hacking-toolkit.git
cd travel-hacking-toolkit
./scripts/setup.sh
```

The six free MCP servers work immediately with zero keys; cash flight and hotel search plus cached award search for the next 60 days work out of the box. To unlock full award search, set API keys with the setup script:

```bash
bash <(curl -fsSL https://raw.githubusercontent.com/borski/travel-hacking-toolkit/main/scripts/setup-keys.sh)
```

The four highest-value keys are Seats.aero, Duffel, Ignav and AwardWallet. In Hermes Agent, put API keys in your shell environment or in `~/.hermes/.env`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| google-flights | 166 | Browser-automated Google Flights search for cash prices, schedules and cabin comparison. |
| compare-flights | 155 | Unified flight comparison across cash, award and portal sources in parallel. |
| flight-search-strategy | 140 | Canonical multi-source flight search strategy with source priority and market selection. |
| compare-hotels | 139 | Unified hotel comparison across Chase Edit, Amex FHR/THC, metasearch and Airbnb. |
| trip-planner | 119 | Full trip planning orchestration combining flights, hotels and points optimization. |
| booking-guidance | 118 | Step-by-step guidance for booking award flights, including the hold-before-transfer rule. |
| tripadvisor | 113 | Tripadvisor Terra API for hotel ratings, restaurant search and attraction reviews. |
| seats-aero | 108 | Award flight availability across 27 mileage programs via the Seats.aero API or MCP. |
| ignav | 106 | Fast REST API flight search via ignav.com for cash prices and market selection. |
| award-calendar | 106 | Cheapest award dates for a route over a date range, shown as a calendar grid. |
| trip-calculator | 105 | Cash vs points cost comparison with transfer ratios, fees and CPP valuations. |
| duffel | 105 | Real-time GDS flight search via the Duffel API with per-fare-class pricing. |
| award-sweet-spots | 105 | Catalog of high-value award redemptions where points outvalue cash. |
| points-valuations | 104 | Cents-per-point valuations across loyalty programs with floor and ceiling rules. |
| transfer-partners | 103 | Credit card to loyalty program transfer ratios for the cheapest redemption path. |
| atlas-obscura | 101 | Search Atlas Obscura for hidden gem and unusual attractions near any destination. |
| alliances | 101 | Airline alliance membership and cross-alliance booking relationships. |

The remaining 37 indexed listings range from 3 to 100 installs.

## Why This Matters for Hermes Agents

This toolkit answers the one question that separates cheap trips from expensive ones: should I burn points or pay cash. The orchestration skills (trip-planner, compare-flights, compare-hotels) chain the individual source skills automatically, so a Hermes agent can run a full multi-source search instead of one site at a time. Reference skills like flight-search-strategy, points-valuations and transfer-partners carry the institutional knowledge that decides when and how to use each tool, which keeps the agent from rookie mistakes like transferring points before confirming availability. Because the six free MCP servers run keyless, an agent can start producing useful flight and hotel results immediately. The suite also encodes hard-won failure paths (fallback-and-resilience) and the hold-before-transfer booking rule, so an agent degrades gracefully when a source rate-limits or blocks scraping.

## Usage

| You say | What happens |
|---|---|
| "Plan a trip to Paris" | trip-planner runs flight search, hotel search and points optimization in one shot. |
| "Find flights SFO to CDG" | compare-flights searches all sources in parallel and applies transfer optimization. |
| "When is the cheapest time to fly on points?" | award-calendar shows the cheapest award dates for the route in a calendar grid. |
| "Should I use points or cash?" | trip-calculator compares cash vs points with CPP and opportunity cost. |
| "Why am I not finding award space?" | lessons-learned loads the mandatory Seats.aero workflow rules. |
| "A tool failed. Now what?" | fallback-and-resilience maps each tool to its best fallback. |
| "How do I actually book this?" | booking-guidance walks through the hold-before-transfer rule and booking flow. |

## Verification

Confirm the plugin landed, then probe one shipped SKILL.md on the `main` branch before reviewing (returns 200):

```bash
ls plugins/travel-hacking-toolkit/skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/borski/travel-hacking-toolkit/main/plugins/travel-hacking-toolkit/skills/alliances/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 13, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| google-flights | Pass | Pass | Warn |
| compare-flights | Pass | Pass | Warn |
| flight-search-strategy | Pass | Warn | Fail |
| compare-hotels | Pass | Pass | Warn |
| trip-planner | Pass | Pass | Warn |
| booking-guidance | Pass | Pass | Pass |
| tripadvisor | Pass | Pass | Warn |
| seats-aero | Pass | Pass | Warn |
| ignav | Pass | Pass | Pass |
| award-calendar | Pass | Pass | Pass |
| trip-calculator | Pass | Pass | Warn |
| duffel | Pass | Pass | Pass |
| award-sweet-spots | Pass | Pass | Pass |
| points-valuations | Pass | Pass | Warn |
| transfer-partners | Pass | Pass | Warn |
| atlas-obscura | Pass | Pass | Warn |
| alliances | Pass | Pass | Pass |
| serpapi | Pass | Pass | Warn |
| fallback-and-resilience | Pass | Pass | Fail |
| stopovers | Pass | Pass | Pass |

The sample covers 20 of the 54 indexed listings.

## Limitations

- Snapshot data, verified Dec 13, 2026: 4,812 combined installs across 54 indexed listings; 1112 GitHub stars; MIT; last pushed 2026-12-08. Counts drift over time.
- Two sampled skills (flight-search-strategy and fallback-and-resilience) carry a Snyk Fail verdict, which drives the Orange tier.
- Full award search needs API keys (Seats.aero, Duffel, Ignav, AwardWallet); the six free MCP servers cover cash search and cached award search for the next 60 days.
- Five browser-automated skills run as Docker images that take bank or loyalty logins; pin those images to a reviewed digest rather than the mutable :latest tag.
- The security sample covers 20 of the 54 indexed listings; the other 34 are not sampled.
- Installs are concentrated in the top tools; the remaining 37 indexed listings range from 3 to 100 installs.

## Related

- [OpportunityOS - Job and Apartment Workflow Setup](/hermes/skills/catalog/arthurzakirov-opportunityos-setup)
- [AgentDesk - Agent-Ready Workstation Setup](/hermes/skills/catalog/arthurzakirov-agentdesk-setup)
- [Solo Founder Skills - Bootstrapped SaaS Setup](/hermes/skills/catalog/whawkinsiv-solo-founder-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with trip-planner for whole-trip requests; it chains flights, hotels and points automatically.
- Run setup-keys.sh once; the four highest-value keys are Seats.aero, Duffel, Ignav and AwardWallet.
- Pin credentialed Docker images to a reviewed digest before running bank or loyalty logins.
- Load lessons-learned before any award flight search; it carries the mandatory Seats.aero workflow rules.
- Keep fallback-and-resilience close when a source fails, rate-limits or blocks scraping.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
