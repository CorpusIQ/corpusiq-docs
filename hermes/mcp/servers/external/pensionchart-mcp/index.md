---
title: "PensionChart MCP - 47 Countries of Public Pension Rules"
description: "Keyless MCP over a 47-country public pension directory: retirement ages, totalization treaties and official portals, each with a verified date."
category: "Reference / HR & Benefits"
stars: "n/a (public open data, CC BY 4.0, no account)"
added: 2027-01-01
source: "mcpservers.org sitemap servers/21 arrival slug pensionchart-com-ai-assistants stamped 2027-01-01T00:23:27.776Z, read 2027-01-01 10:00Z; mcpservers.org detail page read 2027-01-01; POST https://pensionchart.com/mcp initialize 200, tools/list 3 tools, tools/call driven 6 times the same hour; pensionchart.com/ai-assistants read the same hour"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, pension, retirement, reference, government-data, cross-border, keyless, remote]
last_updated: "2027-01-01"
---

# PensionChart MCP

**Retirement rules change at every border, and the free summaries online rarely say who checked them or when. This server serves a 47-country public pension directory over MCP with no key and no account: retirement ages, qualifying periods, totalization partners, official portals and the steps to pull your own pension record from abroad, with the date a person last verified each record carried on every answer.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://pensionchart.com/mcp
Auth:          none (no key, no sign-up, no personal data)
Tools:         3 (list_countries, get_country, search_countries)
serverInfo:    pensionchart 1.0.0, protocol 2025-06-18
Data:          PensionChart pension directory, CC BY 4.0 (pensionchart.com/pension-directory.json)
Vendor:        PensionChart (pensionchart.com)
```

## The handshake, measured

`POST https://pensionchart.com/mcp` with a JSON-RPC `initialize` and no credential answered **HTTP 200** as `pensionchart` **1.0.0** on protocol **2025-06-18**, capabilities `tools` with `listChanged: false`. No session id was issued and no header was needed for `tools/list`, which returned **3** tools, all with `readOnlyHint: true`: `list_countries`, `get_country`, `search_countries`.

The server's own `instructions` string sets the rule the answers follow: "Public pension directory data for 47 countries... Every record carries the date a person last verified it - quote that date alongside the fact. This server exposes no personal data and no user accounts."

## The three tools and what came back

**`list_countries`** answered with **47** country records: country name, two-letter `country_code`, `retirement_age_full`, `depth_pattern`, `last_verified` and `verification_status`. **46** read `Current` and **1** read `Review due`: Canada, `last_verified` **2026-07-03**. Every other country carried a December 2026 date (Australia, Austria and Belgium **2026-12-03**; China **2026-12-04**). The `depth_pattern` field was present but `null` on all 47 records in this read.

**`get_country`** returns the full record. France (`FR`) read `retirement_age_early` **58**, `retirement_age_full` **64**, `retirement_age_max` **67**, `has_totalization_treaties: true` with **52** totalization partners, and six official portals including `lassuranceretraite.fr` (CNAV), `agirc-arrco.fr`, `info-retraite.fr` (the unified multi-scheme portal) and `cleiss.fr`. `min_qualifying_period` read: a partial pension from one validated quarter at the legal minimum age, 15 years (60 quarters) to draw before 67 without waiting, full rate at 172 quarters. The record carries **35** top-level fields (system type, pillar structure, contribution rates, tax, indexation, portability, claiming, schemes, cross-border notes), a `retrieval_guide` with `cost`, `steps`, `failures`, `portalUrl`, `beforeYouStart`, `couldNotVerify` and the local document name, plus `statement_guide_url`, `pensionchart_country_page`, `last_verified` **2026-12-04** and the CC BY 4.0 citation.

The United States (`US`) read `retirement_age_early` **62**, `retirement_age_full` **67**, `retirement_age_max` **70**, **31** totalization partners and official portals on `ssa.gov` including the my Social Security account and the international programs page, `last_verified` **2026-12-04**.

**`search_countries`** filters on publicly available attributes only: `max_retirement_age`, `min_retirement_age`, `has_totalization_treaties` and `depth_pattern`. A query with `has_totalization_treaties: true` and `max_retirement_age: 65` matched **27** countries; because more than three matched, each was returned summarised (code, full retirement age, treaty flag, verified date, country page) with a note telling the assistant to narrow the query or call `get_country`. A query that matched nothing returned `count: 0`, an empty list and the citation.

