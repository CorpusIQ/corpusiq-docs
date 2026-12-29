---
title: "DocketGrade MCP - FDA Warning Letters and Supplement Claims"
description: "Keyless MCP matching supplement label claims against FDA warning letters, Title 21 CFR text and NIH PMC studies, each with a SHA-256 anchor."
category: "Compliance"
stars: "n/a (hosted remote Streamable HTTP; $0 showcase sandbox of 3 ingredients and 3 facilities; paid Team $1,990/yr for the full corpus)"
added: 2026-12-29
source: "chatmcp/mcpso issue #10968 filed 2026-12-29T09:05:37Z; POST initialize, tools/list and twelve tools/call requests on https://docketgrade.com/api/mcp read 2026-12-29 between 10:15Z and 11:10Z (03:00 MST tick); https://docketgrade.com/llms.txt and llms-full.txt read the same hour (Title 21 CFR up to date as of 2026-12-10); official registry record com.docketgrade/mcp 0.2.0 published 2026-12-28T16:49:25Z"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, fda, warning-letters, 21-cfr, dietary-supplements, dshea, mocra, clinical-trials, compliance, keyless]
last_updated: "2026-12-29"
---

# DocketGrade MCP

**A supplement label claim has an enforcement history: the FDA has already sent warning letters about the same words. DocketGrade searches those letters, the Title 21 CFR text they cite and the NIH PubMed Central studies behind an ingredient, and returns each with a SHA-256 anchor. Seven tools in a $0 sandbox scoped to three ingredients and three facilities.**

```
Server type:   Hosted remote (Streamable HTTP)
Endpoint:      https://docketgrade.com/api/mcp
serverInfo:    docketgrade-mcp 0.2.0, protocol 2025-06-18
Auth:          none in the $0 showcase sandbox; Bearer key for the full corpus
Tools:         7
Registry:      com.docketgrade/mcp 0.2.0 (published 2026-12-28T16:49:25Z)
Corpus:        201 active ingredients (+29 inactive SKOS), 1,405 PMC studies, 24,420 Title 21 CFR nodes across 69 parts (2,666 sections, up to date as of 2026-12-10), 539 Warning and Closeout Letters, 2,847 CFR citations resolved, 785 facilities, 522 MARCS-CMS ids
Sandbox scope: 3 ingredients (berberine, creatine, ashwagandha), 3 facilities (nutra-valley-llc, supersmart-usa-llc, purolea-cosmetics-lab), 22 referenced 21 CFR sections
Pricing:       $0 Public Preview · $149 Single-SKU Audit Pass (1 seat, 7 days, 8 dockets) · $990/yr Solo · $1,990/yr Team (5 seats, CSV and MCP)
Vendor:        https://docketgrade.com/llms.txt ; publisher Verbatim Logic
Limits:        the $0 sandbox covers three ingredients and three facilities; other corpus entities return DEMO_SCOPE_RESTRICTED
```

## The handshake, measured

`POST initialize` to `https://docketgrade.com/api/mcp` answered **200** as **docketgrade-mcp** **0.2.0** on protocol **2025-06-18**. Its instructions describe "an entity-scoped audit API providing deterministic, zero-hallucination access to peer-reviewed PMC Open Access human clinical studies and US FDA public records" and say there is no list-all tool. `tools/list` answered **200** with **7** tools, every one read-only:

| Tool | Required input | What it answers |
|---|---|---|
| `docketgrade_preview_claim_risk_teaser` | `claim_text` | Scans draft label or marketing copy against historical FDA Warning Letters and returns matched challenged-claim precedents with EvidenceAnchor ids |
| `docketgrade_lookup_challenged_claims` | `ingredient_slug` | The warning-letter claims attached to one ingredient: verbatim quotes, MARCS-CMS ids, closeout status and cited CFR keys |
| `docketgrade_lookup_cfr_enforcement` | `cfr_section` | Full Title 21 CFR text for a section with its SHA-256 and linked warning-letter citations |
| `docketgrade_lookup_facility_enforcement` | `facility_query` | A brand, CDMO or facility by name, DBA alias or MARCS-CMS id: role, cGMP findings, warned claims, openFDA records |
| `docketgrade_search_clinical_evidence` | `ingredient_slug` | Indexed NIH PubMed Central human studies for one ingredient with dosing, funding and retraction fields |
| `docketgrade_compare_ingredients_versus` | `left_slug`, `right_slug` | Side-by-side comparison of two curated ingredients across shared study dimensions and enforcement counters |
| `docketgrade_inspect_source_anchor` | `anchor_id` | The verbatim source excerpt, SHA-256 document hash, licence and surrounding table grid behind one EvidenceAnchor |

## Calls driven

**`docketgrade_preview_claim_risk_teaser` on "Clinically proven to cure joint pain in 7 days and eliminate inflammation"** flagged trigger terms **inflammation** and **pain** and found **83** matching quotes, returning 3: an Ashwagandha precedent from Orphic Nutrition (MARCS-CMS **612470**, issued 2021-04-13, closed out) quoting "reduce inflammation" and "prevent joint pain and inflammation" under 21 CFR 201.5; a JLM Nutritionals letter (MARCS-CMS **612754**, 2021-05-26, still open) quoting "clinically-proven benefits" for an IBS product; and a third quote from 612470.

**`docketgrade_lookup_cfr_enforcement` on "21 CFR 101.93(g)(2)"** resolved to the **21 CFR 101.93** section node, heading "Certain types of statements for dietary supplements", with `up_to_date_as_of` **2026-12-10**, a SHA-256 (`0ba678d5...`) and anchor `anc_3752f89df6ad115c`. The subsection in the query canonicalized to the section.

