---
title: "Conversion Tracking Report - Ad Pixels and Consent"
description: "Keyless MCP that grades any homepage's ad conversion tracking: which pixels fire, which stay silent, and whether tracking waits for consent."
category: Marketing
stars: "n/a (hosted vendor endpoint, keyless)"
added: 2026-12-07
source: "chatmcp/mcpso issue #9168 (December 7, 2026 evening window); POST initialize, tools/list and tools/call on https://is-bleeding.com/mcp read 2026-12-08 at 03:46Z to 04:05Z; scans of glossier.com and webflow.com plus get_report and get_fix_prompt"
relevance: "★★★"
tags: [mcp, discovery, sweep, evening, conversion-tracking, ads, analytics, pixels, consent, keyless, remote-mcp, marketing]
last_updated: "2026-12-07"
---

# Conversion Tracking Report by Zernio

**The question behind every ad-spend review is not "did we install the pixel" but "did it fire, did it carry a customer identifier, and did it wait for consent" - and this server answers all three from outside the site, without an account.** `scan_site` loads a homepage in a real browser, clicks through the cookie banner, and returns a 0-100 score, a per-network table with the pixel ids it saw, and the gaps ranked by what they cost.

```text
Server type:   Remote, Streamable HTTP (stateless)
Endpoint:      https://is-bleeding.com/mcp
Auth:          none (keyless, rate limited per IP address)
Tools:         3 (scan_site, get_report, get_fix_prompt)
Scope:         homepage only, scanned in a real browser from Sweden
Reports:       one public page per domain at https://is-bleeding.com/<domain>
Publisher:     Zernio (is-bleeding.com)
```

## The handshake, measured

`initialize` with no credential answered **200** as `is-bleeding`, title **Conversion Tracking Report by Zernio**, version **1.0.0**, on protocol **2025-06-18**, with no session id. The server's own instruction string carries the honesty this surface needs:

> A homepage scan can't see a backend Conversions API or checkout pages, so "no server path visible" means unverified, not missing. Not a compliance or security certification.

`tools/list` answered **200** with exactly **three** tools:

| Tool | What it returns |
|---|---|
| `scan_site` | Runs a fresh scan of a homepage: score out of 100, grade, per-network status with pixel ids, consent checks, ranked fixes |
| `get_report` | The latest stored report for a domain, without scanning |
| `get_fix_prompt` | A numbered fix prompt built from the stored report, written for a coding agent |

All three take one argument, `domain` (a bare domain or a URL, 3 to 2,048 characters). `scan_site` adds `rescan`, a boolean that forces a new scan even when a report from the last six hours is stored.

## Two sites, two different failures

**Glossier: five networks, two of them silent.** `scan_site` on `glossier.com` returned **55/100 (grade D)** with an honest range of **30-63** "depending on what can't be seen", scanned **2026-12-08T03:46:08Z**. It found five networks with their ids: Meta **391121354387940**, Google Ads / GA4 **AW-960173363** and **G-J11MBLGD5V**, TikTok **CCQ52JRC77UEQ07IGPRG**, Pinterest **2615292789345** and Microsoft. Two of the installed pixels - Snapchat and Reddit - sent nothing during the full visit, even after the scan accepted the OneTrust banner, and the report says so in the shape an operator can act on: installed and not firing is a broken trigger, not a missing tag. It also recorded that pixels fired before consent, that tracking kept sending after the scan clicked **Reject**, and that Google was reading an old version of the visitor's cookie choice. Elevar is installed, so server events are likely but not visible.

**Webflow: four networks configured and none of them counted.** `scan_site` on `webflow.com` returned **63/100 (grade C)**, range **35-90**, scanned **2026-12-08T04:05:17Z**. Only Google Ads / GA4 was counted, with ids **AW-990123219** and **G-ZVKWSS7ZRF**. The line worth reading: Meta, LinkedIn, Reddit and Microsoft are configured in Google Tag Manager but were not seen firing, so they are not counted as tracked. A tag present in a container and a request leaving the browser are two different facts, and this server measures the second one.

**The read path does not rescan.** `get_report` on `glossier.com` returned the same report with its original **03:46:08Z** timestamp, which is what a client should call when it only needs the stored result. That is also the cheapest way to diff a site week over week: the timestamp moves only when a scan actually ran.

**The fix path names the work.** `get_fix_prompt` on `glossier.com` returned a numbered prompt that carries each network's pixel ids and starts with consent: gate the TikTok pixel on the same consent as everything else, then verify in a private window with a network filter that matches nothing after Reject except Google hits marked `gcs=G100`. It also asks the agent to confirm before changing production code or ad-account settings, and its backend step is Zernio's own product with an API key - the free tier is the scan, not the fix.

## Why this matters for operators

Attribution is an accounting problem with a physical layer. A conversion that never fired, or fired without consent, or fired without a stable click identifier, cannot be attributed after the fact - the ad platform simply never receives it, and the month's report looks like a channel that underperforms. This surface turns three vague questions into measured answers:

- **Installed versus firing.** A tag in the container is an intention; a request from the browser is the event.
- **Consent order.** A pixel that fires before the banner, or keeps firing after Reject, sends data the platform's terms and EU regulators do not allow.
- **Server-side reality.** A backend Conversions API is invisible from outside, so the honest answer is "unknown", and the report says unknown instead of inventing a pass or a fail.

That is the difference a traceable answer makes: the report names the network, the pixel id and the check that failed, so the fix is a ticket rather than an opinion.

## Limits recorded

- **Homepage only.** Checkout, thank-you pages and logged-in flows are never scanned, so a conversion pixel installed only on the order confirmation page does not appear.
- **Server-side code cannot be seen.** "No server path visible" is scored as unknown, not missing; the range on the score is the width of that uncertainty.
- **Scanned from Sweden.** The consent behaviour recorded is the EEA path: a site with no banner has its consent checks excluded or marked unknown for that audience.
- **Point-in-time.** A stored report is reused for six hours unless `rescan` is set; an A/B test running that afternoon is invisible.
- **Public report pages.** Each domain's report is published at `is-bleeding.com/<domain>` and is readable by anyone with the domain.
- **Keyless and rate limited per IP**, with no published quota, so a burst of scans from one egress address will throttle.
- **The fix is the vendor's product.** The scan is free; the server-side-tracking route that `get_fix_prompt` walks toward is Zernio's paid add-on, and the prompt says to ask before touching production.
- Nothing was written and no account was created; all three tools are read-only.

## FAQ

### Does the scan need access to my site, my ad accounts or a login?

No. It loads the public homepage in a real browser and watches the requests the page makes. Nothing is installed, no credential is asked for, and the same scan works on a competitor's site.

### Why is the score a range instead of a number?

Because a backend Conversions API never appears in a page. The single number is what the browser showed; the range is the same score under the two possible realities - server-side tracking present or absent - and the report states which checks it could not see.

### Can I trust "not firing" as a defect?

As a lead, yes; as a verdict, no. The scan visits one page once, so a pixel that only fires on other pages will read as silent. The report says exactly that, and the fix prompt tells the agent to confirm in the ad platform's event manager before changing anything.
