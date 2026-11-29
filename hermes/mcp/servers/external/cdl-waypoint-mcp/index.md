---
title: "CDL Waypoint MCP - DOT Medical Card Rules and CDL Fees"
description: "Seven tools over 51 state DOT rule sets, 16,461 clinics, 5,265 CDL training locations, plus two federal-rule calculators."
category: "Compliance"
stars: "npm cdl-waypoint-mcp 0.1.0, MIT, repository open-us-data/cdl-waypoint-mcp, 0 stars at the 2026-11-29 read"
added: 2026-11-29
source: "mcpservers.org servers/13 sitemap arrival 2026-11-29; official MCP registry io.github.open-us-data/cdl-waypoint-mcp 0.1.0 (OCI stdio package) read 2026-11-29; server installed and driven locally over stdio 2026-11-29: initialize 2025-06-18, seven tools, five driven, two calculators reproduced by hand, resources read for record counts and source licences"
relevance: "★★★"
tags: [trucking, compliance, cdl, dot, medical-card, hours-of-service, stdio, open-data]
last_updated: "2026-11-29"
---

# CDL Waypoint MCP

**A trucking operation is regulated by 51 different rule sets and one federal one, and the small businesses that run it do not hire a compliance officer. CDL Waypoint is a scanner of the public record turned into an MCP server: how each state's licensing agency handles the DOT medical examiner's certificate, what each state charges for a commercial licence, where the DOT physical can actually be done, where the public CDL training is, and two calculators built directly on the federal rules. It is MIT licensed, it needs no key and no account, and every answer carries the agency page it came from and the date that page was checked. What it is not is legal advice, and the server says so on every rule answer.**

```
Server type:  Local (stdio)
Packages:     npm cdl-waypoint-mcp 0.1.0 (MIT, node >= 20)
              ghcr.io/open-us-data/cdl-waypoint-mcp:0.1.0 (OCI, stdio)
Run:          npx cdl-waypoint-mcp      (or)
              podman run --rm -i ghcr.io/open-us-data/cdl-waypoint-mcp:0.1.0
Auth:         none, no account, no key
Data:         https://cdldotguide.com/api/v1/ , cached in memory 6 hours
Data as of:   2026-11-26 (server's own resource)
Tools:        7 (5 data reads, 2 calculators)
Resources:    cdl-waypoint://openapi.json , data-dates.json , terms.json
```

## What the seven tools answer

| Tool | Question it answers |
|---|---|
| `list_states` | Every state and DC with its clinic count and its public training count |
| `get_state_medical_card_rules` | How the state receives the examiner's certificate, its deadlines, self-certification, expiry, contacts |
| `get_state_cdl_costs` | Published permit, licence, retest, endorsement and renewal fees, each with the state's own fee page |
| `find_dot_physical_clinics` | Occupational medicine, urgent care and network locations that state they do DOT physicals, with NPI |
| `find_cdl_schools` | Public training locations from the **FMCSA Training Provider Registry**, with the classes each is registered for |
| `medical_card_expiration` | Estimated expiry from an exam date and certificate length, days left, and when to book the next exam |
| `hours_of_service_check` | Driving time left today under the 11 hour and 14 hour limits, the 30 minute break, and the 60/70 hour cycle |

The server names its own coverage in a resource rather than in prose: **51** states and DC with checked rules, **16,461** clinics, **205** network locations whose network states it offers DOT physicals, and **5,265** CDL training locations. The sources behind those counts are listed with their licences: the FMCSA Training Provider Registry as of **2026-11-11** (a U.S. Government work), the CMS NPPES monthly file as of **2026-11-02**, and clinic network location pages checked **2026-11-11**.

## The two calculators reproduce by hand

Both calculators were run and then checked with arithmetic, because a calculator that is subtly wrong is worse than no calculator.

**The medical card expiry.** An exam dated **2026-01-15** with a **24 month** certificate answered expiry **2028-01-15**, **412 days left** from **2026-11-29**, and a recommendation to book by about **2027-12-16**. The date arithmetic is exact: 24 months on the exam date lands on the same day of the month, 365 days of 2027 plus 47 days of 2028 gives 412, and 30 days of margin before expiry gives **2027-12-16**. The answer cites **49 CFR 391.45** with the eCFR link and repeats the only sentence that matters in practice: *"The date printed on your certificate is the one that counts."*

