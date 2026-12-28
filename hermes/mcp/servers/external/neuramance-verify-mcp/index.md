---
title: "Neuramance Verify MCP - US Federal Compliance Receipts"
description: "Five US federal verification tools over OFAC and BIS lists, HHS LEIE and NPI, SEC XBRL, FDA and the Federal Register, each with a SHA-256 receipt."
category: "Compliance"
stars: "n/a (hosted remote; keyless free tier up to 3 subjects a call)"
added: 2026-12-28
source: "chatmcp/mcpso issue #10912 (2026-12-28T08:26:40Z); keyless initialize, tools/list and fourteen tools/call on https://verify.neuramance.com/mcp read 2026-12-28 between 10:03Z and 10:20Z; https://verify.neuramance.com read the same hour; the OFAC SDN.CSV downloaded from sanctionslistservice.ofac.treas.gov (19,635 rows) and the HHS OIG LEIE UPDATED.csv (84,316 rows) fetched the same hour to check the screen; official registry record com.neuramance.verify/compliance 1.0.1 (isLatest, published 2026-12-28T09:17:08Z) against serverInfo 1.0.0"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, night, compliance, verification, ofac, bis, sanctions, leie, npi, sec, xbrl, fda, federal-register, receipt, keyless]
last_updated: "2026-12-28"
---

# Neuramance Verify MCP

**Five read-only verification oracles over official US federal registries - OFAC and BIS screening lists, HHS OIG LEIE and NPI, SEC XBRL company facts, FDA NDC and 510(k), and the Federal Register - each answer carrying a SHA-256 receipt and a statutory citation.**

```
Server type:   Remote (Streamable HTTP, hosted)
Endpoint:      https://verify.neuramance.com/mcp
serverInfo:    neuramance-verify 1.0.0, protocol 2024-11-05
Auth:          none for the free tier (3 subjects a call); $19 30-day pass or Pro $49/mo to 25
Tools:         5
Registry:      com.neuramance.verify/compliance 1.0.1 (isLatest, published 2026-12-28T09:17:08Z)
Vendor:        https://verify.neuramance.com
Filed:         chatmcp/mcpso #10912, 2026-12-28T08:26:40Z
```

## The handshake, measured

A keyless `POST initialize` answered **200** as **neuramance-verify** **1.0.0** on protocol **2024-11-05** (the request asked for 2025-06-18). Its instructions name the sources: OFAC SDN, BIS CSL, HHS OIG LEIE, CMS NPI, SEC EDGAR Inline-XBRL, FDA openFDA and the Federal Register. A keyless `POST tools/list` answered **200** with **five** tools:

| Tool | Required input | What it answers |
|---|---|---|
| `verify_sanctions_ofac_bis` | `subjects` (`name`, optional `country`, `lei`) | US Treasury OFAC SDN/ALT and US Commerce BIS 13-list CSL screening, optional GLEIF LEI lookup; free tier up to 3 subjects, pass up to 25 |
| `verify_healthcare_oig_npi` | `providers` (`npi`, `firstName`, `lastName`, `organizationName`, `state`) | HHS OIG LEIE exclusion screening with optional CMS NPPES NPI Registry v2.1 cross-check |
| `verify_sec_xbrl_facts` | `tickers` | Exact integer-cent SEC EDGAR Inline-XBRL facts and the balance-sheet identity `Assets == Liabilities + Equity`; modes `verify_financials`, `verify_claim`, `list_facts` |
| `verify_fda_ndc_510k` | none (`mode` required in practice) | FDA drug NDC listings, enforcement recalls and CDRH 510(k) clearances; modes `verify_drug_bundle`, `drug_ndc`, `drug_recalls`, `device_510k` |
| `verify_federal_register_cfr` | none (`query`, `cfr_title`, `cfr_part`, `agency`, `doc_type`) | Federal Register rules, notices, Executive Orders and CFR citations live from federalregister.gov API v1 |

## Calls driven

**Sanctions, short names.** `verify_sanctions_ofac_bis` on *Gazprombank*, *Severstal* and *Siemens AG* returned `verdict_counts` CLEAR **3**, `top_match_score` **0.0** and `match_count` **0** on every subject. Its `snapshot_meta` reported **19,635** OFAC SDN entries (last modified 2026-12-18), **26,390** BIS CSL entries (last modified 2026-12-28 03:30Z), **46,025** total indexed entries, and latency **3.91 ms**.

**Sanctions, listed names.** The same tool on **GAZPROMBANK JOINT STOCK COMPANY**, **PUBLIC JOINT STOCK COMPANY SEVERSTAL**, **WAGNER GROUP** and **SBERBANK** returned EXACT_MATCH at score **1.0** - match counts **5**, **4**, **3** and **1** - with records OFAC-17016, OFAC-37503, OFAC-22543 (listed name *PRIVATE MILITARY COMPANY 'WAGNER'*, alias match) and Sberbank's. Each response carries `receipt_sha256`, `verified_at_utc` and the statutory authority (`31 CFR Part 501` and `15 CFR Parts 730-774`).

**The healthcare screen.** `verify_healthcare_oig_npi` on *Mayo Clinic*, state MN, returned **CLEAR**, resolved an NPI itself (1881018208), and `npi_registry_verified: true` with registry status **A**. On NPI **1972902351** it returned **EXCLUDED_EXACT_NPI**, exclusion type **1128b8** (*Permissive: Entities controlled by a sanctioned individual*), date **2022-03-20**, business **101 FIRST CARE PHARMACY INC**, NY. On the name *184TH STREET PHARMACY CORP* (NY) it returned **EXCLUDED_EXACT_NAME**, type **1128a1** (*Mandatory: Conviction of program-related crimes*), date **2018-04-19**, NPI 1922348218. Its `leie_meta` reports **84,316** exclusions with **9,116** carrying an NPI, file dated 2026-12-10 - the count matches the OIG UPDATED.csv downloaded the same hour (84,316 rows).