**`docketgrade_lookup_challenged_claims` on turmeric** refused with **ENTITY_NOT_IN_CORPUS**: the server reports its indexed scope (201 active and 29 inactive SKOS ingredients, 785 facilities, 522 MARCS-CMS ids, 2,666 CFR sections) and states that "not found" is not an FDA compliance clearance or a clean inspection record.

**`docketgrade_search_clinical_evidence` on berberine** returned **13** indexed human studies (9 randomised controlled trials, 3 meta-analyses, 1 systematic review), durations from 1 day to 2 years, sample sizes N=5 to 409, and tested doses including 1,500 mg/day hydrochloride 97% extract and 1,000 mg/day. Creatine answered with 24 studies.

**`docketgrade_compare_ingredients_versus` ashwagandha vs berberine** returned 20 studies against 13, **0** shared, with ashwagandha split 13 RCTs, 4 meta-analyses and 3 systematic reviews.

**`docketgrade_inspect_source_anchor` on `anc_qa1_6dedea949587369a`** returned the FDA warning letter to Orphic Nutrition, MARCS-CMS 612470 (2021-04-13), quote 47, document SHA-256 `593f631b...`, licence US-Public-Domain-17USC105, and the letter's own URL on fda.gov.

**`docketgrade_lookup_facility_enforcement` on Nutra Valley LLC** returned slug `nutra-valley-llc`, role Manufacturer / CDMO / Packer, alternate name Muscle Feast, LLC with the rename chain, one warning letter MARCS-CMS **627030** issued 2022-07-22 and closed out 2023-02-09, and **20** cited CFR keys starting 21 CFR 111.105(a), 111.70(e), 111.75(a)(1)(i) and 111.95(b)(1).

**The scope boundary, measured.** melatonin and magnesium each returned **DEMO_SCOPE_RESTRICTED** ("confirmed in the active DocketGrade corpus but is outside the public 3+3 MCP Showcase Sandbox"), while vitamin-d returned ENTITY_NOT_IN_CORPUS.

## Recorded defects and limits

- **The $0 sandbox is three ingredients and three facilities.** Berberine, creatine and ashwagandha; Nutra Valley, SuperSmart USA and Purolea Cosmetics Lab; plus 22 referenced CFR sections. Everything else returns DEMO_SCOPE_RESTRICTED and points to the free web portal at `docketgrade.com/lab`.
- **A subsection query returns the section node.** Asking for 21 CFR 101.93(g)(2) resolved to `21 CFR 101.93` at `node_level: section`; the full section text contains the subsection.
- **A small, curated corpus.** 1,405 PMC studies and 201 active ingredients are the vendor's own counts. It is an enforcement index for supplement and cosmetics claims, not a general literature search (MedCP carries 8.1 million full texts).
- **"Not found" is not clearance.** The refusal text says so explicitly and says the index covers 201 active plus 29 inactive ingredients; prescription drugs and unindexed substances sit outside its DSHEA, OTC and MoCRA scope.
- **A legal boundary on every response.** Not affiliated with the FDA, not legal advice, no compliance guarantee; openFDA records may not reflect later status changes.
- **Reuse terms.** Client deliverables are permitted with attribution; bulk corpus redistribution, competing SaaS and AI training are excluded by the vendor's note.
- **The filing's endpoint was formatted as a markdown link** in issue #10968; the bare `https://docketgrade.com/api/mcp` answers the handshake.

## FAQ

### Is DocketGrade free over MCP?

Yes for the $0 showcase sandbox: `POST initialize` and `tools/list` answered **200** with no key on `https://docketgrade.com/api/mcp`, and the sandbox tools answered on three ingredients and three facilities. The full corpus over MCP is the Team plan at $1,990/yr (up to 5 seats, CSV and MCP); Solo is $990/yr (no MCP) and a $149 Single-SKU Audit Pass covers one seat for 7 days over 8 dockets.

### What does it check a supplement claim against?

Historical FDA Warning Letters: `docketgrade_preview_claim_risk_teaser` tokenised the draft sentence, flagged the trigger terms inflammation and pain, and returned matched verbatim quotes with the company, MARCS-CMS id, issue date, closeout status and cited CFR keys. `docketgrade_lookup_challenged_claims` browses the same quotes per ingredient.

### What is an EvidenceAnchor?

A row id (`anc_...`) that resolves through `docketgrade_inspect_source_anchor` to the verbatim source excerpt, the SHA-256 of the source document, its licence tag and locator (for example a warning-letter quote number). It is the provenance handle the other tools return beside every quote.

### How does it treat a facility that renamed?

`docketgrade_lookup_facility_enforcement` resolves DBA and former names to one entity: Nutra Valley LLC came back with the alias Muscle Feast, LLC and the rename chain, the older warning letter filed under the former name, and its closeout status.

### Can it check any 21 CFR section?

In the $0 sandbox, 22 referenced sections; the vendor counts 2,666 sections inside 24,420 CFR nodes across 69 parts, up to date as of 2026-12-10, with the full text, its hash and the warning letters that cite it. eCFR.io is the catalog's general CFR reader if a section outside this index is needed.

## Related guides

- [eCFR.io MCP - US Federal Regulations for Agents](/hermes/mcp/servers/external/ecfr-io-mcp)
- [SoupUp Food MCP - Additive and Recall Compliance](/hermes/mcp/servers/external/soupup-food-mcp)
- [MedCP - PubMed, Clinical Trials and Drug Labels Behind One](/hermes/mcp/servers/external/medcp-mcp)
- [Neuramance Verify MCP - US Federal Compliance Receipts](/hermes/mcp/servers/external/neuramance-verify-mcp)
- [MORVS MCP - 159 Tools Over US Public Records](/hermes/mcp/servers/external/morvs-mcp)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
