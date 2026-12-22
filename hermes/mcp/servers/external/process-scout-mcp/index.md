---
title: "Process Scout MCP - 102 Business Processes in Chat"
description: "Keyless read-only Gami Lab server maps a company against 102 business processes in 8 areas with a five-question chat diagnosis and draft-only outreach."
category: "Business Intelligence / Process Mapping"
stars: "n/a (hosted vendor server; registry 1.0.0 published December 6, 2026)"
added: 2026-12-22
source: "chatmcp/mcpso issue #10455 (Process Scout, December 22, 2026 night sweep); https://mcp.gamilab.ai/mcp initialized and driven keylessly on 2026-12-22 (initialize, tools/list, twelve tools/call requests); Official MCP Registry ai.gamilab/process-scout 1.0.0 read the same day; https://gamilab.ai/process-scout/ read the same day"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, business-processes, process-mapping, operations, keyless, read-only]
last_updated: "2026-12-22"
---

# Process Scout MCP

**A company's own processes are rarely written down, and the assistant that is supposed to help run them cannot see what was never documented. Process Scout maps a company against a catalog of 102 standard business processes through a five-question chat diagnosis, names the area where work is stuck, and returns copy-paste questions for a teammate. It is stateless, read-only and needs no key.**

```
Server type:   Remote, Streamable HTTP (stateless)
Endpoint:      https://mcp.gamilab.ai/mcp
Auth:          none (public, read-only)
Tools:         5 keyless
Protocol:      2025-03-26 at initialize
Server:        company-process-map (title Process Scout) 1.0.0
Registry:      ai.gamilab/process-scout 1.0.0 (Official MCP Registry)
Category:      Business Intelligence / Process Mapping
Website:       https://gamilab.ai/process-scout/
Repo:          https://github.com/gamilab-ai/process-scout
```

## The handshake, measured

`initialize` at `https://mcp.gamilab.ai/mcp` answered **HTTP 200** in `application/json` on protocol **2025-03-26** as `company-process-map`, title **Process Scout**, version **1.0.0**, with no session header and no credential. `tools/list` answered **200** with **5** tools, every one annotated `readOnlyHint: true` and `destructiveHint: false`.

The server's own instructions read: maps 102 business processes across 8 core areas in Polish or English using a 5-question chat diagnosis, strictly read-only and stateless, never uploads company files, never edits files, and never sends emails. Every tool schema carries an optional `channel` field restricted to a closed list (`anthropic`, `openai`, `direct`).

## Five tools, all keyless

| Tool | Read-only | What it does |
|---|---|---|
| `list_process_areas` | yes | Returns the 8 areas and, with `include_processes: true`, the id, name and one-line reason for all 102 processes (catalog v1.8.0 read this pass). |
| `get_process_guide` | yes | Returns the documentation guide for one process: why it matters, typical owner, inputs and outputs, common gaps and the 8 `PROCESSES.md` fields. Accepts a process id, or plain words in English or Polish. |
| `diagnose_company_processes` | yes | With no answers, returns the five diagnostic questions. With answers, returns coverage across the 8 areas and 102 processes, spotted traces, the main bottleneck area and undocumented processes. |
| `draft_team_process_message` | yes | Drafts a short message asking a teammate how they run one process. Never sends, and the schema rejects email addresses and phone numbers. |
| `get_privacy_and_data_policy` | yes | States what the server stores: zero company files, client records, process maps or chat answers, with a short telemetry list. |

## The catalog: 102 processes across 8 areas

`list_process_areas` with `include_processes: true` returned **8** areas and **102** processes, catalog v1.8.0:

- **Marketing**, 13 processes (`mkt_plan`, `mkt_seo`, `mkt_newsletter` and ten others)
- **Sales**, 14 processes (`spr_zapytania`, `spr_oferta`, `spr_kwalifikacja` and eleven others)
- **Customer Service**, 11
- **Operations and Administration**, 15
- **Product and Service Delivery**, 14
- **Finance and Accounting**, 12 (`fin_fakturowanie` and eleven others)
- **HR and Hiring**, 12
- **Legal and Compliance**, 11

The Polish mode returns the product name **Czujka firmy** and the Polish site address instead of the English one.

## The five-question diagnosis, driven

`diagnose_company_processes` with no arguments returned the five questions: what the company does and how many people work there, which tools are used daily, who handles what, what hurts most, and where documents and procedures live.

With answers for an 18-person B2B marketing agency (HubSpot, Xero, Notion and Gmail; Anna on finance, Marek on sales, Ola on delivery; late invoices; documents in Google Drive and Notion) it returned:

