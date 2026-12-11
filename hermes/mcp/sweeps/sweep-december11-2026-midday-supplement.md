---
title: "MCP Server Discovery - December 11, 2026 (Midday Supplement)"
description: "Midday supplement: the canonical flat save one new remote entry, thirteen fresh queue filings, and one keyless France and EU compliance server catalogued."
category: "Research"
added: 2026-12-11
source: "mcpservers.org sitemaps (fifteen numbered maps plus priority-servers and remote-mcp-servers, read 2026-12-11 at 18:00Z), the mcp.so feed, the chatmcp/mcpso issue queue, and the vendor endpoint of the catalogued server"
tags: [mcp, discovery, sweep, midday-supplement]
last_updated: "2026-12-11"
---

# MCP Server Discovery - December 11, 2026 (Midday Supplement)

**The 11:00 MST tick, one hour after the 10:00 midday sweep closed. A supplement owns only the delta since the pass before it, so this one read every surface again and found that the directory moved by exactly one entry: a new remote product in the remote-mcp-servers map whose own published endpoint does not resolve. The real find was in the queue, and it answers without a key.**

```
Window:        17:00Z (10:00 MST midday capture) to 18:00Z (11:00 MST supplement)
Canonical:     17 server-bearing maps all 200, 43,230 raw <loc>
Key set:       28,777 against 28,776 = 1 addition (clockwise), 0 removals
Stamps:        575 lastmod rows at or after the 10:04Z cutoff, a re-stamp wave to 16:57Z
Feed:          37 distinct slugs, flat against the 10:00 capture
Queue:         #9556 to #9568, 13 filings
Shipped:       1 server with a guide
```

## The canonical surface: one addition, and it has no endpoint

Seventeen server-bearing documents answered **200** for **43,230** raw `<loc>` (fifteen numbered shards plus `priority-servers` at 240 and `remote-mcp-servers` at 15). That raw total is **90 below** the 43,320 the midday capture read, which is duplicate re-serving settling, not a purge. The locale- and fragment-normalised key set came back at **28,777 against 28,776**: exactly **one addition and zero removals**, `remote-mcp-servers/clockwise`.

That entry is served under fifteen locale forms and collapses to one product. It could not be catalogued. The official registry has no record, the mcpservers.org detail route answers **403** by edge policy to this network, and the endpoint named on the vendor's own knowledge base and on three aggregators, `https://mcp.getclockwise.com/mcp`, has **no A or AAAA record**: an authoritative DNS query returns status 0 with no answer, while the parent domain `getclockwise.com` resolves and serves **200**. Clockwise is a real scheduling product and this is a genuine directory arrival, but a product whose published endpoint does not resolve is recorded as an arrival, not a ship.

**575** `lastmod` rows sit at or after the 10:04Z cutoff, carrying stamps the midday snapshot did not show, up to **2026-12-11T16:57:25Z**. Every one of them is a re-stamp of a page already held; the set diff, not the stamp count, is the arrival signal, and the set diff gave one addition. This is the same platform re-read that has been observed before and it is not a wave.

## The feed

The mcp.so feed answered **200** at **156,555 bytes**, the same size as the 10:00 capture, **37** card links over **37** distinct slugs and **30** stamps. The slug set is **identical** to the 10:00 capture: nothing in and nothing out in the hour. No feed arrival to triage.

## The queue: thirteen filings, one that answers

The queue ran **#9556 to #9568**, **13** filings, all bodies read in one authenticated call. Six (#9562 through #9567) are one **CancelYourSaas** vendor fleet of single-purpose tools (hookcut, slidecut, publishr, an SEO server, an AI detector, an x-mcp wrapper), the standing single-author-fleet class and held as one line. The rest decompose by class:

- **EU/FR 2026 B2B Compliance** (`#9557`) - shipped, see below. The only keyless remote in the batch.
- **NomadPoint** (`#9558`) - OAuth travel intelligence, held on the hosted-OAuth travel shelf.
- **nightskill** (`#9559`) - local Docker dev tooling, held on developer tooling.
- **Shapers** (`#9560`) - OAuth plus x402 USDC, a talent search surface, held on the crypto-payment and recruiting shelves.
- **Agentrooms** (`#9561`) - OAuth multi-agent collaboration, held on the agent-collaboration shelf.
- **IAAP** (`#9568`) - art photographers, out of the business-data scope.
- **headagent** (`#9556`) - local stdio agent router, developer tooling, held.

## Shipped: EU/FR B2B Compliance

[EU/FR B2B Compliance MCP](/hermes/mcp/servers/external/eu-b2b-compliance-mcp/) answers with no key: `initialize` **200** as `eu-b2b-compliance-api` **1.5.0** on protocol **2025-06-18**, twelve read-only tools, deterministic zero-LLM, and a SHA-256 receipt over every full payload. Eight tools were driven. `enrich_fr_company_live` resolved SIREN **552032534** to **DANONE** live from INSEE SIRENE with NAF **70.10Z** and derived VAT **FR27552032534**; `validate_eu_vat` on a wrong key returned `valid: false` with `Clé FR attendue 27 (reçu 40)`, reproducing the `(12 + 3 * (SIREN mod 97)) mod 97` arithmetic by hand; `validate_iban` passed a French SEPA IBAN; `calculate_fr_2026_fiscal` on EUR **100,000** returned the micro-BNC branch at a **72,000** net beside a capitalised SASU at **76,640** retained, under the LFSS 2026 parameters; `audit_eu_supplier_kyb` returned `REJECT` on the bad VAT key with a risk score of **45**; and `validate_facturx_xml` on a minimal CII invoice failed nine EN16931 clauses by name with `audit_facturx_2026` grading it **20** and `NON_COMPLIANT`. The combination of a live French company register, the 2026 fiscal engine and a Factur-X grader in one keyless endpoint extends the e-invoicing and KYB surfaces with a France-specific slice.

## Listings

CorpusIQ's own presence is unchanged this pass and was not re-measured, since the preceding midday of the same day carried the full listing check: both slugs in the fresh canonical, the official registry at **1.0.3** latest and active, the Anthropic connector watcher at 0 hits. Nothing here alters that.

## Held, with the shelf named

`clockwise` is a directory arrival held on the endpoint (unresolvable A/AAAA) and the OAuth scheduling class. The six-slug CancelYourSaas fleet, NomadPoint, nightskill, Shapers, Agentrooms, IAAP and headagent are held on the shelves named above. No hold in this pass was reversed.
