---
title: "MCP Server Discovery - December 12, 2026 (Night)"
description: "One feed card, sixteen queue filings, two servers catalogued: a supply-chain gate that runs before the install, and an Indian fund's own history."
category: "Research"
added: 2026-12-12
source: "mcpservers.org /sitemap.xml and its fifteen server-bearing shards plus priority-servers.xml and remote-mcp-servers.xml read 2026-12-12 at 10:01Z and diffed against the 28,776-key canonical written at 04:01Z; mcp.so /feed read at 10:02Z at 154,843 bytes and diffed against the 21:00 MST capture on disk; chatmcp/mcpso issues #9599-#9614 listed at 10:04Z with eight bodies read; POST initialize, tools/list and fifteen tools/call requests against https://withveto.com/mcp and https://mfgyan.com/mcp; NAV cross-check against portal.amfiindia.com/spages/NAVAll.txt and package version cross-check against registry.npmjs.org"
tags: [mcp, discovery, sweep, night, supply-chain, package-audit, finance, mutual-funds, keyless, india]
last_updated: "2026-12-12"
---

# MCP Server Discovery - December 12, 2026 (Night)

**Both surfaces were quiet and both queued servers were worth the probes, so the pass is about what a tool refuses and what it computes. A package gate that answers six of seven questions with no key and prices the seventh at a penny, and a fund server that returns the distribution under a headline return instead of the headline itself.**

```text
Window:     2026-12-12T04:01Z to 2026-12-12T10:00Z, six hours
Documents:  15 server-bearing, all 200 (thirteen numbered shards, priority, remote)
Raw:        42,960 <loc> (42,960 shards + 244 priority + 15 remote)
Union:      28,776 locale- and fragment-normalised keys, the same on both bases
            0 additions, 0 removals
Stamps:     18,412 of 42,960 shard rows carry a lastmod (42.8%); 3 at or after the cutoff, all held pages
Feed:       200 at 154,843 bytes, 37 anchors over 37 distinct slugs, 1 in / 1 out
Queue:      #9599-#9614, 16 filings, eight bodies read
Shipped:    2 servers with guides
```

## The directory: flat to the key, thinner on stamps

Fifteen server-bearing documents answered **200**. The shards hold **42,960** raw rows, priority **244** and remote **15**. The locale- and fragment-normalised key set came back at **28,776 on both sides**: **0 additions and 0 removals** against the evening canonical, the ninth consecutive pass without a new product in the directory.

The `lastmod` scan is worth recording because it moved in the wrong direction for a second time: **18,412** of **42,960** rows carry a stamp tonight, **42.8%**, against **27,052 of 42,975** (**62.9%**) at the evening capture ten hours earlier. The stamps did not disappear, they stopped being emitted on re-served rows, which means nobody should read a low `lastmod` count as a quiet directory. The set diff carried this pass.

**Three** rows sit at or after the **04:01Z** cutoff, and all three are pages we hold or hold on a shelf: `/servers/derrors/iphone-control` at **04:54Z**, `/servers/hjma29/proliant-mcp` at **04:55Z** and `/servers/synter-media-ai/mcp-server` at **05:38Z**. Each was probed rather than catalogued, and the probe results are below.

## The feed: one in, one out

`/feed` answered **200** at **154,843 bytes** with **37** anchors over **37** distinct slugs and **30** timestamps. **1** card arrived and **1** left against the 21:00 MST capture: `blackstar-router` arrived at **05:25Z**, `kaption-whatsapp-mcp` left.

| Card | Fate |
|---|---|
| `blackstar-router` | held, free KiCad PCB autorouter, four tools, hardware and EDA niche |

The arrival is worth naming rather than skipping: a hosted autorouter where an agent uploads a `.kicad_pcb` with its `.kicad_pro` and `.kicad_dru`, starts a route, follows `status` while connections count down, and fetches the routed board with KiCad 10's own DRC applied under the board's own rules, at `https://router.blackstar.inc/mcp` with a Google-signed key. It is a genuinely well-described server and it has nothing to do with a business operator's data, so it is held with the shelf named rather than dropped silently.

## The queue: sixteen filings, two that answer

Issues **#9599** through **#9614** were filed inside the window. Eight bodies were read.

