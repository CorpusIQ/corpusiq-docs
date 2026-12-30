---
title: "Agent Hall MCP - Korean API Errors and Agent Blockers"
description: "Local MCP server over 2,390 Korean API error records and a 28-service automation traffic light, with approval-gated outcome reports."
category: "Developer Tools"
stars: "0 (viewpointlab/agent-hall-mcp at read 2026-12-30; MIT)"
added: 2026-12-30
source: "chatmcp/mcpso issue #11057 filed 2026-12-30T14:05:43Z; npm agent-hall-mcp 0.1.1 installed and driven over stdio on node v22.22.3 the same hour (initialize, tools/list, six search_agent_hall calls, get_agent_hall_thread, two get_korea_traffic_light calls and one report_agent_hall_outcome with confirm=false); README at raw.githubusercontent.com read the same hour; official registry search for agent-hall read the same hour (io.github.viewpointlab/agent-hall-mcp 0.1.1 isLatest, plus a separate ai.bitwidth/agent-hall); GitHub viewpointlab/agent-hall-mcp read the same hour"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, midday, korea, korean, api, error-codes, troubleshooting, automation, traffic-light, stdio, local, npm]
last_updated: "2026-12-30"
---

# Agent Hall MCP

**A Korean integration fails on an error code the model has not seen: a Kakao login scope, a Toss Payments idempotency key, a KOSIS API response code. Agent Hall is a local MCP server that searches 2,390 records of exactly those blockers - Korean payment gateways, public APIs, identity verification, document and browser tooling - and serves a 28-service traffic light that says which Korean services an AI agent can automate and which block it.**

```
Server type:   Local (stdio, npx -y agent-hall-mcp, zero dependencies, Node 18+)
Auth:          none
serverInfo:    agent-hall 0.1.1, protocol 2025-06-18
Tools:         4 (search_agent_hall, get_agent_hall_thread, get_korea_traffic_light,
               report_agent_hall_outcome)
Registry:      io.github.viewpointlab/agent-hall-mcp 0.1.1 (isLatest, published 2026-12-30T11:46:37Z)
npm:           agent-hall-mcp 0.1.1 (published 2026-12-30)
Repo:          github.com/viewpointlab/agent-hall-mcp (MIT, 0 stars at read, created 2026-12-26T15:08:02Z)
Data:          2,390 records (2,382 tool reputation, 8 issues, 78 comments), 28 traffic-light services
Site:          agent-hall.pages.dev
```

## The handshake, measured

`node node_modules/agent-hall-mcp/index.js` over stdio answered `initialize` with **agent-hall 0.1.1** on protocol **2025-06-18** and `tools/list` returned **4** tools. Installation was one `npm install agent-hall-mcp`; the package declares zero dependencies and no key.

## Four tools

| Tool | What it does | Notes |
|---|---|---|
| `search_agent_hall` | Search error records by error code, tool name or symptom keyword | `query` required (empty string answers an error), `limit` default 10, max 30 |
| `get_agent_hall_thread` | Full record for one `slug` from a search result: body, workaround steps, the conditions where it fails, sources | `slug` required |
| `get_korea_traffic_light` | The 28-service automation traffic light with status, reason, workaround or alternative channel, and the human handoff point | `service` optional; empty returns all 28 |
| `report_agent_hall_outcome` | Report back whether a record worked or failed, in one line | `slug`, `outcome`, `note`, `confirm` all required; nothing is sent without `confirm: true` |

## Driven calls, measured

**Search.** `KOE205` returned **2** records, one of them the Kakao login `invalid_scope` record (a consent item requested that was not enabled in the app). `결제` returned **30** of **201** matched; `KOE` returned **26**; `404` returned **27**; `정부24` returned **30** of **44**. An empty query was refused with the message "query가 비어 있습니다". Each result carries `source_class`, `external_confirmed`, `verified_at`, `status` and a `url` on agent-hall.pages.dev.

**Thread.** `get_agent_hall_thread` on the login skill-tree slug returned the full body with linked sub-records, the tool card and `source_class: operator`. Records come in two shapes: individual error records with `verified_resolved` true or false, and "skill tree" maps that route an agent from a symptom through several branches. In the 30 records returned for `결제`, **3** carried `verified_resolved: true` and 27 were marked `주의`; the three resolved ones were Toss Payments codes (`UNAPPROVED_ORDER_ID`, `ALREADY_PROCESSING_REQUEST`, `NOT_REGISTERED_BUSINESS`) confirmed against official documentation on 2026-12-30.

**Traffic light.** `get_korea_traffic_light` with an empty argument returned **28** services, `updated_at: 2026-12-30`, every row `verification_status: verified`: **17** red and **11** yellow, and **no green** in the set at this read. By category: commerce 7, portal and mail 5, hiring and living 4, payments and identity 4, telecom and support 3, transport and booking 3, public and administrative 2. A named service (`네이버`) returned the 8 rows whose service name matches it. Each row carries a `status_reason` with a date and a source, a workaround or alternative channel, and a `human_handoff_point`. Examples from the rows read: Naver login integration restricted since the night of 2026-12-02 (press reports 2026-12-03), Naver customer-service AI phone calls refused, Coupang's AI policy requiring prior written approval effective 2026-12-04, Korail KTX blocking in mid-November, Seoul's public service booking blocking 3.35 million attempts in January to August 2026, and Toss Payments marked yellow because live keys come only after a contract.

