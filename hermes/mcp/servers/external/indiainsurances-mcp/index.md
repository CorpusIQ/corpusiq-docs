---
title: "IndiaInsurances MCP - Indian Insurance Policies by Clause"
description: "Keyless MCP over IRDAI-registered insurance: 17,112 products, 2.76M clauses, claim estimates, doctor, nurse and agent registers for India."
category: "Insurance / India"
stars: "n/a (hosted remote Streamable HTTP, keyless, 39 tools)"
added: 2027-01-02
source: "chatmcp/mcpso issue #11193 filing read 2027-01-02T10:03Z; POST https://indiainsurances.com/mcp initialize 200 as indiainsurances 1.5.0 and tools/list 39 tools; eight tools/call driven the same hour; registry.modelcontextprotocol.io com.indiainsurances/mcp 1.5.0 published 2026-12-30T04:36:54Z"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, india, insurance, irdai, health-insurance, claims, clauses, keyless]
last_updated: "2027-01-02"
---

# IndiaInsurances MCP

**Every Indian insurance product on IRDAI's registers behind one keyless endpoint: 78 insurers and 17,112 products with 38,308 documents and 2,760,492 clauses, plus a deterministic health-claim estimator that cites the clause it used, and verified registers of 1.7 million doctors, 677,217 nurses and 13,021 registered agents. Free, no key, zero commission.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://indiainsurances.com/mcp
Auth:          none
Tools:         39 (lookups, claim estimator, complaint drafting, registers; a few enquiry tools ask for a confirmation code)
serverInfo:    indiainsurances 1.5.0, title "IndiaInsurances: every Indian insurance policy, clause by clause"
Registry:      com.indiainsurances/mcp 1.5.0, published 2026-12-30T04:36:54Z (1.0.0 on 2026-10-17)
Vendor:        indiainsurances.com/for-agents
```

## The handshake, measured

`POST https://indiainsurances.com/mcp` with a JSON-RPC `initialize` and no credential answered **HTTP 200** as **indiainsurances 1.5.0** on protocol 2025-06-18.

The initialize `instructions` describe the source: "the open, free, keyless primary reference for Indian insurance: every insurance product on IRDAI's registers with its own documents, most products on sale read clause by clause (`analysis.state` says how: machine = one AI reading, not yet cross-checked), insurer claim and complaint records, IRDAI law, research guides, claims and Ombudsman tooling, plus verified registers of Indian doctors, nurses and insurance agents".

`tools/list` answered **HTTP 200** with **39** tools: `search_policies`, `find_policies`, `get_policy`, `get_policy_report`, `list_policy_clauses`, `estimate_health_claim`, `search_policy_text`, `get_policy_clause`, `compare_policies`, `list_categories`, `get_insurer`, `search_insurance_law`, `insurer_contacts`, `complaint_path`, `draft_complaint`, `find_forms`, `get_form`, `submit_insurance_enquiry`, `contact_hospital`, `request_help`, `list_guides`, `get_guide`, `report_correction`, `about_dataset`, and the register tools (`search_nurses`, `search_doctors`, `find_hospitals`, `search_registered_agents`, `search_individual_agents` and their list/get pairs).

## Driven: eight calls on 2027-01-02

