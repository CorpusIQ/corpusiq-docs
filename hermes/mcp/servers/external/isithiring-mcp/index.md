---
title: "IsItHiring MCP - Test Whether a Company Is Really Hiring"
description: "Four keyless tools that read employers' own careers pages: a hiring verdict, a ghost-job check, live openings and a hiring index."
category: "HR and Recruiting"
stars: "n/a (closed product with no public repository; the directory slug isithiring-com-mcp-server and the registry record com.isithiring/isithiring 1.0.0 name the same endpoint)"
added: 2026-12-01
source: "A new slug in the mcpservers.org canonical capture on 2026-12-01 and a queue filing on the same day; keyless initialize, tools/list and six tools/call responses on https://isithiring.com/mcp, each compared against the vendor's own page for the same company, plus the vendor pricing page read the same morning"
relevance: "★★"
tags: [hiring, recruiting, ghost-jobs, job-search, labour-market, company-research, remote-mcp, keyless]
last_updated: "2026-12-01"
---

# IsItHiring MCP

**Every jobs board is a list of wishes. This one answers a different question: is the company actually adding people, or is the posting a placeholder? IsItHiring reads employers' own careers pages every day - Greenhouse, Lever, Ashby and five more - and exposes the result as four tools that need no key at all. The signal that matters is `share_open_90_days_plus`, the fraction of a company's listings that have been open for more than three months.**

```
Server type:   remote Streamable HTTP
Endpoint:      https://isithiring.com/mcp
Auth:          none for the handshake or the four tools, measured over six calls
Server:        com.isithiring/isithiring 1.0.0, protocol 2025-06-18
Tools:         4 - is_company_hiring, check_job_posting, search_jobs, hiring_index
Sources:       Greenhouse, Lever, Ashby, SmartRecruiters, Workable, Recruitee,
               Personio, Workday, read daily
Registry:      com.isithiring/isithiring 1.0.0
Vendor:        IsItHiring, isithiring.com
```

## What answered without an account

A keyless `initialize` on **https://isithiring.com/mcp** returned **200** on protocol **2025-06-18**, naming the server `com.isithiring/isithiring`, title **IsItHiring**, version **1.0.0**. A keyless `tools/list` returned **200** with all four tools and their schemas. Six `tools/call` requests were then made with no token, no session cookie and no browser user agent, and all six answered with data rather than a gate.

That is the strongest evidence tier this catalog records: a **keyless execution path**, where the numbers in this entry are driven results rather than a vendor's description of them.

The server's own instructions state the method in one sentence: it reads employers' own careers pages every day and names the four entry points, `is_company_hiring` for a verdict, `check_job_posting` for a ghost-job read, `search_jobs` for live roles straight from employers, and `hiring_index` for the companies hiring fastest.

## The four tools

| Tool | Required arguments | What it answers |
|---|---|---|
| `is_company_hiring` | `company` | A verdict, open roles, roles added in 7 and 30 days, the share open 90+ days, and a 0 to 100 hiring score |
| `check_job_posting` | a job URL, or `company` plus `title` | Whether a posting is live on the employer's own page, when it was first published, reposts, duplicates, and the company's hiring trend |
| `search_jobs` | `query`; optional `location`, `remote`, `posted_within_days` (1, 3, 7 or 30) | Open roles read from employers' pages, newest first, each with the company verdict |
| `hiring_index` | `list` = `fastest`, `oldest_listings` or `freshest` | Companies ranked by hiring velocity, by the age of their listings, or by freshness |

## What the numbers look like, and the control that makes them credible

Two companies were driven and then checked against the vendor's own public page for the same company, because a number only one surface reports is a rumour.

**Stripe**, through the tool: verdict `yes`, **768 open roles**, **40 new in the last 7 days**, **226 new in 30 days**, `share_open_90_days_plus` **0.272**, `hiring_score` **91**. The vendor's homepage card for Stripe, read the same morning, reads **768 open roles, 226 new in 30 days, 27 percent open 90+ days, hiring score 91 of 100**. They agree.

**OpenAI**, through the tool: **865 open roles**, **48 new in 7 days**, **295 new in 30 days**, `share_open_90_days_plus` **0.348**, `hiring_score` **90**. The homepage card reads **865, 295, 35 percent, 90**. They agree, and the 34.8 percent rounds to the card's 35.

The `hiring_index` list `fastest` returns the top of the board: **NVIDIA** 1,680 open with **1,548 of them added in seven days** and a score of **100**, **BJAK** 1,577 open and 1,216 new, **SpaceX** 3,218 open with 449 new in a week and **35.8 percent open 90+ days**, **BAYADA Home Health Care** 2,523 open with 448 new, **Ouihelp** 683 open with 312 new.

The mirror list is the one that answers the operator's real question. `oldest_listings` returned **House Buyers of America** with **636 open roles, zero added in seven days, zero added in thirty, and 100 percent of listings open 90+ days**, which the server labels `verdict: stale` and `"Mostly old listings"` with a score of **0**. **SEI** reads 58 open, all 90+ days. That is the ghost-job pattern stated as a measurement rather than an accusation.

