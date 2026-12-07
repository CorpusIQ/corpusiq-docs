---
title: "VAT Number API - EU VAT Validation for Agents"
description: "Keyless MCP for EU VAT checks: live VIES lookup across 27 states plus Northern Ireland, with format and checksum checks for GB, CH, NO and AU."
category: "Finance"
stars: "n/a (hosted vendor endpoint, no key needed on the free tier)"
added: 2026-12-07
source: "chatmcp/mcpso issue #9126 (December 7, 2026 midday supplement); POST initialize, tools/list and four tools/call requests on https://vatnumberapi.com/mcp read 2026-12-07 at 18:03Z; registry record com.vatnumberapi/vat; vendor page and OpenAPI 3 document at https://vatnumberapi.com"
relevance: "★★★"
tags: [mcp, discovery, sweep, midday-supplement, vat, tax, compliance, vies, eu, validation, keyless, remote-mcp, invoicing]
last_updated: "2026-12-07"
---

# VAT Number API

**One tool that answers the question a finance team actually asks before an invoice is paid: is this VAT number real, and whose is it?** The answer comes back as a separate format verdict, a separate checksum verdict and a live VIES registry status with the company name and address the member state discloses. Keyless on the free tier, and when VIES is busy the tool returns the last live answer with the date it was taken instead of guessing.

```text
Server type:   Remote, Streamable HTTP (stateless, no session id issued)
Endpoint:      https://vatnumberapi.com/mcp
Auth:          none on the free tier; optional Pro key as Authorization: Bearer on 9 EUR/month
Tools:         1 (check_vat), read-only
Coverage:      VIES live for the 27 EU member states and Northern Ireland; format and checksum only for GB, CH, NO, AU
Quota:         20 checks per day per IP on the free tier, 5,000 per month on Pro
Registry:      com.vatnumberapi/vat
Publisher:     VAT Number API (vatnumberapi.com)
```

## The handshake, measured

`initialize` with no credential answered **200** as `vatnumberapi` version **1.0.0** on protocol **2025-06-18**, with no `Mcp-Session-Id` header issued. `tools/list` answered **200** with exactly **one** tool:

| Tool | What it returns |
|---|---|
| `check_vat` | `format_valid`, `checksum_valid`, `registry_status`, `name`, `address`, `from_cache`, `cached_at`, `retry_after_seconds` |

The single argument is `vat`, not `vat_number`. Calling the tool with `vat_number` returns `Missing argument: vat` as `isError: true` inside an HTTP **200** envelope. That is a correct refusal with a usable message, and it is also the one place this server is less forgiving than a schema-first client would expect.

## Four calls, four different answers

The interesting part of this surface is that it separates the three questions a compliance check is made of instead of collapsing them into a single yes.

**A French number with a live registry hit.** `check_vat` on `FR40303265045` returned `format_valid: true`, `checksum_valid: true`, `registry: "VIES"`, `registry_status: "valid"`, `name: "SA SODIMAS"` and `address: "11 RUE AMPERE\n26600 PONT DE L ISERE"`. It also returned `from_cache: true`, `cached_at: "2026-12-07T12:46:29Z"` and `live_error: "MS_MAX_CONCURRENT_REQ"` - the member state was busy at request time, so the tool served the last live answer with its timestamp rather than failing or inventing a status.

**A German number that is valid but anonymous.** `check_vat` on `DE811569869` returned `registry_status: "valid"` with `name: null` and `address: null`. Germany does not disclose them. The null is the registry's answer, not a missing field, which matters when an agent is asked to confirm a legal entity name.

**A number that fails before the registry.** `check_vat` on `FR00000000000` returned `format_valid: true`, `checksum_valid: false` and stopped there. No registry call, no status, no name. A refused check costs one of the twenty daily calls, so a client should format-check obvious junk first.

**A UK number after Brexit.** `check_vat` on `" GB 123 4567 89 "` returned `normalized: "GB123456789"` (spaces stripped), `format_valid: true`, `checksum_valid: false`, `registry: null` and `note: "Format and checksum only. No live registry lookup for this country."` The UK left VIES in 2021 and the response says so rather than implying the number is unregistered.

## Why this matters for operators

VAT validation is a small, unglamorous lookup that decides whether an invoice is payable, whether input VAT is recoverable and whether a customer is who they claim to be. Three things in this design are worth copying:

- **Format, checksum and registry are three different answers.** A number can be well-formed and still not exist, and a registry can be offline without the number being wrong.
- **A cached answer carries its date.** `from_cache` plus `cached_at` is the difference between a traceable answer and a guess; an agent can print "valid as of 12:46Z today" instead of "valid".
- **Normalisation is done for you.** Spaces, dots, the Greek `GR` to `EL` spelling and the `CHE` prefix are handled before the lookup, which removes the most common cause of false invalid results.

## Limits recorded

- One tool. This is a validator, not a VAT rate, return-filing or e-invoicing product; the e-invoicing and tax-filing shelves are carried elsewhere in this catalog.
- Free tier is **20 checks per day per IP address**, shared by anything else on the same egress address; Pro is **9 EUR/month** for **5,000 checks**.
- Results reflect what the national registry returns at request time. The vendor states this is not tax or legal advice.
- **DE and ES never return** name and address; VIES sends `---` and the API converts it to `null`.
- Live mode is EU plus Northern Ireland only. UK, Swiss, Norwegian and Australian numbers get format and checksum offline, never a registry status.
- Nothing was written; the tool is read-only and no account was created.

## FAQ

### Does VAT validation through this MCP server cost anything?

Not for occasional checks. The free tier covers **20 checks per day per IP address** with no key and the same data as Pro. Beyond that the vendor sells a **9 EUR/month** plan for **5,000 checks per month**, cancelled from the Stripe receipt link.

### Can an agent use it to confirm a company name for an invoice?

Only where the member state discloses it. France returned `SA SODIMAS` with a street address; Germany returned `null` for both fields while confirming the number is registered. Treat a null name as "the registry withholds this", never as "no such company".

### Why does the tool return a cached result instead of a live one?

VIES national servers answer `MS_MAX_CONCURRENT_REQ` under load. The API retries, and when the state stays busy it returns the last live answer for that number with `from_cache: true` and `cached_at`, so the caller can judge the answer's age and decide whether to retry later.