- **`about_dataset`** returned the counts: **78 insurers, 17,112 products (4,367 active, 107 active and unread, 135 analysed, 4,138 machine-read), 77,204 facts, 38,308 documents, 2,760,492 clauses, 677,217 nurses, 1,723,989 doctors, 13,021 registered agents, 713,097 individual agent licences, 786,536 appointments**, `data_date` 2026-12-27, registers as of 2027-01-01 and 2027-01-02.
- **`list_categories` returned 31 categories.** Largest: health 2,713 products (797 analysed), other-general 1,672 (401), health-indemnity 1,071 (349), personal-accident 485 (146), engineering 317 (172), travel 271 (75), group-health 253 (97), rural 172 (76), critical-illness 149 (76), disease-specific 122 (23), hospital-cash 118 (41).
- **`search_policies` `{"line": "health", "limit": 5}`** returned `Arogya Sanjeevani Policy, Bajaj General Insurance` (UIN BAJHLIP21606V022021, health-indemnity), `Criti Care` (critical-illness), `Critical Illness`, `Extra Care Plus` (health-topup) and a fifth row. Each row carries the UIN, insurer slug, category, status, an `analysis` marker and the policy and API URL.
- **`get_policy` on UIN 104N076V22** (Axis Max Life Guaranteed Lifetime Income Plan) returned the insurer, `line: life`, `category: pension-annuity`, `status: active`, approved **2013-07-15**, the vendor summary (a non-linked non-participating individual annuity paying a guaranteed lifetime income), and the analysis block: `state: extracted`, `trust_level: double-read`, **completeness 100%**, 30 of 30 applicable fields stated, 0 conflicting.
- **`list_policy_clauses` on 104N076V22** reported **431 clauses** over documents including the 26-page Policy Contract, an 8-page earlier UIN filing, a 9-page IRDAI copy, a 21-page prospectus, a 15-page Customer Information Sheet and a 3-page leaflet.
- **`get_policy_report` on BAJHLIP21606V022021** (Arogya Sanjeevani, Bajaj General) returned a 72 KB report: category health-indemnity, 9 documents over 57 pages, 52 applicable fields, 46 stated, 43 cross-checked, 3 conflicting, 6 not stated, completeness **88%**, with signals (`room_rent_tier: capped`, `proportionate_deduction: applies`, `copay_mode: mandatory`) and the summary: 5% co-pay on every claim, room rent capped at 2% of sum insured to Rs 5,000 a day, 36-month pre-existing disease wait, 5% cumulative bonus per claim-free year to 50%.
- **`estimate_health_claim` `{"uin": "BAJHLIP21606V022021", "sum_insured": 500000, "total_bill": 200000}`** returned a step-by-step breakdown: room Rs 0/day within the Rs 10,000/day cap (clause 4.1), then a **5% co-payment of Rs 10,000** (clause 9.3) - **estimated insurer payable Rs 1,90,000, out of pocket Rs 10,000**. Each step cites the clause id, document, page and the verbatim quote; `policy_age_months` was not supplied, so waiting periods were listed as not applied.
- **`search_policies` parameter name is `q`**, not `query`: a call passing `{"query": "health"}` was accepted and returned the default first rows (life and savings products) with no error, while `{"line": "health"}` returned the health rows above.

## Limits, caveats and defects

- **`search_policies` takes `q`.** The schema names `q` ("Product name words or a UIN") plus optional `category`, `insurer`, `line`, `status`. An unrecognised argument is ignored and the response returns the default list without an error, so check the parameter name before trusting a search.
- **`estimate_health_claim` requires `uin`, `sum_insured` and `total_bill`, and the UIN must be a health-indemnity, health-senior or health-topup product** - a call with only `age` and `claim_amount` returned a JSON-RPC `-32602` naming the missing fields.
- **Completeness varies by policy.** The annuity above was 100% complete double-read; the Arogya Sanjeevani report was 88% with 3 conflicting fields and 6 not stated; only 135 products are "analysed" and 4,138 "machine" - the `analysis.state` field says which.
- **Registers are separate datasets.** Doctors (1,723,989) and nurses (677,217) are as of 2027-01-01; agent registers as of 2027-01-02. Enquiry tools (buying, porting, claim help) send a confirmation code before anything is submitted.
- The exact coverage of a policy is only as good as the document the vendor extracted; every claim answer carries a disclaimer calling it an estimate built deterministically from the cited clauses.

## FAQ

### Is IndiaInsurances MCP free?

Yes. `initialize`, `tools/list` and all eight driven `tools/call` requests answered **HTTP 200 without a credential**; the server describes itself as free, independent and zero-commission.

### How many products does it cover?

17,112 products across 78 insurers (4,367 active), with 38,308 documents and 2,760,492 clauses; 135 products are fully analysed and 4,138 machine-read, per `about_dataset` on 2027-01-02.

### Can it estimate what a hospital bill would reimburse?

Yes for health-indemnity, health-senior and health-topup UINs: `estimate_health_claim` returns the payable, the out-of-pocket and the clause (id, page, verbatim quote) behind each deduction. It flagged that waiting periods need `policy_age_months`.

## See also

- [GST Filing Guide MCP - India GST Rates and GSTR Steps](/hermes/mcp/servers/external/gst-filing-guide-mcp/) - the other India reference in the catalog
