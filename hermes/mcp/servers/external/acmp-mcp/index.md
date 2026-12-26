---
title: "ACMP MCP - On-Prem IT Management with Approval Gate"
description: "MIT MCP server for Aagon ACMP: 118 tools over clients, CVEs, updates, assets and helpdesk."
category: Business Operations
stars: 1
added: 2026-10-19
source: "mcpservers.org /all page 1 (herzog-gmbh/acmp-mcp)"
relevance: ★★
tags: [it-asset-management, endpoint-management, helpdesk, patch-management, cve, approvals, self-hosted, on-prem, dach]
last_updated: "2026-12-26"
---

# ACMP MCP

**Self-hosted MCP server for Aagon ACMP, the German client and asset management platform** - one Windows executable on your own ACMP server that turns the ACMP Public API, the ACMP database and the kiosk into 181 MCP tools across 12 areas. Reads run immediately; writes, executes and deletes now run immediately too, with `dryRun` previews, an activity log on every change and an emergency brake on the web surface that blocks them all.

Version 2 removed the four-eyes approval gate of version 1: the vendor says no approval request was ever rejected on safety grounds and the clicks only slowed work, so writes, executions and deletes apply at once and the controls are the preview, the log and the brake.

```
Server type: Self-hosted (Streamable HTTP, JSON-RPC 2.0, protocol 2025-06-18)
Endpoint: http://<HOST>:8765/ on your own ACMP server (binds 127.0.0.1 by default)
Auth: One personal API key per operator (Bearer), optionally bound to that person's own ACMP identity
Safety: dryRun preview on most write tools, activity log (activity-YYYY-MM.jsonl), emergency brake (notbremse.json) on the web surface
Tools: 181 across 12 areas, plus acmp_call for all 167 Public API commands and your own read-only DB tools
Requirements: ACMP 6.9 or 6.10 with AESB/SICS and the Public API enabled; Windows Server with .NET Framework 4.8; DB writers need ACMP 6.10
License: MIT (github.com/Herzog-GmbH/acmp-mcp). Not an official Aagon product; ACMP and AESB are Aagon trademarks
Pricing: The server is free; you still need an ACMP licence
```

## Why This Matters for Operators

Everyone else is putting a chatbot in front of a SaaS app. This one puts an agent in front of the machines on your network - and records what it does. IT questions arrive in plain language ("which computers have not checked in for 30 days", "where is 7-Zip installed", "which clients are missing last month's Windows updates") and the answer comes from the same inventory your IT team already maintains.

The governance story changed with version 2. Writes are no longer frozen requests waiting for one or two named approvers; they take effect at once. What replaced the approval queue: most write tools accept `dryRun: true` and the server's hints tell the agent to show the preview and wait for the person's OK in the chat (always for PowerShell and deletes), every write, execute and delete action is written to an activity log with operator, target, intent and result, and an emergency brake on the web surface locks all write tools for all operators until a human releases it. Whether that trade is acceptable is a decision for the operator: the security now rests on who receives API keys.

## Tools & Capabilities

181 tools in twelve areas, plus your own read-only DB tools in `db-tools.local.json`. Each tool reads, writes (takes effect at once, recorded in the log) or executes and deletes; the brake blocks write and execute/delete tools, and `/settings` shows every tool that changes something.

| Area | Tools | What the agent can do |
|---|---|---|
| System and general | 16 | server info, the operator's own rights (`acmp_whoami`), ACMP server jobs, mail queue, console users, open items, `acmp_call` for all 167 Public API commands, `acmp_send_report`, and read-only database discovery of tables, columns and script rows |
| Clients and inventory | 22 | list clients, find one by name or MAC, OS and last logged-on user, CPU/RAM/disks/services/serial, hardware health (battery and TPM), offline clients, agent versions, drives short on space, services fleetwide, shares, Windows features, individual fields, a registry value read, deleting stale clients (max 25, guarded) |
| Software and security | 22 | installed software per machine and search, outdated software, missing and failed Windows updates, declined updates and update declines, per-client update state, update diagnosis, rollout rings with a test-ring error stop (hold, release), OVAL definitions and CVEs with score and last scan, Defender health, BitLocker status per drive, licence over- and under-deployment |
| Managed Software | 7 | subscribed packages with released version, versions per distribution ring and fleet spread, client state, subscribe packages, set a ring (release, test ring, withdraw, hold or resume), create a scheduled job, one-off test install on 1-5 clients |
| Jobs and execution | 21 | client commands, job history and results, script history, scheduled jobs with conditions and hints, agent planner tasks, scanner status, maintenance windows, step logs and sub-items; enable/disable jobs, set start conditions, create and delete jobs, maintenance windows and templates, start a client command, arbitrary PowerShell as SYSTEM |
| Client commands (optional) | 20 | decode a command into plain-text steps, step catalog, folder tree, drafts, attach or remove install files with SHA-256, new version, release, parameters, move, folders, template library search and install (ACMP CTL), delete |
| Kiosk (optional) | 13 | kiosk tree with visibility filters, existing icons, add or update entries, move and rename, set filters, upload/set/remove icons, folders, restore from automatic backup, delete empty folder |
| Unix Scripts (optional) | 6 | Unix Scripts (ACMP 6.10) with folder, interpreter and released version; results per client with full output; create script, new version, set distribution ring, delete script |
| Containers | 9 | membership both ways, create and change, client restriction, dynamic filter with a preview of who joins or leaves, BitLocker or Defender security profile, delete |
| Assets and master data | 25 | assets and asset types, create and update, lend and return, contacts, companies, locations, departments, cost centres, contracts and contracts expiring soon, custom fields and settings |
| Helpdesk | 18 | read tickets including saved queries, history, work time, costs, linked tickets, assignees, templates, categories, resolutions; create and update tickets, close and reopen, add comments |
| Remote support | 2 | TeamViewer IDs for all clients, and a connection link for a machine or a username |

