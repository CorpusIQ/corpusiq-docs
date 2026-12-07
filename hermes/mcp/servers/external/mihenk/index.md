---
title: "Mihenk - Measured Crypto KOL Data for Agents"
description: "Keyless MCP that measures crypto influencers: score, typical reach, organic share of attention and price moves after their posts, with deleted posts kept."
category: "Financial Data"
stars: "n/a (hosted vendor endpoint, no account and no key)"
added: 2026-12-06
source: "the chatmcp/mcpso submission #9042 filed 2026-12-06T19:15:23Z; POST initialize, tools/list and three of five tools/call requests on https://app.mihenkai.com/mcp read 2026-12-07 at 04:05Z, with the fourth refused at the daily free limit"
relevance: "★★"
tags: [mcp, discovery, sweep, evening, crypto, influencer-analytics, kol, social-measurement, due-diligence, keyless, x402, remote-mcp]
last_updated: "2026-12-06"
---

# Mihenk

**A measurement layer for crypto influencers rather than a leaderboard. It returns a score, the reach a post typically gets as against the follower count, the share of attention that looks organic, and what the price did in the 24 hours after a call. Five tools, keyless, with a hard daily limit.**

Creator analytics in the catalog is broad but built for brand campaigns: [Influee](/hermes/mcp/servers/external/#influee-mcp-new) for campaigns and matching, HypeAuditor on audience quality, Adology on competitor creative. None of them measures a promoter against what the market did afterwards, and none keeps deleted posts. That is the specific job here, and it is the first token-level attention forensics surface in this catalog.

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://app.mihenkai.com/mcp
Auth:          none for the five tools
Tools:         5, read-only
Free allowance: 3 tool calls a day per IP address
Paid tier:     x402, per record
```

## The handshake, measured

`initialize` with no credential answered **200** as `mihenk`, title **Mihenk AI: measured crypto KOL data**, version **1.0.1** on protocol **2025-06-18**. Its instructions set the frame in one line: it measures KOLs and explicitly is not investment advice, and full records are sold per call on the x402 Agent API.

`tools/list` answered **200** with **5** tools: `kol_lookup`, `organic_interest`, `ecosystem_report`, `evidence_search` and `kol_basket`.

## One account, measured

`kol_lookup` on `cobie` returned:

```
mihenk_score:      9.6 (0 to 10)
real_reach:        531,431 typical views per post
followers:         1,194,541
audience_quality:  0.208
topics:            Trade
account_type:      TEAM
region / language: GLOBAL / en
measured_on:       2026-08-25
calls_90d:         measured 0, share null
```

Two things in that payload are worth more than the score. The first is the gap between **1.19M followers** and **531k typical views**, which is the reach question a brand actually has. The second is `measured_on: 2026-08-25`, a measurement date more than three months old at the time of reading, printed in the payload rather than assumed current. `calls_90d` came back with `measured: 0` and null shares, so for this account the call record is simply absent, and the tool says so instead of returning a zero that would read as a bad record.

## Attention on a token, split organic from coordinated

`organic_interest` on **PEPE** over **7** days:

| Field | Value |
|---|---|
| Token | PEPE on Ethereum, `0x6982508145454ce325ddbe47a25d4ec3d2311933` |
| KOLs | 55, of which 24 strong |
| Posts | 103 |
| Views | 159,273 |
| Organic share of views | 100.0% |
| Coordinated posts | 0 |
| Real reach | 288,441 |

The top-KOL table carries the score, the account's own reach and its post and view counts, so it is possible to see that the account with nine posts (`PepeCZBinance`, 15,853 views, score 3.9) contributed less attention than one post from an account with a score of 6.9. Coordination is defined in the tool description: three or more accounts publishing the same text count as coordinated.

## A chain, with the volume question attached

`ecosystem_report` on **solana** over **7** days returned **254** KOLs, **507** posts, **96** tokens and **1,417,552** views, with **25%** of posts followed by more trading volume. The token table ranks by KOL count and views (`STONK` 17 KOLs and 56,922 views, `MIHAO` 15 and 38,574, `CLAUDIA` 14 and 29,865), and the trading table lists KOLs whose posts were followed by volume with `median_volume_x` between **1.56** and **2.12** and `share_volume_up` of 67 to 100 percent. One row shows the honest shape of this data: `EagleEye_Crypto` lifted volume 2.12 times with 67 percent of posts up, while the median 24-hour price move in the call direction was **-10.2 percent**. Attention and price are separate measurements and the payload keeps them separate.

## Limits, recorded

- **Three tool calls a day per IP address.** The fourth call answered HTTP **200** with `isError: true` and the text `Free limit reached: 3 tool calls a day per IP address (resets at 00:00 UTC)`. On a shared egress IP that is a sharply limited allowance, and a guide that quotes more than three measurements has spent them.
- **The free tier is a sample.** Full records are per call over x402 at **0.01 USDC** for `kol/cobie` as published in the response links, so the free tools establish the shape and the paid tier supplies the depth.
- **Measurement dates vary by account** and are printed per record. Read `measured_on` before quoting a score.
- **`evidence_search` and `kol_basket` were not driven** in this pass, because the daily allowance was spent. What they claim is archived posts including deleted ones, and the coins a KOL promoted with median 24-hour moves.
- **Crypto only.** X accounts with token calls; no coverage of non-crypto creators or of paid brand campaigns.

### What can an operator ask it?

Is this promoter's reach real or is it followers; was the attention on a token organic or a coordinated push; which KOLs moved volume on a chain this week and did price follow; what did this account post before it deleted it. What it cannot do: price a campaign, list contact details, measure off-crypto creators, or return a call record where none was measured.

## Connect it

```json
{
  "mcpServers": {
    "mihenk": {
      "type": "http",
      "url": "https://app.mihenkai.com/mcp"
    }
  }
}
```

Spend the three daily calls deliberately: `kol_lookup` on the account in question, `organic_interest` on the token, and `ecosystem_report` on the chain when the question is market-wide rather than about one promoter.