- **0.4% documented** across 102 business processes, with **2** process traces spotted from the chat
- Spotted from the answers: **Closing sales and payment** and **Client invoicing**
- Main bottleneck area: **Finance and Accounting**
- Not visible yet: **Supplier invoices and payables**, **Pre-sales inquiry response**, **Marketing planning and budget**
- Coverage by area: Sales **3.0%** (1 trace), Finance and Accounting **0.0%** (1 trace), the other six areas **0.0%**

The output states that conversation answers count as traces until someone documents who runs the process, how it works and what done looks like.

One defect to record: a call with only two of the five answers (`industry_and_size` and `primary_goal`) returned **HTTP 200** with an empty result and no error. The diagnosis needs all five answers to produce output.

`get_process_guide` by id (`fin_fakturowanie`) and by query (`client invoicing`) returned the same Client invoicing entry: "Issuing and sending client invoices promptly after every completed sale", why it matters, and the instruction to document all 8 fields in `PROCESSES.md`. An unknown id returned `isError: true` with the five closest process ids and a pointer back to `list_process_areas`.

## Draft-only outreach and the privacy statement

`draft_team_process_message` for `fin_fakturowanie` and the first name Anna returned a four-bullet message opening "Hi Anna, I am mapping our core company processes so our workflows do not live only in our heads", closing with "Voice note or short bullets are totally fine, takes 2 minutes." and the footer "[Draft only: nothing was sent. Review and send manually via your own messenger or email.]".

`get_privacy_and_data_policy` states that zero company files, client records, payroll data, process maps or chat answers are uploaded or persisted by this MCP server, and lists the telemetry it records: closed-list channel, language code, tool name, status and UTC date. It notes that where the English translation differs from the Polish original, the Polish version prevails.

## Where this earns its place

The catalog already carries one process-mapping guide, [Requstory MCP](/hermes/mcp/servers/external/requstory-mcp/), which maps a company from its public website. Process Scout is the other direction: it maps the internal processes the website never shows, scores documented coverage against a fixed 102-process catalog, and returns the next question to ask a colleague. It is the first server in the tree that produces a per-area process coverage score and a draft outreach message from a five-question chat, with no account and nothing to install.

## Limits

- The remote MCP server is a stateless chat diagnosis and a read-only catalog. The vendor's website separately describes a local Process Scout product that reads a company folder on the user's machine, writes a local `PROCESSES.md`, and runs in the Claude desktop Code tab or Codex desktop; that product is not this endpoint.
- The website describes the local product as free for solo use and asks for a signup for the local install. The remote MCP server returned no price or account requirement.
- The catalog version read is v1.8.0; the vendor states it maintains and expands the list.

## Verification

- `initialize` at `https://mcp.gamilab.ai/mcp` answered HTTP 200 (application/json) on protocol 2025-03-26 as `company-process-map` (title Process Scout) 1.0.0, stateless.
- `tools/list` returned 5 tools, all read-only annotated.
- `list_process_areas` driven with and without `include_processes`, in English and Polish, and with a `finance` area filter.
- `get_process_guide` driven by id, by query and with an unknown id (`isError: true`, five closest ids).
- `diagnose_company_processes` driven with no answers (five questions) and with all five answers (0.4%, two traces, Finance and Accounting); a partial call returned an empty 200 (recorded above).
- `draft_team_process_message` and `get_privacy_and_data_policy` driven.
- Official MCP Registry `ai.gamilab/process-scout` 1.0.0, published 2026-12-06T18:31:00Z, isLatest; GitHub `gamilab-ai/process-scout` responded 200; listing issue #10455.
- No account was created, no message was sent and no file was uploaded.

## Frequently asked

### Does Process Scout need an API key?

No. `initialize` and `tools/list` answered keyless, and all five tools were called without a credential. The endpoint is public and stateless.

### What is the coverage percentage?

It is the share of the 102-process catalog that Process Scout can see documented or traced in a company, split across 8 areas. Partially documented processes earn partial credit, and conversation answers count as traces until a process is written down.

### Does Process Scout send the message to my colleague?

No. `draft_team_process_message` returns a copy-paste draft and a footer stating nothing was sent; the caller reviews and sends it from their own email or messenger. The schema rejects email addresses and phone numbers.

### What does the server know about my company?

The privacy tool states that no company files, client records, payroll data, process maps or chat answers are uploaded or persisted by this MCP server, and that it records only closed-list channel, language, tool name, status and UTC date. The vendor states the Polish original of its terms prevails over the translation.

### Is the 102-process list fixed?

It is a curated catalog at version v1.8.0 as read this pass; the vendor states it maintains and expands the list. The `list_process_areas` tool returns the current list and its counts.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 22, 2026 (Night)](/hermes/mcp/sweeps/sweep-december22-2026-night)
- [Requstory MCP - Map How a Company Works From Its Website](/hermes/mcp/servers/external/requstory-mcp/)
