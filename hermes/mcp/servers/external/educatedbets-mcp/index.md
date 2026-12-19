---
title: "EducatedBets MCP - Sports Leans With a Public Track Record"
description: "Twenty-eight tools over sports leans, line moves, sportsbook odds and a graded public record; eight work without an account."
category: "Data & Analytics"
stars: "mcp.so submission #10228, December 19, 2026"
added: 2026-12-19
source: "chatmcp/mcpso issue #10228; https://educatedbets.net/mcp initialized, listed and driven keyless on 2026-12-19; plan page at https://educatedbets.net/pricing read the same day; registry record net.educatedbets/educatedbets 1.0.0"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, midday, sports, odds, betting, data, remote]
last_updated: "2026-12-19"
---

# EducatedBets MCP

**Sports research inside an assistant: today's games, the lean of the day in full, how lines have moved, recent results and a graded track record. Eight tools answer with no account; member tools add odds at each sportsbook, breakdowns and a bet log.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://educatedbets.net/mcp
Auth:          None for 8 tools (keyless); an EducatedBets member key for the other 20
Tools:         28 (driven keyless: 7)
Registry:      net.educatedbets/educatedbets 1.0.0 isLatest (streamable-http)
Category:      Data & Analytics
```

## The handshake, measured

`initialize` at `https://educatedbets.net/mcp` answered **HTTP 200** on protocol **2025-06-18** as `educatedbets`, title **EducatedBets**, version **0.1.0**, with `websiteUrl` https://educatedbets.net and no `instructions` string. `tools/list` answered **HTTP 200** with **28** tools. Each description opens with when an assistant should use it.

## The keyless eight

| Tool | What it returns |
|---|---|
| `todays_games` | Games for today or tomorrow: league, teams, start time in US Eastern, status and score |
| `lean_of_the_day` | One game in full: the side, the model's chance, posted odds, break-even, reasons for |
| `line_moves` | With a `game_id`: open and current spread and total; without: the biggest moves on the board |
| `results` | How recent leans finished, won or lost |
| `track_record` | Wins and losses overall, last 7 days, last 30 days and this month, with the start date |
| `game_odds` | To win, the spread and the total for one game with each sportsbook |
| `game_injuries` | Injured players per team with position, status and injury (listed keyless in the submission; not driven in this pass) |
| `game_score` | Score and status of one game |

The other 20 include `my_plan`, `game_lean`, `breakdown`, `open_breakdown`, `best_odds`, `better_odds`, `line_history`, `sim_lab`, `player_props`, `prop_scanner`, `matchup_facts`, `likely_scores`, `same_game_parlays`, `my_bets` and `custom_alerts` - the descriptions mark most of them as needing an EducatedBets member key.

## Driven keyless, with the figures returned

- **`todays_games`** for `2026-12-19` returned a mixed board of finals and live games: EPL Bournemouth **1-1** Coventry City (final), Leeds United **3-0** Fulham, Manchester City **2-1** Hull City; La Liga Espanyol **2-0** Valencia (live); Serie A Como **0-0** AC Milan; NCAAF Iowa at Tennessee; NCAAB Ohio State at Kansas. Each row carried a `game_id` and a page URL.
- **`lean_of_the_day`** returned one NHL game: Montréal Canadiens at Minnesota Wild, 7:00 PM ET, status scheduled. Lean **Minnesota Wild** moneyline, `our_chance_pct` **60.4**, posted odds **-139** at BetRivers, `break_even_pct` **58.2**, with three reasons (sportsbooks disagree on the odds; the Wild have been playing better lately; season-long ratings rate the Wild better than the odds do). The summary closes: "A lean is not a sure thing."
- **`track_record`**: scope "game results only", `since_date` **2026-04-24**. Overall **738-557 (57.0%)**; last 7 days **15-11 (57.7%)**; last 30 days **101-64 (61.2%)**; this month **56-36 (60.9%)**. Its own summary warns that favourites win more often and pay less, so "a win rate is not a profit figure".
- **`game_odds`** on the Wild game returned two books: BetRivers (home -150, away +125, spread -1.5 at +165, total 5.5, over -139, under 112) and Fanatics (-155, +130, -1.5 at +160, 5.5, -135, 110), seen 11:56 AM ET, with `more_sportsbooks_with: "Pro"`.
- **`line_moves`** on the NBA board: Orlando Magic at Atlanta Hawks - Atlanta opened -4.5 and is -4.5, total 218.5 to 216.5, opened from FanDuel, now from DraftKings. Los Angeles Lakers at Denver Nuggets - Denver opened -3.5 and is -5.5, total 231.5 to 233.5.
- **`results`**: latest settled leans include NHL Detroit Red Wings at Philadelphia Flyers, lean Philadelphia to win, **won** (Dec 18, 7:10 PM ET); NCAAF UConn at Florida Atlantic, lean **Under 68.5**, **won**.
- **`game_score`** on the Wild game: status scheduled, "has not started: it starts Sat, Dec 19, 7:00 PM ET."
- **`my_plan`** answered keyless with `locked: true`: "My plan needs an EducatedBets member key. Sign in or start the 14-day trial... then open Profile, Connect an assistant, make a key and add it to this connection."

