---
title: "LLCformation.cc: US LLC and C-Corp Fees, Sourced"
description: "Five keyless tools over verified 2027 US LLC and C-corp state fees, annual reports and franchise taxes, with head-to-head state and service comparisons."
category: "Finance"
stars: "n/a (hosted, keyless, no account, CC-BY-4.0 data)"
added: 2026-12-05
source: "https://llcformation.cc/api/mcp probed on 2026-12-05 at 03:20 MST with a keyless initialize and tools/list, five tools/call calls driven (Wyoming and Delaware costs, the cheapest-state list, a two-state comparison and the service comparison) and one deals call; https://llcformation.cc/.well-known/mcp/server-card.json read the same hour; registry cc.llcformation/us-llc-fees 1.0.0 published 2026-12-04T12:22:12Z; mcpservers.org listing founden-bot/us-state-llc-fees"
relevance: "★★★"
tags: [mcp, discovery, sweep, night, incorporation, llc, formation-fees, state-fees, non-us-founder, remote-mcp]
last_updated: "2026-12-05"
---

# LLCformation.cc

**Every state charges something different to start a company and to keep it open, and this server returns the difference as a number with the state's own fee schedule behind it: all fifty states plus DC, the filing fee, the annual report, the minimum franchise tax, year one and five years, each line carrying a quote and an official source URL.**

The catalog could price a business before and after formation but not the formation itself. ExitValue.ai reports what a company in an industry sells for, AllClear Lending names who funds it, After All Taxes computes what the owner keeps, and the property and credit entries read a company once it exists. None of them answered the first question a new operator asks, which is what the paper costs and what it costs again every year after that.

```
Server type:   Remote, Streamable HTTP, protocol 2025-03-26
Endpoint:      https://llcformation.cc/api/mcp
Auth:          none (server card declares authentication.required false, type none)
Registry:      cc.llcformation/us-llc-fees 1.0.0, published 2026-12-04T12:22:12Z
Announced as:  llcformation-cc 1.1.0, five tools
Server card:   /.well-known/mcp/server-card.json answers 200
License:       CC-BY-4.0, OpenAPI at /api/v1/openapi.json, docs at /llms.txt
Coverage:      fifty US states and the District of Columbia
```

## The handshake, measured

A keyless `initialize` answers **200** in plain JSON as `{"name": "llcformation-cc", "title": "LLCformation.cc US LLC & C-Corp Fee Calculator", "version": "1.1.0"}` on protocol **2025-03-26**, and no session header is issued, so the surface is stateless from the client's side.

A keyless `tools/list` answers **200** with **five** tools and their full input schemas. The server card carries the same five names, `authentication.required: false`, the `CC-BY-4.0` license, the OpenAPI document address and a repository at `github.com/founden-bot/us-state-llc-fees`, so the declared surface and the served surface agree.

## The five tools

| Tool | Arguments | What comes back |
|---|---|---|
| `get_state_llc_cost` | `state` (name, slug or two-letter code), `entity` (`llc` default, or `corp`) | filing fee, annual report, minimum franchise tax, year-one and five-year state totals, five-year total with the cheapest registered agent, a `fee_lines` array with a quote and an official source URL per line, `every_fee_confirmed` and a `read_on` date |
| `compare_two_states` | `state_a`, `state_b`, `entity` | both state blocks side by side, the five-year difference in dollars and which state is cheaper |
| `get_cheapest_llc_states` | `limit` (default 10, max 49) | ranked states by five-year cost, each with filing, annual and five-year-with-agent totals |
| `compare_formation_services` | `state`, `entity`, `has_ssn` | formation services with year-one, renewal and five-year totals, a non-US founder flag and an EIN-without-SSN column |
| `get_formation_deals` | `service` (optional slug) | live sales with the regular price, the sale price and the end date, plus the promo-code checks hub |

## What was driven

**Wyoming LLC, the fee schedule read line by line.** `get_state_llc_cost` on `wyoming` returned a **$100** filing fee quoted from `sos.wyo.gov/Business/docs/BusinessFees.pdf`, an annual report at **$0** whose quote is the anniversary-month rule, and an annual report license tax at **$60**, quoted as the greater of **$60** or **0.0002** of the assets located and employed in Wyoming. Year one **$160**, five years **$400**, five years with the cheapest registered agent **$895** at **$99** a year, `every_fee_confirmed: true`.

