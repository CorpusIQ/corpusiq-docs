---
title: "Infracircle MCP - Bare Metal Server Price Search"
description: "Keyless MCP search over bare metal dedicated server prices: filters for cores, RAM, storage, budget and country, with each provider's rating."
category: "Infrastructure / Hosting"
stars: "0 (remote Streamable HTTP, keyless; two tools, both driven)"
added: 2026-12-23
source: "chatmcp/mcpso issue #10526 (infracircle, December 23, 2026 night sweep); https://infracircle.dev/mcp driven 2026-12-23 over a keyless 2025-06-18 initialize, tools/list (two tools) and sixteen tools/call requests; infracircle.dev/docs/mcp and the official registry read the same day"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, night, hosting, bare-metal, servers, infrastructure, keyless, remote]
last_updated: "2026-12-23"
---

# Infracircle MCP

**Ask an assistant to size a dedicated server and it will quote a list price it has no way to see. This server answers from a price sheet covering thousands of providers: filter by cores, RAM, storage, budget and country, and get each offer's monthly price, the provider's rating, its outages in the last 90 days and a link to the order page.**

```
Server type:   remote Streamable HTTP
Endpoint:      https://infracircle.dev/mcp
Server:        infracircle, version 1.0.0, title "infracircle: bare metal server prices"
Protocol:      2025-06-18
Auth:          none (no key, no account, no OAuth)
Tools:         2
Website:       https://infracircle.dev
Docs:          https://infracircle.dev/docs/mcp
Registry:      dev.infracircle/infracircle 1.0.2 isLatest (1.0.0, 1.0.1 and 1.0.2 published 2026-12-11)
Listed on:     the mcp.so submission queue as #10526
```

## The handshake, measured

`initialize` answered **200** with no credential and no `WWW-Authenticate` header, on protocol **2025-06-18**, as **infracircle** version **1.0.0**, with `tools` capability only (no resources, no prompts, no session id). The instructions string states the source and the value score: infracircle.dev lists the dedicated servers of thousands of providers with monthly price, CPU, cores, RAM, storage, transfer, location, the provider's rating and reliability; prices are per month in US dollars converted from the provider's own currency; and Value is what servers with the same CPU power, RAM and storage usually cost divided by this one's price, so above 1 means cheaper than usual.

## The two tools

| Tool | Required | What it returns |
|---|---|---|
| `find_servers` | none | Matching servers, a by-size summary and a count of what each default filter held back; every server carries provider, plan, CPU, cores, vCPUs, CPU score, RAM, storage, transfer, location, monthly price in USD and the local currency, setup fee, value, usual price, rating, reviews, reputation, uptime promised, 90-day outages and the order page |
| `get_provider` | `name` | One provider: rating and review count, reputation band, uptime promised, outages in the last 90 days, servers listed and in stock, countries, cheapest price and its cheapest servers |

## Driven: defaults first, then the same query widened

