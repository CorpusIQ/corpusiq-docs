---
title: "CountySignals - Contractor Licences as Sales Signals"
description: "Three keyless tools over US public records: contractor licences with insurance X-dates, pre-opening restaurant filings and county signal counts."
category: "Business Operations"
stars: "n/a (hosted; three tools keyless, the lead feed behind a Pro token)"
added: 2026-12-04
source: "https://countysignals.com/mcp probed keylessly on 2026-12-04 at 10:05 MST with initialize, tools/list and seven tool calls; registry com.countysignals/countysignals 1.0.0; https://countysignals.com/ai-info and /pricing read the same hour; chatmcp/mcpso filing #8859; coverage re-probed keylessly on 2026-12-20 (initialize serverInfo 1.1.0, tools/list 63-value county enum, get_county_pulse on or/multnomah and tx/harris, lookup_contractor_license state=or, search_preopening_counts hub=tx) after the maker's GitHub issue #924"
relevance: "★★"
tags: [mcp, discovery, sweep, midday, leads, public-records, construction, insurance, restaurants, us, keyless, remote-mcp]
last_updated: "2026-12-20"
---

# CountySignals

**Most lead tools tell you a business exists. This one tells you when something changed about it: a licence was issued, a general-liability policy is about to lapse, the insurance agency on file switched, or a restaurant filed to open. Each record points back to the government source it was read from.**

The public half of the server is keyless and covers **63 counties** across Washington, Oregon, Texas, New York and Chicago. It is a narrow surface on purpose: three tools that answer "how busy is this county", "is this contractor licensed and when does their insurance lapse" and "how many places filed to open near this ZIP". The contact-level lead feed sits behind a Pro token and was not driven here.

```
Server type:   Remote, Streamable HTTP on Cloudflare Workers
Endpoint:      https://countysignals.com/mcp
Auth:          none for the 3 public tools; Bearer token for the 4 Pro tools
Registry:      com.countysignals/countysignals 1.0.0
Announced as:  countysignals 1.1.0, protocol 2025-06-18
Tools:         7 published, 3 keyless (tools/list answered 200)
Sources:       WA L&I, WA Liquor and Cannabis Board, OR Construction Contractors Board, Texas Alcoholic Beverage Commission, NY State Liquor Authority, NYC and Chicago business licences
```

## The handshake, measured

A keyless `initialize` on 2026-12-20 answers **200** as `{"name": "countysignals", "title": "CountySignals", "version": "1.1.0"}` on protocol **2025-06-18**; on 2026-12-04 the same call answered version **1.0.0**. The instructions string separates the two halves in the server's own words: *CountySignals public tools (no token): get_county_pulse for a launch county's weekly counts, lookup_contractor_license for a Washington or Oregon contractor's license and GL X-date, search_preopening_counts for restaurants that filed to open near a city or ZIP. Contacts and the full feed need a Pro plan token (https://countysignals.com/pricing).* The seven tools split cleanly - `get_county_pulse`, `lookup_contractor_license` and `search_preopening_counts` answer without a credential; `search_leads`, `get_lead`, `list_events` and `territory_stats` require the token.

## The three keyless tools

| Tool | Arguments | What comes back |
|---|---|---|
| `get_county_pulse` | one county slug from a closed list of 63 | last-7-day signal count by type, X-date buckets at 0-15, 16-30 and 31-60 days, renewals due, top trades and five sampled records with their trigger |
| `lookup_contractor_license` | a licence number or part of a business name, plus `state` (`wa` or `or`) | licence type, status, issue and expiry dates, the GL carrier, the agency on file, the policy's X-date and days remaining, and the record URL - Washington L&I with the agency, Oregon Construction Contractors Board with the carrier only |
| `search_preopening_counts` | hub (`wa`, `tx`, `ny`, `chi`) and a city or 5-digit ZIP | how many restaurants and bars filed a liquor or food licence in the last 90 days, with up to 25 names, places, ZIPs, filing dates and the source agency |

## Driven, not described (4 December 2026)

