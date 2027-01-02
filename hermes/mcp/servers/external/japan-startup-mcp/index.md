---
title: "Japan Startup MCP - VPO Pitch Data and Trends"
description: "Keyless read-only MCP over VENTURE PITCH ONLINE public data: startup profiles, twice-monthly pitch events, 2026 trends and a 10-year fact bank."
category: "Finance / Startups"
stars: "n/a (hosted remote Streamable HTTP, keyless, 5 read-only tools)"
added: 2027-01-02
source: "mcpservers.org sitemap shard servers/21 addition read 2027-01-02T10:01Z (slug oikawashinichiro-japan-startup-mcp); POST https://venture-pitch-online.com/mcp initialize 200 as vpo-japan-startup-mcp 1.0.0 and tools/list 5 tools; four tools/call driven the same hour; registry.modelcontextprotocol.io returned no record under the name"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, japan, startups, venture-capital, pitch-events, open-data, keyless]
last_updated: "2027-01-02"
---

# Japan Startup MCP

**A read-only public window into VENTURE PITCH ONLINE (VPO), the twice-monthly Japanese online pitch event: verified public startup profiles, the upcoming event calendar with registration links, a 2026 pitch-trends dataset under CC-BY-4.0, and a 10-year fact bank (116 events, 565 pitches, 539 companies). Public information only, no financials.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://venture-pitch-online.com/mcp
Auth:          none
Tools:         5, all read-only
serverInfo:    vpo-japan-startup-mcp 1.0.0
Registry:      no record found on registry.modelcontextprotocol.io
Vendor:        venture-pitch-online.com (VPO-ONE LLC, Tokyo)
```

## The handshake, measured

`POST https://venture-pitch-online.com/mcp` with a JSON-RPC `initialize` and no credential answered **HTTP 200** as **vpo-japan-startup-mcp 1.0.0** on protocol 2025-06-18.

The initialize `instructions` say: read-only public MCP server. Use the tools to search public Japanese startups, list twice-monthly free online pitch events, retrieve verified 2026 Japan startup pitch trends (CC-BY-4.0) and get official directory and investor sourcing links. Public information only.

`tools/list` answered **HTTP 200** with **5** tools:

| Tool | What it returns |
|---|---|
| `search_japan_startups` | Search verified public profiles of early-stage startups that presented at VPO; company name, founder name and role, public business summary (English and Japanese) |
| `list_pitch_events` | Upcoming and recent twice-monthly free online pitch events with registration links |
| `get_japan_startup_trends_2026` | The 2026 dataset: 22 events, 120 pitch appearances, 113 unique startups, quarterly breakdown and sector shares |
| `get_japan_startup_10year_factbank` | Multi-year fact bank 2018 to 2026: 116 events, 565 pitches, 539 unique companies, yearly breakdown, PR fact cards |
| `get_vpo_entry_links` | Official VPO URLs and guidance by caller role (overseas startup, japan startup, investor VC/CVC, partner) |

## Driven: four calls on 2027-01-02

- **`search_japan_startups` `{"limit": 3}`** returned 3 profiles with full bilingual summaries: **JAFAN Inc.** (CEO Kiho Soejima - manages the official Arita Town Instagram "Arita Ware Fan Club", about 85% of its 32,000 followers overseas), **emotivE Inc.** (President & CEO Masayuki Kessoku - neuro-symbolic AI elderly monitoring, "Anshin Nikki", 448-person trial across 18 locations, about 88% daily usage), **Shokunin Media Co., Ltd.** (Representative Director Yoshihiro Sato - training-guaranteed staffing for construction managers). A query of `AI` returned 3 rows and the note "Public information only (no private financials)".
- **`get_japan_startup_trends_2026`** returned the dataset `VPO Japan Early-Stage Startup Pitch Trends 2026 (Q1-Q4)`, publisher **VPO-ONE LLC, Tokyo**, licence **CC-BY-4.0**, period 2026-01-01 to 2026-12-31, privacy note "100% aggregated statistics only". Annual summary: **22 events held, 120 pitch appearances, 113 unique startups**; quarterly **Q1 6 events / 31 pitches, Q2 4 / 22, Q3 6 / 34, Q4 6 / 33**. Sector share of 113 tagged startups: **AI / Data 79 (69.9%)**, SaaS / B2B Software 60 (53.1%), Enterprise DX 44 (38.9%), Healthcare / Biotech 28 (24.8%), Consumer / Marketplace 27 (23.9%), DeepTech / R&D 15 (13.3%), Japan-Global / Cross-border 14 (12.4%), Hardware / Robotics / IoT 13 (11.5%), Fintech 3 (2.7%). The same answer carries multi-year trends: 2024 24 events / 144 pitches, 2025 18 / 104, 2026 22 / 120, with AI share 22.9% (2024), 25% (2025) and **46.4%** (2026, strict keyword match).
- **`get_japan_startup_10year_factbank`** returned a 33 KB fact bank generated 2027-01-01T04:41:44Z: years in db 2018 to 2026, **116 verified events, 565 pitch appearances, 539 unique companies**, PR fact cards and year-over-year rising keywords. Top card: explicit AI-focused startups rose from 22.9% (2024) and 25% (2025) to 46.4% in 2026 (69.9% on broad classification); fastest-rising theme Manufacturing & Robotics 10.6% to 21.4% (+10.8pt), then Healthcare & Aging Society (+10.6pt).
- **`list_pitch_events` `{"limit": 5}`** returned upcoming editions: **Vol.150 on 2027-12-16** (vp150.peatix.com), **Vol.133 on 2027-04-15** (vp133.peatix.com), **Vol.129 on 2027-02-10** (vp129.peatix.com) and more, twice a month, free online via Zoom, each with an event archive URL.
- **`get_vpo_entry_links` `{"role": "investor_vc_cvc"}`** returned the investor desk URLs (contact?type=investor, /en/partners, /en/directory, /en/data-2026) and the recommended action to browse the directory, attend events or request tailored sourcing.

## Limits, caveats and defects

- **Two surfaces disagree by one startup.** The 2026 dataset's `annual_summary` says **113 unique startups** while the multi-year block in the same answer and the fact bank count **112 unique companies for 2026** (113 vs 112) - recorded as returned.
- **Public information only, and the vendor enforces it**: no revenue, funding amounts, valuations, employee counts or personal contacts; the fact bank carries a privacy guarantee that the data is aggregated statistics only.
- **The dataset is CC-BY-4.0** with a citation line inside every answer: "Source: VENTURE PITCH ONLINE (https://venture-pitch-online.com/en/)".
- **No registry record** was found under the product name on registry.modelcontextprotocol.io.
- Profiles are self-reported pitch summaries, not verified financials; the vendor's own note is "verified public profiles".

## FAQ

### Is Japan Startup MCP free to use?

Yes. `initialize`, `tools/list` and all four driven `tools/call` requests answered **HTTP 200 without a credential**.

### What is VENTURE PITCH ONLINE?

A Japanese twice-monthly online pitch event (free, Zoom) that has run since 2017. The MCP exposes its public archive: 116 events and 565 pitch appearances from 2018 to 2026.

### Can an investor source deals through it?

The tools return public profiles and the vendor's investor/CVC sourcing desk links (`get_vpo_entry_links` with role `investor_vc_cvc`); the desk itself is a contact form, not an MCP call.

## See also

- [VENTURE PITCH ONLINE 2026 data](https://venture-pitch-online.com/en/data-2026) - the open dataset behind `get_japan_startup_trends_2026`
- [VPO startup directory](https://venture-pitch-online.com/en/directory) - the public directory
