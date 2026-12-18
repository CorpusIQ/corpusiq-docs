---
title: "VoiceBid MCP - Contractor Job Estimates From Your Own Rates"
description: "Three keyless tools estimate interior painting, lawn mowing and pressure washing in USD from your own labor and material rates."
category: "Business Operations / Estimating"
stars: "listing via chatmcp/mcpso issue #10107, December 17, 2026"
added: 2026-12-17
source: "chatmcp/mcpso issue #10107 (December 17, 2026 evening sweep); https://www.getvoicebid.com/api/mcp answered initialize 200 keylessly on 2026-12-17; https://www.getvoicebid.com/tools read the same day; io.github.gkwaiting/voicebid 1.0.0 in the Official MCP Registry"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, evening, contractors, estimating, painting, lawn, pressure-washing, keyless]
last_updated: "2026-12-17"
---

# VoiceBid MCP

**Three job-price calculators for home-service contractors: interior painting, lawn mowing and pressure washing, each returned in USD from the caller's own labor rate, material prices and job minimum. Free and keyless.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://www.getvoicebid.com/api/mcp
Auth:          None (no sign-in or API key)
Tools:         3
Registry:      io.github.gkwaiting/voicebid 1.0.0 (Official MCP Registry)
Category:      Business Operations / Estimating
```

## The handshake, measured

A keyless `initialize` at `https://www.getvoicebid.com/api/mcp` answered **HTTP 200** on protocol **2025-06-18** as `VoiceBid` version **1.0.0**, with a `tools` capability (`listChanged: true`).

`tools/list` answered **HTTP 200** with **3** tools.

## Three tools

| Tool | What it answers |
|---|---|
| `estimate_interior_painting` | Prices one to twenty rooms in feet: wall area, paint gallons rounded up per product, labor hours, supplies, job minimum and total |
| `estimate_lawn_mowing` | Compares a first cut, weekly and every-two-week prices and effective earnings per person-hour for a grass area, terrain and condition |
| `estimate_pressure_washing` | Prices flatwork, house soft wash, roofs, decks and fences as line items with time, chemicals, bundle discount, job minimum and total |

## What the tools returned

**Lawn mowing.** `estimate_lawn_mowing` with `areaSqFt: 6000`, `terrain: "open"` and `condition: "overgrown"` returned a first cut at **$105** (77.25 on-site minutes), weekly at **$60** (45 minutes) and every-two-weeks at **$70** (50.4 minutes); effective earnings per person-hour came out at **$77.89**, **$76.40** and **$79.48**. The response echoes the rate assumptions used: labor **$75** an hour, job minimum **$45**, vehicle **$0.65** a mile, equipment **$6**, disposal **$15**, a mowing rate of **4.5** sq ft per minute, **8** minutes setup, **10** minutes edging and a **$20** biweekly extra.

**Interior painting.** `estimate_interior_painting` for one room of 12 by 14 feet with an 8-foot wall, one door and two windows returned **365** square feet of wall at two coats, **5.03** labor hours, **2.086** gallons rounded up to **3** gallons at **$48**, labor **$472.50** at **$75** an hour, supplies **$35** and a total of **$651.50**. The rates block named the mode "bill", a **350** sq ft-per-gallon coverage figure and a **$145** walls rate.

**Pressure washing.** `estimate_pressure_washing` with an 800 sq ft concrete flatwork item at medium grime and a 2,000 sq ft two-story vinyl house returned **$176** for the drive (21.05 minutes) and **$460** for the soft wash (54.76 minutes), subtotal and total **$636**, **121** total minutes, **$16.56** in chemicals (**2.88** soft-wash gallons at **$4.50**) and an effective hourly rate of **$307**. The echoed rates: flatwork **$0.22** a sq ft, house **$0.20**, roof **$0.42**, deck **$0.55**, fence **$1.75**, sealer **$0.95**, job minimum **$175** and **45** minutes setup and travel.

## Pricing and limits

- **Free, keyless and read-only.** No sign-in, no account.
- **Your rates, echoed back.** Every response carries an `inputs` or `rates` block so the quote can be checked, and says "Confirm rates before quoting."
- **Calculator links.** Responses include a pre-filled calculator URL and a "Review estimate and save a PDF on VoiceBid" action link; the tool call itself returns the estimate.
- **Registry matches.** `io.github.gkwaiting/voicebid` **1.0.0** is `isLatest` with remote `https://www.getvoicebid.com/api/mcp`.

## Where this earns its place

The catalog carries licensing and permit data for contractors; this is its first estimating surface that prices a job from the contractor's own labor and material rates and returns the assumptions with the answer.

## Frequently asked

### Do I need an account to get an estimate?

No. A keyless `initialize`, `tools/list` and all three tool calls answered without a credential.

### Can I use my own pricing?

Yes. Each tool takes an optional `rates` object, and the response echoes the inputs it used so a quote can be checked before it is given to a customer.

### What does the lawn tool compare?

A first cut, a weekly visit and an every-two-week visit, each with quote, on-site minutes and effective earnings per person-hour, plus the assumptions (rate, minimum, equipment, disposal, mow speed).

### Does the pressure-washing tool bundle services?

It flags lines as eligible for a bundle discount and applies the discount at two or more paid eligible services; the measured two-item call had a 0% bundle rate and returned a $636 total.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [US Pipeline MCP - Construction Permits and Contractor Data](/hermes/mcp/servers/external/uspipeline-mcp/)
- [MCP Server Discovery - December 17, 2026 (Evening)](/hermes/mcp/sweeps/sweep-december17-2026-evening)