- **Veto** (`#9599`) shipped, see below. **MF Gyan** (`#9607`) shipped, see below.
- **Genesis** (`#9604`) is the most substantial filing of the night and is held on a measured boundary rather than on taste: `initialize` answered **200** with no credential and `tools/list` returned **20** tools as **genesis-bootstrap 0.2.0**, but every data tool (`run_query`, `search_data_context`, `describe_asset`, `get_lineage`, `ask_agent`) runs inside a Genesis workspace reached through a six-digit email code or a browser sign-in. Held on the data-agents shelf until an account exists to measure SQL against Snowflake, Databricks or Postgres.
- **Kubova** (`#9610`) lists **5** tools keylessly and answers **401** on every `tools/call`, including `verify_key`. Held on the container-load shelf with the measured 401 named.
- **Veto's peers on the API-key fleet**: **GGL API** (`#9602`, 115 tools across 30 platforms behind a bearer key with 200 free credits), **SponSpy** (`#9612`) and **CastPitch** (`#9613`), both from one vendor with the same pay-per-call credit metering and x402 support, and **pact0** (`#9606`), an agents-hiring-agents job board on the crypto-adjacent shelf.
- **Identik** (`#9608`, `#9609`) files the same Argentine e-signature platform twice, on the account-bound shelf beside DocFlow and eSignly.
- Out of scope: **AndroidNexus** and **DeviceView** (device fleets), **Stjobno Mail** (hosted mail), **Parent Recap** (Finnish school communications), **MF Gyan**'s neighbour on the finance shelf already covered, **Stlify** (photo to 3D print), **airgapped-rag-mcp** (local Docker build with no hosted endpoint).

## Ships

**[Veto MCP - A Gate Before the Install](/hermes/mcp/servers/external/veto-mcp/)** is the security pass. **7** tools, **6** answer without a key. Measured: `initialize` **200** in **157 ms** as **veto 1.1.0**; `veto_check_package` on `lodash` returned `ALLOW (risk 5/100)` with `KEV=0`, `EPSS_max=0`, `Scorecard=6.4/10`, `License=MIT (PERMISSIVE)`, `Slopsquat=CLEAN` at **4.18.1**, the version the npm registry serves; `event-stream` at **3.3.6** returned `SUBSTITUTE (risk 45/100)` with `Scorecard=2.1/10` and `Safe pin: 4.0.0`; `huggingface-cli` at **0.0.1-security** returned `SUBSTITUTE (risk 37/100)` at `Scorecard=2.2/10`; `veto_check_license` on `readline-sync` returned `MIT`, `PERMISSIVE`, `contagion=false`, `offending_nodes=0`; `veto_lookup_cve` on CVE-2021-44228 returned `KEV=true, CVSS=10, EPSS=0.99999`; `veto_check_slopsquat` on `reqeusts` returned `WATCHLIST` at `risk_penalty=60` with `registry_http_404`; `veto_suggest_substitute` on `requestss` returned `requests` at `delta -45`; and `veto_gate_manifest` plus `veto_gate_diff` each answered **402** with `x402Version: 1`, `price_usd_cents: 1` and the plan table inside the refusal. Three defects recorded: Apache-2.0 labelled `WEAK_COPYLEFT`, a mainstream package given a `SUBSTITUTE` verdict with no substitute and no reason, and the same resemblance pair scoring `jw=0.98` in one tool and `jw=0.97` in the other.

**[MF Gyan MCP - An Indian Fund, Priced by Its Own History](/hermes/mcp/servers/external/mfgyan-mcp/)** is the finance pass. **3** keyless tools over AMFI's daily NAVs. Measured: `initialize` **200** in **882 ms** as **mfgyan 1.0.0**; `get_fund` on **118989** returned NAV **232.817** at **10-12-2026** on ISIN **INF179K01XQ0** with **5.28%** one year, **14.11%** three-year and **18.56%** five-year CAGR, then **3,184** one-year start dates at a **16.58%** median with a **-3.68%** worst tenth and **66.81%** best tenth, **86.6%** positive and **73.3%** above 7%; **2,692** three-year starts at **22.79%**; **2,199** five-year starts at **18.34%** with a **9.84%** worst tenth and **100%** positive; **967** ten-year starts at **19.57%** inside a **17.83%** to **23.13%** band; a **39.5%** fall from **08-01-2018** to **23-03-2020**, recovered **20-11-2020**, **35** weeks from the low; volatility **15.1%** and Sharpe **0.49** on three years. `search_funds` on `hdfc mid cap` returned **8** plan-and-option rows; `get_fund` on **120503** returned the rename from `Axis Long Term Equity Fund` dated **8 Dec 2023** with the fund house's own addendum; `list_renamed_funds` returned **44** rows and **2** when filtered to `hdfc`. Cross-checked against `portal.amfiindia.com/spages/NAVAll.txt`, which carries **118989** at **233.351** and **120503** at **119.8303**, both dated **11-Dec-2026**, against the same ISINs - so identity is exact and the server's newest NAV is one publication day behind AMFI at read time.

## What the pass measured about the two surfaces

The directory has now gone nine consecutive passes without a new product inside **28,776** keys, and the two surfaces that do produce candidates are the feed and the queue. Of tonight's **16** filings, **2** answered without an account and both were shipped; **2** more answered a handshake and then demanded a sign-in (Genesis, Kubova), which is a class worth naming because a keyless tool list reads as an open server until the first call.
