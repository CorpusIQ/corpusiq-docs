---
title: "NursingJobs.Now MCP - US Nursing Jobs and Posted Pay Data"
description: "Twelve keyless tools read 136,283 US nursing openings, posted pay, state licensure compacts and GSA travel stipends."
category: "Jobs & Hiring"
stars: "listing via chatmcp/mcpso issue #10146, December 18, 2026"
added: 2026-12-18
source: "chatmcp/mcpso issue #10146 and the Official MCP Registry entry now.nursingjobs/nursing-jobs 1.0.2 isLatest; https://nursingjobs.now/api/mcp answered initialize 200 keylessly on 2026-12-18; https://nursingjobs.now/openapi.yaml and the vendor data repository read the same day"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, nursing, jobs, healthcare, pay-data, licensure, keyless]
last_updated: "2026-12-18"
---

# NursingJobs.Now MCP

**Live US nursing jobs read from employers' own postings, with the pay each posting states, BLS wage benchmarks, Nurse Licensure Compact status, federal GSA travel stipend ceilings and published Department of Labor visa records. Free, read-only and keyless.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://nursingjobs.now/api/mcp
Auth:          None (free, public, read-only)
Tools:         12
Registry:      now.nursingjobs/nursing-jobs 1.0.2 (Official MCP Registry)
Category:      Jobs & Hiring
```

## The handshake, measured

A keyless `initialize` at `https://nursingjobs.now/api/mcp` answered **HTTP 200** on protocol **2025-06-18** as `nursingjobs-now` (title `NursingJobs.Now`) version **1.1.0**. `tools/list` answered **HTTP 200** with **12** tools. The issue filing names the Registry ID `now.nursingjobs/mcp`; the live Registry record is `now.nursingjobs/nursing-jobs` 1.0.2, `isLatest`, published 2026-12-17T19:44:54Z.

## Twelve tools

| Tool | What it answers |
|---|---|
| `search_healthcare_jobs` | Live US nursing openings with posted pay, location and a direct link |
| `get_healthcare_pay` | Posted hourly pay by nursing track and employer, median and range |
| `get_healthcare_job_market` | Open jobs by track, state and employer with weekly listing counts |
| `get_healthcare_jobs_by_state` | One state or all states: openings by track, pay, cities and employers |
| `list_healthcare_employers` | The employers and sources read, most open jobs first |
| `get_healthcare_employer` | One employer: footprint, openings, posted pay and visa sponsorship |
| `check_employer_visa_record` | US Labor Department certified PERM and H-1B records for healthcare jobs |
| `calculate_travel_stipend` | GSA tax-free weekly ceiling, taxable base, gross, net and blended rate |
| `compare_clinical_pay_by_state` | BLS OEWS wages and licensure compact status across states |
| `compare_nlc_compact_rn_pay` | RN and LPN state medians, NLC eligibility and endorsement fees |
| `get_2027_clinical_pay_hubs` | 105 structured 2027 pay hubs by specialty and metro |
| `calculate_gsa_blended_rate` | Travel pay calculator across 15 specialties, 36h versus 48h |

## What the data returned

**Market size.** `get_healthcare_job_market` returned **136,283** healthcare jobs open at **2,098** employers and sources. By kind of job: Registered Nurses and LPNs/LVNs **110,133**, CNAs and nurse externs **15,201**, NPs and CRNAs **10,910**. By state, most first: Florida **9,297**, Texas **8,987**, California **8,963**, North Carolina **7,886**, Ohio **6,021**, New York **5,584**. Largest employers: Cross Country Healthcare **5,851**, Trustaff **5,364**, TotalMed **3,112**, Advocate Health **2,302**, AdventHealth **2,115**, Universal Health Services **1,981**.

**Posted pay.** `get_healthcare_pay` for the `nurses` track returned a median of **$45/hr** with a typical range of **$40 to $80/hr**, measured from **17,118** distinct posted hourly rates at **1,088** employers. It also reported that **86,319 of the 110,133** open jobs post no hourly rate. Top-paying employers listed: The Helper Bees at **$125/hr**, Stanford Medicine Children's Health, John Muir Health, UCSF Health and Stanford Health Care at **$105/hr**.

**Openings.** `search_healthcare_jobs` for `ICU` reported **11,045** matching jobs and a median posted rate of **$50/hr** (997 distinct rates; 1,291 of the 11,045 jobs post one). Three rows: NICU Travel Nurse at Advantis Medical, **$1,993/wk**, Spartanburg SC; RN, ICU at Pulse Healthcare Services, Springfield IL; Travel Registered Nurse (RN): ICU at Lucid Staffing Solutions, **$2,430/wk**, Madison WI, each listed 2026-12-18.

**One state.** `get_healthcare_jobs_by_state` for Texas returned **3,539** open jobs at **211** employers, posted median **$45/hr** (range **$33.5 to $50/hr**), led by Houston **366**, San Antonio **357**, Dallas **326** and Austin **237**, with Baylor Scott and White Health at **220** openings.

