---
title: "LawfulWeb MCP - EU Website Compliance With Dated Evidence"
description: "Checks EU cookie consent, privacy, imprint and EAA accessibility rules with a real browser and dated evidence."
category: "Compliance"
stars: "listing via chatmcp/mcpso issue #10178, December 18, 2026"
added: 2026-12-18
source: "chatmcp/mcpso issue #10178, the Official MCP Registry entry com.lawfulweb/lawfulweb 0.2.0 isLatest, and https://lawfulweb.com/mcp initialized, listed and driven on 2026-12-18; https://lawfulweb.com/, /guide and /api read the same day"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, evening, compliance, gdpr, cookies, consent, accessibility, eaa, wcag, eu, remote]
last_updated: "2026-12-18"
---

# LawfulWeb MCP

**Check whether a website follows EU cookie, privacy, imprint and accessibility rules, with a scored report, a browser-verified evidence block and a dated report link. Eight keyless tools; no account and no API key.**

```
Server type:   Remote, Streamable HTTP (stateless)
Endpoint:      https://lawfulweb.com/mcp
Auth:          None for the free tier; no API key
Tools:         8 (scan, report, score math, country rules, finding explainers, history)
Registry:      com.lawfulweb/lawfulweb 0.2.0 (Official MCP Registry)
Category:      Compliance
```

## The handshake, measured

`initialize` at `https://lawfulweb.com/mcp` answered **HTTP 200** on protocol **2025-06-18** as `lawfulweb` (title `LawfulWeb`, website `https://lawfulweb.com`) version **0.2.0**, matching the registry's `isLatest`. `tools/list` answered **HTTP 200** with **8** tools. The transport is stateless: a `GET` to `/mcp` answered **HTTP 405** with `{"error":"method_not_allowed","message":"This MCP server is stateless: send JSON-RPC with POST."}`.

The server's `instructions` string says the checks are automated indicators, not legal advice; that scores must be presented exactly as returned, as a number, a range, or `pending` with its possible range, and never converted into a letter grade; that `explain_score` shows the math and `list_rules_for_country` the sources; and that the report link and the method version belong in the answer.

## Eight tools

| Tool | What it does |
|---|---|
| `scan_site` | Scan a public page; runs the static checks and, within the free limits, a real browser that clicks the banner's reject button. Returns per-area scores, findings, browser evidence and a report link |
| `get_report` | Read an earlier report by id with scores, findings, evidence and the method version |
| `explain_score` | The exact score math: every check with weight, state, points lost and the area range formula |
| `list_rules_for_country` | The rule register for an EU/EEA country or Switzerland; omit the country to list all 30 supported countries |
| `explain_finding` | Plain-language explanation of a finding id: why it matters, how to fix it, the legal basis with sources |
| `compare_reports` | What changed between two scans of a site: new and resolved findings, score per area, trackers before consent and after reject |
| `site_history` | The latest public scans of a site: date, method version, per-area scores, open findings, whether a browser test ran |
| `get_developer_task` | Turns a report's open findings into developer-ready Markdown tasks with element, observed behaviour, expected result, fix and retest steps |

`scan_site` takes `url` (required), optional `country` (ISO 3166-1 alpha-2), `lang` (en, de, da, nl, fr, es, it, sv, pl), `site_type` (ecommerce, saas, b2b, media, blog, public, nonprofit, generic) and `max_findings` (1 to 25, default 8). It is the only tool not marked read-only, because it stores the report it creates; the other seven are read-only.

## A scan driven on corpusiq.io

`scan_site` with `{"url":"https://corpusiq.io","country":"DE"}` answered **HTTP 200** with report id `wvfBaUgrz6`, scanned **2026-12-19T04:10:49Z** on method `lawfulweb-score-2026.12.6`:

- **total `pending`** (possible range **54 to 91**), because two key privacy controls could not be decided; **privacy `pending`** (range 4 to 96), **accessibility 82 to 100**, **legal 63**, **headers 100**.
- Coverage `browser_partial`: **7** of **10** checks tested; `ckReject`, `ckA11yManual` and `ckPages` not tested.
- **9 open findings**: 0 critical, **1 high**, 4 medium, 4 low (8 returned by default). The high finding was `legal.imprint_missing`, "No Impressum (legal notice) link found", confidence **Likely** for the German register. Medium findings were Google Analytics active before consent, Google Tag Manager active before consent, two tracking cookies set before consent, and one tracker fired before consent seen in a real browser. Low findings were no accessibility statement link, two cookies without the Secure flag, and no consent banner detected in the HTML.
- **Browser evidence** (2026-12-19T04:10 UTC, browser location US): before consent **2** trackers fired, Google Analytics with 4 requests and data sent, and Ahrefs Analytics with 1 request; tracking cookies `_ga` and `_ga_V4FTPQ7PVR`; **no reject button found**.
- Report link `https://lawfulweb.com/r/wvfBaUgrz6`, print form `/r/wvfBaUgrz6/print`.

