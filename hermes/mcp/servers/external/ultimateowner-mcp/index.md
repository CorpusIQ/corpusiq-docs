---
title: "UltimateOwner - Who Owns a Casino Brand, With Sources"
description: "Four keyless tools trace a casino or betting brand to its owner group, licences, sister sites, self-exclusion coverage and regulator fines."
category: "Business Operations"
stars: "n/a (hosted, keyless, free, CC BY 4.0)"
added: 2026-12-04
source: "https://ultimateowner.org/mcp probed keylessly on 2026-12-04 at 10:10 MST with initialize, tools/list and eight tool calls; registry org.ultimateowner/ownership 1.0.0; https://ultimateowner.org/mcp-server and the open-data repository github.com/MuffinManOne/ultimateowner-open-data read the same hour; chatmcp/mcpso filing #8863"
relevance: "★★"
tags: [mcp, discovery, sweep, midday, legal, gambling, ownership, licences, compliance, self-exclusion, open-data, keyless, remote-mcp]
last_updated: "2026-12-04"
---

# UltimateOwner

**Ask which company owns a betting brand and most assistants will recall a name. This server returns the owner chain, the licensed company and its company number, each licence with its regulator, the sister sites and which national self-exclusion scheme covers them - and a page URL and a regulator URL behind every line.**

