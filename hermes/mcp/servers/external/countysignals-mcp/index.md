---
title: "CountySignals - Contractor Licences as Sales Signals"
description: "Three keyless tools over US public records: contractor licences with insurance X-dates, pre-opening restaurant filings and county signal counts."
category: "Business Operations"
stars: "n/a (hosted; three tools keyless, the lead feed behind a Pro token)"
added: 2026-12-04
source: "https://countysignals.com/mcp probed keylessly on 2026-12-04 at 10:05 MST with initialize, tools/list and seven tool calls; registry com.countysignals/countysignals 1.0.0; https://countysignals.com/ai-info and /pricing read the same hour; chatmcp/mcpso filing #8859"
relevance: "★★"
tags: [mcp, discovery, sweep, midday, leads, public-records, construction, insurance, restaurants, us, keyless, remote-mcp]
last_updated: "2026-12-04"
---

# CountySignals

**Most lead tools tell you a business exists. This one tells you when something changed about it: a licence was issued, a general-liability policy is about to lapse, the insurance agency on file switched, or a restaurant filed to open. Each record points back to the government source it was read from.**

The public half of the server is keyless and covers **14 counties** across Washington, New York and Chicago. It is a narrow surface on purpose: three tools that answer "how busy is this county", "is this contractor licensed and when does their insurance lapse" and "how many places filed to open near this ZIP". The contact-level lead feed sits behind a Pro token and was not driven here.

```
Server type:   Remote, Streamable HTTP on Cloudflare Workers
Endpoint:      https://countysignals.com/mcp
Auth:          none for the 3 public tools; Bearer token for the 4 Pro tools
Registry:      com.countysignals/countysignals 1.0.0
Announced as:  countysignals 1.0.0, protocol 2025-06-18
Tools:         7 published, 3 keyless (tools/list answered 200)
Sources:       WA L&I, WA Liquor and Cannabis Board, NY State Liquor Authority, NYC and Chicago business licences
```

## The handshake, measured

A keyless `initialize` answers **200** as `{"name": "countysignals", "title": "CountySignals", "version": "1.0.0"}` on protocol **2025-06-18**. The instructions string separates the two halves in the server's own words: *Contacts and the full feed need a Pro plan token (https://countysignals.com/pricing).* The seven tools split cleanly - `get_county_pulse`, `lookup_contractor_license` and `search_preopening_counts` answer without a credential; `search_leads`, `get_lead`, `list_events` and `territory_stats` require the token.

## The three keyless tools

| Tool | Arguments | What comes back |
|---|---|---|
| `get_county_pulse` | one county slug from a closed list of 14 | last-7-day signal count by type, X-date buckets at 0-15, 16-30 and 31-60 days, renewals due, top trades and five sampled records with their trigger |
| `lookup_contractor_license` | a licence number or part of a business name | licence type, status, issue and expiry dates, the GL carrier, the agency on file, the policy's X-date and days remaining, and the L&I record URL |
| `search_preopening_counts` | hub (`wa`, `ny`, `chi`) and a city or 5-digit ZIP | how many restaurants and bars filed a liquor or food licence in the last 90 days, with up to 25 names, places, ZIPs, filing dates and the source agency |

## Driven, not described

**A county's week.** `get_county_pulse` on **wa/king** returned `weekTotal: 27`, split as **26 new licences**, **1 insurance-agency switch** and **1 carrier switch**, with `byPack` reading **27 contractors, 0 restaurants**. The X-date block is the useful part for anyone selling insurance or trade services: **345** policies on file, **71** expiring within 15 days, **71** within 16 to 30 days, **203** within 31 to 60 days, and **1,182** renewals due. Top trades read General **20**, siding and windows **2**, restaurant **2**, handyman **2**, landscaping **1**, HVAC **1**. The five samples carry their trigger and the incumbent agency where one is on file - *Green Cty Plumbing & Sewer LLC*, Seattle, *X-date in 5 days, incumbent agency INSURANCE SERVICES GROUP INC*; *Oddjob Construction*, Seattle, *X-date in 5 days, incumbent agency GRIFFITH INS GROUP INC*; *Atwork Maintenance LLC*, Federal Way, an *agency switch* to Farr & Associates LLC WA.

