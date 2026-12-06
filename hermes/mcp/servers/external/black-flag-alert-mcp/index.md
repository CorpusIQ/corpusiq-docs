---
title: "Black Flag Alert - UK Company Credit Risk, Scored"
description: "Six tools over 5.1 million England and Wales companies: an R-Score, five years of financials, CCJs, charges, winding-up activity and a credit exposure figure."
category: "Finance"
stars: "n/a (hosted; initialize and tools/list answer keyless, every tool call needs an API key)"
added: 2026-12-04
source: "https://blackflagalert.com/api/mcp probed on 2026-12-04 at 21:35 MST with initialize and tools/list keyless and tools/call twice without a key; https://blackflagalert.com/.well-known/mcp/server-card.json read the same hour; registry com.blackflagalert/mcp 1.1.0; repository README at raw.githubusercontent.com/lorquaid/black-flag-alert-mcp; chatmcp/mcpso filing #8880"
relevance: "★★★"
tags: [mcp, discovery, sweep, evening, credit-risk, insolvency, ccj, companies-house, uk, kyb, remote-mcp]
last_updated: "2026-12-05"
---

# Black Flag Alert

**Credit risk on the register itself. Every limited company in England and Wales is scored 0 to 100 on what it filed, when it filed it, what it owes, what is charged against it and who has taken it to court - so the question "should we extend this business credit" is answered by a number that sits beside the filing history it was built from.**

The catalog already carries registries that read company records: FileClerk reports UK filing deadlines and filed figures, Ares reads the Czech register, Velarion reads compensation from SEC proxy filings. Black Flag Alert is the first surface here that turns those records into a **risk decision**, with a suggested exposure per company.

```
Server type:   Remote, Streamable HTTP, protocol 2025-06-18
Endpoint:      https://blackflagalert.com/api/mcp
Local variant: bfa-mcp on PyPI, stdio, BFA_API_KEY
Auth:          Bearer token or X-API-Key header on tool calls
Registry:      com.blackflagalert/mcp 1.1.0
Announced as: black-flag-alert 1.2.0, six tools
Coverage:      England and Wales, 5.1 million companies, about 3.64 million scored
Sources:       Companies House filings, High Court and London Gazette winding-up petitions, CCJs, charges
```

## The handshake, measured

A keyless `initialize` answers **200** as `{"name": "black-flag-alert", "version": "1.2.0"}` on protocol **2025-06-18**, and its instructions string states the design in the server's own words: *England & Wales company credit-risk intelligence (5.1M companies, R-Score 0-100). Call search_companies first if you only have a company name.* It also names the trial route: *Tool calls require an API key via Authorization: Bearer or X-API-Key (instant free 14-day trial key).*

A keyless `tools/list` answers **200** with **six** tools and their full input schemas, which is enough to write the tool table below without a credential.

The server card at `/.well-known/mcp/server-card.json` answers **200** and declares the transport, the endpoint, `authentication.required: true` with schemes `bearer` and `apiKey`, `Authorization` as the header and `X-API-Key` as the alternate, plus the protected-resource metadata address.

**One defect recorded rather than smoothed.** `tools/call` without a key did not return a clean refusal. Two attempts on the risk-narrative tool ended in a **502 after 30.1 seconds**, and the edge answered nothing at all on a third. A client that reads a 502 as "server broken" rather than "you need a key" will send the user down the wrong path, and the fix is cheap: a 401 with `WWW-Authenticate`, which is what the registry metadata already promises. The public marketing pages (`/developers`, `/pricing`, `/`) also answered nothing at three points during the sweep while the MCP endpoint and the server card stayed up, so the site was flapping independently of the server.

## The six tools

