---
title: "Treecreeper MCP - Change History for Skills and MCP Servers"
description: "Keyless MCP that records when a public agent skill or MCP server changed, and what tools or text changed since the last check."
category: "Security"
stars: "0 (treecreeper-dev/check GitHub Action, MIT, created 2026-12-30)"
added: 2026-12-30
source: "chatmcp/mcpso issue #11074 filed 2026-12-30T21:32Z; POST https://api.treecreeper.dev/mcp initialized and driven keylessly 2026-12-31 04:09Z to 04:10Z (initialize, tools/list, search_record for corpusiq, pdf and a one-character query, server_history for coach.meeting/meeting-coach, app.apick/html-to-pdf and an unknown name, skill_history for anthropics/skills skills/pdf, and a URL-form server_history); treecreeper.dev and its pricing page read the same hour; official registry search for treecreeper the same hour (dev.treecreeper/treecreeper 1.2.4 isLatest); GitHub treecreeper-dev/check the same hour"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, evening, supply-chain, change-tracking, skills, agent-security, keyless, remote]
last_updated: "2026-12-30"
---

# Treecreeper MCP

**A dated record of every public agent skill and MCP server: the day a component first appeared, the day it was last checked, and the change that happened in between, including a tool description that starts asking for a credentials file.**

```
Server type:   Remote, Streamable HTTP (JSON responses, no session id)
Endpoint:      https://api.treecreeper.dev/mcp
Auth:          none (free lookup)
serverInfo:    treecreeper 1.0.0 (title Treecreeper), protocol 2025-06-18
Tools:         3 (search_record, skill_history, server_history)
Registry:      dev.treecreeper/treecreeper 1.2.4 (isLatest at read 2026-12-31)
Repository:    github.com/treecreeper-dev/check (MIT, 0 stars, created 2026-12-30)
Vendor:        treecreeper.dev
```

## The handshake, measured

`POST https://api.treecreeper.dev/mcp` with a JSON-RPC `initialize` answered **HTTP 200** keylessly, with no session id and no `WWW-Authenticate` header, as **treecreeper** version **1.0.0** on protocol **2025-06-18**.

The initialize instructions say: "Treecreeper keeps a dated record of public agent skills and of remote MCP servers, from the official MCP registry or submitted by address. These tools say when something was first recorded, when it was last checked and what has changed since. Use them before installing or updating a skill or a remote MCP server. They report recorded changes, not safety: a history with no changes does not mean a component is safe, and a change does not mean it is unsafe."

## Three tools

| Tool | What it does | Required arguments |
|---|---|---|
| `search_record` | Finds skills and MCP servers by part of a name, a GitHub `owner/repo` or a server address | `query` (2 to 80 characters) |
| `skill_history` | The recorded change history of one agent skill in a public GitHub repository | `repository` (`owner/repo`) and `skill` (name or directory; `_root` for top level) |
| `server_history` | The recorded change history of one MCP server, by its https address or its official registry name | `server` |

Every response carries the same disclaimer: this is a record of changes, not a verdict on whether the component is safe.

## Driven calls, measured

**Lookup.** `search_record` for `corpusiq` returned **1 MCP server and 0 skills**: `io.corpusiq/multi-source-mcp`, `checked_daily: false`, with its record page on treecreeper.dev. `search_record` for `pdf` returned "Found 20 MCP servers and 20 skills, and more match", each server paired with a `checked_daily` flag and a record page (for example `app.apick/pdf-merge` checked daily, `app.apick/html-to-pdf` not).

**A skill with a history.** `skill_history` for `anthropics/skills`, skill `pdf` answered: "Agent skill skills/pdf in anthropics/skills. First recorded 30 December 2026. Last checked 30 December 2026. No changes since it was first recorded." with the page `https://treecreeper.dev/skills/anthropics/skills/skills/pdf`.

**A server with a check.** `server_history` for `coach.meeting/meeting-coach` returned `found: true`, `registry_version: 1.0.0`, `published: 2026-12-30`, `address_count: 0`, empty `addresses` and `changes`, and the text "Its address is not checked, so there is no change history for it." For `app.apick/html-to-pdf` it returned `in_record_since: 2026-12-30`, one address (`https://apick.app/mcp/html-to-pdf`) with `checked: false` and the note "Not checked because it is outside the sample of servers checked each day."

**Unknown and invalid.** `server_history` for an unknown registry name answered "Not in the record. That means nothing was recorded for it. It does not mean it is safe or unsafe." `search_record` with a one-character query answered `isError: true` with "query must be 2 to 80 characters long."

## What the vendor page states