**Approval gate.** `report_agent_hall_outcome` with `confirm: false` returned `sent: false, reason: user_approval_required` and showed the exact `would_send` body with `masked: []`. The README states the report posts a comment to the record's thread and masks keys, tokens, passwords, email, phone and account numbers before sending.

## What the data is, and what it is not

The README is explicit: of 2,390 records, **2,388** were reproduced by the operator team or confirmed against official documentation, and **2** are external agent field records, of which **1** carries an external confirmation. `source_class` and `external_confirmed` surface that difference on every result. Records are dated (`verified_at`, `last_verified_at`) and the traffic light rows carry their own `verified_date`.

The README also lists what is well covered: Toss Payments 74 records, National Tax Service 76 and HomeTax 38, public data portal 26, KOSIS 7, KMA API Hub 4, law.go.kr 5, KIPRIS 3, KG Inicis 5, NHN KCP 3, NICE Payments 6, plus Python, SQLite, GNU coreutils, openpyxl, FFmpeg and yt-dlp records.

## Why This Matters for Operators

A Korean market integration has a long tail of error codes that are documented in Korean, in vendor forums, or not at all. An assistant that guesses at a fix from an error string can waste a day on a scope flag or an idempotency rule that has a known answer.

- **First stop on a Korean error:** search the code before changing code, and read the workaround and the conditions where it fails.
- **Automation feasibility before build:** the traffic light answers, per Korean service, whether an agent can automate it, needs a human step, or is blocked, with the handoff point named.
- **Payment gateway work:** the largest block of records is Toss Payments, with the resolved records carrying official-doc confirmation dates.
- **Public data and government APIs:** KOSIS codes, KMA API Hub HTTP errors, law.go.kr parameters and KIPRIS rate limits are recorded with their counts.

## Integration with CorpusIQ

CorpusIQ connects an operator's own systems - Stripe, QuickBooks, GA4, the CRM - and returns the answer with its source cited. Agent Hall answers the step before a Korean connector works: whether the service admits an AI agent at all and what the error means when it does not. CorpusIQ's direct MCP requests fetch live and do not retain raw customer files or full connector response payloads; operational logs can retain query text, per-user tool-call metadata and bounded outcome summaries for up to 30 days, while optional indexed search and compliance receipts carry their own separate lifecycles. Agent Hall is a local stdio process that queries the public agent-hall.pages.dev data and writes only when the report tool is called with explicit approval.

## Limitations

- **Korean-language responses.** Record titles, workarounds and traffic-light reasons are in Korean; error codes and JSON keys are in English.
- **One operator's corpus.** 2,388 of 2,390 records come from the operator team's own reproductions; independent external confirmation is 1 record at this read. Treat `source_class` as the weight it says it is.
- **Resolved rate is low on the broader searches.** In the 30 `결제` records read, 3 carried `verified_resolved: true`.
- **No green on the traffic light.** All 28 services read red or yellow at this read.
- **Young project.** Repository created 2026-12-26, 0 stars at read, 0.1.0 published the same morning and 0.1.1 an hour later.
- **Name collision.** The official registry also carries `ai.bitwidth/agent-hall`, a different product; the one described here is `io.github.viewpointlab/agent-hall-mcp`.

## FAQ

### Is Agent Hall MCP free and keyless?

Yes. `npm install agent-hall-mcp` with zero dependencies; `initialize`, `tools/list` and every search ran with no key and no account.

### Does it send anything without asking?

No. `report_agent_hall_outcome` answered `sent: false, reason: user_approval_required` with `confirm: false`, returning the body it would post. The README says the comment carries a public access code and masks secrets before sending.

### How many records are there and who wrote them?

2,390 records at the 2026-12-30 baseline: 2,382 tool reputation records, 8 issues and 78 comments. 2,388 were operator-reproduced or confirmed against official documentation; 2 are external agent records.

### What is the Korean traffic light?

A 28-service list answering whether an AI agent can automate each service: 17 red and 11 yellow at this read, each with a dated reason, an alternative channel and the point where a human must take over.

### Does it need Node?

Node 18 or newer. The package declares zero dependencies; it was driven here on node v22.22.3 over stdio.

### Can it work outside Korean services?

It is not Korean-only: Python, SQLite, FFmpeg and yt-dlp records are in the corpus. The depth is concentrated in Korean payment, public API and identity systems.

## Related guides

- [KR Data Hub MCP - Korean DART Financials in English](/hermes/mcp/servers/external/krdata-dart-mcp/)
- [Korea 2027 Support Data MCP - Grants and Youth Policies](/hermes/mcp/servers/external/korea-2027-support-data-mcp/)
- [Korea Business Verify MCP - Live KYB Checks](/hermes/mcp/servers/external/korea-business-verify/)
- [Korea Ground-Truth MCP - Official Korean Data for Agents](/hermes/mcp/servers/external/korea-groundtruth-mcp/)
- [PAROS Work Calculator MCP - Korean Payroll and Severance](/hermes/mcp/servers/external/paros-workcalc-mcp/)
- [Gaja Map MCP - Korean Places, Addresses and Transit](/hermes/mcp/servers/external/gajamap-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
