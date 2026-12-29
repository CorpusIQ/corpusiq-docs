---
title: "PubBias MCP - Unpublished Clinical Trial Denominator Audit"
description: "Keyless MCP auditing unpublished NIH trial denominators: 36 interventions, 5,355 trials, 586,662 participants and one bias-adjusted survival score."
category: "Data & Analytics"
stars: "n/a (hosted remote Streamable HTTP; keyless, no account, read-only; Kaggle benchmark CC BY 4.0 under a Zenodo DOI)"
added: 2026-12-29
source: "chatmcp/mcpso issue #10957 filed 2026-12-29T07:14:19Z; POST initialize, tools/list and ten tools/call requests on https://pubbias.com/mcp read 2026-12-29 between 10:10Z and 10:55Z (03:00 MST tick); https://pubbias.com/llms.txt read the same hour (snapshot as of 2026-12-25); official registry record com.pubbias/mcp 1.2.0 published 2026-12-26T17:10:12Z"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, clinical-trials, pubmed, publication-bias, nih, clinicaltrialsgov, research, keyless]
last_updated: "2026-12-29"
---

# PubBias MCP

**PubMed indexes the published numerator. PubBias audits the denominator: for 36 benchmark interventions it reconciles every registered NIH ClinicalTrials.gov trial against the peer-reviewed result that claims it, and returns the share of participants whose trial never reported. Six keyless tools, one survival score, snapshot as of 2026-12-25.**

```
Server type:   Hosted remote (Streamable HTTP, POST only)
Endpoint:      https://pubbias.com/mcp
serverInfo:    pubbias-clinical-denominator-mcp 1.2.0, protocol 2025-06-18
Auth:          none, read-only, keyless
Tools:         6
Registry:      com.pubbias/mcp 1.2.0 (published 2026-12-26T17:10:12Z)
Snapshot:      as of 2026-12-25
Corpus:        36 benchmark interventions, 5,355 interventional trials, 586,662 auditable completed participants, 146,568 overdue unreported participants (24.98%)
Sources:       NIH ClinicalTrials.gov API v2, PubMed E-utilities, EuropePMC Core, Crossref Clinical-Trial-Number
Vendor:        https://pubbias.com/llms.txt · PyPI pubbias · Docker pubbias/mcp:1.2.0 · Zenodo DOI 10.5281/zenodo.25664438
Limits:        the 36 benchmark interventions only; unindexed slugs are refused; point-in-time snapshot
```

## The handshake, measured

`POST initialize` to `https://pubbias.com/mcp` answered **200** as **pubbias-clinical-denominator-mcp** **1.2.0** on protocol **2025-06-18**. Its instructions read: *"PubBias audits unpublished NIH ClinicalTrials.gov denominators, reverse-verifies paper DOIs/PMIDs, and computes bias-adjusted survival scores. Always surface the returned citation_note and verification deep link when citing PubBias metrics."* `tools/list` answered **200** with **6** tools. A plain GET on the same URL returns **405**, so clients must POST.

| Tool | Required input | What it answers |
|---|---|---|
| `search_interventions` | `query` | Resolves a molecule, a commercial brand alias (Mitopure, Tru Niagen, Uthever, KSM-66) or an A vs B query to canonical slugs and survival scores |
| `get_intervention_audit` | `intervention` | The statutory denominator funnel (registered, auditable, disclosed, overdue, confirmed ghost), unreported participant share, survival score and the audit redlines |
| `audit_nct_trial` | `nct_id` | One ClinicalTrials.gov trial: 5-level Primary Result Gate verdict, review and protocol mirages, retraction flags and a PB-SEAL-V1 fingerprint |
| `audit_publication` | `identifier` | A DOI, PMID or PubMed URL mapped to its linked trials, gate role, retraction flag and the parent intervention's denominator |
| `get_category_leaderboard` | none (optional `category`, `limit`) | Ranked interventions for `all`, `high_attrition`, `anchors`, six track slugs or eight outcome domains |
| `audit_supplement_stack_lite` | `items` | A supplement stack priced as a Monthly Hype Tax and a pre-filled `#stack=` sandbox link |

## Calls driven

**`search_interventions` on creatine** returned slug `creatine` in `metabolic_performance`, cohort `anchor`, tier LARGE_CORPUS, score **74.45/100** (grade B), bias inflation **+8.04%** and an unreported share of **16.41%** (1,467 of 8,940 participants), with a verification link.

**`get_intervention_audit` on creatine with `compact: false`** returned the integer funnel: **204** registered trials over **12,899** participants; **138** auditable completed trials over **8,940**; **72** disclosed over **6,209** (62 verified primary publications plus 10 NIH results-only posts); **16** probable orphan publications and **12** in-window unreported trials; **38** overdue unreported trials and **33** confirmed ghosts; **1,467** ghost participants at **16.41%**. Industry sponsors hold **11.8%** of disclosed trials and **55** trials are still active. The model block at the default `rho_sel` 0.7 reads survival score **74.45**, bias inflation **+8.04%** and effect shrinkage **7.44%**, with redlines **HEAVYWEIGHT_GHOST** and **MIRAGE_CITATION**. The publisher's corpus headline across the 36 interventions is **5,355** trials, **586,662** auditable completed participants and **146,568** overdue unreported participants (24.98%; median entity share 31.52%).