| Tool | Arguments | What comes back | Metering |
|---|---|---|---|
| `search_companies` | `query`: a name or number | up to 20 matches with `company_number`, name, status and R-Score | free |
| `get_company` | `company_number`: 8 characters | R-Score, risk band, five years of financials, filing history, charges, CCJs, directors, active alerts, suggested credit exposure and a plain-English narrative | calls |
| `get_risk_narrative` | `company_number` | the plain-English risk summary only, with no external credit fetch, described as the cheapest call | calls |
| `get_contacts` | `company_number` | SMTP-validated email addresses, phone and website domain | contact lookups, metered separately |
| `batch_enrich` | `company_numbers`: up to 50 | per company: status, R-Score, overdue flags, charges, CCJs, net assets and suggested exposure, with `found: false` for unknown numbers | calls |
| `usage` | none | the key's rolling 24-hour calls, allowed calls and contact lookups used | free |

The `batch_enrich` schema states its own coverage rule: SC, NI, R, FC and OE prefixed numbers come back with `coverage: out_of_coverage` because the company is registered outside England and Wales. A batch endpoint that says "this input was never covered" is more useful than one that returns an empty row.

## What was and was not driven

The read path was measured; the data path was not, because it needs a key and creating an account on a vendor is not something this sweep does. What is on record from the vendor's own documentation, and labelled as the vendor's example rather than a measurement:

> A credit question about a named UK company resolves through `search_companies` to an 8-character number, then `get_company` returns a score and an exposure - the README's worked example reads **R-Score 93.87, Very Low risk, no CCJs, no outstanding charges, net assets £254K, suggested credit exposure £24,000**.

Treat that figure as the vendor's demo, not as an answer this catalog reproduced.

The trial terms are stated on the README and were not exercised: **14 days, 100 calls plus 20 contact lookups per 24 hours, no card**, key returned by `POST /api/v2/signup` with an email address.

## Why it earns an entry next to the registries already here

Three surfaces already in the catalog read companies and none of them answers a credit question. FileClerk tells you what a company must file and when, with each deadline carrying the rule behind it. Ares reads one country's register including its insolvency register. Velarion reads executive compensation from proxy statements. Black Flag Alert is the one that aggregates the negative events - CCJs, charges, winding-up petitions, late filing - into a single score and puts a **suggested exposure** beside it, which is the number a credit controller, a supplier or a factoring desk actually argues about. UK coverage only, and the tool says so at the batch boundary.

## Limits recorded

- **England and Wales only.** SC, NI, R, FC and OE prefixed numbers return `out_of_coverage`, and Scotland, Northern Ireland and overseas registrations are not scored.
- **About 3.64 million of 5.1 million companies carry an R-Score**; the rest are unscored, and the guide does not claim a score for them.
- **Every tool call needs a key.** Discovery is open, execution is not.
- **`tools/call` without a key returned 502 after 30 seconds on both attempts** rather than a 401, and one attempt answered nothing.
- **The public site flapped during the sweep** while the MCP endpoint stayed up, so a vendor-page status check is not a server check.
- **Version drift, recorded not reconciled:** the registry publishes **1.1.0** while the endpoint announces **1.2.0**.
- **Read-only.** Every tool reads; nothing in the six-tool surface writes to the register.

## Connect it

```
claude mcp add --transport http black-flag-alert https://blackflagalert.com/api/mcp --header "Authorization: Bearer <key>"
```

Or in a JSON client:

```json
{
  "mcpServers": {
    "black-flag-alert": {
      "type": "http",
      "url": "https://blackflagalert.com/api/mcp",
      "headers": { "Authorization": "Bearer bfa_live_..." }
    }
  }
}
```

Locally, without the remote endpoint:

```bash
uv tool install bfa-mcp
```

```json
{
  "mcpServers": {
    "black-flag-alert": {
      "command": "bfa-mcp",
      "env": { "BFA_API_KEY": "bfa_live_..." }
    }
  }
}
```

**See also:** [FileClerk MCP - UK Company Deadlines and Filed Figures](/hermes/mcp/servers/external/fileclerk-mcp/), [Ares MCP - The Czech Business Register](/hermes/mcp/servers/external/#ares-mcp-new) in the external server catalog
