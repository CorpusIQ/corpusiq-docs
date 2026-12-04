---
title: "Tivrin - India and Gulf Jobs With Stated Pay"
description: "Five keyless tools over 259,385 open jobs: search openings, read one, and take a salary median for a role worked out only from pay written on the job posts, with the sample size published beside every figure."
category: "HR & Hiring"
stars: "n/a (hosted, keyless for search and salary)"
added: 2026-12-04
source: "https://tivrin.com/mcp/public probed keylessly on 2026-12-04 at 03:25 MST: initialize, tools/list, list_fields, search_jobs and salary_for_role; https://tivrin.com/connector and https://github.com/tivrin/tivrin-mcp-server; chatmcp/mcpso filing #8822"
relevance: "★★☆"
tags: [mcp, discovery, sweep, night, hiring, jobs, salary, india, gcc, keyless, remote-mcp]
last_updated: "2026-12-04"
---

# Tivrin

**A salary benchmark is only as good as its denominator. This server answers with the count of job posts behind the median, drawn only from posts where the employer wrote the pay down.** Five tools, no key, and coverage that is deliberately not the usual US-heavy set: India, remote worldwide, and the Gulf, read from employers' own career sites.

```
Server type:   Remote, Streamable HTTP (public endpoint) plus a local stdio proxy
Endpoints:     https://tivrin.com/mcp/public (no sign-in) | https://tivrin.com/mcp (OAuth 2.1)
Auth:          none on /mcp/public; OAuth 2.1 with CIMD on /mcp for saved roles and matching
Registry:      io.github.Tivrin/tivrin-mcp-server
Announced as:  tivrin 1.1.0, protocol 2025-06-18
Tools:         5 (tools/list answered 13,470 bytes)
```

## The five tools

| Tool | What it does |
|---|---|
| `search_jobs` | open roles with employer, location, work mode, experience, pay when stated, posting date and the employer's own apply URL |
| `get_job` | one job in full by its `job_id` |
| `list_fields` | the fields Tivrin sorts openings into, with the count of open roles in each |
| `salary_for_role` | a median and middle half for a role, from stated pay on open full-time posts |
| `get_market_salary_guide` | the weekly guide for a whole field, median and 25th to 75th percentile |

## Driven

`list_fields` counted **259,385 open jobs** in all: technicians and trades **35,429**, software engineering **28,820**, finance, audit and banking **25,016**, sales **23,368**, operations next.

`search_jobs` for *accountant* returned live roles posted that day: an Accounts Executive at Prometteur Solutions in Hinjawadi, an Accountant at Ignite Change Consultancy in Bengaluru, a Deputy Manager, Transportation Cost Controller at **PepsiCo** in Hyderabad at 2 to 4 years, an F&B Cost Controller at **Marriott International** in Siliguri, and a Junior Accountant at Intangles in Pune quoting **INR 15 lakh to 20 lakh a year**. Each row carries the employer's own apply route rather than a redirect.

`salary_for_role` on *accountant* resolved the role to the field **Accounting & taxation** and returned a median of **INR 3.6 lakh a year**, a middle half of **INR 2.4 lakh to 6 lakh**, and **226** posts behind it, with the method stated in the same payload: *pay stated on open full-time job posts on Tivrin, at most 3 posts per employer*. That caps the influence of a single company hiring at scale, which is the defect that makes most scraped salary averages useless.

## Limits recorded

- **Latency was the worst of the three servers driven this pass.** The first two `list_fields` calls timed out at 45 seconds and the third answered; two later calls answered inside 100 seconds. A client with a 30-second tool timeout will see timeouts rather than errors, which is the worst failure shape.
- **The location filter did not visibly apply.** A `search_jobs` call carrying `location: "Mumbai"` returned rows across Hinjawadi, Bengaluru, Hyderabad, Pune and Siliguri, so treat location as advisory and filter the result yourself.
- **Pay is often absent.** Most rows in the search result carried `pay: null`; the salary tools then work from the subset that states pay, which is exactly why the post count is published and must be quoted with the median.
- **The outlier is real and visible.** A *Junior* Accountant at INR 15 to 20 lakh sits far above the field median and is in the sample, which is a reminder to read the rows rather than the headline.
- **Coverage is India, remote worldwide and the Gulf**, not the United States. The OAuth endpoint, resume matching and saved roles were not driven; this guide describes the public endpoint only.

## Connect it

```
claude mcp add --transport http tivrin https://tivrin.com/mcp/public
```

Or in a JSON client:

```json
{
  "mcpServers": {
    "tivrin": {
      "type": "http",
      "url": "https://tivrin.com/mcp/public"
    }
  }
}
```

**See also:** [Find Your Role First MCP - Job Search for Agents](/hermes/mcp/servers/external/find-your-role-first-mcp), [VeritaHire MCP - Live US Jobs](/hermes/mcp/servers/external/veritahire-mcp)