`check_job_posting` on a live Greenhouse link returned `status: live`, `ghost_risk: low`, `source: Greenhouse`, `days_since_first_published: 0`, and three signals in plain sentences, including the employer's own URL and the company trend (1,137 new roles in 30 days). The tool reports a verdict, not a probability.

`search_jobs` with `query: "data engineer"` returned roles straight off the employer's board, each with `apply_url` pointing at the employer's own Greenhouse page rather than an aggregator redirect, `days_old: 0`, and the company verdict attached. `salary` was `null` on every row returned, so salary is not a field to build on.

The negative control matters as much as the positives: a made-up company returned `tracked: false` with a note instead of an error or an invented verdict, and the note names all eight applicant tracking systems the crawler covers today.

## What the allowances are

The vendor separates the free verdict from the paid volume, and the split is in the pricing page read on the same morning:

| Item | Guest, no account | Free account | Pro |
|---|---|---|---|
| Hiring verdict for any company | yes | yes | yes |
| Roles shown per company | first 8 | 25 | all |
| Ghost-job checks a day | 3 | 5 | unlimited |
| Hiring Index | top 10 | full | full |
| Weekly email for a followed company | no | yes | yes |
| Daily alerts for companies or searches | no | no | 50 |
| Hiring history | no | no | 90 days |
| Job search depth | capped | capped | 1,000 results per query |

Pro is **$9 a month or $72 a year**, paid by card, Apple Pay or Google Pay through Dodo Payments with local tax included at checkout, cancel in one click, and a **14-day full refund** on the first payment. The vendor's own reasoning for charging at all is in its FAQ: reading thousands of careers pages daily costs money, so the verdicts stay free and Pro pays for the volume.

One caveat belongs here rather than in a footnote. **The MCP endpoint answered six calls in a row with no account while the web Guest tier allows three ghost-job checks a day**, so whether the MCP shares that cap, a separate one, or none was not established by this pass. Treat the price table as the vendor's statement about the product and the six calls as proof that the endpoint works, not as proof of an unlimited allowance.

Two vendor surfaces also disagree on the size of the corpus: the homepage reads **"Updated today from 4,981 careers pages"** while the Pro tier promises "every open role at all **3,000+ companies**". Pages are not companies, so the two numbers can both be true, but the entry records both rather than picking one.

## Setup

Any MCP client that can reach a URL over Streamable HTTP, with no credential:

```
claude mcp add --transport http isithiring https://isithiring.com/mcp
```

The workspace clone answered a plain `initialize` over `curl` with no user agent, so a server-side agent can also call it directly. The registry pointer is `com.isithiring/isithiring` version `1.0.0`, remote `https://isithiring.com/mcp`.

## Where the data comes from, and what that bounds

The corpus is **employers' own applicant tracking systems**: Greenhouse, Lever, Ashby, SmartRecruiters, Workable, Recruitee, Personio and Workday. Three consequences follow, and each one is worth knowing before quoting a number upward:

- **A company that runs its own careers board and no ATS is invisible.** The tool says `tracked: false` rather than guessing, which is the right failure, but it means "not tracked" is not "not hiring".
- **Listing age is the ghost-job measure, not the proof.** A 90-day-old listing can be a hard role; 100 percent of listings at 90 days across 636 roles is a pattern. The server reports the share and the score, and the operator draws the conclusion.
- **Everything is refreshed daily, not live.** A role posted this afternoon may not appear until the next crawl.

For a business operator the uses are concrete: checking whether a prospect, a partner or a competitor is growing before a call, screening a job offer before an evening of applications, and sizing the hiring market in a city before opening a role.

## Frequently asked questions

### Does IsItHiring need an API key?

No. The four tools answered keylessly in this pass, which is unusual for a commercial product and makes it a reasonable default for an agent that needs a hiring signal.

### Is it a job board?

Partly. `search_jobs` returns live roles, but the value is the verdict attached to each one and the age distribution behind the company, not the volume of listings.

### Can it tell whether a specific posting is fake?

It reports whether the posting is live on the employer's own page, when it was first published, whether it has been reposted or duplicated, and the company's trend, then returns `ghost_risk` and signals. It does not claim to prove intent.

### What does Pro add?

Volume and history: every role at every tracked company, unlimited ghost-job checks, daily alerts, 90 days of hiring history and a 1,000-result search. Pro is $9 a month or $72 a year.

## See also

- [The external MCP server catalog](/hermes/mcp/servers/external/) for the wider research shelf
- [OpenSEO MCP](/hermes/mcp/servers/external/openseo-mcp/) for the other keyless-or-OAuth research entry from this pass
- [CorpusIQ connectors](/connectors) for the read-only sources CorpusIQ connects to business accounts
- [IsItHiring pricing](https://isithiring.com/pricing) for the plan table this entry summarises
