---
title: "GulfTender Radar MCP - UAE and GCC Tender Go/No-Go"
description: "MIT local stdio server that parses a UAE or GCC tender notice into AED budgets, bid bond and ICV flags, then returns a bid go/no-go verdict."
category: "Business Operations"
stars: "0 (github.com/Foxtrot425/gulftender-radar-mcp, created 2026-12-28)"
added: 2026-12-28
source: "chatmcp/mcpso issue #10911 (2026-12-28T08:09:41Z); the repository cloned from github.com/Foxtrot425/gulftender-radar-mcp and driven over stdio on 2026-12-28 between 10:05Z and 10:15Z with node 22.23.4 and --experimental-strip-types; the World Bank WDS v3 queries the live tool builds reproduced with curl the same hour; official registry search gulftender returned 0 records"
relevance: "★★☆☆☆"
tags: [mcp, discovery, sweep, night, procurement, tenders, uae, gcc, saudi, bid-bond, icv, miaat, stdio, mit]
last_updated: "2026-12-28"
---

# GulfTender Radar MCP

**Paste a UAE or GCC tender notice and get it back as numbers: AED budget, bid-bond percentage and cash amount, MoIAT ICV flag, deadline, then a go/no-go verdict against a bidder's bank-guarantee facility and ICV certificate. Three deterministic tools, local stdio, zero LLM calls.**

```
Server type:   Local stdio (and Streamable HTTP on :4320 in server mode)
Install:       npx -y github:Foxtrot425/gulftender-radar-mcp --stdio
Repo:          github.com/Foxtrot425/gulftender-radar-mcp (MIT, 0 stars, created 2026-12-28T08:08:49Z)
serverInfo:    wolfpack-gulftender-radar-mcp 1.0.0, protocol 2025-03-26
Runtime:       package.json engines node >=24; ran on node 22.23.4 with --experimental-strip-types
Tools:         3
Registry:      no record found (search gulftender, 0 results)
Filed:         chatmcp/mcpso #10911, 2026-12-28T08:09:41Z
```

## The handshake, measured

The repository was cloned and `node --experimental-strip-types server.ts --stdio` answered `initialize` with `serverInfo` **wolfpack-gulftender-radar-mcp** **1.0.0** on protocol **2025-03-26**, and `tools/list` with **three** tools:

| Tool | Required input | What it answers |
|---|---|---|
| `parse_gcc_tender_notice` | `rawNotice` | Tender ref, title, portal, buyer, sector, AED value, bid-bond percentage and amount, document fee, ICV and UAE PASS flags, deadline and hours left |
| `evaluate_gcc_bid_gonogo` | `rawNotice`, `hasMoIatIcvCertificate`, `maxBidBondFacilityAed` | One of `STRONG_GO`, `CONDITIONAL_GO`, `NO_GO_BID_BOND_LIMIT`, `NO_GO_ICV_MISSING`, a readiness score, reasons, a compliance checklist and a Slack brief |
| `list_live_mena_procurement_notices` | none (`limit`) | Public MENA procurement notices from the World Bank WDS v3 feed |

## Calls driven

**Dubai RTA notice.** `parse_gcc_tender_notice` on an RTA notice with `Estimated Value: AED 2,400,000` and a 3% bid bond returned tenderRef **RFP-2026-RTA-8841**, portal **DUBAI_ESUPPLY**, sector **ICT_AI_CYBER**, `estimatedValueAed` **2400000**, `bidBondPct` **3**, `requiredBidBondAed` **72000**, `documentFeeAed` **1000**, `icvCertificationRequired` false, `uaePassRequired` true, deadline **2027-01-08T12:00:00+04:00**, `hoursUntilDeadline` **264**.

**DEWA notice in US dollars.** The same tool on a DEWA notice with `Estimated Contract Value: USD 1,770,000` converted at 3.6725 to `estimatedValueAed` **6500325**, a 5% bid bond to `requiredBidBondAed` **325016**, `documentFeeAed` **2500**, `icvCertificationRequired` true, `uaePassRequired` false, `hoursUntilDeadline` **527**.