**One employer.** `get_healthcare_employer` for `cleveland-clinic` returned an academic medical center employing **83,000** caregivers across 23 hospitals and 300 outpatient clinics, **1,204** open jobs (RN and LPN **942**, NP and CRNA **159**, CNA and extern **103**), and noted that only **0.2%** of its open jobs state an hourly rate.

**Visa records.** `check_employer_visa_record` for Cleveland Clinic returned **6** certified green card (PERM) and **124** H-1B applications for healthcare jobs from 1 October 2025 to 30 June 2026, including physician 75 H-1B at **$111.06/hr** and 29 H-1B at **$160.58/hr**. The response warns that a record shows the employer has sponsored that kind of job, not that an offer is genuine.

**Travel pay math.** `calculate_travel_stipend` for Texas (Arlington / Fort Worth / Grapevine, December 2026, GSA FY2027) returned a tax-free ceiling of **$1,904/wk** ($1,344 lodging at $192/night plus $560 M&IE at $80/day), a $30.00/hr base at 36 hours = **$1,080/wk** taxable, total weekly gross **$2,984/wk** (blended **$82.89/hr**), estimated weekly net **$2,725/wk**, and an illustrative W-2 staff equivalent of **$99.59/hr** against a Texas BLS staff median of **$46.14/hr**. `calculate_gsa_blended_rate` for `icu-travel-rn` at $32.00/hr returned $3,056/wk gross, $2,780/wk net, a blended **$84.89/hr**, and the 48-hour comparison at $3,568/wk.

**State comparison.** `compare_clinical_pay_by_state` for RN returned the US median **$46.90/hr** ($97,550/yr), California **$67.44/hr** ($126,248/yr), Texas **$46.14/hr** ($86,374/yr) and Florida **$40.48/hr** ($75,779/yr), each with its NLC compact flag.

**2027 hubs.** `get_2027_clinical_pay_hubs` reported **105** hubs; the first three were New York Travel RN (**$57.56/hr** BLS median), Los Angeles (**$65.18/hr**) and San Francisco (**$89.71/hr**).

## Pricing and limits

- **Free and keyless.** `initialize`, `tools/list` and seven tool calls answered without a credential.
- **Data licence.** The vendor repository `founden-bot/us-nursing-pay-and-staffing-data` is published under CC BY 4.0.
- **Discovery documents.** `https://nursingjobs.now/.well-known/mcp.json` and `https://nursingjobs.now/openapi.yaml` are published.
- **Attribution in answers.** Job rows carry a link with `utm_source=mcp` back to the posting page.

## Where this earns its place

The catalog has UK visa-sponsor jobs and general job boards; this is the first US clinical-workforce surface with posted pay measured from live postings, BLS wage benchmarks, Nurse Licensure Compact status, GSA stipend calculators and Department of Labor visa records behind one keyless endpoint. Pay questions that otherwise need four websites and a spreadsheet come back with the source data named.

## Verification

- `initialize` and `tools/list`: **HTTP 200** on 2026-12-18.
- Driven keyless: `get_healthcare_job_market`, `get_healthcare_pay`, `search_healthcare_jobs`, `get_healthcare_jobs_by_state`, `calculate_travel_stipend`, `compare_clinical_pay_by_state`, `calculate_gsa_blended_rate`, `list_healthcare_employers`, `get_healthcare_employer`, `check_employer_visa_record`, `get_2027_clinical_pay_hubs`.
- Registry: `now.nursingjobs/nursing-jobs` 1.0.2 `isLatest` with remote `https://nursingjobs.now/api/mcp`.

## Frequently asked

### Do I need an API key for NursingJobs.Now?

No. The endpoint is free, public and read-only; `initialize`, `tools/list` and every tool driven here answered without a credential.

### Where does the pay data come from?

Posted hourly rates are measured from live job postings; state wage comparisons cite US Bureau of Labor Statistics OEWS data, and travel stipend ceilings cite federal GSA per diem rates.

### Can it check whether an employer sponsors visas?

Yes. `check_employer_visa_record` reads US Labor Department certified PERM and H-1B application records for healthcare jobs, with the caveat that a record does not prove a particular offer is genuine.

### Does a state comparison include licensure?

Yes. `compare_clinical_pay_by_state` and `compare_nlc_compact_rn_pay` carry Nurse Licensure Compact status alongside BLS wages and GSA stipend ceilings.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 18, 2026 (Night)](/hermes/mcp/sweeps/sweep-december18-2026-night)
- [SponsorJobs MCP - UK Visa Sponsor Jobs and Licence Checks](/hermes/mcp/servers/external/sponsorjobs-mcp/)
- [SurroScore MCP - Surrogate Pay Benchmarks by State](/hermes/mcp/servers/external/surroscore-mcp/)