**A licence, by number and by name.** `lookup_contractor_license` on **101PEPC881MZ** returned **101 Pest Control LLC**, licence type **CONSTRUCTION CONTRACTOR**, carrier **Philadelphia Indemnity Ins Co**, agency **CALLIS & ASSOCIATES INC**, GL expiring **2027-01-07** - **34** days out - with the `secure.lni.wa.gov` record URL on the row. The same tool called with a *name* fills the fields the number search left empty: **Green City Landscaping INC**, Burien, King County, licence **GREENCL764RT**, `status: ACTIVE`, issued **2024-12-30**, expiring **2026-12-30**, carrier **Penn-Star Ins Co**, agency **AIC INSURE AMERICA LLC**, GL expiring **2026-12-19** at **15** days.

**Pre-opening filings.** `search_preopening_counts` with `hub: "wa", place: "Seattle"` returned **3** filings in 90 days: *Salty Blue Fish & Chips* (98103, **2026-11-23**), *Chopchop* (98104, same day) and *Endolyne Joe'S* (98136, **2026-11-19**, kind **Bar**), each sourced to the **WA Liquor and Cannabis Board**. The New York hub answers to a ZIP: `hub: "ny", place: "10001"` returned **1**, *Keepnet Inc.*, filed **2026-12-01**, source **NY State Liquor Authority**, kind *Other food*.

**The other end of the list.** `get_county_pulse` on **il/cook** returned `weekTotal: 1` with `byPack` **0 contractors, 1 restaurant**, `renewalsDue: 0` and every X-date bucket at zero - the county is carried for its restaurant filings rather than its contractor records, and the payload says so by arithmetic rather than by prose.

## What this adds next to the lead tools already in the catalog

Eleven lead-generation servers are catalogued here, and most of them sell contact discovery from a database. CountySignals sells **dated public-record events** on a narrow set of trades, with the government URL attached to each row, and it exposes the *insurance calendar* - when a contractor's general-liability policy lapses and which agency holds it - which is the trigger an insurer, an agency or a trade supplier actually works from.

## Limits recorded

- **The public feed started tracking the day it was driven.** `get_county_pulse` on King County reports `trackingSince: 2026-12-04T13:30:57Z`, three and a half hours before the call, and `monthTotal: null` because there are not yet 30 days of history. The week counts are therefore a few hours of records, not a week, and the payload is explicit about it.
- **Field population depends on the query form.** The licence-number lookup returned `status`, `issued` and `expires` as **null** while the name lookup on the same tool filled all three. The record exists either way; the date fields did not populate by number.
- **Errors are one line.** A two-character query and an out-of-list county both return `isError: true` with *Check the arguments: see the tool's inputSchema.* - correct, but it names neither the offending field nor the accepted values.
- **Contacts and the full feed are behind a Pro token**, and that path was not driven, so no lead-level claim is made here.
- **Coverage is 14 counties** in Washington (King, Pierce, Snohomish, Spokane, Clark), New York (Manhattan, Brooklyn, Queens, Bronx, Staten Island, Nassau, Suffolk, Westchester) and Cook County. Nothing outside those answers.
- **Read-only.** There is no write path; the server reports what the sources published.

## Connect it

```
claude mcp add --transport http countysignals https://countysignals.com/mcp
```

Or in a JSON client:

```json
{
  "mcpServers": {
    "countysignals": {
      "type": "http",
      "url": "https://countysignals.com/mcp"
    }
  }
}
```

## Which counties can I ask about?

Fourteen: **wa/king**, **wa/pierce**, **wa/snohomish**, **wa/spokane**, **wa/clark**, **ny/manhattan**, **ny/brooklyn**, **ny/queens**, **ny/bronx**, **ny/staten-island**, **ny/nassau**, **ny/suffolk**, **ny/westchester** and **il/cook**. The county slug is a closed enum, so an out-of-list value is refused rather than guessed.

**See also:** [Hiring Signals MCP - Employers' Own Careers Pages](/hermes/mcp/servers/external/hiring-signals-mcp/), [Hilead MCP - Hiring Signal Leads](/hermes/mcp/servers/external/hilead-mcp/)