Every tool accepts `format: "json"`. New native commands are added declaratively in `api-tools.json`, own read-only SQL tools go in `db-tools.local.json`, and the community template library ([ACMP CTL](https://herzog-gmbh.github.io/acmp-ctl/)) installs client-command templates as drafts.

## Installation

On the ACMP server, clone the repository and run the PowerShell assistant:

```powershell
.\install.ps1
```

Nine steps, each explained before it runs: prerequisite check (SICS, port 3950, .NET, free port), the Public API toggle in the ACMP console, install to `C:\ProgramData\AcmpMcp`, the SICS user, the service and a login test, your admin API key and web login, optional ACMP identity binding, optional features (ad-hoc PowerShell, DB reports, the DB write tools), then the LAN binding. `.\install.ps1 -CheckOnly` verifies without changing anything; `.\install.ps1 -NonInteractive -SicsUser ... -AdminName ...` runs unattended with the password in `$env:ACMP_SICS_PASSWORD`; running `install.ps1` again updates in place and keeps config and operators.

Connect a client:

```bash
claude mcp add --transport http acmp http://<HOST>:8765/ --header "Authorization: Bearer <personal-api-key>" --scope user
```

Claude Desktop has a packaged `.mcpb` extension (latest `mcpb-v1.4.0`, published December 8, 2026; the first release `mcpb-v1.0.0` was October 18, 2026). Clients that only speak stdio bridge through `mcp-remote`. Configurations for Claude Code, Claude Desktop, Codex CLI, VS Code/GitHub Copilot, Cursor and Gemini CLI are in `docs/CLIENTS.md`, and `AGENTS.md` is the step-by-step runbook for an AI agent on the server.

## Configuration

| Key | Meaning |
|---|---|
| `sics.username` / `password` | the SICS/AESB base connection to ACMP |
| `sics.virtualRouter` / `wssPort` | default `VCMN` / `3950` |
| `mcp.bindAddress` / `httpPort` | default `127.0.0.1` / `8765`; LAN exposure through `set-network-admin.ps1 -BindAddress <IP>` |
| `web.publicUrl` / `web.users` | address of the web surface and the operators with web access (the version 1 `approval` section is migrated to `web`) |
| `runPowershell.clientCommandId` | optional; enables `acmp_run_powershell` and `acmp_read_registry` |
| `runPowershell.protectedClients` / `protectedClientIds` | optional; extra machines where the server starts no jobs (the ACMP/MCP server itself is always included) |
| `db.connectionString` | optional, read-only; enables the database report tools |
| `helpdesk.createdStateId` | optional; the ticket state new tickets get |
| `ccWriter.*` / `kioskWriter.*` / `wumWriter.*` / `unixWriter.*` / `cfWriter.*` / `jobWriter.*` | optional, off by default; write client commands, kiosk entries, update decisions, unix scripts, custom fields, jobs, Managed Software, container filters, maintenance windows and security profiles to the ACMP database |
| `wumWatch.*` / `dashboard.*` / `reports.allowedMailDomains` / `ctl.sources` | optional: the test-ring error-stop watcher, dashboard thresholds, mail domains allowed for `acmp_send_report`, template library sources |

Add colleagues with `.\add-user.ps1` or the `/onboarding` page. Web logins use their own token per operator and are independent of the ACMP and MCP keys, so a leaked API key does not unlock the web surface (the emergency brake, the activity log, the open-items list).

The web surface: `/dashboard` (offline clients, low disk, old scans, failing jobs, open items), `/dashboard/rollout`, `/dashboard/updates` (test-ring error stop and decisions), `/activity` (filter by operator, tool, errors), `/settings` (brake, web users, all tools that change something), `/onboarding`, `/changelog`, `/setup`.

## Business Relevance

- **IT and MSP teams:** answer fleet questions from the chat window instead of the console, and let the agent prepare remediation with a preview and a log line.
- **Regulated and mid-size environments:** the activity log records operator, target, intent and result for every change, and the emergency brake is one switch on the web surface.
- **Asset and contract work:** lend and return hardware, keep contacts, locations and cost centres current, and surface contracts expiring soon without a spreadsheet.
- **Helpdesk:** "open a ticket, printer on the second floor is not printing" becomes a real ACMP ticket with a category, an assignee and a comment trail.
- **Licence and update hygiene:** over- and under-deployment per title, missing and failed updates per machine, CVEs with score, BitLocker and Defender state per drive.

## Integration with CorpusIQ

CorpusIQ reads the business systems - accounting, CRM, analytics - and keeps the numbers consistent across AI clients. ACMP covers the estate those numbers are produced on: ask CorpusIQ what the licence line costs, ask ACMP which machines are actually running the software, in the same conversation. The activity log and the brake follow the same idea CorpusIQ applies to answers: the system acts, and a named human can stop it.

## Limitations

- **You must already run ACMP.** It is an add-on for a licensed, on-premises system, not a hosted service anyone can connect to. ACMP 6.9 or 6.10 with AESB/SICS and the Public API enabled, on Windows Server with .NET Framework 4.8; the database write tools need ACMP 6.10.
- **The documentation is in German.** The README, installation guide, usage cheat sheet and most client configs are German because the ACMP user base is DACH; issues in English are accepted.
- **No TLS is built in.** It binds to localhost by default and refuses LAN mode without an API key, but across network boundaries you need a TLS proxy or VPN in front, plus firewall rules by source subnet.
- **Wide blast radius.** The vendor says plainly that the server grants full ACMP access including command execution on every endpoint; treat each API key like an admin password. `acmp_run_powershell` runs as SYSTEM.
- **No four-eyes approval any more.** Version 2 applies writes, executions and deletes immediately; the guardrails are `dryRun` previews, the activity log and the emergency brake, so safety depends on who holds an API key and on a human pulling the brake.
- **The optional writers bypass ACMP's own rights check.** Client-command, kiosk, update, unix-script, field and job writing goes to the database with a dedicated SQL login rather than through the Public API, so ACMP does not verify the operator's ACMP permissions for those tools. They are off by default and restricted to an allowed-requester list.
- **Very new.** Repository created October 11, 2026, five releases (`mcpb-v1.0.0` through `mcpb-v1.4.0`, December 8, 2026), one star, no third-party track record. Pin the release, test on a lab ACMP instance, and start with the read-only tools.

## FAQ

### Does the agent act on its own?

Since version 2, yes: reads run immediately and writes, executions and deletes apply immediately too. The guards are that most write tools accept `dryRun: true` and the server tells the agent to show the preview and wait for the person's OK in the chat (always for PowerShell and deletes), every action lands in the activity log, and the emergency brake on the web surface blocks all write tools for all operators until a human releases it.

### What happened to the four-eyes approval gate?

It was removed in version 2. The vendor says no approval request was ever rejected on safety grounds in its practice and the approval clicks only slowed work. Updating from version 1 rewrites the config (`approval` → `web`, with a backup); old approval tokens become web logins and must be renewed with `.\renew-web-tokens.ps1`, and open approval requests are no longer executed.

### Can every operator do everything?

No. Each operator has their own API key, and can optionally be bound to their own ACMP identity, in which case ACMP checks that person's real rights. What an operator may *request* in the optional writer tools is a separate allow-list (`ccWriter.allowedRequesters`).

### What happens after an ACMP update?

Before writing anything through the optional writers, the server checks the ACMP version, tables, triggers and the write login's rights, and test-unpacks and re-packs the 50 newest commands. If anything differs, it writes nothing. The vendor tested against ACMP 6.10.

### Is it free?

The server is MIT-licensed and free. ACMP itself is a commercial product you license from Aagon, and the server is not an official Aagon product.

## See Also

- [Security Recipes MCP - CVE Intelligence and Remediation](/hermes/mcp/servers/external/security-recipes-mcp)
- [A4B CMMS MCP - Asset & Maintenance Management](/hermes/mcp/servers/external/a4b-cmms-mcp)
- [Tenable MSSP MCP - Managed Security Tenants](/hermes/mcp/servers/external/tenable-mssp-mcp)
- [MCP Servers Index](/hermes/mcp/servers/external/)
- [CorpusIQ Connectors](/hermes/mcp/connectors/)
