---
title: "DeductionDiff MCP - Retailer Deduction Codes"
description: "Keyless MCP that explains 669 US retailer deduction codes with meaning, dispute deadline, what to send and dated sources."
category: "Business Operations"
stars: "0 (no public server repository; open codes.json CC BY 4.0 adapted from Kota AI us-retail-deduction-codes)"
added: 2026-12-31
source: "chatmcp/mcpso issue #11127 filed 2026-12-31T14:09:50Z by ojarbas; POST https://deductiondiff.com/mcp initialized and driven keylessly 2026-12-31 17:05Z to 17:12Z (initialize, tools/list, 13 tools/call plus a bad retailer and an unknown code refusal); deductiondiff.com, /mcp-server/, /pricing and /codes.json read the same hour; official registry com.deductiondiff/deductiondiff 1.1.0 isLatest at read"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, midday, retail, deductions, supply-chain, cpg, compliance, keyless, remote]
last_updated: "2026-12-31"
---

# DeductionDiff MCP

**A retailer deducts 1,240 dollars from a supplier's remittance with code 22. This server explains the code in the words the retailer never prints on the remittance: what it means, the official name, how long the supplier has to dispute it, what paperwork to send, where the public sources disagree, and the date every source was last seen. Nine US retailers, 669 codes.**

```
Server type:   Remote, Streamable HTTP (JSON responses, stateless, no session id)
Endpoint:      https://deductiondiff.com/mcp
Auth:          none (free, no key, no signup; read-only)
serverInfo:    deductiondiff 1.1.0 (title "DeductionDiff: retailer deduction codes"), protocol 2025-06-18 (header) / 2025-03-26 (initialize reply)
Tools:         3 (lookup_deduction_code, search_deductions, list_retailers)
Registry:      com.deductiondiff/deductiondiff 1.1.0 (isLatest at read 2026-12-31)
Website:       deductiondiff.com (by Jarbas Labs)
Data:          deductiondiff.com/codes.json (1,080,353 bytes, 669 codes, sources attached)
```

## The handshake, measured

`POST https://deductiondiff.com/mcp` with a JSON-RPC `initialize` answered **HTTP 200** keylessly with no session id and no `WWW-Authenticate` header, as **deductiondiff** version **1.1.0** with the title "DeductionDiff: retailer deduction codes" and the `mcp-protocol-version: 2025-06-18` response header. The `instructions` string is the product brief: it names the nine retailers, says fields no source states come back as "not stated by sources", and asks the model to cite each source's `page_url` and sources back to the user. The vendor page states the server is stateless (a plain GET on `/mcp` returns 405) and that `initialize` is optional because a `tools/call` works as the first request.

`tools/list` returned **3** tools, every one with `readOnlyHint: true`, `openWorldHint: false` and a closed schema (`additionalProperties: false`):

| Tool | Arguments | What it returns |
|---|---|---|
| `lookup_deduction_code` | `code` (required), `retailer` (optional: walmart, amazon, target, kroger, unfi, kehe, costco, lowes, cvs) | Official name, meaning, category, dispute window and days, what to send, common causes, dispute steps, where sources disagree, every source with the date seen, page URL |
| `search_deductions` | `query` (required, words or a code; a retailer named in the query filters like the `retailer` argument), `retailer` (optional) | Up to 10 matches with code, retailer, official name, short meaning, dispute window and page URL, plus `total` and `truncated` |
| `list_retailers` | none | Retailers covered with code counts, total codes, and the data URL |

## Nine retailers, 669 codes

`list_retailers` returned **9** retailers, **669** codes in total:

| Retailer | Codes |
|---|---|
| Walmart | 116 |
| Amazon | 17 |
| Target | 94 |
| Kroger | 14 |
| UNFI | 297 |
| KeHE | 26 |
| Costco | 13 |
| Lowe's | 56 |
| CVS | 36 |

The vendor home page adds the source count: **11 public sources, each dated**.

## Driven calls, measured

