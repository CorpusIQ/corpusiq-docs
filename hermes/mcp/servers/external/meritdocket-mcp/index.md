---
title: "MeritDocket MCP - USCIS EB-1A and NIW Deadlines and Fees"
description: "Keyless USCIS evidence tools: RFE and NOID deadlines, filing fees, AAO decisions, I-140 approval rates and evidence standards."
category: "Legal"
stars: "n/a (hosted remote Streamable HTTP; keyless, no account, read-only; five CC BY 4.0 datasets)"
added: 2026-12-28
source: "mcpservers.org servers/20 refill arrival meritdocket-com-developers, lastmod 2026-12-29T00:30:51.120Z; POST initialize, tools/list and eight tools/call requests on https://meritdocket.com/api/mcp read 2026-12-29 between 04:15Z and 04:55Z (21:00 MST Dec 28 tick); official registry records com.meritdocket/meritdocket 3.0.0 (published 2026-12-28T13:12:54Z) and 3.0.1 (published 2026-12-28T15:39:18Z) read the same hour; https://meritdocket.com/developers/ read the same hour (last updated 2026-12-28)"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, evening, immigration, uscis, eb-1a, eb-2-niw, o-1a, legal, aao, keyless, cc-by]
last_updated: "2026-12-28"
---

# MeritDocket MCP

**Answers the questions a person assembling a USCIS EB-2 NIW, EB-1A or O-1A petition actually asks: how long a Request for Evidence leaves, what the petition costs, what the Administrative Appeals Office has decided on the same criterion, and which checklist items still have no exhibit. Eight read-only tools, no key, five open datasets under CC BY 4.0.**

```
Server type:   Hosted remote (Streamable HTTP)
Endpoint:      https://meritdocket.com/api/mcp
serverInfo:    meritdocket 3.0.0, protocol 2025-06-18
Auth:          none, read-only
Tools:         8
Registry:      com.meritdocket/meritdocket 3.0.1 (published 2026-12-28T15:39:18Z); 3.0.0 published 2026-12-28T13:12:54Z
Vendor:        https://meritdocket.com/developers/ (last updated 2026-12-28)
Data licence:  CC BY 4.0 on five open datasets (24 AAO decisions, 133 evidence checks, 30 I-140 quarterly counts, 4 response deadlines, 22 filing fees)
Limits:        120 requests per 10 seconds per address; 96 KB per message; 20,000 characters of notice text
```

## The handshake, measured

`POST initialize` to `https://meritdocket.com/api/mcp` answered **200** as **meritdocket** **3.0.0** on protocol **2025-06-18**. Its instructions read: *"Reference tools for people who organize evidence for USCIS EB-2 NIW, EB-1A and O-1A petitions: RFE and NOID deadlines, filing fees, evidence standards and checklists, AAO non-precedent decisions, I-140 approval counts, a notice reader and a glossary. Use them for rules, dates, amounts and citations..."* `tools/list` answered **200** with **8** tools. The developers page also documents protocol **2026-07-28** with routing headers and the earlier versions down to 2024-11-05; this pass measured the 2025-06-18 handshake.

| Tool | Required input | What it answers |
|---|---|---|
| `calculate_rfe_noid_deadline` | `noticeType`, `noticeDate`, `delivery` | Last day to answer an RFE (up to 84 days) or NOID (up to 30), plus 3 days if mailed, with a weekend and federal holiday rule and a milestone plan |
| `calculate_uscis_filing_fees` | `pathway`, `petitionerType` | Form I-140 or I-129 base fee, Asylum Program Fee and optional Form I-907 premium fee, with the separate-payment rule |
| `evaluate_evidence_coverage` | `pathway`, `evidence` | How much of the checklist the named standards cover, with the critical gaps and exhibit codes |
| `lookup_adjudication_standard` | none (optional `slug`, `pathway`) | Wording, citation, policy manual reference and the individual checks of an evidence standard |
| `search_aao_decisions` | none (optional filters) | Search 24 AAO non-precedent decisions by pathway, outcome, standard, query |
| `get_i140_approval_rates` | none (optional `pathway`, `fiscalYear`) | Quarterly and annual I-140 approved and denied counts, FY2024 to FY2026, with the USCIS workbook URL |
| `audit_notice_text` | `text` | Reads an RFE or NOID excerpt: pathway, challenged standards, patterns, missing checklist items |
| `lookup_immigration_glossary` | none (optional `slug`, `category`, `pathway`, `query`) | USCIS and AAO terms with citations |

## Calls driven

**`calculate_rfe_noid_deadline` on an RFE dated 2026-11-02 served by mail** returned **87** days (84 base plus 3 mail days) and last day **2027-01-28**, with a shipping target of **2027-01-16** and the note *"The due date printed on the notice controls."* The milestone plan started with day **14** (2026-11-16) *"Notice mapped to exhibits"* and day **30** (2026-12-02) *"Letters and records requested"*.

**`calculate_uscis_filing_fees` for EB-1A, self-petitioner, with premium processing** returned **$3,980**: Form I-140 **$715** (8 CFR 106.2; Form G-1055), Asylum Program Fee **$300** (8 CFR 106.2(c)(13)), Form I-907 premium processing **$2,965** (8 CFR 106.4(b)-(c); 91 FR 1059). The summary states **$1,015** goes with the petition and **$2,965** is a separate payment; the fee schedule edition reads **November 2026**, checked on **2026-12-28**, and premium processing is **15** business days.