**Delaware, and where the two entity types diverge.** A Delaware LLC returned a **$110** Certificate filing fee, an annual LLC tax of **$400** owed every year whatever the income and due June 1, year one **$510** and five years **$2,110**. A Delaware C-corp on the same tool returned a **$109** incorporation fee from the August 2026 fee schedule, a **$50** annual report, a **$175** minimum franchise tax under the Authorized Shares Method, year one **$334** and five years **$1,234**. The `read_on` date on that state block is **2026-11-30**, six days older than the rest of the surface, which the guide records rather than averages away.

**The comparison an operator actually asks for.** `compare_two_states` on Wyoming against California for an LLC returned **$100 / $60 / $160 / $400** for Wyoming against **$90 / $810 / $900 / $4,140** for California, a five-year state-fee difference of **$3,740** with Wyoming named cheaper. California's **$800** annual minimum is the line that produces it, and both states return `every_fee_confirmed: true`, so the diff is between two fully sourced blocks rather than a sourced block and an estimate.

**The cheapest five years.** `get_cheapest_llc_states` with `limit: 5` ranked **Arizona**, **Mississippi** and **Missouri** level at the top: **$50** to file, **$0** a year, **$50** over five years and **$545** with the cheapest agent, `read_on: 2026-12-04`. The tool states that it excludes jurisdictions with unconfirmed fees, so this is a ranking of the confirmed set rather than of all fifty states.

**Services and deals.** `compare_formation_services` on Wyoming for a founder without an SSN returned a `form_5472_note` beside the prices: a US single-member LLC wholly owned by a foreign person and disregarded for federal income tax generally files Form 5472 with a pro forma Form 1120 for a tax year with a reportable transaction with a related party. `get_formation_deals` returned a live **doola** Starter sale at **$193** from **$297** and a Tax and Compliance sale at **$1,299** from **$1,999**, both ending **2026-12-07**, `read_on: 2026-12-05`.

## Two measured defects, and the field to trust instead

`compare_formation_services` describes itself as comparing **20** US formation services. Every call made in this pass returned **10** rows: Wyoming, California, Texas and New Mexico, each with and without an SSN, all ten. A client that quotes "twenty services compared" would be repeating a description the endpoint does not honour, and the guide records the count as measured rather than advertised.

The same tool returns a `detail_url` on `llcformation.cc` for each service, which is the commercial layer of the site, while the state fee lines carry the government URL behind the figure. The two are separate and should be read separately: a state number can be checked at `sos.wyo.gov` or `corpfiles.delaware.gov` in one click, and a service ranking cannot be checked anywhere except by reading each service's own pricing page.

## Why it earns an entry

It is the only surface here that answers what a company costs to exist in a named state, it answers with the state's own document behind every line, and it does so without a key, an account or a card. The five-year totals turn a fee list into a decision: the difference between Wyoming and California for an LLC is **$3,740** over five years, which is the number that decides where a small company with no physical presence registers. The non-US founder path is a real one rather than an afterthought, with the Form 5472 note attached to the same record as the price.

## Limits recorded

- **Every figure carries a date.** The state blocks read **2026-11-30** and **2026-12-04** in this pass, and Delaware's block was a week older than the rest. Re-read the `read_on` field before quoting a total.
- **The cheapest-state list covers confirmed jurisdictions only**, and its own limit is 49, so it is a ranking of the checked set rather than of all fifty states.
- **Service prices are third-party list prices plus sales**, and the sale windows expire: the two doola sales read here end **2026-12-07**.
- **The service comparison is the site's commercial surface.** The fee data is CC-BY-4.0 with a government source per line; treat the service ordering as a pointer to each service's own page.
- **Not tax or legal advice.** The Form 5472 note describes a filing rule in one sentence and does not assess a particular owner's situation.
- **Nothing beyond the read path was tested.** There are no write tools, no account and no state filing integration on this endpoint, which is also why there is nothing that can be broken by an agent.

## Connect it

```
claude mcp add --transport http llcformation https://llcformation.cc/api/mcp
```

Or in a JSON client:

```json
{
  "mcpServers": {
    "llcformation": {
      "type": "http",
      "url": "https://llcformation.cc/api/mcp"
    }
  }
}
```

No header, no key and no account on any of the five tools, so the same block works in an agent, in CI and on a laptop.

**See also:** [ExitValue.ai MCP - M&A Multiples by Industry](/hermes/mcp/servers/external/exitvalue-ai-mcp/), [AllClear Lending MCP - Named Lenders by Industry and State](/hermes/mcp/servers/external/allclear-lending-mcp/), [QuickBooks MCP Server](/hermes/mcp/servers/external/quickbooks-mcp/)