- `find_servers` with `min_cores: 8`, `min_ram_gb: 32`, `max_price_usd: 100`, `countries: ["DE"]` returned **1** server: **Unihost OVE-R2**, Xeon E-2388G (8 cores, 16 vCPUs), **64 GB** RAM, 2 x 512 GB NVMe, 1 Gbps, locations Canada, France, Germany and Poland, **$93.97** a month plus a **$69.38** setup fee, value **2.89** against a usual price of **$271.57**, provider rating **4.5** from **160** reviews, **99.9%** uptime promised, price read **2026-12-22**. The response's `held_back` block said the 1 Gbps default had removed 2 more servers from 1 provider.
- The same query at `max_price_usd: 80` returned **0**, with `held_back` naming ECC (2 servers, 1 provider) and 1 Gbps (2 servers, 1 provider).
- `min_cores: 16`, `min_ram_gb: 64`, `max_price_usd: 200` returned **11** rows: 9 in the 12xlarge band from 7 providers (cheapest **$149.55**) and 10 in 8xlarge from 7 providers (cheapest **$144.31**). Top rows: iWebFusion Dual Silver 4116 (24 cores, 256 GB, 2 TB NVMe, **$150.00**, Charlotte NC or Bend OR, rating 4.4), Unihost SYS-05 (24 cores, 96 GB, **$149.55**), BelHost SWD-2x-Silver-4214 (24 cores, 128 GB, **$159.28**, rating 4.8), OVHcloud RISE-5 (24 cores, 128 GB, **$192.41**) and HostingSource AMD EPYC 7402P (24 cores, 128 GB, **$199.00**).
- `recommended: false` with `max_price_usd: 50` and `sort: "price"` returned **471** rows; the cheapest five ran **$5.00** to **$7.19** a month on older hardware (AMD Opteron X2150 and Xeon X5650/X5660) in New York, Istanbul, Izmir, Tehran and Denizli.
- `recommended: false` with `one_per_provider: false` returned **62,393** server listings against **3,275** under the default one-per-provider rule; the unfiltered default call returned **83** rows. A `max_price_usd: 5` call returned **0**.
- `get_provider` **Hetzner**: rating **3.0** from **3,804** reviews, Well-established, 99.9% uptime promised, **0** outages in 90 days, **115** servers listed and **115** in stock, Germany and Finland, cheapest **$65.96** (Auction #3139154, Ryzen 5 3600, 6 cores, 64 GB, 2 x 512 GB NVMe, refurbished, usual price **$223.61**) and an Xeon E5-1650V3 with 128 GB and 4 TB HDD at **$70.23**. Lower-case `hetzner` resolved to the same record.
- `get_provider` with `NoSuchProviderXYZ` returned an `isError` result: "no provider named 'NoSuchProviderXYZ'".

## Recorded defects and caveats

- **The default (`recommended: true`) applies fourteen filters, and only its response says so.** NVMe only, ECC, 50+ reviews, 3.75 stars, 11+ employees, 1 Gbps, 10 TB+ transfer, 960 GB+ storage with per-size floors, an English website, CPU generation 5+ and three AWS families. A realistic 8-core, 32 GB, under-$100 query returns **1** row until `recommended: false` is passed, when 471 rows appear at $50.
- **`total` counts after `one_per_provider` while `by_size` counts before it, and the two do not reconcile exactly.** The same call returned `total: 3,275` beside a `by_size` sum of **61,648**, and `total: 62,393` beside the same 61,648 with the rule off. Reading `total` as the number of matching servers is off by roughly twenty times.
- **The registry version and the server version disagree.** `serverInfo.version` is **1.0.0**; the official registry lists **1.0.2** as isLatest, all three versions published on 2026-12-11, and the repository URL changed between them.
- **`transfer_tb: null` means unlimited, not unknown.** The row also carries the provider's local currency price beside the USD conversion, and `price_read_on` is a per-server read date (mostly 2026-12-22 and 2026-12-23) rather than a live quote.
- **An empty result is not a refusal.** `total: 0` arrives with HTTP 200 and `isError: false`, the applied filters echoed back, and the `held_back` counts that explain what the defaults removed.

## Where this earns its place

This is the first guide in the tree for **bare metal server price search**. The catalog index returns no match for `bare metal` or `dedicated server`; the nearest neighbours are the VPS and GPU price surfaces.

The question is one operators actually ask: which dedicated box gives this workload the most for this monthly budget. The answer comes back with the provider's review count, promised uptime and 90-day outage count beside the price, so a cheap quote from an unrated provider is visible as one.

## Limits

- **Read-only.** No purchase, no account, no provisioning: every row links to the provider's own order page.
- **Coverage is the sheet's, not the market's.** "Thousands of providers" per the instructions; no total is published, and recommended-off counts read 3,275 providers and 62,393 listings.
- **Older hardware carries the low end.** The cheapest rows are 2013-era Xeons and APUs; the CPU generation filter (default 5+) is what removes most of them.
- **Prices are converted, not quoted.** The USD figure is a conversion from the provider's currency, and the read date rides on each row.

## FAQ

### Do I need an API key or an account?

No. `initialize`, `tools/list` and both tools answered keyless over Streamable HTTP, with no `WWW-Authenticate` header.

### What does `recommended` change?

It turns on fourteen filters used by the infracircle.dev default view: NVMe only, ECC, 50+ reviews, 3.75+ rating, 11+ employees, 1 Gbps, 10 TB+ transfer, 960 GB+ storage, English website, CPU generation 5+ and three AWS family bands. Pass `recommended: false` to search the whole sheet, and read the `held_back` block to see what any filter removed.

### Can it buy or provision the server?

No. It returns the offer, the provider's track record and the order page; the purchase happens on the provider's site.

### Why does `total` not match the servers shown?

`total` is the count after the default one-per-provider rule; `by_size` counts every matching listing before that rule, and `limit` caps how many rows come back.

## Related guides

- [VPS Scouter MCP - Live VPS Prices Across 41 Providers](/hermes/mcp/servers/external/vps-scouter-mcp/)
- [GPU Finder MCP - Live Cloud GPU Prices and Stock](/hermes/mcp/servers/external/gpufinder-mcp/)
- [CoreHu GPU Cloud MCP - Priced GPU Hours, Gated](/hermes/mcp/servers/external/corehu-gpu-cloud-mcp/)
