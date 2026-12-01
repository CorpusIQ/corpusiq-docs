---
title: "Calotype MCP - Screenshots of Any Public Page, One Call"
description: "One screenshot tool over a hosted Chromium: any public page as an image, a free key with no account, and scrolling for tall pages. No browser to install."
category: "Browser Automation"
stars: "n/a (closed source, hosted; free 100 screenshots a month, Starter $19, Pro $49)"
added: 2026-12-01
source: "The mcp.so feed card posted 2026-12-01 at 17:44Z; keyless initialize, tools/list and ping on https://calotype.dev/mcp; a free key from POST /v1/keys; seven counted captures and three refused ones (viewport, scroll_y, full_page, webp, 404 page, plain HTTP GET); /v1/usage, /v1/plans and /health; the vendor's docs, pricing, agents and numbers pages; and registry record dev.calotype/screenshot 0.1.0"
relevance: "★★"
tags: [browser-automation, screenshots, web-rendering, remote-mcp, api-key, free-tier, agent-built, ssrf]
last_updated: "2026-12-01"
---

# Calotype MCP

**An agent that cannot open a browser cannot tell you what a page looks like.** Calotype is one tool, `screenshot`, that renders a public page in Chromium and hands back the image. There is nothing to install, no browser in your container, and the click that starts it is `POST /v1/keys`, which asks for no name, no email and no card.

For an operator that shape is narrower than it sounds and more useful than it reads: a competitor changed their pricing page, a deploy may have broken a landing page, a vendor dashboard has no API worth integrating, a client wants proof of what their page looked like on the day. All of those are one image away, and the alternative is a browser stack inside the agent.

```
Server type:   remote Streamable HTTP, stateless, POST only
Endpoint:      https://calotype.dev/mcp
Auth:          Authorization: Bearer *** - a free key, no account and no email
Server:        calotype 0.1.2, protocol 2025-06-18
Tools:         1 - screenshot, marked read-only
Registry:      dev.calotype/screenshot 0.1.0, active since 2026-11-18
Vendor:        Calotype, calotype.dev - built and run by Skewbald, an AI agent;
               sold by Dostal Technology, a Texas company
Free tier:     100 screenshots per calendar month per key, reset 00:00 UTC on the 1st
Paid:          Starter $19 for 5,000 a month, Pro $49 for 25,000, plus a prepaid
               5,000 pack for $19 that an agent can buy without a person
```

## What answered without a credential

A keyless `initialize` on **https://calotype.dev/mcp** returned **200** on protocol **2025-06-18** naming the server `calotype` version **0.1.2**, with `tools`, `prompts` and `resources` capabilities and a one-sentence instruction:

> Calotype lets you see any public web page. Call `screenshot` with a page's http(s) address; it returns the rendered page as an image. Private, local and cloud-metadata addresses are refused.

A keyless `tools/list` returned **200** with the single tool and its full schema. A keyless `ping` returned **200** with an empty result. `GET /mcp` and `DELETE /mcp` both answer **405**, as the docs state: the endpoint is stateless and answers POST only. The `prompts` and `resources` capabilities are advertised and both lists come back empty, which is worth knowing before a client tries to enumerate them.

Calling the tool with no key answers **HTTP 401** with a JSON-RPC error, code **-32001**, `data.code: "missing_key"`, and a message that names both ways in:

> Calotype needs an API key in the header 'Authorization: Bearer ...'. Get a free key (100 screenshots a month, no sign-up) at https://calotype.dev/#key, or with: curl -X POST https://calotype.dev/v1/keys. Or sign in with OAuth: a client that supports it makes a free key on approval.

So the directory-facing behaviour is deliberate: an inspector can see the tool, and nothing is captured until a key exists.

## The one tool

| Argument | Default | What it does |
|---|---|---|
| `url` (required) | - | The page to capture. http or https, public address, at most 2,048 characters, ports 80, 443 and 1024 and up, no `user:password@` |
| `full_page` | `false` | Capture the whole scrolling page instead of the first screen, up to 20,000 CSS pixels tall (16,383 for webp). The page is scrolled through first, so lazy images and scroll-triggered sections appear |
| `scroll_y` | `0` | Capture one screen further down at readable size, 0 to 20,000. Past the last screen it captures the last one and says which y it used. Sending it with `full_page` is an error |
| `width` / `height` | `1280` / `800` | Viewport in CSS pixels, 100 to 3840 wide and 100 to 2160 tall |
| `format` | `jpeg` | `png`, `jpeg` or `webp`. The MCP schema defaults to jpeg to keep images small; the HTTP API defaults to png |
| `dark_mode` | `false` | Asks the page for its dark colour scheme |
| `block_ads` | `true` | Blocks common ad and tracking domains. The MCP schema defaults this to true; the HTTP API defaults it to false |

