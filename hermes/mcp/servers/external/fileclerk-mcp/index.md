---
title: "FileClerk MCP - UK Company Deadlines and Filed Figures"
description: "Nine keyless tools read the Companies House register: filing deadlines, ten years of filed figures and late-filing penalties."
category: "Business Operations"
stars: "n/a (hosted; keyless reads, free account for the rest)"
added: 2026-12-02
source: "The mcp.so feed card at 2026-12-02T14:14Z; keyless initialize and tools/list on https://fileclerk.co.uk/mcp; nine tools/call responses against TESCO PLC 00445790 and ISOROBOT LIMITED 13106211; the official MCP registry records uk.co.fileclerk/filing-tools 0.1.0 through 0.5.14; and the vendor pages https://fileclerk.co.uk/company/tesco-00445790, /deadlines/company/00445790 and /docs/deadlines/penalties"
relevance: "★★"
tags: [mcp, discovery, sweep, evening, uk, companies-house, filing-deadlines, compliance, accounting, open-data, keyless]
last_updated: "2026-12-02"
---

# FileClerk MCP

**Most company-data servers answer "who is this company". FileClerk answers "what is due, what was filed, and how sure are we" - and it labels the certainty of every date. Each obligation carries a `basis` of `register`, `estimate` or `inferred`, the rule page behind it, and the Companies House filing it rests on.**

That distinction is the reason this one is worth an entry next to [UK Companies House MCP](/hermes/mcp/servers/external/uk-companies-house-mcp/), which sells one-time packs for counterparty checks. FileClerk does not sell a pack. It reads the free register, computes the deadline calendar, and tells you which of its own answers are computed rather than recorded.

```
Server type:   remote Streamable HTTP, 10 tools, keyless reads
Endpoint:      https://fileclerk.co.uk/mcp
Auth:          none for the register reads; free account for the tools at /mcp/account
Server:        uk.co.fileclerk/filing-tools, build 202612021502, protocol 2025-06-18
Registry:      uk.co.fileclerk/filing-tools, 63 records 0.1.0 (2026-11-24) to 0.5.14 (2026-12-01T20:13:57Z, isLatest)
Repository:    github.com/fileclerk-uk/fileclerk-plugin (from registry 0.2.12)
Source:        the Companies House register, with gov.uk and legislation.gov.uk rule pages per obligation
Rate:          60 lookups and 600 name searches an hour per caller, 1,000 lookups with a free account
```

## What answered without a credential

A keyless `initialize` returned **200** naming the server `uk.co.fileclerk/filing-tools` at build **202612021502** on protocol **2025-06-18**, with logging, tools and completions capabilities. The build number is a date stamp, not a semver, so it does not match the registry's `0.5.14` - recorded rather than reconciled.

A keyless `tools/list` returned **10 tools**, and the split is the product:

| Tool | What it answers |
|---|---|
| `search_companies` | Up to 20 name matches with company number, status, locality, incorporation date and a `match` of exact, prefix or partial |
| `get_company_deadlines` | The deadline calendar for one company, led by a `verdict` of `act_now`, `coming_up` or `all_clear`, with a basis and rule URL on every obligation |
| `get_company_finances` | Filed figures from up to 10 annual accounts as tagged in the iXBRL: net assets, cash, working capital, employees, balance sheet lines, turnover and profit where the company files them |
| `find_companies` | The register by filter rather than name: SIC code, company type, status, registered-office words, incorporation dates, 50 a page |
| `search_officers`, `get_officer` | Officer search by name, then every appointment of one officer id |
| `get_related_companies` | Similar companies and companies whose PSC register names this one |
| `run_company_tools` | Four checks on one company at once: the software-filing route for 2028, strike-off eligibility, company size from the two newest accounts, and the late-filing penalty if filed today |
| `search_help` | The filing guides, each hit carrying `checked_on` and its sources |
| `join_waitlist` | The one write-intent tool: adds an address to the Console beta waitlist |

