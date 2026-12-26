---
title: "Casino License Check MCP - Gambling Register Lookups"
description: "Keyless MCP over 47 official gambling registers: a casino's licence status, holder and number, regulator block lists and new licence arrivals."
category: "Compliance"
stars: "n/a (hosted remote Streamable HTTP; keyless, no account, read-only)"
added: 2026-12-26
source: "mcpservers.org servers/19 refill (casinolicensecheck-com-casino-license-api, lastmod 2026-12-26T00:17:21Z); POST initialize, tools/list and five tools/call requests on https://casinolicensecheck.com/mcp read 2026-12-26 between 10:05Z and 10:20Z; official registry record com.casinolicensecheck/casino-license-check 1.0.0 published 2026-12-25T05:06Z; vendor page https://casinolicensecheck.com/casino-license-api/ read the same hour"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, night, gambling, licensing, compliance, regulators, keyless]
last_updated: "2026-12-26"
---

# Casino License Check MCP

**A gambling licence is not a fact a model knows; it is a row in a regulator's register that changes. Casino License Check reads 47 official registers and answers which one lists a casino, in the regulator's own status words, with the date the register was read.**

```
Server type:   Remote (Streamable HTTP, hosted)
Endpoint:      https://casinolicensecheck.com/mcp
serverInfo:    casino-license-check 1.0.0, protocol 2025-06-18
Auth:          None (free, 20 checks a day)
Tools:         5
Registry:      com.casinolicensecheck/casino-license-check 1.0.0
Vendor page:   https://casinolicensecheck.com/casino-license-api/
Listed via:    mcpservers.org servers/19 refill (lastmod 2026-12-26T00:17:21Z)
```

## The handshake, measured

A keyless `POST initialize` answered **200** on protocol **2025-06-18** as **casino-license-check** **1.0.0**, `title: "Casino License Check"`, `websiteUrl: https://casinolicensecheck.com`. A keyless `POST tools/list` answered **200** with **5** tools.

## The five tools

| Tool | Required | What it answers |
|---|---|---|
| `check_casino` | `casino` (a web address or a name) | Whether a casino or betting site is on a licence in force in any of the registers read daily, plus regulator block lists |
| `search_licensee` | `company_or_number` | Every gambling licence held by a company, or the holder of a licence number or company registration number, with the web addresses on it |
| `get_jurisdiction` | `jurisdiction` | Licensing in one jurisdiction: the regulator, its official register, what the licence covers, how to verify it, taxes and sources |
| `list_new_casinos` | none (`jurisdiction`, `weeks` optional) | Casino and betting web addresses that appeared in an official register for the first time in recent weeks |
| `list_registers` | none | Every official register read, with its record count and the date it was last read |

## What a call returns

- **`list_registers`** returned **47** official registers and **49** jurisdiction guides, each with a record count and a read date: Anjouan Gaming **1,327** records, Belgium KSC **295**, Australia ACMA **216**, Brazil SPA **87**, Alberta AGLC **45**, Alderney AGCC **37**, Bulgaria NRA **32**, reads dated 2026-12-25 and 2026-12-26.
- **`check_casino` on `bet365.com`** answered that the address is listed on a licence in force in **Alberta (AGLC)**, **Bulgaria (NRA)**, **Malta (MGA)**, **Pennsylvania (PGCB)**, **Sweden (SGA)** and **United Kingdom (UKGC)**, and that five other regulators list it on a block list: Colombia (Coljuegos), Latvia (VID), Lithuania (NKSC), Slovakia and Switzerland (ESBK and Gespa). The Alberta rows carry status in register "iGaming - Operator", licensee **Hillside (International Gaming) ENC**, expires **2027-07-13** and the register read date.
- **`search_licensee` on `Flutter Entertainment`** returned `not_in_registers_read` over the 47 registers, with the note that some registers print no licence numbers.
- **`get_jurisdiction` on `malta`** returned the Malta Gaming Authority, the Gaming Act 2018 (Chapter 583), the 2023 Act XXI Article 56A shield, the Legal Notice 84 of 2026 tax reform effective 1 October 2026, a 10-year licence term and the EUR 25,000 annual fee.
- **`list_new_casinos` with `weeks: 3`** returned **218** web addresses first seen in an official register between **2026-12-07** and **2026-12-26** (first 60 shown), each with jurisdiction, first-seen date and licensee, for example `bossbet.com.au`, Australia, BetMax Pty Ltd.

## Where the answers come from

The vendor page states the server reads the same data as its casino licence search: 47 official gambling registers, most of them read every day, and returns the regulator, the status in the register's own words, the licence number, the date the register was read and a link to verify it. The data is published under **Creative Commons Attribution 4.0**, with attribution and a link. Free, read-only, no sign-in, 20 checks a day.

## Why this earns its place

The catalog carried [iGaming Stats](/hermes/mcp/servers/external/igaming-stats-mcp/) for casino market statistics and [UltimateOwner](/hermes/mcp/servers/external/ultimateowner-mcp/) for tracing a betting brand to its owning group and regulator fines, but no surface that answers a licence question from the regulator's own register with the read date on the row and the block lists beside it. For an operator taking payments from gambling traffic, a payment processor or an affiliate doing due diligence, the licence status and the block-list flags are the two facts that change the decision.

## Recorded defects and caveats

- **A group brand name is not a licensee name.** `search_licensee` on Flutter Entertainment found nothing while `check_casino` on bet365.com returned the licences held by Hillside (International Gaming) ENC. Search the licensee's legal name or the licence number.
- **The daily allowance is shown and shared with the address.** A response reported "Free checks left today: 18" after two checks, against the vendor's 20 checks a day.
- **First seen is not the licence issue date.** The tool states this on the result.
- **Coverage is the registers the vendor reads.** 47 registers and 49 jurisdiction guides; a licence in a jurisdiction outside the list is not visible.
- **Licence numbers can be null.** The Alberta rows carried `license_number: null`; status, licensee and expiry were populated.

## FAQ

### Do I need an API key or an account?

No. `initialize`, `tools/list` and all five `tools/call` requests answered keyless on 2026-12-26. The vendor page states a free allowance of 20 checks a day.

### Which gambling regulators does it read?

47 official registers, among them Alberta AGLC, Alderney AGCC, Anjouan Gaming, Australia ACMA, Austria BMF, Belgium KSC, Brazil SPA, Bulgaria NRA, Malta MGA, Sweden SGA and the United Kingdom UKGC, with 49 jurisdiction guides.

### Does it say whether a casino is legal to play at from my country?

It returns the block-list entries where a regulator publishes them, for example the Colombia, Latvia, Lithuania, Slovakia and Switzerland lists on bet365.com, and the tool says to check the player's own country.

### Is the data free to reuse?

The vendor publishes it under Creative Commons Attribution 4.0 for anyone to reuse with credit and a link to casinolicensecheck.com. The MCP server is free and needs no sign-in.

## Related guides

- [iGaming Stats MCP - Sourced Casino Market Statistics](/hermes/mcp/servers/external/igaming-stats-mcp/)
- [UltimateOwner MCP - Casino Brand Ownership Traces](/hermes/mcp/servers/external/ultimateowner-mcp/)
- [LicenseGuard MCP - License Compliance Verdicts](/hermes/mcp/servers/external/license-guard-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
