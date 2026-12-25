---
title: "US Crypto Law MCP - Bills, State Rules, Agency Actions"
description: "Keyless MCP over US crypto legislation: where 100 bills stand, state bitcoin ATM and reserve rules, and agency actions with source dates."
category: "Compliance"
stars: "n/a (hosted remote Streamable HTTP; keyless, no account, read-only)"
added: 2026-12-25
source: "chatmcp/mcpso issue #10667 (2026-12-25T04:40:08Z); POST initialize, tools/list and seven tools/call requests on https://bitcoinnews.us/mcp read 2026-12-25 between 10:03Z and 10:05Z; the tracker page https://bitcoinnews.us/tools/us-crypto-law-tracker and the setup page https://bitcoinnews.us/mcp read the same hour; the repository github.com/marginsystems/us-crypto-law-mcp answered 200; official registry io.github.marginsystems/us-crypto-law 1.0.0"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, night, crypto, law, legislation, congress, sec, cftc, stablecoins, bitcoin-atm, keyless]
last_updated: "2026-12-25"
---

# US Crypto Law MCP

**A bill's status changes without a headline: a cloture vote fails 49 to 50, a committee holds a bill for a year, a state files three bills for next session. US Crypto Law answers "is it law yet" from the official document and gives the date an answer is from.**

```
Server type:   Remote (Streamable HTTP, hosted)
Endpoint:      https://bitcoinnews.us/mcp
serverInfo:    us-crypto-law 1.0.0, protocol 2025-06-18
Auth:          None (60 calls a minute per network address, no key)
Tools:         4
Registry:      io.github.marginsystems/us-crypto-law 1.0.0
Repository:    https://github.com/marginsystems/us-crypto-law-mcp (MIT)
Tracker page:  https://bitcoinnews.us/tools/us-crypto-law-tracker
Listed via:    chatmcp/mcpso issue #10667 (2026-12-25T04:40:08Z)
```

## The handshake, measured

A keyless `POST initialize` answered **200** on protocol **2025-06-18** as **us-crypto-law** **1.0.0**, `title: "US Crypto Law by Bitcoin News US"`, `websiteUrl: https://bitcoinnews.us/tools/us-crypto-law-tracker`. A keyless `POST tools/list` answered **200** with **4** tools.

The `instructions` string tells the model how to answer: give the date an answer is from; a state marked `not_checked_yet` has not been read, so do not say it has no law; nothing here predicts what will happen, and it is not legal advice.

## The four tools

| Tool | Required | What it answers |
|---|---|---|
| `get_bill_status` | `bill` (number or name) | Whether a US crypto bill passed: furthest stage, any failed vote with its count, last official action, what has to happen next |
| `search_crypto_bills` | none | The crypto bills of the 119th Congress by words, topic, chamber, stage, congress or date, with the furthest stage each reached |
| `state_crypto_law` | `topic` (`bitcoin_atm` or `reserve`) | What each state's law says about bitcoin ATMs or a state bitcoin reserve, with the day the text was read |
| `agency_actions` | none | Rules, proposals, withdrawals, orders, notices and press releases from ten agencies, with effective dates and comment deadlines |

`search_crypto_bills` accepts a `topic` enum of eleven values: `stablecoins`, `market_structure`, `reserve`, `cbdc`, `tax`, `bitcoin_atm`, `crime_and_scams`, `officials_and_ethics`, `consumers_and_custody`, `mining`, `blockchain_technology`. `agency_actions` accepts `agency` as one of `sec`, `cftc`, `fincen`, `occ`, `fdic`, `federal_reserve`, `ncua`, `irs`, `treasury`, `white_house` and `kind` as one of `final_rule`, `proposed_rule`, `withdrawn`, `order`, `guidance_or_notice`, `press_release`.

## What a call returns

Five result calls were driven keyless on 2026-12-25, every one **HTTP 200** with both a short text answer and a structured `data` object; two error paths are recorded under defects.