Every call below answered HTTP **200** on 2026-12-31 between 17:05Z and 17:12Z.

- **Searches.** `search_deductions` `"shortage"` returned `count: 10, total: 48, truncated: true`, first hit Amazon code `shortage-claim` ("Shortage Claim", dispute window "Conflicting: 30 days from invoice due date vs up to 2 years from invoice due date (since mid-2025, North America)"). `"late delivery"` returned `total: 37`, first hit UNFI code `AVL` ("Natural: Late Delivery Penalty", a load more than 30 minutes past its appointment, $250, dispute window "not stated by sources"). `"pricing"` returned `total: 126`, first hit Costco `Pricing Claim` (window not stated). `"pass-through"` returned `total: 37`, first hit KeHE `MCB`.
- **Retailer named in the query.** `search_deductions` `"walmart 1.5"` came back with `retailer: "Walmart (from query)"`, `count: 1, total: 1` and one result (Walmart code `1`, "Defective"): the query parser pulled the retailer out of the words.
- **Walmart code 22.** `lookup_deduction_code` `{"code": "22", "retailer": "walmart"}` returned `found: true, count: 1`: "Goods Billed not Shipped", category `shortage`, meaning "the invoice bills more units of an item than the Walmart facility recorded receiving", dispute window "2 years from the claim date (third-party report; Walmart publishes no per-code window)" (`dispute_window_days: 730`, `window_from: "claim date"`), `what_to_send` "Signed BOL (collect) or signed POD with DC stamp (prepaid), invoice, PO and ASN, entered in APDP", four common causes and five `how_to_dispute` steps (read the remittance, the claim backup in APIS, gather proof, file in APDP, fix the root cause). It carries **5 sources**, each with the date `2026-12-30`. The `sources_disagree` field names the label split (SupplyPike and Kota: "Goods Billed not Shipped"; 8th & Walton: "Merchandise Billed Not Shipped"; Confido: "Short-Ships") and says the 2-year window is Kota's general Walmart figure.
- **Target A035.** `{"code": "A035"}` returned Target "RTV: Not Ordered" (return to vendor of items not ordered or shipped in error, returned by a Target DC), dispute window "Not published by Target; third-party reports commonly cite up to 18 months ... and 3 months (domestic) or 6 months (import) for PO disputes, from the chargeback date. Confirm in Partners Online." (`dispute_window_days: 90`, `window_from: "chargeback date"`), `sources_disagree` "no disagreement noted".
- **KeHE MCB.** `{"code": "MCB"}` returned "Manufacturer Chargeback" (promotion funding billed back to the brand, grouped by supplier and DC every two weeks, plus a processing fee), 180 days after the deduction was taken, what to send "Promotion agreement and the retailer deal authorization, via KeHE Connect K-Solve".
- **Leading zeros.** `{"code": "0087"}` resolved to Walmart code `87` ("Other") with `also_written_as: ["0087"]`: the input form is normalised to the canonical code.
- **Unknown code.** `{"code": "ZZZ999"}` answered HTTP 200 with `found: false`, `isError: false` and the message "No entry for code \"ZZZ999\" in DeductionDiff. Not stated by sources we have read; we do not guess. Try search_deductions, your retailer portal, or the list page."
- **Unknown retailer.** `{"code": "22", "retailer": "krogerz"}` answered HTTP 200 with `isError: true` and the text `Unknown retailer "krogerz". Covered: walmart, amazon, target, kroger, unfi, kehe, costco, lowes, cvs.`
- **Empty search.** `search_deductions` `"zzzqqq nothing"` returned `count: 0, total: 0` with the note "No match. Not stated by sources we have read; we do not guess."

## Data, licence and pricing