A scan of the same URL a minute later **without** `country` answered `browser_test.ran: false` with the note that only the page source and HTTP headers were checked, 5 findings, legal 100, and a total range of 61 to 89. Read `coverage` and `evidence.browser_test` before comparing two scores: the browser test does not run on every call, and the `country` register decides which national rules apply (German imprint here).

## The country rules register

`list_rules_for_country` with no argument listed **30** supported countries (all EU members plus Norway, Iceland and Switzerland). Germany's register reported level `national` with **5** national rules and the topics cookies, imprint, eaa, guidance and penalty verified **2026-12-18**; the cookie rule cited **§ 25 TDDDG** with a link and a source verified **2026-12-13**. France's register reported 6 national rules with imprint and penalty not yet verified. `explain_finding` for `legal.imprint_missing` returned the E-Commerce Directive Art. 5 basis beside the German **§ 5 DDG** link.

## Plans and pricing

Read on `https://lawfulweb.com/` on 2026-12-18:

- **Free tier:** no account and no API key; the same free limits apply as on the website.
- **Audit $19 one-time:** one full browser scan, a clean PDF report, and one free retest within 14 days; the $19 counts toward any plan.
- **Solo $9/mo** ($90/yr): 1 monitored site, weekly re-scans.
- **Pro $19/mo** ($190/yr): 10 monitored sites, weekly re-scans, change history, regression alerts.
- **Agency $49/mo** ($490/yr): 30 monitored sites, daily re-scans, white-label PDF reports.
- **Agency+ $149/mo** ($1,490/yr): 100 monitored sites, daily re-scans, white-label PDF reports.
- A 14-day money-back at low usage and a stackable agency add-on of 5 websites for $10/mo. A REST API runs the same scan at `POST /api/scan` and `GET /api/report/:id`, no key.

## Where this earns its place

The catalog carries consent platforms that create banners and policies ([ConsentStack](/hermes/mcp/servers/external/consentstack-mcp/) and [iubenda](/hermes/mcp/servers/external/iubenda-mcp/)) and accessibility checkers such as [LazyNext Accessibility Checker](/hermes/mcp/servers/external/lazynext-accessibility-checker-mcp/). LawfulWeb is the independent read-only check: it takes any public URL, runs a real browser to the banner's reject button and reports what still fires, scores four areas under a versioned method, and ties each finding to a dated country rule register with official sources. For an agency auditing client sites or an operator checking a newly added pixel, the answer is a dated report link that can be re-run and compared, with no account needed to start.

## Verification

- `initialize` and `tools/list`: **HTTP 200** on 2026-12-18 at `https://lawfulweb.com/mcp`; `serverInfo` `lawfulweb` 0.2.0, protocol 2025-06-18, **8** tools.
- `scan_site` driven on `https://corpusiq.io` with `country: DE`: **HTTP 200**, report `wvfBaUgrz6`, scores and findings as quoted above.
- `list_rules_for_country` with no country: **200**, 30 countries; with `country: DE, topic: cookies`: **200**, § 25 TDDDG citation.
- `explain_finding`, `get_report` and `site_history` answered **200**.
- Official MCP Registry `com.lawfulweb/lawfulweb` 0.2.0 `isLatest`, active, published 2026-12-15T20:24:55Z.
- No account was created; every call used the keyless free tier.

## Frequently asked

### Do I need an API key to scan a site?

No. `scan_site` answers without an account or key on the free tier; the paid plans add monitoring, PDF reports and white-label output.

### Why is the total score sometimes pending?

When a key privacy control cannot be decided (for example no consent banner is found in the HTML), LawfulWeb reports the total as `pending` with a possible range instead of a number, and the instructions say never to turn pending into a pass.

### What evidence does a scan keep?

The report records the scan time, method version, browser location, the trackers and tracking cookies seen before consent, and whether a reject button was found. Each finding carries a confidence label from Confirmed to Can't verify.

### Does the country argument change the result?

Yes. The country register applies national rules on cookies, imprint, accessibility and guidance; with `country: DE` the corpusiq.io report flagged a missing Impressum as a high finding and scored legal 63, where the scan without a country scored legal 100 and listed the imprint finding as low and exempt.

### Is the result legal advice?

No. The server description and the site both call the output automated indicators, not legal advice.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 18, 2026 (Evening)](/hermes/mcp/sweeps/sweep-december18-2026-evening)
- [ConsentStack MCP](/hermes/mcp/servers/external/consentstack-mcp/)
- [iubenda MCP](/hermes/mcp/servers/external/iubenda-mcp/)
- [LazyNext Accessibility Checker MCP](/hermes/mcp/servers/external/lazynext-accessibility-checker-mcp/)
- [EU AI Act Explorer MCP](/hermes/mcp/servers/external/eu-ai-act-explorer-mcp/)
