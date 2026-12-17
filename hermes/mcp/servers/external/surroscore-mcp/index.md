---
title: "SurroScore MCP - Surrogate Pay Benchmarks by State"
description: "Nine keyless tools compare what US surrogacy agencies publish for surrogate pay, requirements and insurer exclusions, by state."
category: "Health & Family"
stars: "listing via mcpservers.org, December 17, 2026"
added: 2026-12-17
source: "mcpservers.org /sitemaps/servers/17.xml (December 17, 2026 midday sweep); https://surroscore.com/mcp answered initialize 200 keylessly on 2026-12-17; https://surroscore.com/mcp-server.html read the same day; com.surroscore/agencies 1.0.0 in the Official MCP Registry"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday, surrogacy, pay-benchmarks, insurance, us, keyless]
last_updated: "2026-12-17"
---

# SurroScore MCP

**What US surrogacy agencies publish they pay surrogates and require of them, by state, read from the agencies' own websites. Free to call and no sign-in.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://surroscore.com/mcp
Auth:          None (free, read-only, no sign-in)
Tools:         9
Registry:      com.surroscore/agencies 1.0.0 (Official MCP Registry)
Category:      Health & Family / Surrogacy
```

## The handshake, measured

A keyless `initialize` at `https://surroscore.com/mcp` answered **HTTP 200** on protocol **2025-06-18** as `surroscore` ("SurroScore for agencies") version **1.0.0**, with `websiteUrl` `https://surroscore.com/mcp-server.html` and a `tools` capability (`listChanged: false`).

The instructions string states the frame: figures are what agencies publish or confirmed to SurroScore, never estimates, and answers should cite the SurroScore page link given with each answer.

`tools/list` answered **HTTP 200** with **9** tools.

## Nine tools

| Tool | What it answers |
|---|---|
| `pay_benchmark` | Where a base pay figure ranks among agencies publishing pay for surrogates living in a state: rank, median, middle half and highest published figures. `state` required; optional `base_pay`, `agency`, `experienced` |
| `pay_changes` | Pay, benefits, states and requirement changes from the monthly scan; filter by `agency`, `kind`, `days` |
| `requirements_benchmark` | How a maximum BMI, maximum age and excluded states compare with other agencies: share accepting more, how many exclude each state |
| `insurance_check` | For a state, which 2027 individual marketplace insurers exclude or limit coverage for a surrogate, with the insurer's own words and document link |
| `find_agency` | One agency's SurroScore page, published pay, base and whether it claimed its page |
| `site_audit_preview` | Counts from the monthly scan of an agency's own website: pay figures that disagree between pages, old years next to pay, missing basics |
| `site_audit` | For a claimed agency through its personal link: every site-scan finding with the page and the exact words |
| `profile_check` | For a claimed agency: what is on its page, what is missing or old, how to update it |
| `surrogate_demand` | For a claimed agency: package estimates started from each state beside agencies accepting surrogates there |

## What the benchmarks returned

**Texas first-time base pay.** `pay_benchmark` with `state: "TX"` and `base_pay: 45000` returned **122** agencies publishing a first-time base pay for surrogates living in Texas (two brand-new agencies with no track record excluded):

- Median **$55,000**; middle half **$50,000-$60,000**; range **$25,000-$80,000**.
- **$45,000 ranks 106 of 122** (tied with 7 more): **105** agencies publish more, **9** publish less.
- Highest: Northeast Assisted Fertility Group - NY **$80,000**; Arden Surrogacy, Fertility Source Companies, Growing Generations, Kind Heart Surrogacy, Second Bloom Surrogacy and The Surrogacy Source at **$75,000**; Surrogate Parenting Services **$72,000**; Conceptual Options **$70,000**.

**Requirements.** `requirements_benchmark` with `bmi_max: 32` returned: **106** agencies publish a maximum BMI, median **32**, range **29-38**; **39 of 106 (37%)** accept higher. **153** agencies publish a maximum age: median **40**, range **35-45**. Louisiana and Nebraska: paid surrogacy is legally restricted there and checked agencies do not work with surrogates in them. Of the **12** agencies whose state list SurroScore holds, the most often excluded states are New York (4), Alaska (3), Mississippi (3), Virginia (3), Indiana (2), Maine (2), Montana (2) and Oklahoma (2).

**Insurance.** `insurance_check` for Texas returned the **2027** individual marketplace plans (checked **2026-12-15**). **Ambetter from Superior HealthPlan excludes a member's surrogate pregnancy in 38 of 38 plans**, with the insurer's own wording and a document link. Antidote Health of TX, Blue Cross and Blue Shield of Texas, CHRISTUS Health Plan, Community First, Community Health Choice, Harbor Health, Imperial Insurance, Molina Healthcare and Oscar answered "no surrogacy exclusion found".

**Changes.** `pay_changes` over 30 days returned "No changes recorded for that yet". SurroScore re-reads every agency's website once a month (around the 27th) and records only changes it checked on the agency's own pages.

## Pricing and limits, measured

- **Free with no sign-in.** The vendor's MCP page lists Free, No sign-in, Read-only, and says it holds no surrogate data.
- **Reference data only.** Every answer carries the agency or state page link it came from; counts are of agencies that publish a figure, never of all agencies.
- **Monthly scan cadence.** Change records appear after the monthly re-read, not in real time.
- **Agencies claim their pages.** The audit, profile and demand tools work only through a claimed agency's personal link; the preview is open to anyone.
- **The registry record matches.** `com.surroscore/agencies` version **1.0.0** is `isLatest` in the Official MCP Registry, with remote `https://surroscore.com/mcp`.

## Where this earns its place

The catalog carries pay and requirement benchmarks for other regulated service industries and a growing set of state-level data surfaces. SurroScore is the first surrogacy-compensation surface: agency-published base pay ranked by state, BMI and age requirement benchmarks, and 2027 marketplace insurer exclusions quoted in the insurer's own words.

## Frequently asked

### Do I need a key or an account to call SurroScore?

No. A keyless `initialize` at `https://surroscore.com/mcp` answered **HTTP 200**, and the vendor lists the server as free, no sign-in and read-only.

### What does `pay_benchmark` actually return?

For a state and an optional base pay figure: the number of agencies publishing, the median, the middle half, the range, the rank of the figure and the highest published figures with their agency pages.

### Does `insurance_check` cover every state?

It answers for the state passed. The Texas read returned 2027 individual marketplace plans checked 2026-12-15, with Ambetter excluding surrogate pregnancy in 38 of 38 plans and the other listed insurers returning no exclusion found.

### How current is the data?

SurroScore says it re-reads agency websites once a month around the 27th; `pay_changes` records only changes it checked on the agency's own pages.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 17, 2026 (Midday)](/hermes/mcp/sweeps/sweep-december17-2026-midday)
