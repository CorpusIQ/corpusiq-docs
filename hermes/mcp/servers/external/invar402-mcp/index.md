---
title: "Invar402 MCP - Trust Scores for Pay-Per-Call APIs"
description: "A free pre-check, a $0.002 verdict and a live catalog of 8,032 crypto-price services, all readable without a wallet."
category: "Data & Analytics"
stars: "0 (MIT wrapper at github.com/dumeinao441-ux/invar402-mcp, created 2026-11-29T21:44Z; the durable asset is the HTTP API at invar402.com)"
added: 2026-11-30
source: "mcp.so feed card invar402 stamped 11/30/2026, 07:36 AM; llms.txt, /check, /rankings, /search and /preview driven keyless on 2026-11-30; GitHub repository metadata read the same day"
relevance: "★★"
tags: [x402, agent-payments, trust-scores, data-quality, verification, base, remote-api]
last_updated: "2026-11-30"
---

# Invar402 MCP

**An agent that pays per call has a problem this catalog has not carried before: the bill arrives whether or not the answer was true. Invar402 sells the check. It pays a pay-per-call service, compares what came back against independent reference data including its own Bitcoin node, and grades the service on delivery rather than uptime. The full verdict costs $0.002 in USDC on Base; the discovery routes, the catalog, the leaderboard and a three-sample preview all answer without a wallet, which is why this entry could be written against a live surface rather than a pricing page.**

```
Server type:   HTTP API with an x402 v2 paid path; MCP layer is a local wrapper
API base:      https://invar402.com
MCP endpoint:  none at /mcp (POST answers 405 method_not_allowed)
MCP wrapper:   github.com/dumeinao441-ux/invar402-mcp (MIT, created 2026-11-29)
Network:       Base mainnet, eip155:8453
Paid lookup:   $0.002 USDC per /verify, $0.01 USDC for /verify/bulk up to 20 ids
Free trial:    3 successful /verify calls per wallet per ISO week
Docs:          https://invar402.com/llms.txt
```

## What was actually driven

Six routes answered keylessly on 2026-11-30, and the numbers below are copied from the responses rather than from the marketing page.

`/check?id=58` returned **`known: true`**, `last_status: "up"`, `sample_count: 5`, reason *"Reached on 5 of 5 probes"*, `price_usdc: "0.002"` and a pointer to `/verify?id=58`. The same call with a URL instead of an id returned unchanged behaviour for a service outside the catalog: **`known: false`**, `last_status: "unknown"`, reason *"Not in the rated catalog"*. A pre-check that can say "unknown" instead of "up" is the honest shape.

`/rankings` returned `data_version: 20261129T113652Z` and category totals with a paid-verified count beside each: **crypto-price 8,032 services, 30 paid-verified**; **fx 517 services, 15 paid-verified**. The top crypto-price entry carried `grade: "A"`, `trust_score: 96`, `delivery_status: "verified"`, `price_usdc: 0.001` and `recommendation: "proceed"`.

`/search?q=bitcoin` returned **5** rows and separated them by verification depth rather than by score: `verification_level: "paid"` on one result and `"quote_only"` on the rest. That distinction is the product: paid means the checker spent money and compared the payload, quote-only means it saw the price and nothing else.

`/preview` returned three samples in the full paid shape, one labelled `role: "best"`, each carrying the service description, price per call, trust score, grade, verdict, verification level and last-checked time.

`/mcp` was probed too, because the listing calls it an MCP server. A POST there answered **405 `method_not_allowed`**, and `/.well-known/oauth-protected-resource` answered **404**. So the MCP layer is the local wrapper package, not a hosted endpoint, and this guide says so rather than implying a remote connector.

## The free tier is a real tier

Most paid data services treat discovery as a loss. This one publishes six free routes that do the job an agent needs before it spends anything.

| Route | What it answers |
|---|---|
| `/check?url=` or `?id=` | In the catalog or not, last checked, coarse up or down, sample count, one reason |
| `/search?q=` | Keyword hits with grade, verification level and last checked |
| `/recommend?need=` | Ranked picks for a plain-language need |
| `/compare?id=`, `?q=` or `?category=` | Side-by-side price, grade and delivery, plus a value pick |
| `/leaderboard`, `/rankings` | Host-level means and per-category ranked services |
| `/history?id=&days=` | Daily grade, score, probe counts and delivery result |
| `/selfcheck?url=` | Unpaid seller check: reachability, 402 shape, x402 version, Bazaar pitfalls |

`/selfcheck` deserves a note because it is the route most likely to be used by someone who is not a customer. It makes one GET to a submitted endpoint, reports whether it answers 402 and with which x402 version, validates the `accepts` field, lists the common submission pitfalls (a description over 500 characters, a service name over 32, more than five tags, a missing output schema), and states plainly that it never pays. Ten checks per IP per hour, no storage.

History in the catalog begins **2026-11-24**, which is worth knowing before anyone reads a trend into a chart: this is a three-week-old measurement surface, not a three-year one.

## Three things to know before paying

**The grade is a delivery claim, not a security audit.** A means the checker paid the service and the payload matched reference data. It says nothing about what the service does with the request, whether it keeps logs, or whether its operator is trustworthy in any other sense.

**Verification depth travels with the row.** A grade without `verification_level` is half the story, and the free routes return the level precisely so a caller can tell a paid verification from a quote check. Ranking by grade alone will mix the two.

**The trial needs a signature, not an account.** Three `/verify` calls per wallet per ISO week, unlocked by an EIP-191 `personal_sign` over a message the site returns, then two headers on each call. No email, no password, and the vendor states that submitted URLs are not stored.

## Where it sits beside Signal Lab

The catalog already carries **Signal Lab**, which grades free data sources and hosted MCP servers with a 0 to 100 consensus score. The two answer different questions and are worth reading together rather than instead of each other. Signal Lab asks *is this source free, licensed and unbroken*. Invar402 asks *did this paid endpoint actually deliver what it sold, and at what price*. One is a directory with audits; the other is a meter on the pay-per-call economy.

## Why it earns an entry, at two stars

Two stars rather than three, and the reason is the wrapper rather than the idea. The repository behind the MCP layer was created **2026-11-29T21:44Z**, one day before this pass, with **zero stars**, a single owner and an MIT licence; the endpoint has no MCP transport of its own, so an agent reaches it through a local package or plain HTTP. The vendor's independence is asserted in its own words, with its own Bitcoin node named as one reference - plausible, unverified here, and labelled as such.

What earns the entry is the pattern. Agents are beginning to spend money per call, and the missing piece in every operator's risk model is a check that costs less than the mistake. A $0.002 verdict against a $0.001 API is that check, the catalog is real and countable, and the free routes mean an agent can decide whether to pay before it holds a wallet.