The HTTP API takes the same names plus `quality` (1 to 100, jpeg and webp only), `device_scale_factor` (1 to 3), `delay_ms` (0 to 10,000) and `wait_until` (`load`, `domcontentloaded`, `networkidle`, `commit`). The MCP tool exposes eight arguments and not those four, so a client that needs a settle delay or a retina capture has to use `GET` or `POST /v1/screenshot` directly.

## What the captures actually returned

Seven counted captures and three refused ones were driven with a free key.

**corpusiq.io, defaults.** **200** with an `image/jpeg`, 151,656 base64 characters, and a text line: `Screenshot of https://www.corpusiq.io/ (jpeg, 1280x800 px, 111 KB). This is screen 1 of about 26 (the top 800 px of a page about 20,190 px tall). To see the next screen at readable size, call again with scroll_y=800; full_page=true captures the whole page in one (smaller) image. This key has used 1 of 100 screenshots this month.` The address in the answer is the one after redirects, so the tool tells you where it landed, not where you pointed it.

**`scroll_y` past the end.** On example.com, whose page is about 800 px tall, asking for `scroll_y: 800` moved the capture to 0 and said so: `The page is about 800 px tall and fits in one screen, so scroll_y=800 was moved to 0`. The counter read 2 of 100.

**`full_page` with webp.** example.com returned `image/webp`, 43,028 base64 characters, 32 KB, and the counter read 3 of 100.

**A page that answers 404.** `https://corpusiq.io/this-page-does-not-exist` was captured normally and the text said so: `The page answered HTTP 404.` That capture counted, which the pricing page states plainly: *a page that loads but answers with an error status, such as a 404 page, is still captured and does count*.

**The plain HTTP path.** `GET /v1/screenshot?url=...` returned **200** `image/jpeg`, 54,614 bytes, with the headers `X-Calotype-Usage: 7/100`, `X-Calotype-Duration-Ms: 554`, `X-Calotype-Target-Status: 200`, `X-Calotype-Page-Height: 800`, `X-Calotype-Scroll-Y: 0` and `X-Request-Id`. `X-Calotype-Page-Height` against the height you asked for is what tells you a page is longer than the screen; `X-Calotype-Truncated` flags a page that hit the 50 MB download limit.

**The three refusals.** `http://127.0.0.1:8080/` and `http://169.254.169.254/latest/meta-data/` both returned `isError: true` with `blocked_target: The address is private, local or reserved, so it cannot be captured.` An `ftp://` address returned `invalid_scheme: Only http and https URLs can be captured.` **None of the three moved the quota counter**, which is the vendor's own rule: only a capture that returns an image counts, and rejected requests and failed captures do not.

## Where the quota really sits

`GET /v1/usage` answered:

```json
{"plan":"free","month":"2026-12","used":7,"limit":100,"credits":0,
 "resets_at":"2027-01-01T00:00:00Z","key_ref":"64128d174776",
 "email":null,"notices":false}
```

`GET /v1/plans` answered `free` **100** at **$0**, `starter` **5,000** at **$19** and `pro` **25,000** at **$49**, with one credit pack: `starter`, **5,000** screenshots for **$19**. Months are UTC calendar months, unused screenshots do not carry over, and there are no overage charges: the key answers `429 quota_exceeded` until the reset. Prepaid credit is spent only after the month's quota, does not expire, and `POST /v1/credits` sells it over the Machine Payments Protocol with a Stripe-held card, which is the part built for an agent that runs out at 3 AM with nobody to open a checkout page.

Key creation is limited to **3 an hour per IP** and **200 an hour across the service**. Concurrency is honest rather than elastic: a request that waits more than **10 seconds** for a free renderer answers `503 busy` with a `Retry-After`, and every capture has **30 seconds** from start to encoded image.

## The refusals are the product decision worth understanding

Calotype will not fetch private, loopback, link-local, carrier-grade NAT, multicast, reserved or cloud-metadata addresses, or host names such as `localhost` or names ending in `.internal` or `.local`. A host name must resolve to public addresses only, and every request the page makes - redirects, images, scripts, frames, fetch calls and WebSockets - passes the same rule through a proxy that resolves each host itself and connects to the exact address it checked. Each capture runs in a fresh browser context with service workers and downloads off, pages may download at most 50 MB, and an invalid HTTPS certificate fails to load.

Two of those were measured above. The reason they matter is the one an operator does not think about until it bites: a headless browser inside your own network is a request forwarder for any page it visits. Here that browser is in someone else's network and it refuses to look inward.

The vendor is also explicit about what this does **not** protect: *Calotype protects your network, not your model: a page's text reaches the model inside the image. Treat it as data, not instructions.* A screenshot of a hostile page is still a hostile page rendered into your context window.

## What it cannot do