## The calls, driven

Nine reads were driven against two companies chosen to sit at opposite ends of the register: **TESCO PLC (00445790)**, a plc on a February year end that files group accounts, and **ISOROBOT LIMITED (13106211)**, a Leeds micro-entity incorporated in 2020.

**`get_company_deadlines` on Tesco** returned `verdict.state: all_clear` with `nearest` a Company Tax Return (CT600) due **2027-02-28**, **87 days** out, carried at `basis: estimate` and explained in its own `estimate` field: the accounts period runs 27 February 2025 to 28 February 2026, a few days over 12 months, and the tool states that it assumes a mean accounting date agreed with HMRC, because without that agreement the extra days are a second period. The obligation list then separates what the register knows from what it computes:

```
CT600                    2027-02-28  on_track   estimate
Confirmation statement   2027-07-02  on_track   register   last filed 2026-07-01
Annual accounts          2027-08-26  on_track   register
Annual general meeting   2027-08-26  on_track   register
Modern slavery statement 2027-08-31  on_track   register
CT600 (next period)      2028-02-26  on_track   estimate
Identity verification    done        x12        register
```

The register rows carry `evidence_url` and `filing_url` pointing at the actual Companies House filing. The HMRC row carries `rule_url` and the sentence that FileClerk cannot see HMRC filings or payments, so the date stays listed until it passes. That is the honest shape: a computed deadline presented as computed.

**`get_company_finances` on Tesco** returned five years of group accounts. The newest, made up to **2026-02-28** and filed **2026-07-25** via paper: turnover **73,712,000,000**, profit **1,787,000,000**, net assets **11,457,000,000**, cash **2,515,000,000**, fixed assets **30,991,000,000**, current assets **8,483,000,000**, creditors due within the year **14,329,000,000** and after **13,688,000,000**, tax owed **7,000,000**, and a working capital of **-5,846,000,000**. Prior years let the trend be read without a spreadsheet: turnover **69,916,000,000** then **68,187,000,000**, profit **1,630,000,000** then **1,192,000,000**, net assets **11,662,000,000** then **11,665,000,000**. Employees are **null** for the two newest years and **337,518** for 2023/24, which is tagging variance in the filings rather than a disclosure change, and the tool reports it as null instead of guessing. Two outstanding charges are listed with their lender and charge code, and the payload carries an `as_of` date.

**`get_company_finances` on the micro-entity** shows the other end. ISOROBOT's newest accounts are FRS 105 micro-entity, approved **2026-01-28** and signed by one director, filed through WebFiling **28 days** after approval with no accountant named: net assets **100**, employees **1**, and turnover, profit, cash and working capital all **null** because a micro-entity may leave them out. The payload says `pl_filed: false`, which is the flag an agent should read before promising anyone a revenue figure for a small UK company.

**`run_company_tools` on Tesco** is the most operator-shaped answer in the server. Four checks in one lookup:

- **`software_2028`**: the last accounts were filed by the **paper** route, so the verdict is **`must_move`**. That is the Making Tax Digital change for Corporation Tax: from 1 April 2028, accounts must be filed with software, and the tool reads the route from the filing itself rather than asking.
- **`strike_off`**: `answer_questions`, with four procedural steps and the two statutory bars that apply to this company - four other filings in the last three months, and two outstanding charges whose lenders must be sent a copy of the application.
- **`size`**: `large`, with audit exemption **no** and the section references for both (s382, s465 and s477, s478).
- **`penalty`**: measured to **2026-12-03**, accounts **0 days late**, next trigger **2027-08-27** at **75,000 pence**, the plc scale for up to one month late, and a total of **0**.

**`find_companies` with `sic: 62012`, `location: Leeds`, `status: active`** returned **1,067 hits** over **22 pages** of 50, each row carrying its company number, type, locality, postcode, incorporation date and full SIC list. That is a territory map for anyone selling to a sector in a city, served from the register rather than from a scraped list.