**A county's week.** `get_county_pulse` on **wa/king** returned `weekTotal: 27`, split as **26 new licences**, **1 insurance-agency switch** and **1 carrier switch**, with `byPack` reading **27 contractors, 0 restaurants**. The X-date block is the useful part for anyone selling insurance or trade services: **345** policies on file, **71** expiring within 15 days, **71** within 16 to 30 days, **203** within 31 to 60 days, and **1,182** renewals due. Top trades read General **20**, siding and windows **2**, restaurant **2**, handyman **2**, landscaping **1**, HVAC **1**. The five samples carry their trigger and the incumbent agency where one is on file - *Green Cty Plumbing & Sewer LLC*, Seattle, *X-date in 5 days, incumbent agency INSURANCE SERVICES GROUP INC*; *Oddjob Construction*, Seattle, *X-date in 5 days, incumbent agency GRIFFITH INS GROUP INC*; *Atwork Maintenance LLC*, Federal Way, an *agency switch* to Farr & Associates LLC WA.

**A licence, by number and by name.** `lookup_contractor_license` on **101PEPC881MZ** returned **101 Pest Control LLC**, licence type **CONSTRUCTION CONTRACTOR**, carrier **Philadelphia Indemnity Ins Co**, agency **CALLIS & ASSOCIATES INC**, GL expiring **2027-01-07** - **34** days out - with the `secure.lni.wa.gov` record URL on the row. The same tool called with a *name* fills the fields the number search left empty: **Green City Landscaping INC**, Burien, King County, licence **GREENCL764RT**, `status: ACTIVE`, issued **2024-12-30**, expiring **2026-12-30**, carrier **Penn-Star Ins Co**, agency **AIC INSURE AMERICA LLC**, GL expiring **2026-12-19** at **15** days.

**Pre-opening filings.** `search_preopening_counts` with `hub: "wa", place: "Seattle"` returned **3** filings in 90 days: *Salty Blue Fish & Chips* (98103, **2026-11-23**), *Chopchop* (98104, same day) and *Endolyne Joe'S* (98136, **2026-11-19**, kind **Bar**), each sourced to the **WA Liquor and Cannabis Board**. The New York hub answers to a ZIP: `hub: "ny", place: "10001"` returned **1**, *Keepnet Inc.*, filed **2026-12-01**, source **NY State Liquor Authority**, kind *Other food*.

**The other end of the list.** `get_county_pulse` on **il/cook** returned `weekTotal: 1` with `byPack` **0 contractors, 1 restaurant**, `renewalsDue: 0` and every X-date bucket at zero - the county is carried for its restaurant filings rather than its contractor records, and the payload says so by arithmetic rather than by prose.

## Re-driven after the coverage expansion (20 December 2026)

The maker reported the expansion in GitHub issue #924 the same day; every figure below comes from a fresh keyless call, not from the report.

**A pulse in a newly covered state.** `get_county_pulse` on **or/multnomah** returned `weekTotal: 18` - **9 GL carrier switches** and **9 new licences** - with `byPack` **18 contractors, 0 restaurants**, `trackingSince: 2026-12-07T11:33:50Z`, **703** policies on file across the X-date buckets (**119** within 15 days, **167** at 16 to 30, **417** at 31 to 60), **384** renewals due, top trades General **19**, Painting **10** and Specialty **7**. The five samples led with *Aqua Line Plumbing INC*, Troutdale, *X-date in 15 days*, and *Bridgetown Drywall LLC*, Beaverton, *X-date in 14 days*.

**A Texas county reports its restaurant pack.** `get_county_pulse` on **tx/harris** returned `weekTotal: 17` - **10 license status changes**, **8 pre-opening filings** and **5 new licences** - with `byPack` **0 contractors, 17 restaurants**, top trades Restaurant **42** and Bar **18**, and every X-date bucket at zero. `search_preopening_counts` with `hub: "tx", place: "Houston"` returned **37** filings in 90 days; the newest, *Prime Time Dining* (ZIP **77063**, filed **2026-12-18**, kind **Bar**), is sourced to the **Texas Alcoholic Beverage Commission**.

**An Oregon licence.** `lookup_contractor_license` with `query: "plumbing", state: "or"` returned **Dialed Plumbing LLC**, Happy Valley, Clackamas County, licence **264820**, type **Residential Specialty Contractor**, `status: Active`, issued **2026-12-16**, expiring **2028-12-16**, carrier **Property & Casualty Ins CO of Hartford**, `agency: null`, GL expiring **2027-07-01** at **193** days, with the `data.oregon.gov` record URL. The null agency field is the Oregon half's stated limit: CCB records carry the carrier only.

## What this adds next to the lead tools already in the catalog

Eleven lead-generation servers are catalogued here, and most of them sell contact discovery from a database. CountySignals sells **dated public-record events** on a narrow set of trades, with the government URL attached to each row, and it exposes the *insurance calendar* - when a contractor's general-liability policy lapses and which agency holds it - which is the trigger an insurer, an agency or a trade supplier actually works from.

