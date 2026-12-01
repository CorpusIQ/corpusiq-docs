---
title: "VPS Scouter MCP - Live VPS Prices Across 41 Providers"
description: "Seven keyless tools over 529 VPS plans from 41 providers: cheapest by spec, head-to-head comparisons and a tracked price-change log."
category: "Development & Infrastructure"
stars: "n/a (read-only public endpoint, CC BY 4.0 data; open repository at github.com/vpsscouter/vpsscouter-mcp)"
added: 2026-12-01
source: "A queue filing on mcp.so (#8571) on 2026-12-01; keyless initialize, tools/list and six tools/call requests on https://vpsscouter.com/mcp, every figure reconciled against the vendor's own page for the same plan, plus the vendor's MCP page read the same morning"
relevance: "★★★"
tags: [vps, hosting, pricing, cloud-cost, finops, infrastructure, procurement, remote-mcp, keyless]
last_updated: "2026-12-01"
---

# VPS Scouter MCP

**Every infrastructure decision starts with the same question, and the honest answer is "it depends which provider's pricing page you last opened".** VPS Scouter reads the published list prices of **529 VPS plans from 41 providers** from each provider's own page, keeps a dated log of every change, and answers spec questions across all of them at once - with no key, no account and no per-call cost.

```
Server type:   remote Streamable HTTP (stdio bridge on npm)
Endpoint:      https://vpsscouter.com/mcp
Auth:          none - read-only, CC BY 4.0 data
Server:        vps-scouter 1.1.0, protocol 2025-06-18
Tools:         7, all read-only
Coverage:      529 plans, 41 providers, prices checked 2026-12-01T05:05:42Z
Registry:      io.github.vpsscouter/vps-scouter 1.1.0 (matches the endpoint)
Vendor:        VPS Scouter, vpsscouter.com
```

## What answered without an account

A keyless `initialize` on **https://vpsscouter.com/mcp** returned **200** on protocol **2025-06-18**, naming the server `vps-scouter`, title **VPS Scouter**, version **1.1.0** - the same version the official registry carries for `io.github.vpsscouter/vps-scouter`, which is the reconciliation this catalog likes to be able to write. A keyless `tools/list` returned all seven tools with schemas, and six `tools/call` requests answered with data and no credential.

The registry record's own description states the boundary: *Live VPS prices, renewal costs, comparisons and price index. No API key required.*

The vendor page agrees and adds the licence and the commercial disclosure in plain words: endpoint `/mcp`, Streamable HTTP, seven tools, **auth none (CC BY 4.0)**, prices checked **December 1, 2026**, and *"Some links earn us a fee; that never changes the ranking."*

## The seven tools

| Tool | Arguments | What it answers |
|---|---|---|
| `find_cheapest_vps` | `min_ram_gb`, `min_vcpu`, `min_storage_gb`, `max_price_usd_month`, `location`, `billed_monthly`, `nvme`, `unlimited_bandwidth`, `windows`, `limit` | Plans matching a spec floor, ordered by average monthly list cost over 24 months with renewals included |
| `list_providers` | none | Every tracked provider with its slug, plan count and VPS Scouter page |
| `get_provider_plans` | `provider` | One provider's complete lineup: price, term, renewal, vCPU, RAM, storage type, bandwidth, datacentres, source URL |
| `compare_providers` | `provider_a`, `provider_b` | A written verdict plus medians per GB of RAM and per vCPU for exactly two providers |
| `recommend_vps_for_use_case` | `use_case`, `limit` | Minimum and recommended specs for a named workload, with a pick and the fitting plans behind it |
| `price_changes` | `provider`, `days` | Recorded increases and cuts per plan, newest first, with before and after |
| `vps_price_index` | none | Market medians per GB of RAM and per vCPU, plus a per-provider table |

## What the numbers look like

`list_providers` returned **41 providers** and the `plan_count` values sum to **529** - the same 529 the vendor page claims, which is the control that makes the rest of this entry checkable.

`vps_price_index` returns `prices_checked_at: 2026-12-01T05:05:42.730Z`, **529 plans, 41 providers**, a market median of **$4.59 per GB of RAM** and **$11.97 per vCPU**, and then the spread that matters. Cheapest per GB of RAM: **AccuWebHosting $0.74 (from $4.92 a month), Hostinger $0.96 (from $6.49), GreenGeeks $0.96, RackNerd $1.00 (from $1.33), OVHcloud $1.00 (from $4.14)**. Most expensive in the table sit above $8 per GB. Two providers with almost identical entry prices land in the same band on price per GB of memory, and the gap between the cheapest median and the market median is the number to carry: **$0.74 against $4.59 is a 6.2x spread**.

