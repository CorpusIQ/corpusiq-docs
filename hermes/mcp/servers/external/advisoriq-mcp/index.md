---
title: "AdvisorIQ MCP - Advisor CE and RIA Firm Data"
description: "Continuing education rules, deadlines and RIA firm data for US financial advisors."
category: Finance
stars: n/a (new listing)
added: 2026-10-06
source: "mcp.so feed (Oct 6, 2026 midday sweep)"
relevance: ★★
tags: [financial-advisors, compliance, continuing-education, ria, form-adv, finra, remote-mcp, keyless]
last_updated: "2026-12-26"
---

# AdvisorIQ MCP

**Remote MCP server (Streamable HTTP, read-only, no sign-in)** - continuing education rules and firm-level data for the US financial advice industry. AdvisorIQ tracks CE rules for 17 designations and IAR CE in the states that adopted it, and publishes Form ADV data on every US registered investment adviser, with official sources and checked dates on every answer.

```
Server type: Remote (Streamable HTTP)
Auth: None (read-only, no sign-in)
Endpoint: https://mcp.advisoriq.com
Tools: 19 read-only tools (CE requirements and calculator, IAR CE by state, deadlines, webinars and replays, research, RIA directory and rankings, planning figures and calculators, peer benchmark, advisor pay)
Pricing: Free to connect
Server version: 0.2.1
Built by: AdvisorIQ (advisoriq.com)
Registry: com.advisoriq/advisoriq (version 0.2.0, active)
```

## Why This Matters for Operators

Compliance questions have an ugly failure mode: an AI assistant answers from memory, and memory is wrong about deadlines, state rules and credit hours. AdvisorIQ's server is built as a citation machine instead - every figure carries the official source and the date it was checked, and the tools refuse rather than guess when a rule is not confirmed.

The surface covers both sides of the industry: the rules advisors must satisfy (17 designations - CFP, CIMA, CPWA, RMA, CIMC, CFA, ChFC, CLU, RICP, CAP, CASL, ChSNC, CLF, FSCP, TPCP, WMCP and DAFCP - plus state IAR CE and FINRA's Maintaining Qualifications Program) and the RIA market itself, from SEC Form ADV - firm search, a firm's full profile, national and state rankings, and market data on every registered investment adviser. It has grown into planning too: verified planning figures, a Roth conversion room calculator, Social Security claiming by age, federal estate tax exposure, a peer benchmark and BLS advisor pay data.

## Tools & Capabilities

The server lists 19 read-only tools:

| Area | Tools | What the agent can do |
|---|---|---|
| CE requirements | `ce_requirements`, `ce_calculate` | The rule per designation with source URL, quote and checked date, and what an advisor owes this cycle with the deadline and days left |
| State IAR CE | `iar_ce_state`, `iar_ce_states` | Whether one state requires CE for investment adviser representatives, and the full NASAA adoption map with the status this year |
| Deadlines | `compliance_deadlines` | Confirmed regulatory and CE deadlines between two dates |
| Education content | `upcoming_webinars`, `replays`, `search_research`, `get_article` | Webinars, published replays and AdvisorIQ research articles, summarised or in full |
| RIA directory | `search_ria_firms`, `get_ria_firm` | Find US registered investment advisers and read one firm's Form ADV figures by CRD number |
| Rankings and market data | `ria_rankings`, `ria_market_stats`, `ria_peer_benchmark` | National and state rankings, market stats, and a firm's assets and clients per advisory employee |
| Planning figures | `planning_figures`, `roth_conversion`, `social_security_claiming`, `estate_tax_exposure` | Verified planning figures by year with agency source, Roth conversion room, Social Security benefit by claiming age, federal estate tax exposure |
| Advisor pay | `advisor_pay` | BLS Occupational Employment and Wage Statistics for personal financial advisors |

## Installation

```bash
claude mcp add advisoriq --transport http https://mcp.advisoriq.com
```

No sign-in required. The server answers over Streamable HTTP and accepts protocol versions 2026-07-28, 2025-11-25, 2025-06-18 and 2025-03-26.

One transport gotcha from a live probe on 2026-12-26: the endpoint sits behind Cloudflare, and a request carrying a default Python user agent got HTTP 403 (error 1010, browser signature) while the same `initialize` with a browser user agent returned HTTP 200 with `serverInfo` advisoriq 0.2.1. A client whose user agent looks like a script may need one set.

## Configuration

```json
{
  "mcpServers": {
    "advisoriq": {
      "url": "https://mcp.advisoriq.com"
    }
  }
}
```

## Business Relevance

- **Advisors and compliance staff** check CE rules, deadlines and credit calculations with a citation instead of a search across four websites.
- **Firms** researching peers, competitors or acquisition targets read Form ADV profiles and rankings in the conversation.
- **Recruiters and consultants** in wealth management get firm-level market data on demand.
- **Anyone** preparing a licensing or registration question gets an answer that names its source and checked date.

## Integration with CorpusIQ

CorpusIQ reads the operator's own systems read-only; AdvisorIQ adds the regulatory and market layer around them. For advisory businesses, that means one conversation can hold both the firm's own numbers (from the connected stack) and the industry facts that surround them - who is registered, what rules apply, and what the rankings say - each with its source visible.

## Limitations

- US market only; the CE and Form ADV coverage does not extend to non-US regulators.
- Read-only: no filing, registration or submission actions.
- Refusals are deliberate - an error means the rule was not confirmed, not that the tool is broken.
- New listing: no track record in this catalog yet.

## FAQ

### Do I need an account?

No. AdvisorIQ's MCP server does not require authentication; connect with the endpoint URL directly.

### What is covered for continuing education?

CE rules for 17 designations (CFP, CIMA, CPWA, RMA, CIMC, CFA, ChFC, CLU, RICP, CAP, CASL, ChSNC, CLF, FSCP, TPCP, WMCP, DAFCP), state IAR CE in the jurisdictions that adopted it, and FINRA's Maintaining Qualifications Program, a CE calculator and compliance deadlines, each with the official source and checked date.

### Where does the firm data come from?

SEC Form ADV filings, surfaced as firm search, individual profiles, national and state rankings and market stats.

## See Also

- [MCP Servers Index](/hermes/mcp/servers/external/)
- [CorpusIQ Connectors](/hermes/mcp/connectors/)
- [X1 Wealth MCP - Cited Family Office Records](/hermes/mcp/servers/external/x1-wealth-mcp/)
- [Truthifi MCP - Verified Household Finance Records](/hermes/mcp/servers/external/truthifi-mcp/)
