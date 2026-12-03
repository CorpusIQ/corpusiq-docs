---
title: "Royalty Clerk MCP - Texas Wells and Late-Interest Rules"
description: "Six keyless tools over Texas RRC, Comptroller and CAD records: wells by place, operator profiles, county totals and a statutory late-royalty calculator."
category: "Data & Analytics"
stars: "n/a (hosted; keyless, no account)"
added: 2026-12-03
source: "The mcpservers.org twelve-sitemap capture written 2026-12-03 at 10:04Z; keyless initialize and a six-tool tools/list on https://royaltyclerk.com/mcp; four tools driven against Midland County, Karnes County, Karnes City and Pioneer Natural Res. USA P-5 665748; the official MCP registry record com.royaltyclerk/texas-mineral-data 2.0.0; and the vendor pages https://royaltyclerk.com/texas/counties/midland-county-tx and /tools/late-payment-interest"
relevance: "★★★"
tags: [mcp, discovery, sweep, night, energy, oil-and-gas, texas, public-records, royalties, mineral-rights, keyless]
last_updated: "2026-12-03"
---

# Royalty Clerk MCP

**Every other data server in this tree answers about a company. This one answers about a piece of ground: how many wells sit within ten miles of a town, how much oil a county produced last year, who operates them, and what Texas statute owes a royalty owner when a payment is late.**

The late-interest tool is the entry point. It is a deterministic calculator wired to Tex. Nat. Res. Code sections 91.402 and 91.403, and it returns the due date, the days late, the rate and the interest to the cent, with the rule that produced them.

```
Server type:   remote HTTP, 6 tools, keyless
Endpoint:      https://royaltyclerk.com/mcp
Auth:          none
Server:        royaltyclerk-wells-near 2.0.0 (registry name com.royaltyclerk/texas-mineral-data)
Protocol:      2025-06-18
Sources:       Railroad Commission of Texas, Texas Comptroller, county appraisal districts (CAD)
Scope:         Texas only; street addresses are refused by the server
```

## What answered without a credential

A keyless `initialize` returned **200** naming `royaltyclerk-wells-near` at version **2.0.0** on protocol **2025-06-18**. The name describes the first tool rather than the server, which is worth recording as it stands: the registry calls the product `com.royaltyclerk/texas-mineral-data` and the endpoint calls itself after the wells lookup.

Its `instructions` string sets the contract: read-only Texas oil, gas, royalty and mineral ownership tools from RRC, Comptroller and CAD records, street addresses not accepted, and every answer must show its credit line and a link to its canonical Royalty Clerk page. The credit line is in the payload, not in a footer:

```
Source: Royalty Clerk (royaltyclerk.com) - Texas RRC, Comptroller & CAD public records.
```

A keyless `tools/list` returned **200** with **6 tools**: `wells_near`, `lease_production`, `operator_profile`, `county_stats`, `late_interest_calc` and `mineral_buyer_check`.

## The calls, driven

**`county_stats` on Midland** (FIPS 48329, RRC county 329, district 08) returned **3,570 active leases** and **241,283,410 bbl of oil and 1,035,909,208 mcf of gas** in the last twelve months through **2026-08**, plus **442,391 CAD mineral accounts for tax year 2026** at a **median value of 630 USD** and a **total appraised value of 24,703,059,012 USD**. It then named the top five operators by production with their P-5 numbers: Pioneer Natural Res. USA (665748) on 1,573 producing leases and 90,372,471 bbl, Diamondback E&P (217012) on 625 and 44,846,591 bbl, XTO Energy (945936) on 247 and 19,062,133 bbl, Chevron U.S.A. (148113) on 148 and 17,870,731 bbl, Apache (027200) on 145 and 17,292,242 bbl.

**`county_stats` on the FIPS code 48255 instead of the name** resolved to Karnes County and returned **2,557 active leases**, 77,252,681 bbl and 241,622,112 mcf, **181,923 CAD mineral accounts with 1,541 estate-titled**, a median of **940 USD** and a total of **8,688,794,500 USD**, with Burlington Resources, Marathon Oil Ef, EOG, Devon and BPX as the top operators. Two identifier forms, one shape of answer.