**The SEC check.** `verify_sec_xbrl_facts` on **AAPL** (`verify_financials`) returned CIK 0000320193, 10-K for fiscal year 2026 filed 2026-11-03, period end 2026-09-26, accession 0000320193-26-000026, `verification_status` **VERIFIED_BALANCED**, `equation_delta_cents` **0**: assets **404,548,000,000.00**, liabilities **292,455,000,000.00**, equity **112,093,000,000.00**, revenues **478,834,000,000**, operating income **158,063,000,000**, net income **132,175,000,000**, cash **36,305,000,000**. On **MSFT** (`list_facts`) it read the 10-Q for Q1 FY2027 (period 2026-09-30): assets **779,403,000,000**, liabilities **308,894,000,000**, equity **470,509,000,000**.

**The register check.** `verify_federal_register_cfr` on the term *sanctions* with `max_results` 3 returned `total_available` 10,000 and first document **2026-19678**, *Sanctions Penalties Regulations*, a Rule published 2026-09-25 by the Treasury Department and the Foreign Assets Control Office.

**The one that does not answer free.** `verify_fda_ndc_510k` (`device_510k`, K253690) returned `isError: true` with the text *"This tool is paid per call. Get it at https://glama.ai/router/sellers/neuramance-verify/tools/verify_fda_ndc_510k"*. The other four tools answered keylessly.

## What it caught, and what it missed

A short trading name is not enough for the sanctions screen. **Gazprombank** and **Severstal** came back **CLEAR at score 0.0** while the OFAC SDN list the tool itself indexes (19,635 entries, the same count as the treasury file downloaded the same hour) carries `GAZPROMBANK JOINT STOCK COMPANY`, `GAZPROMBANK (SWITZERLAND) LTD` and `PUBLIC JOINT STOCK COMPANY SEVERSTAL`. Given the exact legal names the same tool returned EXACT_MATCH at 1.0. Enter the name as the list prints it, or treat a CLEAR on a short brand name as inconclusive. This is the same recall shape the [SoupUp KYB](/hermes/mcp/servers/external/soupup-kyb-mcp/) screen showed on those two names.

The OIG screen matched the LEIE file: two excluded records picked from the downloaded UPDATED.csv (one by NPI, one by name) both returned an exclusion verdict with type, description and date.

## Recorded defects and limits

- **Short-name recall gap.** *Gazprombank* and *Severstal* returned CLEAR at 0.0; the exact listed names returned EXACT_MATCH at 1.0. The matcher rewards the listed form.
- **The 3-subject free cap drops the extra subject silently.** A four-subject call returned `verdict_counts` summing to **3** and three receipts, with no truncation field - SBERBANK was omitted, though the same name alone returned EXACT_MATCH 1.0.
- **`verify_fda_ndc_510k` is paid per call** through a Glama Router link, not part of the keyless tier; the filing says "no auth required for free tier".
- **SEC calls rate-limit.** Several `verify_sec_xbrl_facts` calls returned HTTP **429** Too Many Requests while other calls in the same session answered 200 and marked `cached: true`.
- **Protocol version.** The server answered **2024-11-05** to an `initialize` that asked for 2025-06-18.
- **Version drift.** Registry **1.0.1** published 2026-12-28T09:17:08Z against a server reading **1.0.0**.
- **One publisher, many servers.** Nine `com.neuramance.*` registry records appear on the same two days (AccessTag, BuildoutPulse, DirectATS, EdgeTape, E-Rate Shredder, FilingPulse, InsiderTape, TaxPacket and Verify), each in a $19-pass shape. FilingPulse was held earlier on the SEC filings shelf; Verify is catalogued on its measured federal-registry surface.

## FAQ

### Do I need an API key?

No. Keyless `initialize`, `tools/list` and fourteen `tools/call` requests answered **200** on 2026-12-28 for four of the five tools. The free tier caps a sanctions or healthcare call at 3 subjects; the $19 30-day pass or Pro $49/mo raises it to 25.

### Can I treat a CLEAR as clearance?

Not from a short name. The screen returned CLEAR at score 0.0 for Gazprombank and Severstal while the SDN file it indexes carries both. Give the exact listed name, and read the receipt's `verdict` and `top_match_score` before relying on the answer.

### What is in a receipt?

Every response carries `receipt_sha256`, `verified_at_utc`, `source_url`, `statutory_authority` and the snapshot metadata of the list it read (for sanctions: the SHA-256 of the OFAC SDN file and the BIS CSL file, the entry counts and last-modified dates).

### Which tools answer without payment?

Four: `verify_sanctions_ofac_bis`, `verify_healthcare_oig_npi`, `verify_sec_xbrl_facts` and `verify_federal_register_cfr`. `verify_fda_ndc_510k` returns an `isError` pointing at a per-call Glama Router page.

## Related guides

- [MORVS MCP - 159 Tools Over US Public Records](/hermes/mcp/servers/external/morvs-mcp/)
- [SoupUp KYB MCP - Company, Tax ID and Sanctions Check](/hermes/mcp/servers/external/soupup-kyb-mcp/)
- [SoupUp Food MCP - Additive and Recall Compliance](/hermes/mcp/servers/external/soupup-food-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