`find_cheapest_vps` with a 4 GB floor returned **453 matching plans** and put three at the top: **RackNerd 4 GB KVM at $4.00 a month** (4 vCPU, 60 GB SSD, 10 TB, nine datacentres, source `racknerd.com/specials`), **OVHcloud VPS-1 at $4.14** (2 vCPU, 40 GB NVMe, unlimited bandwidth, eight datacentres) and **OVHcloud VPS-1 (US) at $4.54**. Narrowing to 8 GB with NVMe in Europe left **151 plans**, led by **AccuWebHosting VPS Peak at $6.90** (2 vCPU, 8 GB, 100 GB), **OVHcloud VPS-2 at $7.84** (4 vCPU, 8 GB, 75 GB) and **Hostinger KVM 2 at $8.79**.

`compare_providers` on Hetzner against DigitalOcean returns a written verdict rather than only a table: *"Hetzner is cheaper: it costs less at 2, 4, 8, 16 and 32 GB RAM; at 1 GB RAM the two cost about the same. It starts at $5.97 a month against $6.00 at DigitalOcean."* Then the medians (**$6.29 against $7.88 per GB of RAM, about 20 percent less**), the counterpoint (**DigitalOcean scales to 256 GB, Hetzner tops out at 192**), and the storage difference (NVMe on every Hetzner plan, SSD on DigitalOcean). A recommendation that names where it does not win is worth more than a ranking.

`recommend_vps_for_use_case` for **n8n** states the sizing logic instead of guessing: minimum **2 GB RAM, 1 vCPU, 20 GB**, recommended **4 GB and 2 vCPU** with a note about PostgreSQL and large files, **503 matching plans**, and a pick of the same RackNerd 4 GB plan at **$4.00**.

## The price log, and where it stops being a signal

`price_changes` covers **tracking since 2026-10-27**. The last seven days hold **19 changes, 7 cuts and 12 rises** - and the shape of them is a warning worth recording: the largest recent "rise" is **AccuWebHosting VPS Supreme from $19.82 to $19.83**, and the matching "cut" is **VPS Edge from $4.91 to $4.90**. One cent in either direction on a provider whose list price is set in another currency is a conversion artefact, not a vendor decision. Filter this feed for moves that exceed a threshold before telling an operator that hosting is getting more expensive; the tool reports what it measured, which is not the same as what changed.

## What it does not do

It is not a purchasing or deployment tool: nothing here provisions, buys or cancels a server. It tracks **VPS list prices**, not reserved-instance or negotiated enterprise rates - for enterprise cloud IaaS pricing the catalogue's [Opencloudcosts](/hermes/mcp/servers/external/opencloudcosts) entry is the closer fit. Renewal prices appear where a provider publishes them and are `null` where it does not, so a `$4` headline with `renewal_usd_month: null` is a promise nobody made.

## Setup

```bash
claude mcp add --transport http vps-scouter https://vpsscouter.com/mcp
```

Any remote-capable client takes the URL with authentication set to none. Stdio-only clients use the npm bridge:

```bash
npx -y @vpsscouter/mcp compare hetzner digitalocean
npx -y @vpsscouter/mcp cheapest --ram 4 --eu --monthly --nvme
```

A server card is published at `/mcp/server-card`, and the raw dataset is downloadable as CSV and JSON from the vendor page.

## Frequently asked questions

### Does VPS Scouter need a key or an account?

No. The handshake, `tools/list` and all seven read-only tools work with no credential, and the data is published under **CC BY 4.0** with the credit line given on the vendor page.

### How current are the prices?

Each response carries `prices_checked_at`; this pass read **2026-12-01T05:05:42Z**. The vendor describes the refresh as weekly, so treat any figure as a snapshot and quote the timestamp with it.

### Can it compare more than two providers at once?

`compare_providers` takes exactly two. For a wider set, `find_cheapest_vps` with a spec floor returns a ranked list across every tracked provider, and `vps_price_index` gives the market medians.

### Does the price log show real vendor increases?

Not reliably on its own. It records what the price was and what it is now, so a one-cent move from currency conversion appears beside a real repricing. Read the magnitude before the direction.

## See also

- [Opencloudcosts](/hermes/mcp/servers/external/opencloudcosts) - credentialless AWS, GCP and Azure list and enterprise pricing, for cloud IaaS rather than VPS retail plans.
- [IsItHiring MCP](/hermes/mcp/servers/external/isithiring-mcp/) - the same keyless-execution pattern applied to hiring signals rather than hosting costs.