**`operator_profile` by P-5 number 665748** returned Pioneer Natural Res. USA, Inc. with P-5 status `active`, org type Corporation, headquarters Spring, Texas, **4,168 active leases of 5,751**, and last-twelve-month production of **226,610,230 bbl of oil and 822,833,210 mcf of gas**. It also carried an inspections block through **2026-11-01**: **22,452 inspections, 383 not compliant, 328 violations, 0 major violations, 20 still open, 0 complaints**. That compliance block is the part no company-data server in this tree returns.

**`operator_profile` by company name "Pioneer Natural Resources" returned no match.** The register's own spelling is `PIONEER NATURAL RES. USA, INC.`, and the lookup does not fuzzy-match it. Use the P-5 number or the register's display name.

**`wells_near` on Karnes City** (Karnes County, 28.885 / -97.9008) returned three rings and a permits count: **5 wells within 1 mile** (all producing), **362 within 3 miles** (333 producing, 28 idle, 1 plugged), **3,348 within 10 miles** (2,978 producing, 321 idle, 49 plugged), and **100 drilling permits within 10 miles in the last 12 months**, data as of **2026-12-03**. The nearest well is API **42-255-32364** at **0.82 miles**, operated by Marathon Oil Ef LLC on the CARTER-HOLM UNIT.

**`late_interest_calc`, oil, production month 2025-01, paid 2026-12-03, 10,000 USD** returned due date **2025-04-01**, **611 days late**, a federal primary credit rate of **4.50 percent on the due date**, a statutory rate of **6.50 percent**, and **1,088.08 USD** of interest, citing Tex. Nat. Res. Code sections 91.402 and 91.403 and describing the method as simple interest, actual days over 365.

Both halves reproduce by hand. The due date is sixty days after the end of the production month, so 31 January plus 60 days is **1 April 2025**. The elapsed days to 3 December 2026 are **611** (365 to 1 April 2026, then 246). 10,000 at 6.5 percent for 611 of 365 days is **1,088.08 USD**. The federal primary credit rate the tool quotes on the due date is 4.50 percent, and 4.50 plus the two points the statute allows is the 6.50 it applies. The 120-day first-sale rule is exposed as a `first_sale` flag rather than assumed.

## Limits, measured

- **Two tools stayed undriven, and that is recorded rather than filled in.** `lease_production` returned `No matching Texas RRC lease was found` on three identifier shapes: an RRC lease number, a slug built from the nearest well's lease name, and a `query` for `CARTER-HOLM UNIT` with the county given. `mineral_buyer_check` returned no match on two company names. Both tools want an exact identifier (an RRC number with a district, a lease slug, an 11 digit Comptroller taxpayer number), and no payload from this pass carried one. Nothing is claimed about what they return.
- **A lease name from one tool does not resolve in another.** `wells_near` printed the lease name CARTER-HOLM UNIT, and `lease_production` could not find that name. Use RRC numbers between tools.
- **Texas only, and the geographic inputs are strict.** Street addresses are refused by instruction, and the tool takes a town, a county, a ZIP or a lat/lon pair.
- **Production lags.** Both county reads reported production through **2026-08** while the wells read is current to **2026-12-03**. Quote the as-of month with any production figure.

## Where it sits

The catalog carries public-records servers for company registries (Companies House, state business registries), federal contracting (AwardCast), and property. It carried nothing on mineral rights, well records or operator compliance before this entry, and the statutory late-interest calculator is the first deterministic statutory calculator in the tree that can be checked by hand in two lines of arithmetic.

The natural pair is [Craft Quantities MCP](/hermes/mcp/servers/external/craft-quantities-mcp/) on the surfaces side: one computes what a job takes, this one records who owns what under it.

## See also

- [Craft Quantities MCP - Takeoffs From Cited Calculators](/hermes/mcp/servers/external/craft-quantities-mcp/) - cited arithmetic for construction quantities
- [FileClerk MCP - UK Company Deadlines and Filed Figures](/hermes/mcp/servers/external/fileclerk-mcp/) - a register where every obligation carries its basis
- [External MCP Server Catalog](/hermes/mcp/servers/external/) - the full tree
