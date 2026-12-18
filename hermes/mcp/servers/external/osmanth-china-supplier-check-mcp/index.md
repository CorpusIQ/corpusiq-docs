---
title: "Osmanth China Supplier Check MCP - USCC Format Screen"
description: "Two keyless tools screen a Chinese supplier's self-reported details: GB 32100-2015 credit-code checksum, domain age and email domain."
category: "Compliance"
stars: "listing via chatmcp/mcpso issue #10168, December 18, 2026"
added: 2026-12-18
source: "chatmcp/mcpso issue #10168 and the vendor site https://check.osmanth.com; https://check.osmanth.com/mcp answered keyless initialize 200 on 2026-12-18; four tool calls including a refused argument name driven the same day"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday, china, supplier, due-diligence, uscc, compliance, keyless]
last_updated: "2026-12-18"
---

# Osmanth China Supplier Check MCP

**Two free, keyless tools screen the identifiers a Chinese supplier gives about itself: the 18-character Unified Social Credit Code format via the GB 32100-2015 checksum, the website domain's age from RDAP, and whether the email domain matches. It states its own limit: this is not a registry lookup.**

```
Server type:   Remote, Streamable HTTP (local Node stdio option offered)
Endpoint:      https://check.osmanth.com/mcp
Auth:          None (keyless)
Tools:         2
Website:       https://check.osmanth.com/
Provider:      Guangxi Yangbei Enterprise Consulting Management Co., Ltd. (Osmanth)
Category:      Compliance
```

## The handshake, measured

A keyless `initialize` at `https://check.osmanth.com/mcp` answered **HTTP 200** on protocol **2025-06-18** as `osmanth-china-supplier-check` (title "Osmanth China Supplier Check (format + public-signal screen, not a registry)") version **1.0.0**. `tools/list` answered **HTTP 200** with **2** tools.

The server's instructions are unusually explicit about the boundary: it checks credit-code format and public domain and email signals only, does **not** query gsxt.gov.cn, Qichacha or Tianyancha, and a "valid" code only means the code is well-formed.

## The two tools

| Tool | Arguments | What it answers |
|---|---|---|
| `check_uscc_format` | `code` (required) | Validates the 18-character Unified Social Credit Code against the GB 32100-2015 checksum and decodes its parts |
| `screen_china_supplier_signals` | `code`, `site`, `email`, `years` | Runs the format check plus public-signal checks: domain age from RDAP, free-mail detection, domain match, and a verdict |

## What the data returned

**A valid code.** `check_uscc_format` with `91450100MA5QBRQL0Y` returned `valid: true` with no problems; decoded: authority "Market regulation (SAMR) - commercial entity", entity type "Enterprise (company)", admin code `450100`, province **Guangxi**, city **Nanning**, org code `MA5QBRQL0`; checksum expected `Y`, given `Y`, ok.

**A mistyped code.** Changing the last character to `X` returned `valid: false` with the problem "Checksum fails (last character should be \"Y\", not \"X\"). The code is mistyped or invented."

**The screen.** `screen_china_supplier_signals` with that code, `site: https://example.com`, `email: sales@example.com`, `years: 5` returned verdict **green**, an empty `redFlags` list and three `ok` lines: the code is structurally valid (registered in Nanning, Guangxi; Enterprise), the domain `example.com` was registered **1995-08-14** (31.3 years old), and the email domain matches the company website. `nextSteps` named four actions: match the code on gsxt.gov.cn against the business licence, never pay a differently named or personal bank account, check the business scope covers manufacturing, and search court enforcement records.

**No code given.** A screen with no credit code still returned `verdict: green` but a caution: "No credit code given. A real Chinese company can always show its 18-character Unified Social Credit Code ... Refusal is a red flag."

**The error path.** Calling `check_uscc_format` with the argument name `uscc` instead of `code` returned `isError: true`: "Missing required argument: code".

## The disclaimer, in the vendor's words

"Automated screen from public signals only. It cannot confirm that the code belongs to the company you are talking to, that the company is still active, or anything about product quality. Use it to decide whether to dig deeper."

## Surface details

The site offers a hosted endpoint and a zero-dependency Node stdio option at `https://check.osmanth.com/downloads/osmanth-supplier-check-mcp.mjs`. Docs: `/api/docs`, `/llms.txt`, `/openapi.json`, and an MCP descriptor at `/.well-known/mcp.json`. Support: support@osmanth.com.

## Where this earns its place

The catalog's other supplier check, [corpdex](/hermes/mcp/servers/external/corpdex-mcp/), reads 14 national registers and GLEIF and does not include China. This one covers the China-specific first question a buyer asks - is the 18-character code on the licence even a well-formed code? - plus domain-age and email-domain signals, and it is careful to say it is a screen and not a register lookup. Cheap to call, and honest about what it does not know.

## Verification

- `initialize` and `tools/list`: **HTTP 200** on 2026-12-18 on protocol 2025-06-18; **2** tools.
- Driven keyless: `check_uscc_format` twice (valid and mistyped), `screen_china_supplier_signals` twice (with and without a code), plus one refused argument name.
- Issued from chatmcp/mcpso issue **#10168**, filed 2026-12-18.

## Frequently asked

### Does Osmanth confirm that a company exists?

No. It confirms the code's format and public signals only, and says plainly that it does not query any Chinese company registry. Matching the code on gsxt.gov.cn is a `nextStep` the tool itself returns.

### What does the valid code tell you?

Four decoded parts: the authority, the entity type, the administrative division code (province and city) and the organisation code, and whether the GB 32100-2015 checksum matches.

### Do I need an API key?

No. A keyless `initialize`, `tools/list` and every tool call answered HTTP 200.

### Which signals does the screen check?

Credit-code format, website domain age from public RDAP, whether the email domain matches the website, and whether a free-mail address was given - against the supplier's own claims (including years in business).

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 18, 2026 (Midday)](/hermes/mcp/sweeps/sweep-december18-2026-midday)
- [corpdex MCP - Supplier Checks Across 14 Registers](/hermes/mcp/servers/external/corpdex-mcp/)