- **`search_crypto_bills` with `limit: 5`** answered "There are **100** crypto bills on the list of the 119th Congress." The newest action is **H.R. 1919, Anti-CBDC Surveillance State Act**: passed the House **219 to 210** on July 17, 2025, now with the Senate Banking Committee since December 18, 2026. The payload also links the bill to the CBDC ban that did become law: **H.R. 6644, section 1101, Public Law 119-101**, in force until December 31, 2030, with the note that "its wording is not the same as this bill's".
- **`get_bill_status` with `bill: "CLARITY"`** returned two matches and said so: no bill is called exactly CLARITY. **H.R. 3633, Digital Asset Market Clarity Act** passed the House **294 to 134** on July 17, 2025, has been on the Senate calendar since June 1, 2026, and on September 15, 2026 lost a cloture vote **49 to 50** (needed 60), carried as a `setback` object with the yes and no counts; the second match is **H.R. 9175, Tax Clarity for Mining and Staking Act**.
- **`state_crypto_law` with `topic: "bitcoin_atm"`, `state: "TX"`** answered Texas: three bills filed for the 2027 session would ban crypto ATMs (H.B. 271, S.B. 181, H.B. 1082), two more would require warnings (H.B. 1276, S.B. 525); the source list carries the capitol.texas.gov link and `retrievedAt: 2026-12-23T12:00:00Z`, and the payload states **25 states checked, 26 not checked yet**.
- **`state_crypto_law` with `topic: "reserve"`** returned all **51** jurisdictions (states and DC): **3 in force, 1 bill pending, 13 bill did not pass, 4 official search done nothing found, 1 banned (Connecticut)**; **21 of 51** checked against official sources, **30 not checked yet**.
- **`agency_actions` with `agency: "sec"`, `limit: 3`** answered **9** crypto documents fit. The newest is a **proposed rule of December 17, 2026**: "Broker-Dealer Financial Responsibility Rules as Applied to Tokenized Securities and Non-Security Crypto Assets", Federal Register document **2026-25711**, comments open until **February 16, 2027**.

## Where the answers come from

The tracker page states the sources: bill status files the US Government Publishing Office releases for every bill, checked for changes **every hour**; the Federal Register and press releases from six agencies; state rules read **by hand from the official text**, each result carrying the day it was read. A bill is on the list when crypto is its main subject or a section of its own is about it. The 119th Congress ends at **noon Eastern on January 3, 2027**; a bill that is not law by then ends and must be introduced again under a new number, and its last status stays on the page marked as ended.

## Why this earns its place

The catalog holds SEC filing readers and legal corpora, but nothing that answers **where a crypto bill stands right now** with the vote count and the next step. Three things separate it:

- **The source is named on every result.** Every bill links to congress.gov and carries a `checked_by_hand` flag; state results carry the official text URL and the read date; agency results link to the Federal Register or the agency release.
- **It says what it has not read.** States that were not checked come back as `not_checked_yet` with the note that this does not mean there is no law, and the count (26 of 51 for bitcoin ATMs, 30 of 51 for reserves) is on the payload.
- **Free with no key.** The tracker page states both the MCP server and the plain API are free and need no key.

## Recorded defects and caveats

- **`agency_actions` rejects uppercase agency names.** Passing `agency: "SEC"` returns `isError: true` with "agency: Invalid option: expected one of \"sec\"|\"cftc\"|...". A model that copies the agency label as printed will hit this; the refusal does list the ten valid values.
- **Name lookups fall back to a word search.** `get_bill_status` with a name that is not exact returns every bill whose name shares the words, with a `note` explaining it. Reading only the first result can mix up two bills that share a name.
- **A pure bill status endpoint.** `get_bill_status` does not return the news around a bill; the answer is the status file plus the last action. For agency activity the caller has to ask `agency_actions`.
- **State scope is narrow.** Only bitcoin ATM rules and state bitcoin reserves are covered; other state crypto law is out of scope. Court rulings and bills before the 119th Congress are also declared out of scope.
- **As-of dates differ by surface.** State results carried `asOf: 2026-12-23T12:00:00Z` on December 25; bill results carried "as of December 25, 2026". Read the date per answer rather than assuming one clock.
- **Not legal advice.** The vendor says so on the page and in the instructions string.

## FAQ

### Do I need an API key or an account?

No. `initialize`, `tools/list` and all five `tools/call` requests answered keyless on 2026-12-25. The filing states 60 calls a minute per network address.

### Which bills does it know about?

The 100 crypto bills and resolutions of the 119th Congress on the tracker's list, plus crypto sections inside larger bills (the defense bill H.R. 11244 carries section 1088 on a blockchain inventory pilot). Bills before the 119th Congress are out of scope.

### What does "not checked yet" mean?

A state the maintainers have not read against the official text. The payload lists those states separately and says not checked does not mean no law.

### Does it say whether a bill will pass?

No. The page states it reports how far a bill got and what has to happen next, never whether it will happen.

### Is there a plain API too?

Yes. The tracker page states the MCP server and a plain API are both free and need no key; the setup page is https://bitcoinnews.us/mcp.

## Related guides

- [SEC EDGAR MCP](/hermes/mcp/servers/external/sec-edgar-mcp/)
- [LawfulWeb MCP](/hermes/mcp/servers/external/lawfulweb-mcp/)
- [Legalize MCP](/hermes/mcp/servers/external/legalize-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