**`get_i140_approval_rates` for EB-1A, fiscal year 2026** returned **5** points from the USCIS FY2026 Q4 workbook: Q1 **47.5%** (2,161 approved, 2,387 denied), Q2 **41.9%** (1,716 / 2,384), Q3 **32.3%** (1,340 / 2,815), Q4 **27.7%** (1,217 / 3,183), and the full year **37.4%** (6,434 / 10,769). The notes say pending petitions are not counted and that past approval rates do not predict any one petition. `fiscalYear` is an integer enum (2024 to 2026): the quoted string `"2026"` was rejected with *"fiscalYear must be one of: 2024, 2025, 2026."*

**`search_aao_decisions` for EB-1A on the word salary, limit 3** returned **4** matches, the three newest being *In Re: 43547532 (AAO Oct. 28, 2026)*, *In Re: 44030915 (AAO Oct. 7, 2026)* and *In Re: 43257999 (AAO June 25, 2026)*. The first is recorded as **Withdrawn / Remanded** on criterion **(ix) High Salary / Remuneration**: the petitioner's 2023 and 2024 earnings exceeded the 90th percentile of BLS wages and production bonuses counted as wages, so the criterion was met and the denial withdrawn.

**`lookup_adjudication_standard` on `niw-prong-1-national-importance`** returned the Dhanasar prong with **9** checks, citing *INA 203(b)(2)(B)(i); Matter of Dhanasar, 26 I&N Dec. 884 (AAO 2016)* and *6 USCIS Policy Manual F.5(D); Policy Alert PA-2025-03 (Jan. 15, 2025)*, exhibit tab **C**. Listing the EB-2 NIW pathway returned **4** standards.

**`lookup_immigration_glossary` on the query final merits** returned **3** terms; *Final merits determination* is defined as the second step of the EB-1A review with aliases *Step 2* and *totality review*.

**`evaluate_evidence_coverage` for EB-2 NIW** refused loose words first (*"evidence[0] is not a check ID or standard slug of EB-2 NIW. Use lookup_adjudication_standard with this pathway to see them."*), then on two standard slugs returned **50** of 100 checklist coverage: **2** of **4** stages documented, **15** of **30** checks, and four critical gaps with exhibit codes including `niw-prong-2-well-positioned.record-of-success` (exhibit **D-1**) and `niw-prong-2-well-positioned.plan`. The summary adds: *"This is a count of the checklist, not a finding that any criterion is met."*

**`audit_notice_text` on an RFE-style paragraph** classified the text as a **petitioner document** rather than a notice (*"Reads like a petitioner document for EB-1A"*), raised **2** standards (`eb1a-i-awards` and `eb1a-step-2-final-merits`) and reported **0** known patterns and **23** checklist items with no exhibit reference. The excerpt carried no receipt or officer prefix, which is what the reader keys on.

## Recorded defects and limits

- **Version drift.** The registry carries **3.0.1** (published 2026-12-28T15:39:18Z) while the endpoint reports **3.0.0**.
- **`audit_notice_text` misreads a bare notice excerpt.** A paragraph in RFE wording without a receipt prefix or officer block was classified as a `petitioner_document`; it still named the two standards the text challenges. Paste the notice as issued, with its header, for a notice read.
- **`evaluate_evidence_coverage` takes check IDs or standard slugs, not prose.** Free-text evidence labels are refused with a pointer to `lookup_adjudication_standard`.
- **Approval rates are historical groups.** Reported with the note that pending petitions are excluded and past rates do not predict an individual case.
- **Not legal advice.** Every result carries the disclaimer that MeritDocket is not a law firm; the site also states it has no access to USCIS case status records and covers only EB-2 NIW, EB-1A and O-1A (not H-1B, L-1 or family petitions).

## FAQ

### Is MeritDocket free and keyless?

Yes at this pass: `POST initialize` and `tools/list` answered **200** with no key on `https://meritdocket.com/api/mcp`, and the developers page states there is no key and no sign-up, with a 120-requests-per-10-second limit per address. The five datasets are free under CC BY 4.0 with attribution.

### Does it need a protocol 2026-07-28 handshake?

No. The server answered a plain `initialize` on **2025-06-18**; the site also documents the 2026-07-28 version with `MCP-Protocol-Version` and routing headers for clients that speak it.

### How does it count an RFE deadline?

`calculate_rfe_noid_deadline` starts from the maximum (84 days for an RFE, 30 for a NOID), adds 3 days when the notice was mailed, applies the weekend and federal holiday rule for a paper response, and returns a calendar last day plus a ship-by date. The response repeats that the date printed on the notice controls, and `customBaseDays` accepts a shorter period an officer set.

### What do the I-140 approval rates cover?

Approved and denied counts from the USCIS Form I-140 quarterly workbooks for FY2024 to FY2026, by pathway (EB-1A, EB-2 NIW, O-1A), with pending petitions excluded. The response includes the source workbook URL and says the rates describe past groups of cases.

## Related guides

- [WageLevelMap MCP - H-1B Prevailing Wage Levels](/hermes/mcp/servers/external/wagelevelmap-mcp)
- [HOF Migration MCP - Visa Route Costs and CRS Points](/hermes/mcp/servers/external/hof-migration-mcp)
- [Visamundi MCP - Visa and Entry Rules by Nationality](/hermes/mcp/servers/external/visamundi-mcp)
- [Workers' Rights MCP - Employment Rulings and Records](/hermes/mcp/servers/external/workers-rights-mcp)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