**The go/no-go table.** On an Abu Dhabi ADGPG notice (AED 1,800,000, 5% bond, ICV mandatory): facility **50,000 AED** and ICV true returned **NO_GO_BID_BOND_LIMIT**, readiness **25%**; facility **500,000 AED** and ICV true returned **CONDITIONAL_GO**, readiness **78%**; facility **500,000 AED** and ICV false returned **NO_GO_ICV_MISSING**, readiness **35%**. The DEWA notice with ICV true and a 500,000 AED facility returned **STRONG_GO**, readiness **88%**, with a Slack brief quoting the 325,016 AED bond and the deadline.

**The live feed.** `list_live_mena_procurement_notices` with `limit` 5 returned `{"items": []}`. The World Bank WDS v3 query the tool builds (`docty_exact=Procurement+Notice` with a caret-joined `count_exact`) answers `total: 0` when repeated with curl; the same API answers **145,888** for `docty_exact=Procurement Plan` and **214,096** for `qterm=procurement`, so the filter value returns nothing. The tool falls back to its three presets only when the request throws, not when the list is empty.

**An empty notice.** `parse_gcc_tender_notice` with an empty string returned `tenderRef` `GCC-RFP-UNSPECIFIED`, portal `WORLDBANK_MENA`, `estimatedValueAed` 0 and a null deadline, without an error.

## Recorded defects and limits

- **The live-notices tool returns an empty list.** `list_live_mena_procurement_notices` answered `{"items": []}`; the World Bank WDS filter it uses (`docty_exact=Procurement Notice`) returns total 0 on the same hour while `Procurement Plan` returns 145,888. Only the two parsing tools carry the pass.
- **The deadline countdown is anchored to a fixed reference time.** `parseGulfTenderNotice` defaults `referenceNowIso` to **2026-12-28T12:00:00+04:00** (hard-coded), so `hoursUntilDeadline` and `isUrgent72h` read the same tomorrow: the RTA notice reports 264 hours and the ADGPG notice 50 hours whatever day you ask.
- **The portals named in the README are text labels, not data sources.** Dubai eSupply, MoF DPP, ADGPG, DEWA/ADNOC and Etimad appear in the portal-detection regex; the only outbound call in the code is the World Bank WDS v3 request.
- **Node 24 is declared, node 22 needed a flag.** `package.json` requires `node >= 24`; the server started on node 22.23.4 only with `--experimental-strip-types`.
- **serverInfo name differs from the repo.** The handshake names `wolfpack-gulftender-radar-mcp`.
- **No registry record.** The official registry search returned 0 results for gulftender; the GitHub repository was created 11 minutes before the filing.
- **Roadmap surface, not a filing product.** No pricing, no account, no database; the scoring is arithmetic over the pasted notice and the two bidder numbers you supply.

## FAQ

### Does it read the UAE government procurement portals?

No. The only network call in the code is the World Bank WDS v3 API for `list_live_mena_procurement_notices`, and that call returns an empty list. The parser works on notice text you paste into `rawNotice`.

### Why does the countdown always say the same number of hours?

The deadline arithmetic subtracts a hard-coded reference time, `2026-12-28T12:00:00+04:00`. Read `submissionDeadlineIso` and compute the gap yourself.

### What does the go/no-go verdict compare?

The bid-bond amount (`estimatedValueAed × bidBondPct / 100`) against the `maxBidBondFacilityAed` you pass, and the notice's ICV flag against `hasMoIatIcvCertificate`. The four verdicts are STRONG_GO, CONDITIONAL_GO, NO_GO_BID_BOND_LIMIT and NO_GO_ICV_MISSING.

### How is a Gulf tender amount converted to dirhams?

The engine uses fixed rates: USD 3.6725, SAR 0.9793, QAR 1.0089, OMR 9.539, KWD 11.96 and AED 1.0. USD 1,770,000 became 6,500,325 AED in the measured call.

## Related guides

- [Licitaciones MCP - Chile Public Tenders Over MCP](/hermes/mcp/servers/external/licitaciones-mcp/)
- [Alsaba Cloud MCP - Saudi Tender Math, Capped by Law](/hermes/mcp/servers/external/alsaba-cloud-mcp/)
- [MORVS MCP - 159 Tools Over US Public Records](/hermes/mcp/servers/external/morvs-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
