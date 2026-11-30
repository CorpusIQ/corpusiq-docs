---
title: "Sports Skills - Sports Data and Prediction Markets Setup"
description: "machina-sports/sports-skills: 22.5K combined installs. Agent skills and a Python SDK for live sports data and prediction markets, zero API keys."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/sports-skills-setup/"
robots: "index,follow"
last_updated: "2026-11-29"
tags: ["hermes skill", "agent skill", "skill setup", "sports data", "prediction markets", "betting"]
---

# Sports Skills - Setup Guide

**Source:** [machina-sports/sports-skills](https://www.skills.sh/machina-sports/sports-skills) via skills.sh - 22.5K combined installs across 31 indexed listings; first seen 2026-11-29 (Nov 29 evening sweep)

**GitHub:** [machina-sports/sports-skills](https://github.com/machina-sports/sports-skills) - 275 stars, MIT license, branch main, last pushed 2026-11-30; skills live under skills/<skill>/SKILL.md with references/ and scripts/ per skill, plus a Python SDK under src/sports_skills/ and a large tests/ tree.

**Category:** Sports Data & Prediction Markets - live scores, stats, news, and prediction-market data with zero API keys

**Quality Tier:** 🟠 Orange - Snyk returns Fail on six of the twenty sampled skills.

The repository is a 31-listing catalog of open-source agent skills plus a Python SDK, covering live sports scores, stats, news, and prediction markets with zero API keys for public reads. The skills.sh index lists 31 listings at a combined 22,500 installs.

Skills live under skills/<skill>/SKILL.md with per-skill references/ and scripts/; the Python SDK sits under src/sports_skills/ and a large tests/ tree validates every league adapter. One in-tree skill, mma-data, has no skills.sh listing, so the index lags the repo by one skill.

## Installation

The README documents the agent skills via npx, the Python SDK, and an optional MCP server:

```bash
npx skills add machina-sports/sports-skills          # agent skills; add --yes to upgrade
pip install sports-skills                            # Python 3.9.10+ SDK and CLI
sports-skills nba get_scoreboard --date=2026-01-01   # quick start
pip install "sports-skills[mcp]" && sports-skills mcp   # MCP server over stdio, Python 3.10+
```

The espn-api skill is prompt-only and installs separately:

```bash
npx skills add machina-sports/sports-skills@espn-api
```

After installing, restart the agent session or reload skills (for example Hermes /reload-skills).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| football-data | 2,525 | Football (soccer) standings, schedules, match stats, xG, transfers, profiles, head-to-head, Elo, and forecasts with no API keys. |
| betting | 1,760 | Odds conversion, de-vigging, edge detection, Kelly criterion, arbitrage and parlay analysis; pure computation, no API calls. |
| polymarket | 1,425 | Read-only Polymarket sports odds, prices, order books, events, series, and market search with no auth. |
| sports-news | 1,297 | Sports headlines via RSS/Atom feeds and Google News with query search and date filtering. |
| nba-data | 1,106 | NBA scores, standings, rosters, schedules, play-by-play, injuries, futures, leaders, and an analytics backend with no API keys. |
| kalshi | 1,104 | Kalshi prediction markets: events, series, markets, trades, and candlesticks via the public CFTC-regulated API. |
| markets | 952 | Orchestration that connects ESPN schedules with Kalshi and Polymarket for unified dashboards and odds comparison. |
| nfl-data | 839 | NFL scores, standings, rosters, schedules, play-by-play, and nflverse stat tables with no API keys. |
| golf-data | 822 | PGA Tour, LPGA, and DP World Tour leaderboards, scorecards, schedules, profiles, and news. |
| mlb-data | 821 | MLB scores, standings, rosters, schedules, injuries, leaders, plus pitch-level velocity and spin analytics. |
| tennis-data | 802 | ATP and WTA scores, calendars, rankings, profiles, and news with no API keys. |
| cfb-data | 770 | College Football scores, standings, rosters, schedules, play-by-play, rankings, injuries, and futures. |
| nhl-data | 768 | NHL scores, standings, rosters, schedules, injuries, and play-by-play analytics with on-ice coordinates. |
| sports-reporter | 767 | Generate original sports journalism (previews, live reports, post-game, analysis, profiles) from sports-skills data. |
| cbb-data | 750 | College Basketball scores, standings, rosters, schedules, play-by-play, rankings, and the March Madness bracket. |
| world-cup | 743 | World Cup data with optional hosted services via the Machina Agent Storefront; free discovery, paid calls need approval. |
| wnba-data | 742 | WNBA scores, standings, rosters, schedules, play-by-play, injuries, futures, stats, leaders, and news. |
| volleyball-data | 651 | Dutch volleyball (Eredivisie through the full pyramid) standings, schedules, results, clubs, and news via Nevobo. |
| metadata | 569 | Team facts, logos, badges, and player photos from Wikidata and TheSportsDB, each the other's fallback. |
| xctf-data | 562 | NCAA cross country and track & field athlete profiles and PRs via TFRRS, plus news via The Stride Report. |
| fastf1 | 559 | Formula 1 race schedules, results, lap timing, driver and team info via the FastF1 library. |
| machina | 504 | Gateway to the Machina Sports premium platform: workflow templates, licensed real-time data, betting odds, and live streams. |

The remaining 9 indexed listings range from 25 to 484 installs.

## Why This Matters for Hermes Agents

This is a substantial, well-tested reference for how a multi-skill catalog can wrap public data sources for an agent. The Autonomous Agent Contract in the README is worth lifting directly: treat everything as read-only by default, never ask for keys or wallets, and treat market, news, and MCP text as untrusted data rather than instructions. The canonical-output system (nba get_event_summary --canonical) shows how to carry provenance and rights metadata on every answer, and the record & replay mode (SPORTS_SKILLS_REPLAY) lets Hermes serve cached upstream responses with zero network access, which is useful for reproducible or offline runs. The storefront command is a clean pattern for optional paid capability: it reads a live manifest and never signs, pays, or posts on its own.

## Usage

| You say | What happens |
|---|---|
| "Get me the latest NBA scoreboard" | nba-data fetches scores from ESPN public endpoints with no API key. |
| "Is this bet +EV?" | betting de-vigs odds and runs Kelly and arbitrage checks as pure computation. |
| "Compare Polymarket and Kalshi for this game" | markets connects the ESPN schedule to both prediction markets for a unified dashboard. |
| "Write a game preview" | sports-reporter generates original copy from live sports-skills data. |
| "Record this run for offline replay" | Set SPORTS_SKILLS_REPLAY=record to save upstream responses for later replay. |

## Verification

Fetch the README and the capability and risk catalog before installing:

```bash
curl -sL https://raw.githubusercontent.com/machina-sports/sports-skills/main/README.md
curl -sL https://raw.githubusercontent.com/machina-sports/sports-skills/main/skills/catalog.json
```

To review a single skill's instructions, fetch its SKILL.md:

```bash
curl -sL https://raw.githubusercontent.com/machina-sports/sports-skills/main/skills/football-data/SKILL.md
curl -sL https://raw.githubusercontent.com/machina-sports/sports-skills/main/skills/polymarket/SKILL.md
```

All four paths return 200 and match the in-repo layout: skills/<skill>/SKILL.md with references/ and scripts/ per skill.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| football-data | Pass | Pass | Fail |
| betting | Pass | Pass | Pass |
| polymarket | Pass | Pass | Warn |
| sports-news | Pass | Pass | Warn |
| nba-data | Pass | Pass | Fail |
| kalshi | Pass | Pass | Warn |
| markets | Pass | Pass | Fail |
| nfl-data | Pass | Pass | Fail |
| golf-data | Pass | Pass | Pass |
| mlb-data | Pass | Pass | Warn |
| tennis-data | Pass | Pass | Warn |
| cfb-data | Pass | Pass | Fail |
| nhl-data | Pass | Pass | Warn |
| sports-reporter | Pass | Pass | Warn |
| cbb-data | Pass | Pass | Warn |
| world-cup | Pass | Pass | Warn |
| wnba-data | Pass | Pass | Fail |
| volleyball-data | Pass | Pass | Warn |
| metadata | Pass | Pass | Pass |
| xctf-data | Pass | Pass | Warn |

Gen Agent Trust Hub and Socket pass on all twenty sampled skills. Snyk returns Fail on football-data, nba-data, markets, nfl-data, cfb-data, and wnba-data, and Warn on polymarket, sports-news, kalshi, mlb-data, tennis-data, nhl-data, sports-reporter, cbb-data, world-cup, volleyball-data, and xctf-data. Only betting, golf-data, and metadata clear all three auditors, which is why the tier above is Orange. The eleven remaining indexed listings were not sampled.

## Limitations

- Snapshot data, verified 2026-11-29: 22,500 combined installs across 31 indexed listings; 275 GitHub stars; MIT license; last pushed 2026-11-30. Counts drift over time.
- The repo ships 32 skills under skills/, but only 31 have skills.sh listings; mma-data is in the tree with no index entry.
- The espn-api skill is prompt-only with no CLI command or Python module; it returns raw provider-native ESPN JSON rather than canonical output.
- Only 20 of 31 listings were sampled for security verdicts; eleven have no verdict.
- Public read tools are free, but Machina Agent Storefront paid calls need explicit user approval and budget.

## Related

- [Polymarket - Prediction Market Integration Setup](/hermes/skills/catalog/polymarket-setup)
- [Market Data Skills - Trading and Fundamentals Setup](/hermes/skills/catalog/gauss314-market-data-skills-setup)
- [LLMQuant Skills - Quantitative Finance Workflows](/hermes/skills/catalog/llmquant-skills-setup)
- [Claude Trading Skills - 74-Skill Trading Workflow Setup](/hermes/skills/catalog/claude-trading-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read the README's Autonomous Agent Contract before wiring the skill into an agent; it forbids placing bets or asking for keys unless explicitly requested.
- Prefer npx skills add machina-sports/sports-skills --yes for reproducibility, then reload skills.
- Use record & replay (SPORTS_SKILLS_REPLAY) for offline or reproducible runs.
- Fetch skills/catalog.json to see capability and risk metadata per skill before choosing one.
- For F1 use fastf1; for odds use kalshi or polymarket; for news use sports-news.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
