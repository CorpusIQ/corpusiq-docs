---
title: "Workers' Rights MCP - Employment Rulings and Records"
description: "Keyless MCP over 145,000+ U.S. employment court records: search rulings, employer track records, EEOC steps and rights by state."
category: "Legal"
stars: "n/a (hosted remote Streamable HTTP; keyless, no account, read-only)"
added: 2026-12-26
source: "mcpservers.org servers/19 refill (www-workers-rights-com-mcp, lastmod 2026-12-26T00:16:56Z); POST initialize, tools/list and seven tools/call requests on https://www.workers-rights.com/api/mcp read 2026-12-26 between 10:05Z and 10:25Z; official registry record com.workers-rights/employment-law 1.2.0 published 2026-12-17T16:28Z; vendor methodology https://www.workers-rights.com/methodology read the same hour"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, legal, employment, court-records, eeoc, rights, keyless]
last_updated: "2026-12-26"
---

# Workers' Rights MCP

**An employment question turns on what courts in similar situations decided, not on a generic rule. Workers' Rights searches about 10,400 published U.S. employment rulings from a 145,000+ court-record corpus, looks up one employer's federal court history, and walks a worker through the EEOC stages with the deadline in days.**

```
Server type:   Remote (Streamable HTTP, hosted)
Endpoint:      https://www.workers-rights.com/api/mcp
serverInfo:    com.workers-rights/employment-law 1.2.0, protocol 2025-06-18
Auth:          None (free, read-only, rate-limited)
Tools:         9
Registry:      com.workers-rights/employment-law 1.2.0
Vendor page:   https://www.workers-rights.com
Listed via:    mcpservers.org servers/19 refill (lastmod 2026-12-26T00:16:56Z)
```

## The handshake, measured

A keyless `POST initialize` answered **200** on protocol **2025-06-18** as **com.workers-rights/employment-law** **1.2.0**, `title: "Workers' Rights - Employment Law Corpus"`. A keyless `POST tools/list` answered **200** with **9** tools.

## The nine tools

| Tool | Required | What it answers |
|---|---|---|
| `search_rulings` | none | Published U.S. employment-law opinions by query, law, court, circuit, state, outcome and date |
| `find_similar_cases` | one criterion | How comparable published opinions were decided: plaintiff win rate and outcomes by stage |
| `get_employer_track_record` | `employer` | One employer's federal court record: distinct cases, published opinions with outcomes, recent dockets |
| `get_attorney_track_record` | `attorney` | One named attorney's federal docket history with caption, court, year and the side represented |
| `explain_my_rights` | one of `issue` or `protected_class` | The federal laws, and state laws when a state is given, that may protect a worker |
| `get_eeoc_process` | none (`stage` 1 to 9 optional) | The nine stages of an EEOC charge, with durations and filing deadlines |
| `get_evidence_preservation_checklist` | none (`group` optional) | What to write down and list before a firing so an attorney can ask for preservation |
| `find_employment_attorney` | one of state, city or lat/lng | Public-source employment-attorney listings near a U.S. place, nearest first |
| `get_corpus_stats` | none | Size and freshness of the corpus, monitored sources and the outcome distribution |

## What a call returns

- **`get_corpus_stats`** returned **145,000+** U.S. court records collected, **9,000+** attorneys, **172** monitored legal data sources, last updated **2026-12-25**, an employer graph of **8,323** employers with at least three distinct cases built over **264,000+** federal dockets (RECAP), and the stored outcome counts: plaintiff wins **3,004**, defendant wins **7,707**, settlements **534**, dismissed **1,488**, mixed **558**, remanded **1,429**.
- **`search_rulings` on `retaliation`** reported **1,123** matching rulings; the newest shown was **Strong v. Fort Myer Construction Corp.** (2026-11-02, summary judgment, defendant win, employer Fort Myer Construction Corp.).
- **`get_employer_track_record` on `Amazon`** returned **549** distinct federal cases, **10** trusted published employment opinions (1 plaintiff win, 1 defendant win, 3 settled, 1 dismissed, 2 mixed, 2 remanded), recent opinions with links and **518** federal docket records.
- **`explain_my_rights` with `issue: "retaliation"`, `state: "TX"`** named Title VII and the FLSA retaliation provision with their official links, noted that federal employees have 45 days to contact their EEO counselor, and pointed at the Fifth Circuit.
- **`find_similar_cases` with `claim_types: ["retaliation"]`** returned **1,853** comparable published opinions nationwide, **185** plaintiff wins across **1,601** decided outcomes, a **12%** win rate, with dismissals kept in the denominator.
- **`get_eeoc_process` at stage 1** returned the pre-filing stage: **180 days** in some states and **300** in others, federal employees 45 days under 29 CFR 1614.105.
- **`find_employment_attorney` with `state: "TX"`** returned two Austin listings from Google Places office data, one flagged "not confirmed at this office".

