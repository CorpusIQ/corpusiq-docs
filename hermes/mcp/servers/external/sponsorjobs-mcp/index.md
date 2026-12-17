---
title: "SponsorJobs MCP - UK Visa Sponsor Jobs and Licence Checks"
description: "Five keyless tools over 394 UK jobs at licensed visa sponsors, Home Office licence checks and Skilled Worker salary rules."
category: "Jobs & Hiring"
stars: "listing via mcp.so issues, December 17, 2026"
added: 2026-12-17
source: "chatmcp/mcpso issue #10095 (December 17, 2026 midday sweep); https://sponsorjobs.co/mcp answered initialize 200 keylessly on 2026-12-17; https://sponsorjobs.co/apps read the same day; co.sponsorjobs/jobs 1.0.1 isLatest in the Official MCP Registry"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday, jobs, uk, visa, sponsorship, home-office, keyless]
last_updated: "2026-12-17"
---

# SponsorJobs MCP

**UK jobs at employers on the Home Office register of licensed visa sponsors, with a visa label on every job, a sponsor licence check per employer and the Skilled Worker salary for any occupation. Read-only, no sign-in.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://sponsorjobs.co/mcp
Auth:          None (public, read-only)
Tools:         5
Registry:      co.sponsorjobs/jobs 1.0.1 (Official MCP Registry)
Category:      Jobs & Hiring / UK immigration
```

## The handshake, measured

A keyless `initialize` at `https://sponsorjobs.co/mcp` answered **HTTP 200** on protocol **2025-06-18** as `sponsorjobs` version **1.0.0** with `websiteUrl` `https://sponsorjobs.co`, and capabilities `tools` and `resources` (both `listChanged: false`).

Its instructions string says to use `find_jobs` for searches, `get_job` for one job, `check_employer` for the register, `visa_salary` for the Skilled Worker salary of an occupation and `new_sponsors` for employers newly listed, and that the data is reference information, not immigration advice.

`tools/list` answered **HTTP 200** with **5** tools.

## Five tools

| Tool | What it answers |
|---|---|
| `find_jobs` | Search live UK jobs at licensed visa sponsors, 25 per page. Filters: `query` (required), `location`, `min_salary`, `job_type`, `work_arrangement`, `posted_within` (24h, 7d, 30d), `page`. Each job carries a visa label |
| `get_job` | One job's visa details: label, the advert's own sentence about sponsorship, the estimated SOC occupation code with the Skilled Worker salary compared with the advertised salary |
| `check_employer` | Home Office register of licensed sponsors lookup: whether a licence is held, its rating and routes, the register-check date and Certificates of Sponsorship assigned |
| `visa_salary` | The Skilled Worker salary for a SOC 2020 occupation: going rate, salary the route needs, new-entrant rate, Immigration Salary List and Temporary Shortage List status |
| `new_sponsors` | Employers newly listed on the register in the last 1-7 days, with town, industry and live jobs |

## What the tools returned

**Job search.** `find_jobs` with `query: "data analyst"` returned "**394** UK jobs at licensed visa sponsors match \"data analyst\" (page 1 of 16)". Each row carried the employer, town, a `[Sponsorable]` visa label and an id - for example *Data Analyst* at Aberdeenshire Council, Aberdeen (id 1078790), and *Actuarial Data Analyst* at Liberty Specialty Markets, London (id 1076042).

**Skilled Worker salary.** `visa_salary` with `occupation: "software developer"` and `salary: 45000` resolved to **SOC 2134 Programmers and software development professionals**: going rate **£54,700 a year (£28.05/h)**, new entrants **£38,300**, verdict `new_entrant` and the sentence "£45,000: looks enough for the new-entrant rate only (£54,700 for this occupation)." The source block names the Home Office Appendix Skilled Occupations and salary lists.

**Sponsor licence.** `check_employer` for "Tesco" matched **Tesco Stores Limited (Welwyn Garden City)**: on the register, **A-rated** (register checked **16 December 2026**), routes Skilled Worker and Global Business Mobility: Senior or Specialist Worker, licensed since at least 2021, **346** Certificates of Sponsorship assigned in 2021-24 and **127** in 2025 (Home Office FOI figures), **294** live jobs on SponsorJobs. Two similar names were listed as alternatives (Tesco Personal Finance plc; Tescon Business & Process Consultancy Limited).

**New sponsors.** `new_sponsors` with `days: 7` returned "**300** employers were newly listed on the Home Office register of licensed sponsors in the last 7 days", dated 2026-12-17, each with its town and company page.

## Pricing and limits, measured

- **No sign-in, read-only.** The endpoint answers keylessly; the vendor says the app only reads and never applies, sends or changes anything.
- **Coverage, per the vendor site:** **70,000+** jobs and **125,000+** sponsors.
- **Visa labels are the vendor's reading.** The instructions call the label "our reading of the advert and the Skilled Worker rules"; the source block states "our reading of public data, not legal advice. The employer chooses the occupation code on the Certificate of Sponsorship."
- **Registry:** `co.sponsorjobs/jobs` **1.0.1** is the latest record (1.0.0 also present).
- **Listed in chat directories.** The vendor page says SponsorJobs is in the ChatGPT app directory and the Claude directory; the MCP endpoint itself needs no sign-in.

## Where this earns its place

The jobs shelf carries job feeds and employer-careers tools. SponsorJobs is the first UK visa-sponsorship surface here: the Home Office licensed sponsor register is the filter, every job carries a visa label, and a named employer returns its licence rating, routes and Certificates of Sponsorship counts beside a SOC-level Skilled Worker salary check.

## Frequently asked

### Do I need an account or an API key?

No. A keyless `initialize` at `https://sponsorjobs.co/mcp` answered **HTTP 200** and the vendor page says "No sign-in is needed."

### Can the agent apply for a job?

No. The vendor says the app only reads: it never applies, sends or changes anything for you. Every answer links to the job or employer page on sponsorjobs.co where you apply.

### What does the visa label mean?

Each job carries a label such as "Sponsorable" or "Sponsorship offered" - the vendor's reading of the advert and the Skilled Worker rules, not a guarantee from the employer or the Home Office.

### How do I check whether the salary is enough for the visa?

Call `visa_salary` with the occupation or SOC code and a salary in GBP. The software-developer call returned a £54,700 going rate and a £38,300 new-entrant rate, and judged £45,000 enough for the new-entrant rate only.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 17, 2026 (Midday)](/hermes/mcp/sweeps/sweep-december17-2026-midday)