**The hours of service.** A driver on duty at **06:00**, asking at **15:30**, having driven **300 minutes**, answered **4 h 30 min of driving left, set by the 14-hour window**, window closing at **8:00 PM**, with a 30 minute break due inside that time. The arithmetic is right and the tool picks the correct binding constraint: the 11 hour driving limit would leave **6 h** (11 minus 5 driven), so the **14 hour** window bound at 4.5 h is the one that limits the day, and the answer says so instead of printing the smaller of two numbers.

The same call at **21:00**, three hours past the window, answered **0 h 00 min of driving left** with the window closing at 8:00 PM. Correct in substance and abrupt in tone: it reports zero without saying the day is already over.

## What makes it usable in a regulated trade

Three choices lift this above the usual data wrapper.

**Every rule answer carries three things:** the state agency that owns it, the date the page was checked, and the official URL. Texas, for example: the **DPS** page, checked **2026-11-11**, stating that since **June 23 2025** certified examiners send results electronically through the **National Registry**, that Texas stopped accepting **paper medical certificates on April 10 2026**, and that a driver should allow up to **10 business days** for the record to update. That is the exact chain of facts a dispatcher needs, and none of it is invented by the server.

**Fee answers quote the state's own published line items** rather than a rounded figure. California answers **$100** for an original Class A or B, **$59** for adding tank, doubles or hazmat (with the note that the TSA background check is separate), **$59** for renewal, **$46** for a retest and **$44** for a replacement, each tied to the DMV fee page.

**Clinic answers distinguish what is known from what is inferred.** Austin, Texas lists **73** clinics, and the entries separate an occupational medicine clinic from a network location whose network *states* it offers DOT physicals, with the network's statement page, its hours, an NPI and the reminder that only an examiner on the FMCSA National Registry can perform the exam.

## Four things a client author should know

1. **The container image is amd64 only.** `podman run` on an arm64 host fails immediately with `exec /usr/local/bin/node: exec format error`, so an arm machine needs the npm path or an emulator. The npm package installed clean in under a second with **95** dependency packages and ran under node **22**.
2. **`hours_of_service_check` takes half hour clock strings, not timestamps.** The parameter names read like dates (`on_duty_start`, `current_time`) and an ISO timestamp is refused with **`MCP error -32602`** followed by all **48** valid options twice, which floods a context window. Pass `06:00` and `15:30`.
3. **There is no date parameter on the hours check at all**, so a shift that crosses midnight cannot be expressed. For a trade where overnight runs are routine that is a real hole, not a nitpick.
4. **The data lags by days, and says so.** Every answer ends with the data date, **2026-11-26** at this read, and the rule pages behind it carry their own check dates. A medical card deadline computed from a rule page checked a fortnight earlier is fine; a fee from a page the state changed last week would not be, which is why the source line matters.

## Who it is for

Fleet managers and dispatchers answering a driver's question without a phone call, driver schools checking what a state actually requires before enrolling someone, staffing and logistics firms screening whether a candidate's medical card is live, and compliance teams building a driver file where each fact has a URL behind it. The pairing with mileage-rate arithmetic is natural: rate per mile from one server, hours and credentials from this one.

### What is a DOT medical card and why does it matter to an agent?

It is the examiner's certificate a commercial driver must hold to stay licensed, and in most states it now reaches the licensing agency electronically rather than as paper. The rules on how it is transmitted, how long it lasts and what happens when it expires differ by state, which is exactly the kind of answer an agent can retrieve per state instead of generalising.

### Does the server need an API key?

No. It reads the public JSON API at `cdldotguide.com/api/v1/` and caches files in memory for six hours. There is no account, no token and no per-call metering, and the licence is MIT.

### Can it tell me whether a specific clinic will pass me?

No, and it does not claim to. It lists clinics that describe themselves as offering DOT physicals and warns that only an examiner on the FMCSA National Registry can perform the exam. Whether a given examiner will certify a given driver is a clinical decision outside any directory.

### How current is each dataset?

Per source, in the server's own `data-dates.json` resource: rules checked **2026-11-11**, the FMCSA training registry **2026-11-11**, NPPES **2026-11-02**, and the assembled dataset **2026-11-26**. Read that resource before quoting a figure.

## See also

- [Ogarnio Mileage Rates MCP](/hermes/mcp/servers/external/ogarnio-mileage-rates-mcp/) for the IRS rate per mile with the statutory basis and in-force dates, the other half of a driver pay calculation
- [eCFR.io MCP](/hermes/mcp/servers/external/ecfr-io-mcp/) for reading 49 CFR 391.45 and 395.3 directly when a case turns on the regulation rather than the summary
- [Compliance & Regulatory](/hermes/mcp/servers/external/#compliance-regulatory) in the catalog index