## Plans and pricing

Read on https://educatedbets.net/pricing on 2026-12-19:

- **Free** - the public record, matchup pages, the Lean of the day with its full breakdown, top two sportsbook prices, the after-final page, bet tracker and alerts.
- **Analyst $30/mo** - the 14-day free trial runs at this level: matchup numbers, injury feed, value bets, up to three player-prop leans a day, three full game breakdowns a day, today's board top 5.
- **Pro $70/mo** - best price across eight books, market context, line history and lineup news.
- The submission states the product is for people 21+ where sports betting is legal, and describes it as research, not a promise of results.

## Where this earns its place

The catalog held odds and markets but not a graded record. [MagicMarkets MCP](/hermes/mcp/servers/external/magicmarkets-mcp/) streams live prices and places orders through a hosted trading API; the sports entries elsewhere are score boards and odds lines. EducatedBets is the first server here that answers "how accurate has this been": a public win-loss record since April 24, 2026 (738-557), settled against the line it posted before each game, with the break-even figure beside the model's chance on today's lean. That pairing - a lean with its break-even price and a track record with its sample size - is what a research question actually needs.

## Verification

- `initialize` and `tools/list`: **HTTP 200** on 2026-12-19 at `https://educatedbets.net/mcp`; `serverInfo` educatedbets 0.1.0, protocol 2025-06-18, **28** tools.
- `todays_games`, `lean_of_the_day`, `track_record`, `game_odds`, `line_moves`, `results` and `game_score` each answered **HTTP 200** keyless with the figures quoted.
- `my_plan` returned the locked message quoted above.
- Official MCP Registry search for `educatedbets` returned `net.educatedbets/educatedbets` 1.0.0 `isLatest`, streamable-http.
- No account was created; no member key was held.

## Frequently asked

### Do I need an account?

For eight of the 28 tools, no: games, the lean of the day, line moves, results, the track record, odds, injuries and scores answered or are listed as keyless. Odds from more books, breakdowns, player props and the bet log need a member key, and the 14-day trial is the Analyst level.

### How is the record defined?

Game results only, since 2026-04-24, each settled against the line EducatedBets posted before the game. Overall was 738 won, 557 lost (57.0%) on 2026-12-19; the server itself notes a win rate is not a profit figure because favourites win more often and pay less.

### What is the break-even percentage?

The share of wins a bet at the posted odds needs to break even. On the Canadiens at Wild lean the model gives the Wild 60.4% against a 58.2% break-even at -139.

### Can it place a bet?

No tool here places, funds or withdraws a bet. The tools read games, odds, lines, results and a member's own logged bets; the site describes the product as research, not a promise of results.

### Which sports are covered?

The board read on 2026-12-19 carried EPL, La Liga, Serie A, NCAAF, NCAAB and NHL; the submission also names NFL, MLB, college football and basketball, soccer and UFC.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 19, 2026 (Midday)](/hermes/mcp/sweeps/sweep-december19-2026-midday)
- [MagicMarkets MCP](/hermes/mcp/servers/external/magicmarkets-mcp/)