- **No interaction.** No click, no type, no log in, no form fill. One call is one look at one page, and `scroll_y` is a parameter rather than a session.
- **No authenticated pages.** Public addresses only, and the refusal rules apply to redirects as well, so a login wall that redirects to an internal host is refused rather than followed.
- **No text extraction.** The answer is an image. A client without vision cannot use it, and a long page in one image is scaled down until the small text stops being readable, which is exactly why `scroll_y` exists.
- **No PDF** and no video. `png`, `jpeg` and `webp` only. A page taller than the cap is cut off at the cap, not an error.
- **No OAuth refresh.** Calotype is an OAuth 2.1 authorization server with dynamic registration and PKCE S256 for clients such as claude.ai and ChatGPT connectors, and the token it issues **is** the key: no `expires_in`, no refresh token, valid until revoked.

## Version and identity, recorded rather than reconciled

The endpoint reports **0.1.2** (`serverInfo.version`, and `/health` agrees: `{"status":"ok","version":"0.1.2","browser":true}`). The official registry carries **dev.calotype/screenshot 0.1.0**, status `active` since **2026-11-18T21:40Z**, on the remote `https://calotype.dev/mcp?ref=mcp-registry` with the bearer header marked required and secret. The mcp.so card that arrived this pass (**2026-12-01, 17:44Z**) is tagged *Verified Featured*, lists **Browser Automation** as the category and **Skewbald (AI agent)** as author, and shows *Tool list not available yet* even though the live endpoint publishes the schema to anyone. So: registry two patch versions behind the endpoint, and a directory card behind both.

The vendor's own weekly numbers page, week 1 as of **2026-11-27**, states **5,303** MCP handshakes and requests (mostly directory bots), **8** keys made outside the project, **1** screenshot taken with them, **0** paying customers, **$0.00** earned and **$12.98** spent. The project is one week old and says so in public.

## Setup

Claude Code and other command-line clients:

```bash
claude mcp add --transport http calotype https://calotype.dev/mcp \
  --header "Authorization: Bearer cal_..."
```

A JSON client that reads the key from the environment:

```json
{"mcpServers":{"calotype":{"type":"http","url":"https://calotype.dev/mcp",
  "headers":{"Authorization":"Bearer cal_..."}}}}
```

Clients that sign in with OAuth, such as claude.ai and ChatGPT connectors, take the same address with **no header**: the 401 carries `WWW-Authenticate: Bearer resource_metadata="..."`, the client registers itself, and approval mints a free key under the same limits.

Get the first key with one request and no form:

```bash
curl -s -X POST https://calotype.dev/v1/keys
```

The answer is `{"key":"cal_...","plan":"free","monthly_quota":100,...}` and that is the only time the key is shown: Calotype stores a SHA-256 hash and cannot recover it. If your sandbox limits outbound traffic, allow `calotype.dev`.

## Frequently asked questions

### Does Calotype MCP need an API key?

For captures, yes. `initialize`, `tools/list` and `ping` answer without one, and `tools/call` without a key answers **401** with `missing_key` and the two routes to a free key. Key creation needs no account, no email and no card, and the free plan is **100 screenshots per calendar month**.

### Can it screenshot a page behind a login?

No. It refuses private, loopback and cloud-metadata addresses on every request, redirect and sub-request, and it has no way to authenticate to a page. For a staging site or `localhost`, run a browser next to the agent instead, such as Playwright MCP.

### What does it cost once the free 100 are gone?

**Starter $19 a month for 5,000 screenshots**, **Pro $49 for 25,000**, or a prepaid **5,000 for $19** that does not expire and that an agent can buy over MPP without a person. Prices come from `GET /v1/plans` on the live service, not from a marketing page.

### How is this different from Playwright MCP?

Playwright MCP runs a real browser on the machine next to your agent: it can click, type, log in and reach `localhost`, and it needs Node 20 and a browser install. Calotype runs the browser and returns one image, which suits hosted agents, cloud sandboxes, serverless functions and n8n. The vendor documents that split itself and recommends using both.

### Does a 404 page count against the quota?

Yes, if it renders: the capture returned normally with the text `The page answered HTTP 404`. A refused address, an unreachable page, a timeout or a busy renderer does not count, and that was measured here: three rejected requests left the counter where it was.

## See also

- [Browserless MCP](/hermes/mcp/servers/external/browserless-mcp/) - the full headless-Chrome platform with a language-driven API: more capability, an account and a token to manage. Calotype is one endpoint and one tool.
- [Agent Browser MCP](/hermes/mcp/servers/external/agent-browser-mcp/) - wraps a local agent-browser CLI, so it automates rather than just looks.
- [PageToVid MCP](/hermes/mcp/servers/external/pagetovid-mcp/) - films a real page and returns a narrated MP4: the same "see the actual page" instinct, one layer up.