## Where the answers come from

The vendor's methodology page states the grounding: public court records from CourtListener and citation-bearing law tables, plus a corpus of published opinions selected for employment law. The catalog counts are exact and the labels carry their own caveats: older automated outcome labels name the side of the caption (the party that brought the case), not necessarily the worker or the employer, and the tool says so on every result. The service is legal information, not legal advice, with a notice on each answer.

## Why this earns its place

The catalog holds [Casus](/hermes/mcp/servers/external/casus-mcp/) for a French tax and legal corpus, [LawfulWeb](/hermes/mcp/servers/external/lawfulweb-mcp/), [HandbookHub](/hermes/mcp/servers/external/handbookhub-mcp/) for employee handbooks and [Safe Mind](/hermes/mcp/servers/external/safe-mind-mcp/) for a German employer's psychological risk assessment, but nothing on U.S. employment rulings: an employer's own federal court record, comparable-case win rates with the denominator stated, and the EEOC stage timeline are not available from any other entry in the tree. The employer track record is the piece a business operator cannot get from a general search.

## Recorded defects and caveats

- **Outcome labels are stored classifications, not holdings.** The tool states that older automated labels name the side of the case caption, not necessarily the worker or the employer, and that they are not source-checked; some rows carry no winner.
- **Claim and law labels are index metadata.** A statute mentioned in background or a citation is not necessarily a claim decided in that opinion; the payload says to verify the opinion before attributing a holding.
- **Later case history is not verified.** Appeals and changes in law after the opinion may not be reflected.
- **The corpus count is broader than the searchable set.** `get_corpus_stats` counts 145,000+ collected court records, while the published employment rulings browsed by search are about 10,400 per the registry description.
- **Attorney listings are Google Places office data.** One listing carried "not confirmed at this office" and the payload names the source and date.
- **Rate limits.** The vendor page states 60 requests a minute per address and 600 a minute globally.
- **Not legal advice.** Every response carries the notice.

## FAQ

### Do I need an API key or an account?

No. `initialize`, `tools/list` and seven `tools/call` requests answered keyless on 2026-12-26. The server is read-only and rate-limited for fairness.

### What exactly does the corpus hold?

`get_corpus_stats` reports 145,000+ collected U.S. court records, about 10,400 published employment rulings, 9,000+ attorneys in the directory, 172 monitored legal sources, 8,323 profiled employers and 264,000+ federal dockets, last updated 2026-12-25.

### Is a win rate a prediction for my case?

No. `find_similar_cases` states the figures are patterns across comparable published opinions (1,853 opinions, 185 plaintiff wins of 1,601 decided, 12%), that most matters settle privately and never produce an opinion, and that an attorney has to apply the facts.

### How does it get an employer's record?

`get_employer_track_record` combines published federal opinions that carry an outcome label with federal docket records from RECAP that may have no written opinion: for Amazon it returned 549 distinct federal cases, 10 trusted published employment opinions and 518 docket records.

## Related guides

- [Casus MCP - French Tax and Legal Corpus in Chat](/hermes/mcp/servers/external/casus-mcp/)
- [HandbookHub MCP - Employee Handbooks in Chat](/hermes/mcp/servers/external/handbookhub-mcp/)
- [Safe Mind MCP - Psychological Risk Assessment for German Employers](/hermes/mcp/servers/external/safe-mind-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