## Limits recorded

- **The public feed started tracking the day it was driven.** `get_county_pulse` on King County reports `trackingSince: 2026-12-04T13:30:57Z`, three and a half hours before the call, and `monthTotal: null` because there are not yet 30 days of history. The week counts are therefore a few hours of records, not a week, and the payload is explicit about it.
- **Field population depends on the query form.** The licence-number lookup returned `status`, `issued` and `expires` as **null** while the name lookup on the same tool filled all three. The record exists either way; the date fields did not populate by number.
- **Errors are one line.** A two-character query and an out-of-list county both return `isError: true` with *Check the arguments: see the tool's inputSchema.* - correct, but it names neither the offending field nor the accepted values.
- **Contacts and the full feed are behind a Pro token**, and that path was not driven, so no lead-level claim is made here.
- **Coverage is 63 counties** - Washington (25): King, Pierce, Snohomish, Spokane, Clark, Whatcom, Thurston, Kitsap, Benton, Skagit, Yakima, Chelan, Clallam, Island, Franklin, Cowlitz, Lewis, Walla Walla, Grant, Kittitas, Mason, San Juan, Grays Harbor, Jefferson, Stevens; Oregon (17): Multnomah, Clackamas, Washington, Marion, Deschutes, Lane, Jackson, Linn, Yamhill, Douglas, Josephine, Lincoln, Coos, Polk, Klamath, Benton, Clatsop; Texas (12): Harris, Dallas, Travis, Bexar, Tarrant, Montgomery, Williamson, Collin, Fort Bend, Hidalgo, El Paso, Denton; New York metro (8): Manhattan, Brooklyn, Queens, Bronx, Staten Island, Nassau, Suffolk, Westchester; and Chicago (Cook County). Nothing outside those answers.
- **Oregon licence rows carry the carrier, not the agency.** `lookup_contractor_license` with `state: "or"` reads Oregon Construction Contractors Board records: the GL carrier and expiry populate and the agency field is null. Washington L&I rows are the ones that carry the insurance agency on file.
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

Sixty-three, in five states and one city:

- **Washington (25):** **wa/king**, **wa/pierce**, **wa/snohomish**, **wa/spokane**, **wa/clark**, **wa/whatcom**, **wa/thurston**, **wa/kitsap**, **wa/benton**, **wa/skagit**, **wa/yakima**, **wa/chelan**, **wa/clallam**, **wa/island**, **wa/franklin**, **wa/cowlitz**, **wa/lewis**, **wa/walla-walla**, **wa/grant**, **wa/kittitas**, **wa/mason**, **wa/san-juan**, **wa/grays-harbor**, **wa/jefferson** and **wa/stevens**.
- **Oregon (17):** **or/multnomah**, **or/clackamas**, **or/washington**, **or/marion**, **or/deschutes**, **or/lane**, **or/jackson**, **or/linn**, **or/yamhill**, **or/douglas**, **or/josephine**, **or/lincoln**, **or/coos**, **or/polk**, **or/klamath**, **or/benton** and **or/clatsop**.
- **Texas (12):** **tx/harris**, **tx/dallas**, **tx/travis**, **tx/bexar**, **tx/tarrant**, **tx/montgomery**, **tx/williamson**, **tx/collin**, **tx/fort-bend**, **tx/hidalgo**, **tx/el-paso** and **tx/denton**.
- **New York metro (8):** **ny/manhattan**, **ny/brooklyn**, **ny/queens**, **ny/bronx**, **ny/staten-island**, **ny/nassau**, **ny/suffolk** and **ny/westchester**.
- **Chicago (1):** **il/cook**.

The county slug is a closed enum, so an out-of-list value is refused rather than guessed. The list was re-read from the live `get_county_pulse` inputSchema on **2026-12-20** (63 values; it held 14 on 2026-12-04).

## Which states does lookup_contractor_license cover?

Two. `state: "wa"` (the default) searches Washington L&I records and returns the insurance agency on file alongside the carrier, the policy X-date and the `secure.lni.wa.gov` record URL. `state: "or"` searches Oregon Construction Contractors Board records: licence status and dates, the GL carrier, the X-date and the `data.oregon.gov` record URL, with the agency field always null.

**See also:** [Hiring Signals MCP - Employers' Own Careers Pages](/hermes/mcp/servers/external/hiring-signals-mcp/), [Hilead MCP - Hiring Signal Leads](/hermes/mcp/servers/external/hilead-mcp/)