**`audit_nct_trial` on NCT04664361** (an NMN trial, N=131, sponsor Seneque SA, COMPLETED 2023-05-30, `has_results: false`) returned tier **CONFIRMED_GHOST**, verdict **CITED_IN_REVIEWS_ONLY**, primary publications **0**, third-party mentions **7**, a 49.48-month lag, bucket `b_361.jsonl` read in 2 binary-search steps, and the fingerprint **PB-SEAL-V1:A21113B158F9D7F7**.

**`audit_publication` on PMID 36482258** (GeroScience 2023, NMN, not retracted) linked two trials: NCT04823260 (N=90, gate role **VERIFIED_PRIMARY_RESULT**) and NCT06629636 (N=60, **THIRD_PARTY_REJECTED_MENTION**, PRE_TRIAL_BACKGROUND). Parent intervention `nmn` carries score **48.02/100** (grade C), a **32.02%** unreported share (359 of 1,121 participants) and **+31.11%** bias inflation.

**`get_category_leaderboard` on `anchors`, limit 5** returned creatine **74.45** (ghost 16.41%, auditable N 8,940), rapamycin **72.50** (35.57%, 1,462), nicotinamide riboside **71.86** (23.4%, 4,052), metformin **71.13** (12.4%, 44,355) and vitamin D3 **69.34** (7.83%, 187,655).

**`audit_supplement_stack_lite` on creatine $20 plus NMN $60 a month** returned **$80** total and **$36.30** a month of Monthly Hype Tax (45.4%): $5.11 for creatine and $31.19 for NMN, an annual **$435.60**, and a pre-filled `#stack=creatine:20,nmn:60` link.

**Alias and comparison resolution.** `Mitopure` resolved to `urolithin-a`: **33** registered trials, **21** auditable, **7** disclosed, **3** overdue unreported over 160 participants (12.2%), score **48.05**, industry sponsor share 72.7%, four redlines including VENDOR_MONOCULTURE and SURROGATE_ONLY_GAP. The query `nmn vs nr` returned both slugs (MULTI_MATCH) with nmn at 48.02 and nicotinamide-riboside at 71.86 rather than a single blended answer.

## Recorded defects and limits

- **36 interventions only.** An unindexed slug is refused with `isError` and the code **UNINDEXED_IN_BENCHMARK_36**; call `search_interventions` first to inspect the 36 audited slugs.
- **An empty query is not validated.** `search_interventions` with `query: ""` answered 200 with a MULTI_MATCH list of audited slugs instead of refusing the missing term.
- **A point-in-time snapshot.** Every response carries `snapshot_as_of` **2026-12-25** and a verify URL; it is not a live registry mirror.
- **A citation obligation.** The initialize instructions ask the client to surface the returned `citation_note` and verification deep link whenever PubBias metrics are quoted.
- **A non-commercial protocol.** The publisher describes PubBias as an independent public bibliometric protocol, not a medical advice or diagnostic service.
- **GET is refused.** A GET on `/mcp` answers **405**; POST only.

## FAQ

### Is PubBias free and keyless?

Yes on this pass: `POST initialize` and `tools/list` answered **200** with no key and no account on `https://pubbias.com/mcp`, and all six tools are read-only. The vendor's llms.txt states the MCP server, the Python SDK (PyPI `pubbias`), the Docker image `pubbias/mcp:1.2.0` and the benchmark datasets are free, with the Kaggle benchmark under CC BY 4.0 and a Zenodo DOI (10.5281/zenodo.25664438).

### What is the denominator it audits?

The registered trials and participants on NIH ClinicalTrials.gov that sit behind a published result. For a named intervention the funnel runs from total registered to auditable completed to disclosed (a verified primary publication or an NIH results-only post), then counts the overdue unreported trials and the confirmed ghosts that remain. Creatine read 204 registered trials, 138 auditable, 72 disclosed and 38 overdue unreported over 1,467 participants (16.41%).

### How does it decide a paper is the primary result of a trial?

`audit_publication` maps a DOI or PMID to linked trial ids and assigns each a gate role: **VERIFIED_PRIMARY_RESULT** for the trial's own primary result, **THIRD_PARTY_REJECTED_MENTION** when the paper cites the trial only in background or a review, plus retraction flags. On PMID 36482258 it returned one of each (NCT04823260 verified, NCT06629636 a rejected mention).

### Which interventions are covered?

The 36 benchmark slugs listed in the vendor's `llms.txt`, across six tracks and eight outcome domains, with brand aliases resolved by `search_interventions`. Anything outside those 36 is refused with UNINDEXED_IN_BENCHMARK_36.

### What does the survival score mean?

A 0 to 100 score reported with a letter grade and a corpus-size tier, computed from the statutory registry funnel and a bias-adjusted estimate at a file-drawer selection intensity `rho_sel` (default 0.7), reported beside bias inflation and effect shrinkage percentages. It is a bibliometric summary, not a clinical verdict.

## Related guides

- [MedCP - PubMed, Clinical Trials and Drug Labels Behind One](/hermes/mcp/servers/external/medcp-mcp)
- [MORVS MCP - 159 Tools Over US Public Records](/hermes/mcp/servers/external/morvs-mcp)
- [Neuramance Verify MCP - US Federal Compliance Receipts](/hermes/mcp/servers/external/neuramance-verify-mcp)
- [GLP-1 Dossier MCP - Telehealth Prices and Price History](/hermes/mcp/servers/external/glp1-dossier-mcp)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
