---
title: "Class Action Hero MCP - Open US Settlement Tracker"
description: "Keyless MCP over open US class action settlements: deadlines, funds, eligibility, proof required, claim kits and payout status."
category: "IP/Legal"
stars: "n/a (hosted remote Streamable HTTP; keyless free tools, read-only)"
added: 2026-12-27
source: "mcpservers.org servers/19 refill (classactionhero/mcp-server, lastmod 2026-12-27T00:18:28Z); POST initialize, tools/list and twelve tools/call requests on https://mcp.classactionhero.app/mcp read 2026-12-27 between 10:02Z and 10:08Z; official registry record app.classactionhero/mcp 1.3.0; vendor page https://classactionhero.app/ read the same hour"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, night, legal, class-action, settlements, consumer, keyless]
last_updated: "2026-12-27"
---

# Class Action Hero MCP

**Whether a class action settlement is still open, what it pays, who qualifies and what proof a claim needs are facts with dates, not answers a model can recall. Class Action Hero serves an open dataset of U.S. class action settlements through eleven read-only tools, and every row carries its deadline, fund, administrator and official claim link.**

```
Server type:   Remote (Streamable HTTP, hosted)
Endpoint:      https://mcp.classactionhero.app/mcp
serverInfo:    class-action-hero 1.3.0, protocol 2025-06-18
Auth:          None for the free tools (Pro API key for full eligibility depth)
Tools:         11
Registry:      app.classactionhero/mcp 1.3.0
Vendor page:   https://classactionhero.app/
Listed via:    mcpservers.org servers/19 refill (lastmod 2026-12-27T00:18:28Z)
```

## The handshake, measured

A keyless `POST initialize` answered **200** on protocol **2025-06-18** as **class-action-hero** **1.3.0**, `title: "Class Action Hero"`, `websiteUrl: https://classactionhero.app/`. A keyless `POST tools/list` answered **200** with **11** tools. The data is published under **Creative Commons Attribution 4.0** with a DOI, 10.5281/zenodo.23463525.

## The eleven tools

| Tool | Required | What it answers |
|---|---|---|
| `search_settlements` | `query` | Open settlements matching a keyword across name, eligibility text and administrator |
| `get_settlement` | `slug` | One settlement: deadline, fund, eligibility, proof requirement, administrator and claim link |
| `list_closing_soon` | none (`days` optional) | Open settlements whose claim deadline falls inside the next N days, soonest first |
| `list_closing_this_week` | none | Open settlements closing in the next 7 days |
| `list_no_proof_settlements` | none | Strict no-proof subset where the claim form is the whole requirement |
| `list_closed_settlements` | none (`query`, `limit` optional) | Closed settlements from the archive, with payment stage where tracked |
| `get_payout_status` | `slug` | Payment status of a closed settlement: stage, announced payment date, last checked |
| `check_breach` | `company` | Whether a company or breach is tied to an open settlement or a tracked data breach case |
| `verify_settlement_site` | none (name or URL) | Whether a settlement name or claim site is in the dataset, a legit check for a claim page |
| `get_claim_kit` | `slug` | A claim kit for one settlement: days left, proof, claim URL, administrator details |
| `check_eligibility` | one of `states`, `categories`, `keywords` | Matches a situation against open settlements (full depth with a Pro API key) |

## What a call returns

- **`list_closing_soon`** with `days: 30` returned `as_of: 2026-12-27`, **125** settlements, 20 shown, first **Prime Healthcare Patient Privacy (Pixel)** closing **2026-12-28** with "$20 per approved claim; claims-made, no fixed fund" and administrator Kroll.
- **`list_closing_this_week`** returned **31** open settlements; **`search_settlements`** on `data breach` returned **65** matches, first **Kelly Benefits Data Breach** at **$5M** closing 2026-12-28.
- **`list_no_proof_settlements`** returned **6**; first **GoodRx Privacy**, **$32M**, deadline **2026-12-29**, proof requirement `none`, for US persons who used any GoodRx service before Apr 20, 2024.
- **`get_settlement`** on `goodrx-privacy-2026` returned administrator A.B. Data, claim URL goodrxprivacysettlement.com and the CC BY 4.0 attribution block; **`get_claim_kit`** returned `days_left: 2` beside the eligibility text.
- **`check_breach`** on `AT&T` returned **3** matches with eligibility and claim links; **`verify_settlement_site`** on `Equifax` returned `found: true`, **Equifax Credit Score Error (OMS)**, open, closing **2026-12-28**, administrator Verita.
- **`list_closed_settlements`** on `equifax` returned **1** closed case: Equifax Hard-Inquiry Dispute, **$30M**, deadline 2026-11-29.
- **`get_payout_status`** on that slug returned stage "closed - not tracked in Payment Watch" with the payment date null; the page notes closed results include the payment stage when the case is tracked there.

## Where the answers come from

The vendor describes the server as a hosted implementation over the Class Action Hero open dataset of open U.S. class action settlements, refreshed several times a day, plus closed settlements tracked through payout. Current counts are published at `classactionhero.app/api/stats-snapshot.json`. Every result carries a source and license block: "Data via Class Action Hero - https://classactionhero.app", **CC BY 4.0**, DOI **10.5281/zenodo.23463525**. Fund figures are total settlement funds, never per-person payout estimates.

## Why this earns its place

The catalog carried consumer-claims-adjacent guides such as [BillBack MCP](/hermes/mcp/servers/external/billback-mcp/) for medical bill checks and [Sears William MCP](/hermes/mcp/servers/external/searswilliam-mcp/) for US healthcare cost lookups, but nothing that tracks open U.S. class action settlements. For an operator publishing a claims page, an agency advising clients, or a consumer asking "is this settlement real and is it still open", the deadline, the proof requirement and the official claim URL are the answer, and all three come back on the row.

## Recorded defects and caveats

- **`check_eligibility` needs at least one of `states`, `categories` or `keywords`.** A plain description was refused with "provide at least one of: states, categories, keywords"; the description field is not enough.
- **Lists return 20 rows per page.** `list_closing_soon` reported `count: 125` and `returned: 20`; page with offset and limit.
- **Payment tracking is partial.** `get_payout_status` returns the stage only where the case is tracked in Payment Watch and says so when it is not.
- **`verify_settlement_site` means "is a settlement".** It matched Equifax to the Credit Score Error (OMS) case by name; treat the match as the dataset's candidate, not a legal opinion.
- **Open dataset, not legal advice.** Eligibility text is the settlement's own words; the server is read-only and free tools carry no key.
- **Strict no-proof is its own subset.** Six settlements qualify; the rest need at least a notice or class-member id.

## FAQ

### Do I need an API key or an account?

No. `initialize`, `tools/list` and all eleven tools were called keyless on 2026-12-27. The vendor notes the eligibility tool's full depth needs a Pro API key.

### How many settlements are open right now?

`list_closing_this_week` returned 31 and `list_closing_soon` with 30 days returned 125 as of 2026-12-27.

### Can I verify whether a settlement website is real?

Yes. `verify_settlement_site` checks a name or official claim URL against the open and closed dataset and returns the matched settlement with its administrator and claim URL.

### What license covers the data?

Creative Commons Attribution 4.0, with attribution "Data via Class Action Hero - https://classactionhero.app" and DOI 10.5281/zenodo.23463525 carried in each response.

## Related guides

- [BillBack MCP: A Medical Bill Checked Before It Is Paid](/hermes/mcp/servers/external/billback-mcp/)
- [Sears William MCP: US Healthcare Cost Lookups](/hermes/mcp/servers/external/searswilliam-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
