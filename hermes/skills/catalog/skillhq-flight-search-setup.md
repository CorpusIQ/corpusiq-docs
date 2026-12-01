---
title: "Flight Search - Google Flights Agent Skill Setup"
description: "skillhq/flight-search: 3.2K combined installs. Google Flights search skill that finds flight prices and schedules via browser automation."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/skillhq-flight-search-setup/"
robots: "index,follow"
last_updated: "2026-11-30"
tags: ["hermes skill", "agent skill", "skill setup", "flight search", "travel", "browser automation"]
---

# Flight Search - Setup Guide

**Source:** [skillhq/flight-search](https://www.skills.sh/skillhq/flight-search) via skills.sh - 3.2K combined installs across 1 indexed listing; first seen 2026-11-30 (Nov 30 evening sweep)

**GitHub:** [skillhq/flight-search](https://github.com/skillhq/flight-search), 36 stars, MIT license, branch main, last pushed 2026-04-13, not archived. The single skill is SKILL.md at the repo root, with a references/interaction-patterns.md cookbook for tricky interactions.

**Category:** Travel - Google Flights price and schedule search via browser automation

**Quality Tier:** 🟡 the single sampled listing passes Gen Agent Trust Hub while Socket and Snyk both warn.

flight-search is a single-skill package from skillhq that teaches a coding agent how to search Google Flights. It drives a browser to pull flight prices and schedules, compares cabins, and returns booking links, so a developer can check fares without leaving the terminal. It targets Claude Code and Codex but is written for any agent that can run a skill.

The skill has two search paths: a fast URL path that returns direct results in three commands for round trip, one way, business and first class, and passenger counts, and an interactive fallback that drives the Google Flights form for premium economy and multi-city itineraries. Economy and business results are fetched in parallel and merged with a delta column so the upgrade cost is visible at a glance.

## Installation

```bash
npx skills add https://github.com/skillhq/flight-search --skill google-flights
```

Requirements from the README: the agent-browser CLI (github.com/nicobailey/agent-browser) installed and available in PATH.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| google-flights | 3,213 | Searching Google Flights for prices, cabins, and booking links from the terminal |

No indexed listings fall below the threshold; the single listing appears above.

## Why This Matters for Hermes Agents

flight-search is a compact example of a browser-automation skill that wraps a third-party web app behind plain natural-language triggers. Instead of asking an agent to hand-drive Google Flights, it encodes the search flow into a URL fast path for common cases and an interactive form-automation fallback for the harder ones, so the agent gets consistent, tabular results rather than raw page markup. The parallel fetch of economy and business fares, merged with a computed upgrade delta, is a useful pattern for any comparison workflow: gather the two datasets concurrently and let the output carry the difference. For a Hermes agent builder, the skill also demonstrates a clean dependency boundary, the browser lives in a separate CLI tool (agent-browser) that the skill calls rather than re-implementing, and a references/ cookbook for edge-case interactions. The whole package is small and human-readable, which makes it a reasonable reference for how to structure a single-skill repo.

## Usage

| You say | What happens |
|---|---|
| "Find flights from BKK to NRT, March 20-27" | Searches Google Flights and returns a table of airlines, times, durations, stops, and economy and business fares with the upgrade delta |
| "How much is a flight from LAX to London?" | Runs a round-trip fare lookup and lists the options |
| "Cheapest flights from JFK to CDG in June" | Returns the lowest fare options for the route and dates |
| "One-way business class from SFO to Tokyo, April 15" | Runs a one-way search in the business cabin |
| "Booking links for that flight" | Extracts provider prices and direct booking URLs for the selected flight |

## Verification

After install, confirm the skill landed in place and the agent-browser dependency is on PATH:

```bash
ls ~/.claude/skills/
which agent-browser
```

Review the SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/skillhq/flight-search/main/SKILL.md
```

The repo is small and human-readable: a single SKILL.md at the root plus a references/interaction-patterns.md cookbook for tricky interactions.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| google-flights | Pass | Warn | Warn |

The single sampled skill returns one Pass and two Warn across the three scanners.

## Limitations

- Snapshot data, verified 2026-11-30: 3,213 combined installs across 1 indexed listing; 36 GitHub stars; MIT license; last pushed 2026-04-13. Counts drift over time.
- The skill depends on the agent-browser CLI being installed and available in PATH; it is not bundled with the skill.
- Premium economy and multi-city (3+ legs) searches use an interactive fallback that drives the Google Flights form, so they need a live browser session rather than the fast URL path.
- The repo last pushed in April 2026, so Google Flights page-structure assumptions may have drifted since.
- Security verdicts are a point-in-time sample of one skill; re-check before production use.

## Related

- [Flightclaw Skills - Flight Agent Setup](/hermes/skills/catalog/flightclaw-agents-setup)
- [Browser-Use Automation - AI Browser for Anti-Bot Sites Setup](/hermes/skills/catalog/browser-use-automation-setup)
- [Web Access Skill - Unified Browsing & Scraping Setup](/hermes/skills/catalog/web-access-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the URL fast path for round trip, one way, business and first class, and passenger counts; it returns direct results in three commands.
- Ask for booking links after you pick a flight; the skill extracts provider prices and direct URLs.
- Install agent-browser before the skill and confirm it is on PATH, or searches fall back to interactive form automation.
- Watch the delta column; economy and business fares are fetched in parallel so the upgrade cost is visible at a glance.
- Treat the April 2026 snapshot as a starting point; edit the skill if Google Flights changes its page structure.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