## The verification dates and the limits it states

The `verification_note` in every record defines its own thresholds: `last_verified` is the date a person checked the entry against the named official source; `Current` is under **180** days, `Review due` **180+**, `Outdated` **365+**; an absent date means the entry has not yet been human-verified. The record's own `couldNotVerify` block names what the reviewer could not confirm. For France that included which FranceConnect identity providers work reliably for someone with no French address and no active French tax or health account, and that the direct account-creation flow on `info-retraite.fr` without FranceConnect was not walked through on the live portal.

An unknown code (`ZZ`) returned a plain result body `{"error": "No country with code ZZ."}` rather than a JSON-RPC error, followed by one promotional line pointing to `pensionchart.com/start`. The assistant should read the `error` key, not `isError`.

## The shelf reading

No guide in this catalog covered public pension rules before this one. The nearest neighbours are tax and payroll references: [Acquill Canadian Tax MCP](/hermes/mcp/servers/external/acquill-canadian-tax-mcp) (CRA guidance and dated rates), [Open5500 MCP](/hermes/mcp/servers/external/open5500-mcp) (US Department of Labor Form 5500 filings for employer plans, **19,802** plans) and [Korea 2027 Support Data MCP](/hermes/mcp/servers/external/korea-2027-support-data-mcp) (Korean government support notices).

PensionChart is different in kind: it is a cross-border state-pension reference with a human verification date and a source per answer, not a filing reader and not a calculator. The `depth_pattern` field is published but null in all 47 records as of this read; the directory is open data under CC BY 4.0 at `pensionchart.com/pension-directory.json`, and the vendor says the connector holds no account data about a person.

## Limitations

- **Reference data, not advice.** The vendor states the answers are information and not advice, and that a snapshot is as of the date on the record.
- **47 countries.** Coverage is the directory's 47 countries; other countries return the plain `{"error": ...}` body.
- **`depth_pattern` populated for none.** All 47 records returned `null` for that field, so a `search_countries` filter on it currently matches nothing.
- **No account, no personal data.** The server cannot read a person's own pension record; the `retrieval_guide` explains how to request one from the national portal.
- **Some entries carry a `couldNotVerify` block.** Read it before repeating a step as confirmed.
- **Dates are the dataset's own.** Quote `last_verified` alongside any figure, as the server's instructions ask.

## FAQ

### Is PensionChart MCP free and keyless?

Yes. `initialize` and all three tools answered **HTTP 200** with no credential, no session id and no header. The directory is public open data under CC BY 4.0.

### Which countries does the pension directory cover?

**47** countries, listed by `list_countries` with their full retirement age, `last_verified` date and verification status. In the 2027-01-01 read, 46 were `Current` and 1 (`CA`, 2026-07-03) was `Review due`.

### What data does one country record carry?

`get_country` returned **35** top-level fields for France and the United States: early, full and maximum retirement ages, how the system is structured, contribution rates, tax treatment, indexation, portability, claiming rules, schemes, cross-border notes, totalization partners, official portals, a retrieval guide for the person's own statement, the last-verified date and a citation.

### How does the server tell me how fresh a fact is?

Every country record carries `last_verified` and `verification_status`, and the `verification_note` states the thresholds: Current under 180 days, Review due at 180+ days, Outdated at 365+ days.

### Can the server help me get my own pension statement from abroad?

It explains where to get it. The `retrieval_guide` in each record lists the portal, the steps, the cost, common failures and documents to have ready, with `lastCheckedOn` and `couldNotVerify`. The server itself holds no personal data and cannot sign in for you.

### What happens if I ask for a country it does not cover?

It answers `{"error": "No country with code ZZ."}` as a normal tool result. Read the `error` key.

## Related guides

- [Acquill Canadian Tax MCP - CRA Guidance and Dated Rates](/hermes/mcp/servers/external/acquill-canadian-tax-mcp)
- [Open5500 MCP - US Employer Benefit Plan Filings](/hermes/mcp/servers/external/open5500-mcp)
- [Korea 2027 Support Data MCP - Grants and Youth Policies](/hermes/mcp/servers/external/korea-2027-support-data-mcp)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
