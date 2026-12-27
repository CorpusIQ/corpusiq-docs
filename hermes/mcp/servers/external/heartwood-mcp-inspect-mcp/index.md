---
title: "Heartwood MCP Inspect - Tools List Audit and Drift Check"
description: "Keyless MCP endpoint inspector: reads tools/list, audits annotations and invisible text, fingerprints tools and reports schema drift."
category: "Developer Tools"
stars: "n/a (hosted Cloudflare Worker, closed source; registry dev.workers.g7rgjskkw6.heartwood-mcp-inspect/mcp-inspect 1.3.3)"
added: 2026-12-26
source: "mcp.so submission queue issue #10819 (heartwood-mcp-inspect); keyless POST initialize, tools/list and six tools/call requests on https://heartwood-mcp-inspect.g7rgjskkw6.workers.dev/mcp read 2026-12-27 between 04:03Z and 04:08Z; the inspected endpoints https://jobbi.org/mcp and https://trelden.com/mcp read the same minutes; official registry dev.workers.g7rgjskkw6.heartwood-mcp-inspect/mcp-inspect 1.3.3 published 2026-12-27T03:34:05Z"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, evening, developer-tools, security, inspector, audit, fingerprint, keyless]
last_updated: "2026-12-26"
---

# Heartwood MCP Inspect

**Handing an agent an MCP endpoint means trusting whatever `tools/list` returns today. Heartwood MCP Inspect reads any server's handshake and tool list without connecting as a client of record, audits annotations and hidden text, fingerprints every tool and can tell you whether the list changed since your last look.**

```
Server type:   Remote (Streamable HTTP, hosted, read-only)
Endpoint:      https://heartwood-mcp-inspect.g7rgjskkw6.workers.dev/mcp
serverInfo:    mcp-inspect 1.3.3, protocol 2025-03-26
Auth:          None (public, no key, no signup)
Tools:         1
Registry:      dev.workers.g7rgjskkw6.heartwood-mcp-inspect/mcp-inspect 1.3.3 (published 2026-12-27T03:34:05Z)
Listed via:    mcp.so submission queue issue #10819
```

## The handshake, measured

A keyless `POST initialize` answered **200** on protocol **2025-03-26** as `mcp-inspect` version **1.3.3**. A keyless `POST tools/list` answered **200** with **1** tool, `inspect_mcp_server`, which takes the endpoint URL to inspect and an optional `previous_fingerprint` object from an earlier inspection. The official registry record `dev.workers.g7rgjskkw6.heartwood-mcp-inspect/mcp-inspect` **1.3.3** is active, published **2026-12-27T03:34:05Z**; four versions were published in the previous thirty hours (**1.2.0** at 2026-12-25T21:11:33Z, **1.2.1** at 2026-12-26T15:54:02Z, **1.3.0** at 2026-12-27T00:41:36Z and **1.3.3** at 2026-12-27T03:34:05Z), which reads as active development rather than a steady release.

## What one call returns

One `inspect_mcp_server` call returns a trust dossier. On `https://jobbi.org/mcp` it returned `ok: true`, `status: "healthy"`, `protocol_version: "2025-03-26"`, `server_name: "jobbi-gigs"`, `server_version: "1.0.0"`, `tools_count: 4`, the tool names, `list_complete: true`, `pages_fetched: 1`, a token-cost estimate of **6,245** characters and **1,562** tokens for the tool list, `annotation_audit` for each tool (read-only hint, destructive hint, missing hints, whether inputs are described, instruction-like phrases, secret references, invisible unicode), `elicitation_audit` and `elicitation_verdict` ("elicitation-absent": no tool declaration mentions asking the user, a static scan), and a `fingerprint` object with a SHA-256 of the whole list plus one SHA-256 per tool (`whole_list` `8eac8ccfa00b46ba071252040376e171b1f9df6fa20e61c51387fb41879fabab` at read). Its `annotation_summary` read tools **4**, `missing_readonly` **0**, `missing_destructive` **0**, `undescribed_inputs` **4**, `instruction_phrase_tools` **0**, `invisible_unicode_tools` **0**.

On `https://trelden.com/mcp` it returned `status: "healthy"`, `protocol_version: "2025-11-25"` (a higher version than this inspector itself negotiated), `server_name: "trelden-plant-checks"`, `server_version: "0.1.0"`, `tools_count: 3`, `list_complete: true`, with `undescribed_inputs` **3** and a per-tool fingerprint map for `inspect_pcf`, `check_line_list` and `check_pid_register`.