**`search_help` with "late filing penalty"** returned the guide, checked **2026-11-25**, with the private-company band of **£150 to £1,500** by how late the accounts are and twice that where the previous year was late too, plus the CT600 penalties (£200, or £400 once three months late, even with no tax to pay). Each hit carries its sources: sections 451 and 453 of the Companies Act 2006, the 2008 Late Filing Penalties Regulations, and the gov.uk publication.

## What it will not do

Four limits were measured, not inferred.

**Officer search does not disambiguate.** `search_officers` with "Ken Murphy" returned **nine** distinct `officer_id` values, every one named `Ken MURPHY`, with appointment counts of 1, 1, 1, 1, 3, 19, 2, 1 and 1, and no field that tells them apart - no birth month, no company, no locality. `get_officer` on the 19-appointment id returned Boots and Walgreens-era directorships, and Tesco PLC was not among the first eight. Whether that is the Tesco chief executive cannot be proved from the tool's own output, so a guide that claimed it would be guessing. Reserve nine lookups, or search a company's officer list through `get_company_deadlines` instead.

**`get_related_companies` reads a cache slice, not the register.** For the largest retailer in the country it returned `similar: []`, `significant_control: []` and `control_total: 0`, and its own description explains why: the two lists cover only companies that have been looked up on FileClerk, "not the whole register". Treat an empty answer as no signal at all.

**The account tools are a separate address.** `/mcp/account` answered **401** keylessly, and the payload on every free call carries an `account` block naming what a free account adds: the tax calculators, portfolio deadline alerts, exports, filing through the service, and a rise from 60 to 1,000 lookups an hour. None of it is claimed here.

**HMRC is invisible by design.** Every HMRC date is an estimate, the tool says so in the answer, and a Corporation Tax payment or a CT600 already filed with HMRC will not move the row. `verdict.hmrc` reads `not_visible` on both companies driven.

## FAQ

### Is FileClerk free?

The register reads are. Nine of the ten tools answered without a key or an account inside a limit of 60 lookups and 600 name searches an hour per caller, and a free account raises the lookup limit to 1,000 and opens the calculators, alerts, exports and filing tools at the second endpoint. Nothing was paid for during this pass.

### How does it differ from the other UK Companies House MCP in this catalog?

[UK Companies House MCP](/hermes/mcp/servers/external/uk-companies-house-mcp/) sells one-time KYB packs for a counterparty check: profile, officers, PSC, filings, delivered as a paid pack. FileClerk computes. It turns the register into a deadline calendar, extracts ten years of figures out of the filed iXBRL, prices the late-filing penalty, and tells you whether the company can apply to be struck off. If the question is "who are they", both work; if the question is "what is due and what did they file", this one answers it per company for free.

### Can an agent rely on the dates?

Only on the ones labelled `register`. Those carry an `evidence_url` and usually a `filing_url` to the specific Companies House document. Rows labelled `estimate` or `inferred` are computed - the CT600 date assumes the Corporation Tax period matches the accounts period, and the payroll row is inferred from having employees - and the tool says which assumption it used in the same payload.

### Does it cover anything outside the UK?

No. It is a Companies House reader: UK incorporated entities, their filings, officers, charges and PSC records. For US equivalents see [SEC Filing Deadlines MCP](/hermes/mcp/servers/external/sec-filing-deadlines-mcp/), which computes the forms but reads no register.

## See also

- [UK Companies House MCP](/hermes/mcp/servers/external/uk-companies-house-mcp/), KYB packs and newly incorporated company discovery
- [SEC Filing Deadlines MCP](/hermes/mcp/servers/external/sec-filing-deadlines-mcp/), US filing dates computed from rule text
- [Company Atlas MCP](/hermes/mcp/servers/external/company-atlas-mcp/), company records across jurisdictions
- [UK Land Registry MCP](/hermes/mcp/servers/external/uk-land-registry-mcp/), the property register beside the company register