That matters for a particular kind of work: checking a counterparty before a sponsorship, an affiliate deal or a payment relationship, or answering "who is really behind this site" when the brand is a white label. The data is published under CC BY 4.0 with a DOI, the answers are read-only, and the server's own instructions ask a client to cite `page_url` and `sources` rather than paraphrase.

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://ultimateowner.org/mcp
Auth:          none (free, read-only, no key, no account)
Registry:      org.ultimateowner/ownership 1.0.0
Announced as:  ultimateowner 1.0.0, protocol 2025-06-18
Hosting:       Fly.io, noindex on the endpoint
Tools:         4 (tools/list answered 200)
Licence:       data CC BY 4.0, DOI 10.5281/zenodo.24833930
Open data:     github.com/MuffinManOne/ultimateowner-open-data
```

## The handshake, measured

A keyless `initialize` answers **200** as `{"name": "ultimateowner", "title": "UltimateOwner: who owns casino and betting brands", "version": "1.0.0", "websiteUrl": "https://ultimateowner.org/mcp-server"}` on protocol **2025-06-18**, with tools capability and `listChanged` false. The instructions string states the contract in the server's own words: *read-only facts ... cite the page_url and sources ... CC BY 4.0 (credit UltimateOwner). No recommendations or rankings, and no promotions.* No session header is issued.

## The four tools

| Tool | What it answers |
|---|---|
| `who_owns` | the owner chain up to the top group, the licensed company and its company number, every licence with a number where the regulator publishes one, owner-proof status and the count of sister brands |
| `check_brand_and_sister_sites` | the owner group with its brand and white-label counts, the sister sites as *N brands + M white-label sites*, and, when a country or scheme is passed, which national self-exclusion scheme covers the brand and how much of the group it covers |
| `get_regulatory_fines` | fines and other regulator actions newest first - date, company, owner group, regulator, amount, currency, kind, reason and source URL - filterable by brand, group, regulator or start date |
| `search` | name resolution across brands, owner groups, licensed companies and regulators, each match with a page URL |

## Driven, not described

**One brand, traced to the top.** `who_owns` on **LeoVegas** answered that the brand is owned by **MGM Resorts International**, that the licensed company is **LeoVegas Gaming PLC** registered in **Malta** under company number **C59314**, and that owner proof is *verified*. Ten licences came back with their numbers: **UKGC account 39198**, **Netherlands KSA 1970**, **Italy ADM 16019**, **MGA/CRP/237/2013**, **Ireland 1012453** (Remote Bookmaker's Licence), **Sweden 715772534** on **Roar Vegas Ltd**, **Germany GGL** on **LVSports Limited**, plus Denmark, Spain and the Irish excise route, each carrying the regulator's own URL as `source`. The brand record reads `status: active`, `country_sites: 6`, `checked_at: 2026-10-14`, and **10** sister brands under the same group.

**A white label, and the exclusion question behind it.** `check_brand_and_sister_sites` on **PlayOJO** with `jurisdiction: "GB"` resolved the owner group to **SkillOnNet**, a *platform* headquartered in Malta with private owners, **56 brands and 18 white-label sites** across **174** websites. The sister-sites block reads **55 brands + 18 white-label sites** with the first 50 of **73** named and a pointer to the owner page for the rest. The self-exclusion block is the part worth the call: **GamStop covers PlayOJO**, and of the group's **71** active SkillOnNet sites, **68** are covered - so *for the other 3, a GamStop exclusion may not apply*. That sentence is the kind of thing a responsible-gambling or media-buying review needs and rarely gets from a brand page.

**Fines, priced and sourced.** `get_regulatory_fines` on **Entain** returned **9** actions, `returned: 9`. The largest is a **GBP 585,000,000** deferred prosecution agreement dated **2023-12-05** over the former Turkey-facing business, booked with an extra **GBP 20,000,000** charity payment and **GBP 10,000,000** of costs, sourced to the Crown Prosecution Service. Below it: **EUR 2,650,000** from the Dutch **Kansspelautoriteit** on **2025-01-23** for duty-of-care failures toward 18 to 23 year olds with large losses, a decision published 28 October 2025, objected to and rejected on 5 August 2025 with an appeal pending; **EUR 217,200** from Spain's **DGOJ** for letting a self-excluded player play, a nominal EUR 362,000 reduced after admission and early payment; **EUR 3,000,000** from the same Dutch regulator on **2023-11-30** for anti-money-laundering failures. Filtering by regulator works the same way: **UKGC** returns `total: 47` with the newest 20 - **QuinnBet GBP 609,104** on **2026-08-20**, **Evolution Malta GBP 4,750,000** on **2026-07-23**, **Petfre GBP 900,000** on **2026-06-30**, **Paddy Power Betfair GBP 2,000,000** on **2025-12-17** marked *amount approximate as reported*.

**The refusal path, tested.** A nonsense brand returns `found: false` with the hint to try a shorter name or a domain and a link to the search page; a blank brand returns `isError: true` with *Missing "brand"* and the expected example. `search` on **Kindred** answers one match, the owner group **Kindred Group plc**, *12 brands · operator*.

## Why an operator would keep it

- **Counterparty checks with a citation.** Every licence and fine carries a `source` URL on the regulator's own domain, and the answer text carries the page to quote.
- **Group exposure in one call.** Which brands sit under one owner, and how many of them a national exclusion scheme actually covers.
- **Reusable data.** CC BY 4.0 with a DOI, so a figure can be carried into a report with credit rather than scraped from a page.

## Limits recorded

- **Gambling only.** Nothing here answers a question about any other industry; it is a vertical register, not a business-entity lookup.
- **Read-only.** No write path at all, and no personal data: brands, licensed companies, licences, fines and schemes.
- **Freshness is per record.** The LeoVegas brand record was checked **2026-10-14** while the fines list carried actions dated **2026-08-20**; a single call mixes several check dates and the payload shows them per record.
- **Amounts are as reported.** The Paddy Power Betfair figure is explicitly marked approximate, and reduced fines keep both the nominal and the final number.
- **Not exhaustive.** UKGC reports **47** total actions and the tool returns **20** per call; the response states both numbers rather than implying 20 is the whole set.

## Connect it

```
claude mcp add --transport http ultimateowner https://ultimateowner.org/mcp
```

Or in a JSON client:

```json
{
  "mcpServers": {
    "ultimateowner": {
      "type": "http",
      "url": "https://ultimateowner.org/mcp"
    }
  }
}
```

## Is the data free to reuse?

Yes. The tools return the licence note in their own payloads: **CC BY 4.0**, free to reuse including commercially, with credit to UltimateOwner and a link to the page. The open-data repository and the Zenodo DOI are published, so the reuse terms are inspectable rather than promised.

**See also:** [Frag Hugo MCP - German GDPR Duties on a Calendar](/hermes/mcp/servers/external/frag-hugo-mcp/), [DutyKit MCP - The Compliance Gate Before an Agent Acts](/hermes/mcp/servers/external/dutykit-mcp/)