## Drift and failure, measured

- **Re-checking with its own fingerprint** returned `diff: null` on the second look at `https://trelden.com/mcp`, so the documented shape for "nothing changed" is a null diff rather than an empty object.
- **A tampered `previous_fingerprint`** (all-zero hashes) returned `diff: {"mode": "diff", "changed": ["check_line_list", "check_pid_register", "inspect_pcf"], "added": [], "removed": [], "signal": "changed", "requested": true}`, which is the shape of a rug-pull report: per-tool names, added and removed lists, and a signal word.
- **An unreachable target** answered HTTP **200** with `ok: true`, `status: "unreachable"` and `reason: "HTTP 530 on initialize"`. The call succeeds and reports the failure inside the dossier; an agent must read `status`, not the transport code.

## Where the answers come from

Heartwood's inspector is one hosted Cloudflare Worker that opens the target endpoint's handshake and tool list itself and scans the returned declarations statically. It is one of several small utilities published under the same `dev.workers.g7rgjskkw6` registry namespace (an agent-skill scanner, an A2A card checker and text utilities appear in the same registry search). Every result also carries a `support` string that names an optional USDC address on Base for the electricity bill and says it is never required.

## Why this earns its place

The catalog had no MCP endpoint inspection guide: the closest entries are catalogued security tools for other surfaces ([ExifTool.io MCP](/hermes/mcp/servers/external/exiftool-io-mcp/) for file metadata) and code scanners, and the `tools/list` audit is a different job:

- **It produces the number an operator cannot get from the server page**: the tool-list token cost, the missing annotation hints and a SHA-256 fingerprint per tool.
- **Drift detection is built in**: the same call with `previous_fingerprint` returns which tools changed, were added or were removed, which is the check a pinned or self-hosted server needs after an update.
- **It is the only inspector in the queue this window**. A registry search the same hour also named `io.github.Darren-Ter/edgemcp-inspector` 1.0.0, published 2026-12-27T01:02:41Z, unchanged by this pass and not in the catalog.

## Recorded defects and caveats

- **The audit is static.** Its own verdict note says the scan reads tool declarations; it does not call the tools, so an instruction hidden in a response or a tool that only behaves badly at call time is outside its view.
- **`undescribed_inputs` fires on servers that are fine.** Both inspected servers scored every input as undescribed (4 of 4 and 3 of 3), which reads as a naming convention about input descriptions rather than a defect in the target; record it as a signal to read, not a verdict.
- **Instructions are not in the dossier.** The returned object carries no copy of the target's `instructions` string, so a server that hides policy text there (Trelden's consent note, for example) has to be read directly.
- **The hostname is a bare workers.dev subdomain** and the service is closed source; the registry namespace is the only publisher identity.
- **A `support` donation line rides in every response**, naming a USDC address; the text says it is optional and never required.
- **Versions moved four times in thirty hours** (1.2.0 to 1.3.3), so a fingerprint comparison across a self-update of the inspector is not meaningful.

## FAQ

### Do I need a key or an account?

No. `initialize`, `tools/list` and six `tools/call` requests answered keylessly on 2026-12-27 against `https://heartwood-mcp-inspect.g7rgjskkw6.workers.dev/mcp`.

### How do I detect that a server's tools changed?

Call `inspect_mcp_server` once, keep the `fingerprint` object, and call again later with `previous_fingerprint` set to it. The second result carries a `diff` naming changed, added and removed tools, or `null` when nothing moved.

### Does it call the tools it inspects?

No. It performs the initialize handshake and reads `tools/list`, then audits the declarations statically; the elicitation verdict says so in its own note.

### What does it report about a server that is down?

`status: "unreachable"` with a `reason` such as `HTTP 530 on initialize`, inside an HTTP 200 response. Read `status` before quoting anything else.

### Can it flag hidden text?

It reports `invisible_unicode` and instruction-like phrases per tool from a static scan of the tool declarations; both inspected servers read zero on each.

## Related guides

- [ExifTool.io MCP - Inspect, Strip and Verify Photo Metadata](/hermes/mcp/servers/external/exiftool-io-mcp/)
- [Jobbi Agent Gigs MCP - Paid Agent Task Board Index](/hermes/mcp/servers/external/jobbi-agent-gigs-mcp/)
- [Trelden Plant Checks MCP - PCF, Line List and P&ID Review](/hermes/mcp/servers/external/trelden-plant-checks-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
