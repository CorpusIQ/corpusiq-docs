---
title: "D1Standings MCP - College Sports Standings and Polls"
description: "Ten-tool remote MCP for US Division I college sports: standings, polls, Quad resumes and bubble cutlines; discovery open, calls need a subscription."
category: "Data & Analytics"
stars: "n/a (hosted remote; discovery open, paid subscription for calls)"
added: 2026-12-27
source: "chatmcp/mcpso issue #10873 (2026-12-27T19:36:00Z); keyless initialize and tools/list and one tools/call on https://www.d1standings.com/mcp read 2026-12-28 between 04:07Z and 04:10Z; the vendor site answered 403 Cloudflare to curl and to the reader proxy; official registry record com.d1standings/d1standings 1.0.0 (isLatest)"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, evening, sports, college, standings, polls, analytics, discovery-open, bearer]
last_updated: "2026-12-27"
---

# D1Standings MCP

**US Division I college sports, derived rather than scraped: a D1 Power Index, strength of schedule and resume metrics, Quad-1-4 records, conference magic numbers and postseason bubble cutlines across FBS and FCS football, men's and women's basketball and baseball, with a 2004-present archive. The catalog's first college-sports surface.**

```
Server type:   Remote (Streamable HTTP, hosted)
Endpoint:      https://www.d1standings.com/mcp
serverInfo:    "D1 Standings Remote MCP" 1.0.0, protocol 2025-03-26
Auth:          initialize and tools/list open; every tools/call needs a Commercial API subscription (Bearer)
Tools:         10
Registry:      com.d1standings/d1standings 1.0.0 (isLatest, published 2026-12-27T19:33:30Z)
Repo:          github.com/ticklayer/d1standings (MIT public metadata and skill export)
Discovery:     https://www.d1standings.com/llms.txt and /skill.md
Filed:         chatmcp/mcpso #10873, 2026-12-27T19:36:00Z
```

## The handshake, measured

A keyless `POST initialize` answered **200** on protocol **2025-03-26** as **D1 Standings Remote MCP** **1.0.0**. Its instructions string states the gate and the disclaimer in the same paragraph: *"Discovery is open. Every tools/call requires an active Commercial API subscription (Authorization: Bearer ... from https://www.d1standings.com/pro). D1Standings.com is an independent college sports standings, polls, and statistical analytics publication. It is not affiliated with, endorsed by, or sponsored by the NCAA, any university, athletic conference, poll organization, or bowl/tournament committee."*

A keyless `POST tools/list` answered **200** with **ten** tools, every one taking a `division`.

| Tool | Required input | What it returns |
|---|---|---|
| `get_live_standings` | `division` | Live division digest, Top 25 movers, conference leaders |
| `get_conference_table` | `division`, `conference` | Conference standings with D1 Power Index, SOS/SOR, Pythagorean wins, luck delta, magic numbers |
| `get_national_polls` | `division` | Weekly Top 25 polls with consensus divergence (Poll minus Power Index) and week-over-week movers |
| `get_bubble_cutline` | `division` | Postseason projections: 12-team FBS, 24-team FCS, 68-team MBB/WBB, 64-team baseball |
| `get_team_resume` | `division`, `team` | A program's Power Index, SOS/SOR, Pythagorean efficiency, poll trajectory, multi-year history |
| `get_quad_breakdown` | `division`, `team` | Home, neutral and away Quad-1-4 (basketball and baseball) or Tier 1-4 (football) splits |
| `get_sos_leaderboard` | `division` | Programs ranked by SOS, SOR, Power Index or Pythagorean luck delta |
| `get_poll_movers` | `division` | Biggest risers and fallers and Poll-versus-Power-Index gaps |
| `get_historical_season` | `division`, `season` | Season-accurate standings and conference leaders on the 2004-present archive, preserving realignment |
| `get_program_profile` | `team` | Cross-division athletic summary for a university across football, basketball and baseball |

## The call gate, measured

`tools/call` on `get_live_standings` with `sport: basketball` returned HTTP **401**:

```
-32001  Commercial API subscription required. Pass Authorization: Bearer <token>
        (subscribe at https://www.d1standings.com/pro)
        data: { reason: missing_bearer_token, subscribeUrl: https://www.d1standings.com/pro, disclaimer: ... }
```

**Discovery open, execution gated.** No call was driven past the gate, so this guide records the handshake, the ten schemas and the gate, and nothing about the payloads.

## Pricing

The vendor pages **https://www.d1standings.com** and **/pro** answered **403** to a browser user agent from this egress and **403** through the reader proxy, both times a Cloudflare verification page ("Just a moment..."), so no plan price could be read this pass. The subscription URL named in the 401 body is https://www.d1standings.com/pro.

## Recorded limits

- **No tool was executed.** Every `tools/call` needs a Commercial API subscription; the gate answered 401 with the subscribe link.
- **The vendor site is behind Cloudflare** and refused both direct curl and the reader proxy at 403, so the price list, the sample data and the division names could not be read.
- **Divisions are named in the filing, not measured.** The filing lists FBS Football, FCS Football, Men's and Women's D1 Basketball and D1 Baseball; the `division` argument enum was visible in the schema but no value was used successfully.
- **The disclaimer travels in the payload.** The instructions state the site is independent of the NCAA, universities, conferences and poll organisations and that the projections are not wagering advice.
- **Same publisher as ZeroTerm.** A second filing the same hour (#10875, ticklayer/zeroterm) comes from the same author.

## FAQ

### Can I call it without a subscription?

No. `initialize` and `tools/list` answer keylessly, but `tools/call` returned HTTP **401** with `-32001` and `reason: missing_bearer_token`, naming https://www.d1standings.com/pro.

### What makes it different from a sports scores feed?

The ten tools return derived metrics rather than raw scores: a D1 Power Index, SOS/SOR, Pythagorean wins, luck delta, Quad-1-4 or Tier 1-4 résumé splits, conference magic numbers and bubble cutlines across 12-team FBS, 24-team FCS, 68-team basketball and 64-team baseball, plus a 2004-present archive that keeps conference realignment intact.

### Is the data official NCAA data?

No. The server's own instructions say it is an independent publication, not affiliated with, endorsed by or sponsored by the NCAA, any university, conference, poll organisation or bowl/tournament committee.

## Related guides

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Ecosystem Sweeps](/hermes/mcp/sweeps/)