- **Source mix.** Self-described as **11 public sources, each dated**. The code 22 result cites five URLs (SupplyPike supplier wiki, 8th & Walton, Confido, the Kota AI dataset on GitHub, an SPS Commerce article). The `codes.json` metadata credits Kota AI's `us-retail-deduction-codes` dataset under CC BY 4.0 ("rewritten, merged with other sources") and states "Informational only. Not affiliated with any retailer."
- **Pricing.** Free: **US$0**, no account, no card: any code lookup, the public `codes.json` and the MCP server. A paid tier, **Remittance Pro, US$29/month or US$290/year**, is listed as "coming soon" and not on sale yet: it decodes a whole remittance CSV in the browser (20 most urgent lines in the free preview) with dispute deadlines, a ready dispute text per code and an .ics deadline calendar. Paddle is named as the planned merchant of record.
- **Registry.** `com.deductiondiff/deductiondiff` **1.1.0** isLatest at read (a **1.0.0** record sits under it), remote `streamable-http` at `https://deductiondiff.com/mcp`, by Jarbas Labs (the same publisher as the IC50 Calculator MCP shipped the same day).

## The shelf reading

The catalog held deduction-adjacent tools only at the edges: invoice audits (`Invoice and Receipt QA`, `Invoice Parser Pro`), chargeback tooling (`RevClamp`, `ChargebackDesk`), marketplace operations (`Walmart Marketplace MCP`) and comparison-price servers. No guide in the tree explains a retailer's **deduction code** from the supplier's side, and no other server carries the dispute deadline, what-to-send list and dated sources for a remittance line. DeductionDiff is the first retail deduction-reference server in the catalog.

## Limitations

- **Reference data, not a dispute filing tool.** It reads and searches codes; it cannot file a dispute or connect to a retailer portal.
- **Third-party sources only.** Deadlines are what public sources state; Walmart publishes no per-code window and the server says so on every Walmart code. Target's window is "not published by Target".
- **US retailers only.** Nine retailers, 669 codes. No Canadian, European or UK retailer.
- **Single free tier and a future paid tier.** The CSV decoder is a preview until checkout is live.
- **No public server repository.** Only the data file is open (codes.json, CC BY 4.0 adapted from Kota AI).

## FAQ

### Does the DeductionDiff MCP server need an API key?

No. `initialize`, `tools/list` and every driven `tools/call` answered 200 with no credential and no `WWW-Authenticate` header. The vendor page says "no API key, no signup, read-only".

### Which retailers does it cover?

Nine: Walmart (116 codes), Amazon (17), Target (94), Kroger (14), UNFI (297), KeHE (26), Costco (13), Lowe's (56) and CVS (36), **669** codes in total.

### What happens when the sources disagree or do not state a field?

`lookup_deduction_code` returns a `sources_disagree` sentence naming each source's label or figure (Walmart code 22 lists three labels for the same meaning), and any field no source states comes back as "not stated by sources" rather than a guess. Codes and deadlines carry the date each source was seen.

### Does it tell me how to dispute the deduction?

Yes. Each code carries `what_to_send`, `common_causes` and a `how_to_dispute` list. For Walmart code 22 the step list names APIS and APDP in Retail Link; for KeHE MCB it names the KeHE Connect K-Solve app and the 180-day window.

### Is the data original?

Partly. The metadata credits Kota AI's `us-retail-deduction-codes` dataset under CC BY 4.0 and says the data was rewritten and merged with other public sources. Eleven public sources are cited across the set, each with the date seen.

### Is the paid tier live?

No. Remittance Pro (US$29/month or US$290/year) is marked "coming soon"; the CSV decoder runs in a free in-browser preview. Everything through the MCP server is free.

## Related guides

- [Invoice and Receipt QA MCP - Decimal Invoice Audit](/hermes/mcp/servers/external/invoice-receipt-qa-mcp)
- [RevClamp MCP - Stripe Revenue Leakage and Chargeback Proof](/hermes/mcp/servers/external/revclamp-mcp)
- [Walmart Marketplace MCP - Spec-Driven Marketplace Operations](/hermes/mcp/servers/external/walmart-marketplace-mcp)
- [IC50 Calculator MCP - 4PL Dose-Response Curves](/hermes/mcp/servers/external/ic50-calculator-mcp)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