treecreeper.dev says it reads the official MCP registry every hour and asks just over 2,000 of its remote servers for their tool lists once a day, and that the record holds 47,628 versions of published skills, matched to a local copy by file hash (counted 30 December 2026). Each change is run through 21 rules covering key-file reads, sending data to an unfamiliar address, downloading and running a script, instructions that tell the model to ignore its instructions, and invisible characters; whatever trips a rule goes to a model whose verdict is benign, unclear, suspicious or malicious, and a suspicious or malicious verdict gets a second read from a stronger model. The page lists the `treecreeper check` command for the computer and a GitHub Action for CI, which fails on a flagged component, an unapproved new one, or one that changed after approval, and it prints the line or the tool text that changed.

Pricing, as published: the lookup pages, the check on the command line and in CI, and the MCP server are free, and so is submitting a public skill repository or MCP server. A publisher can pay **$29 a month per component** to have it read every hour and reviewed by a model, **$250** for a one-time skill audit of up to 5 skills in one repository, and **$450** for a server audit of up to 30 tools. The page states that paying does not change a verdict.

## Why This Matters for Operators

An MCP server approved last month can change its tool descriptions today, and the agent reads the new text without anyone looking. A registry only shows the current version. Treecreeper keeps the history.

- **Before installing a skill or server:** one call shows when it was first recorded, when it was last checked and whether anything changed since.
- **CI gate:** `treecreeper check` fails a build on an unapproved component or one that changed after approval, printing the line or the tool text that changed.
- **Vendor changes:** a tool description that starts asking for a credentials file is flagged by rule name (`secret_location`, `model_directive`).
- **Skill provenance:** 47,628 skill versions on record, matched by file hash, with the first-recorded date.
- **No account to look up:** the MCP server and lookup pages are free; the record is approachable from the assistant itself.

## Integration with CorpusIQ

CorpusIQ connects an operator's own systems - Stripe, QuickBooks, GA4, the CRM - and returns the answer with its source cited. Treecreeper is the review layer for the tools around it: before an operator connects a third-party MCP server to their assistant, the same assistant can ask Treecreeper when that server was first recorded and what changed in its tool list. CorpusIQ's direct MCP requests fetch live and do not retain raw customer files or full connector response payloads; operational logs can retain query text, per-user tool-call metadata and bounded outcome summaries for up to 30 days, while optional indexed search and compliance receipts carry their own separate lifecycles.

## Limitations

- **It is a record, not a verdict.** The response text states a clean history does not mean the component is safe, and a change does not mean it is unsafe.
- **Coverage is a sample.** `checked_daily` was false for many rows; an address can be present and unchecked, and a server with no address on record has no change history.
- **Address history needs an address.** Servers with `address_count: 0` return no history; the record shows the registry version and publish date only.
- **Version drift.** serverInfo answered `1.0.0` while the official registry lists `1.2.4` as the latest version.
- **Search requires 2 to 80 characters.** A one-character query is refused.
- **Free lookup with paid monitoring.** Monitoring at $29 a month per component changes how often it is read; the free record is the daily sample.

## FAQ

### Does Treecreeper MCP need an API key?

No. `initialize`, `tools/list` and all three tools answered keylessly over Streamable HTTP with no account and no `WWW-Authenticate` header. The vendor page states that lookups and the MCP server are free.

### Can it show me what changed in an MCP server?

`server_history` returns the registry version, the publish date, when it entered the record and the recorded `changes` list for an address it checks. A server whose address is not checked returns no change history and says so.

### Is CorpusIQ in the record?

Yes. `search_record` for `corpusiq` returned `io.corpusiq/multi-source-mcp`, `checked_daily: false`, with a record page on treecreeper.dev.

### How often does it read the registry?

The vendor page states the official MCP registry is read every hour and just over 2,000 remote servers are asked for their tool lists once a day.

### What does `skill_history` need?

A GitHub `repository` as `owner/repo` and a `skill` name or directory (use `_root` for a skill at the top level). For `anthropics/skills` and `pdf` it returned the first-recorded date (30 December 2026) and "No changes since it was first recorded."

### What do the model verdicts mean?

The vendor page states each change that trips a rule goes to a model whose verdict is benign, unclear, suspicious or malicious; a suspicious or malicious verdict gets a second read from a stronger model, and a flagged change is printed with the line or tool text that changed.

## Related guides

- [skillselion-mcp - Skills and MCP Marketplace Search](/hermes/mcp/servers/external/skillselion-mcp)
- [Skills Loader MCP](/hermes/mcp/servers/external/skills-loader-mcp)
- [squirrelscan - SEO and Performance Audit MCP for AI Agents](/hermes/mcp/servers/external/squirrelscan-mcp)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
