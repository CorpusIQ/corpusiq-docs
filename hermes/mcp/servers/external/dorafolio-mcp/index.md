---
title: "DoraFolio MCP - Validate EU DORA Register of Information"
description: "Validates a DORA Register of Information payload against the 2024/2956 tables, with GLEIF LEI lookups and EBA rule explainers."
category: "Compliance"
stars: "mcpservers.org canonical addition, December 19, 2026"
added: 2026-12-19
source: "mcpservers.org canonical addition (servers/17, 2026-12-19) and https://dorafolio.zybric.com/mcp initialized, listed and driven on 2026-12-19; dorafolio.zybric.com/pricing read the same day; Official MCP Registry io.github.coobeet/dorafolio 1.0.0 isLatest"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, compliance, dora, eba, xbrl, gleif, lei, eu, remote]
last_updated: "2026-12-19"
---

# DoraFolio MCP

**Check an EU DORA Register of Information payload against the 15 EBA ITS 2024/2956 templates before an NCA filing, look up GLEIF LEIs and read EBA rule explanations. Three tools answer without an account; the account tools need OAuth 2.1.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://dorafolio.zybric.com/mcp
Auth:          None for the free tools; OAuth 2.1 for account tools
Tools:         5 (validate, GLEIF lookup, EBA explainer, saved registers, audit ledger)
Registry:      io.github.coobeet/dorafolio 1.0.0 (Official MCP Registry, isLatest)
Category:      Compliance
```

## The handshake, measured

`initialize` at `https://dorafolio.zybric.com/mcp` answered **HTTP 200** on protocol **2025-06-18** as `DoraFolio MCP` **1.0.0**. The `instructions` string says the server covers EU DORA Register of Information (ITS 2024/2956) validation, GLEIF LEI lookups and EBA rule explanations, and that free tools work anonymously while account tools require OAuth 2.1. `tools/list` answered **HTTP 200** with **5** tools; all five are marked read-only.

## Five tools

| Tool | What it does |
|---|---|
| `validate_dora_roi` | Validate a Register of Information payload as xBRL-CSV files or as table rows across B_01.01 to B_99.01, returning NCA rule violations with severities and repair hints |
| `lookup_gleif_lei` | Validate a 20-character ISO 17442 LEI and query the official GLEIF API for status, jurisdiction and registration dates with a DORA B_05.01 readiness note |
| `explain_eba_dora_error` | Explain an EBA rule code or table code with a quick answer, broken and fixed examples, a remediation checklist and the NCA context |
| `list_dora_registers` | List saved DoraFolio registers (OAuth required: 401 without a token) |
| `get_dora_audit_ledger` | Read the DoraFolio audit ledger (OAuth required) |

## A payload driven: three blocking checks on a one-table test

`validate_dora_roi` with a single `B_01.01` row returned **HTTP 200** with `ok: true`, verdict **WILL BE REJECTED**, **3** blocking diagnostics, **1** warning and **3** passed checks:

- **Error 808 (blocking)** in `FilingIndicators.csv`: 14 of the 15 required templates are omitted (B_01.02, B_01.03, B_02.01, B_02.02, B_02.03, B_03.01, B_03.02, B_03.03, B_04.01, B_05.01, B_05.02, B_06.01, B_07.01 and B_99.01).
- **Error 714 (blocking)** twice on `parameters.csv`: missing `entityID` parameter and missing `refPeriod` parameter, with guidance to use a namespace-prefixed 20-character LEI and an ISO date.
- **INFO-CONTAINER (warning)**: the source was uploaded without an xBRL-CSV .zip container (META-INF/reportPackage.json, reports/report.json, reports/parameters.csv and reports/FilingIndicators.csv).

A GLEIF lookup for `529900T8BM49AURSDO55` returned **Ubisecure Oy** of **FI**, entity status **ACTIVE**, registration status **ISSUED**, initial registration 2016-08-04, last update 2026-06-09, next renewal 2027-06-28, and a B_05.01 readiness note marked **ready**. `explain_eba_dora_error` with `query: B_01.01` returned the supported rule-code list and 15 template codes, with an Error 808 guide whose quick answer states that all 15 templates (B_01.01 through B_99.01) must be declared lowercase `reported=true`, including empty tables, in UTF-8 CSV without BOM. The guide names the NCAs that enforce it strictly, including CSSF eDesk, BaFin MVP and ACPR OneGate.

