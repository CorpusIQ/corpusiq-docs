---
title: "Vape Laws and Tax Tools - US Excise Tax for Agents"
description: "Keyless MCP for US vape compliance: state and city excise tax on an order, licences, filing dates, shipping rules and dated law changes with sources."
category: "Operations"
stars: "n/a (hosted vendor endpoint, no account and no key)"
added: 2026-12-06
source: "mcp.so feed card vape-laws-tax-tools stamped 2026-12-06T20:55Z; POST initialize, tools/list and seven tools/call requests on https://mcp.vapesocietysupplies.com/mcp read 2026-12-07 at 04:05Z; rates, licences and dates as returned by the tools; vendor page https://vapesocietysupplies.com/vape-laws-tax-tools/"
relevance: "★★"
tags: [mcp, discovery, sweep, evening, excise-tax, compliance, retail, regulated-products, state-law, shipping, licensing, keyless, remote-mcp, small-business]
last_updated: "2026-12-06"
---

# Vape Laws and Tax Tools

**A calculator that answers four questions a regulated retailer asks every month: how much excise tax this order owes, what licence the state wants, when the return is due, and whether the product may ship there at all. Keyless, nine read-only tools, and every figure comes back with the statute or tax department page behind it.**

The catalog has vertical compliance surfaces (e-invoicing in France and Germany, employment law, food labelling) and it had no excise-tax shelf at all. This is the first one: a single product category, taxed at state, county and city level, where the rate is not a single number but a formula that changes by unit, by millilitre and by product type.

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://mcp.vapesocietysupplies.com/mcp
Auth:          none, no account
Tools:         9, all read-only
Coverage:      50 states and DC, plus county and city layers
Publisher:     Vape Society Supply, Columbia, Missouri
```

## The handshake, measured

`initialize` with no credential answered **200** with `serverInfo` `vss-vape-tools` version **1.5.0** on protocol **2025-06-18**, a `websiteUrl` of the vendor store and no session id. `tools/list` answered **200** with **9** tools: `vape_tax`, `check_shipping`, `search_guides`, `list_guides`, `read_guide`, `find_coils`, `state_licenses`, `filing_deadlines` and `law_changes`.

Every reply opens with the same notice: general information for adults 21 and older and for businesses, not legal or tax advice, and laws and rates change. Every reply also carries `as_of` or `last_checked`, a date the caller can print beside the answer.

## Three taxes on one order

`vape_tax` for two 60 mL bottles of e-liquid at $24.99 each shipped to **Chicago, IL** returned an estimate of **$180.00**, or **$90.00 per bottle**, built from three separate taxes:

| Tax | Amount | How the tool explains it |
|---|---|---|
| Illinois tobacco products tax | $9.00 | 2 bottles x (about $10.00 estimated wholesale x 45%) |
| Cook County vapour tax | $24.00 | 2 bottles x (60 mL x $0.20 per mL) |
| Chicago liquid nicotine tax | $147.00 | 2 bottles x ($1.50 per item + 60 mL x $1.20 per mL) |

That is the whole design point. One state-level percentage (45% of wholesale) is not the answer; the county adds a per-millilitre rate and the city adds a per-item rate on top. The tool also names who charges it: Illinois has licensed distributors pay it, and from **January 1, 2027** remote retailers that meet its sales criteria must collect it too.

Call the same tool without a price and it does not guess. It returns `missing: "Give price (each item's price in US dollars) to figure this tax."` and leaves the amount out, which is the right refusal for a money figure.

## What a store needs before it sells

`state_licenses` for **PA** returned four separate requirements: an OTP retailer licence at **$25 per location** renewed yearly in myPATH, an OTP wholesaler and manufacturer licence at **$1,500 per location**, a Philadelphia tobacco retailer permit on top of the state licence, and ENDS certification for the Attorney General's directory under **Act 57 of 2025**, renewed by April 21 each year. It also states the directory rule with its enforcement date: products had to be certified by June 20, 2026, enforcement against unlisted products began **October 19, 2026**, and retailer fines start at **$500 per product**.

`filing_deadlines` for the same state gave the tax basis (40% of the purchase price from the wholesaler, on liquids and devices), the frequency (monthly), the form (OTP Monthly Tax Return in myPATH, with Schedule C for wholesalers), the next due date (**2026-12-20**, covering November) and the PACT Act report due **2026-12-10**. The due-date rule cites 72 P.S. 8204-A and notes a weekend or holiday moves to the next business day.

`check_shipping` for **Iowa** returned a verdict per product type with live catalogue counts: disposables **98**, prefilled pods **27**, e-liquid **2,200**, devices **109**, parts **165**, nicotine pouches **22**, dry herb **30**, accessories **31**, every one marked `ships`. The counts are a storefront fact rather than a legal one, and the response labels them as such.

## Dates, not summaries

`law_changes` opened a window of September 7, 2026 to December 6, 2027 and returned dated rows with the primary source on each: Iowa penalties start **2026-12-17** for products off its directory, Virginia directory certifications issued before December 31, 2025 run out **2026-12-31**, Colorado drops the distributor service fee on **2027-01-01**, Iowa adds a **$0.05 per mL** vapour products tax under SF 2480 on the same day with parts sold without nicotine no longer counted as vapour products, and Nebraska requires a licence and pouch tax from remote sellers above $100,000 or 200 sales a year under LB 212.

`find_coils` on a GeekVape Aegis Legend 3 returned three compatible coil families with resistance, wattage range and draw style (0.15 ohm at 80 to 90 watts, 0.25 ohm at 45 to 57 watts, 0.4 ohm at 50 to 60 watts), plus the link to the vendor's compatibility guide. That is product data rather than compliance data, and it is the one tool here that serves a shop counter rather than a finance desk.

## Limits, recorded

- **Not tax or legal advice, and the server says so in every payload.** The figures leave out ordinary sales tax; checkout shows the exact amount.
- **The wholesale cost is estimated at 40% of the retail price** unless `wholesale_cost` is supplied, so an Illinois estimate moves when the real wholesale invoice is given.
- **One product category only.** Vapes and nicotine pouches, six product types, orders of up to 20 lines.
- **Checkout collection is not live.** The vendor's own FAQ says collecting and reporting the tax at checkout is coming in a paid version.
- **The tool is the vendor's storefront as well as its calculator**: shipping replies carry shop links with a `utm_source=vss-product-finder` parameter, so a product listing inside an answer is a commercial link and should be read as one.

### What can an operator ask it?

What tax does a mixed order of disposables and e-liquid owe in Denver; which licence does a new shop need in Ohio and what does it cost; is the December return due before or after the PACT report; can this product ship to Iowa under its directory law; what changed in vape tax this quarter. What it cannot do: file the return, register the business, give advice on a specific dispute, or quote a rate for a state it has not researched, which it handles by naming the source date instead of inventing a number.

## Connect it

```json
{
  "mcpServers": {
    "vape-laws-tax": {
      "type": "http",
      "url": "https://mcp.vapesocietysupplies.com/mcp"
    }
  }
}
```

Start with `vape_tax` and always pass `price` (and `wholesale_cost` if it is known), then `state_licenses` and `filing_deadlines` for the same state, and `law_changes` last so the answer carries the dated changes that already apply.