The two account tools returned the JSON-RPC error `-32001` with the message that the tool requires OAuth 2.1 authentication.

## Plans and pricing

Read on `https://dorafolio.zybric.com/pricing` on 2026-12-19 (native EUR, self-serve):

- **Free validator: 0 EUR forever**, browser-local pre-check.
- **Filing Pass: 279 EUR/yr** for one legal entity, with xBRL-CSV auto-repairs, board and auditor PDF certificates and an Article 28(3) audit ledger.
- **Pro Continuous: 799 EUR/yr** for up to 5 legal entities.
- **Consultancy: 1,999 EUR/yr** for up to 25 client entities (about 79.96 EUR per client entity) with white-label PDF certificates.
- The page states the 2027 filing window: reference date 31 December 2026, CSSF eDesk open 18 January to 31 March 2027.

## Where this earns its place

EU compliance entries in the catalog coach frameworks ([ISMS Copilot](/hermes/mcp/servers/external/isms-copilot-mcp/), which lists DORA among its frameworks) and EU regulation explainers ([EU AI Act Explorer](/hermes/mcp/servers/external/eu-ai-act-explorer-mcp/)). DoraFolio is the first server aimed at the DORA Register of Information filing itself: deterministic checks against the ITS 2024/2956 table set and the EBA error codes, GLEIF LEI validation tied to the B_05.01 fields, and an anonymised free validator that needs no upload of the payload. For a financial entity or an advisor running the annual register, it turns a rejected NCA upload into a list of blocking rule codes with repair hints.

## Verification

- `initialize` and `tools/list`: **HTTP 200** on 2026-12-19 at `https://dorafolio.zybric.com/mcp`; `serverInfo` `DoraFolio MCP` 1.0.0, protocol 2025-06-18, **5** tools.
- `validate_dora_roi` test payload: **HTTP 200**, `ok: true`, verdict WILL BE REJECTED, 3 blocking (Error 808, Error 714 twice), 1 warning (INFO-CONTAINER), 3 passed.
- `lookup_gleif_lei` on 529900T8BM49AURSDO55: **HTTP 200**, Ubisecure Oy, FI, ACTIVE, ISSUED.
- `explain_eba_dora_error` on B_01.01: **HTTP 200**, listed the rule codes and the 15 template codes.
- `list_dora_registers` and `get_dora_audit_ledger`: JSON-RPC `-32001`, OAuth 2.1 required.
- Official MCP Registry `io.github.coobeet/dorafolio` 1.0.0 `isLatest`.
- No account was created; every call used the free anonymous tools.

## Frequently asked

### Do I need an account to validate a register?

No. `validate_dora_roi`, `lookup_gleif_lei` and `explain_eba_dora_error` answered anonymously. The two account tools require an OAuth 2.1 token.

### What does Error 808 mean here?

The EBA rule that all filing indicators must be sent as true: every one of the 15 ITS 2024/2956 templates has to be declared with lowercase `reported=true`, including empty tables, which are submitted as header-only CSV files.

### Does a valid LEI check the whole register?

No. `lookup_gleif_lei` checks the LEI against GLEIF and adds a B_05.01 readiness note; the table content still has to pass `validate_dora_roi`.

### What does the free tier include?

The free browser-local validator, 0 EUR forever, covers pre-submission checks. Paid plans add auto-repairs, certificates, the audit ledger and multi-entity monitoring.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 19, 2026 (Night)](/hermes/mcp/sweeps/sweep-december19-2026-night)
- [ISMS Copilot MCP](/hermes/mcp/servers/external/isms-copilot-mcp/)
- [EU AI Act Explorer MCP](/hermes/mcp/servers/external/eu-ai-act-explorer-mcp/)
- [CRAVigil MCP](/hermes/mcp/servers/external/cravigil-mcp/)
