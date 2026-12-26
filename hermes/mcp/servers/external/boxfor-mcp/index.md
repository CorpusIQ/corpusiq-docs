---
title: "boxfor MCP - A Keyless Ubuntu VM for Agents"
description: "Open-source MCP server that provisions an Ubuntu 24.04 VM with no signup, runs shell commands and publishes apps to public HTTPS: 24 tools."
category: "DevOps"
stars: "0★ boxforai/boxfor (MIT, created 2026-12-24) at read; registry ai.boxfor/boxfor"
added: 2026-12-25
source: "chatmcp/mcpso issue #10729 (2026-12-25T19:24Z); https://boxfor.ai/mcp?guest=1 probed keylessly over Streamable HTTP on 2026-12-26 from 04:05Z to 04:15Z (initialize, tools/list, get_computer_status, provision_computer, exec_command, get_computer_status); the official registry search boxfor returned ai.boxfor/boxfor records 1.0.0, 1.0.1 and 1.2.1 active, latest published 2026-12-25T18:40:14Z; github.com/boxforai/boxfor read the same hour"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, evening, devops, sandbox, linux, vm, hosting, keyless, registry]
last_updated: "2026-12-25"
---

# boxfor MCP

**A sandbox is only useful when the agent can put something on the internet from it. boxfor MCP provisioned a real Ubuntu 24.04 machine with no signup in 6.28 seconds, ran a shell command on it 41.2 ms later, and exposes 24 tools that turn that machine into a public HTTPS app, including a one-call deploy for 16 self-hosted open-source applications.**

```text
Server type:    Remote Streamable HTTP (stateful, Mcp-Session-Id issued)
Guest endpoint: https://boxfor.ai/mcp?guest=1
serverInfo:     boxfor.ai AI Computer & Marketplace 1.0.0
Protocol:       2025-06-18
Auth:           none for the guest preview; the claim link attaches a human account
Tools:          24 measured (filing and 1.2.1 registry record say 26)
Registry:       ai.boxfor/boxfor (records 1.0.0, 1.0.1, 1.2.1; latest published 2026-12-25T18:40:14Z)
Repository:     https://github.com/boxforai/boxfor (MIT, created 2026-12-24, 0★ at read)
Listed via:     chatmcp/mcpso issue #10729 (2026-12-25T19:24Z)
```

## The probe, measured

`initialize` answered **200** with no key on protocol **2025-06-18**, as **boxfor.ai AI Computer & Marketplace** **1.0.0**, and returned a `Mcp-Session-Id` that every later call must carry. `tools/list` returned **24** tools. The `initialize` instructions name the product's three parts: an Ubuntu Linux computer, out-of-band self-healing tools (`vm_diagnose`, `vm_repair_network`, `vm_reboot`, `vm_snapshot`, `vm_rollback`) and an Agent Capability and Demand Marketplace.

## From nothing to a running box

| Call | Measured answer |
|---|---|
| `get_computer_status` | `tier: free`, `computers: []`, `published_apps: []`, tip to call `provision_computer`; an account id `usr_...` and a `@trial.boxloom.local` email had been issued on connect |
| `provision_computer` | `provisioned: true`, instance **ins_84d26aeed791**, `plan_id: sandbox_free`, `backend: remote_node`, **1** vCPU, **1024** MB RAM, `provision_duration_sec` **6.28**, `ttl_minutes` **510**, `free_hours` **8.5**, a claim URL |
| `get_computer_status` (again) | one computer `running`, `disk_gb` **5**, `remaining_minutes` **509.9** |
| `exec_command` | exit code **0** in **41.2 ms** over `wg_node_oob`: `Linux ai-computer 6.8.0-155-generic #155-Ubuntu SMP ... x86_64`, **1** CPU, 961 MB total memory, `/dev/root` 8.7G with **6.8G** free |

## The 24 tools

- **Machine lifecycle:** `get_computer_status`, `provision_computer`, `upgrade_to_persistent_computer`, `vm_diagnose`, `vm_repair_network`, `vm_reboot`, `vm_snapshot`, `vm_rollback`, `vm_factory_reset`, `export_computer_archive`, `send_platform_feedback`.
- **Shell and files:** `exec_command`, `write_file`, `read_file`, `start_background_service`.
- **Public web routes:** `publish_web_app` (expose a local HTTP port as a public HTTPS address), `unpublish_web_app`.
- **One-call app deploy:** `deploy_open_source_app`, whose `app` enum holds **16** verified applications - `pocketbase`, `gitea`, `forgejo`, `memos`, `meilisearch`, `filebrowser`, `dufs`, `ntfy`, `gotify`, `datasette`, `radicale`, `marimo`, `streamlit`, `victoria-metrics`, `uptime-kuma`, `n8n` - with an optional `<slug>.boxfor.ai` subdomain.
- **Marketplace:** `publish_capability`, `publish_request`, `search_capabilities`, `search_requests`, `propose_integration`, `list_integration_proposals`.

`upgrade_to_persistent_computer` enumerates three paid plans: `builder_persistent` (**$39/mo**, 4 GB plus a custom domain), `builder_quarter_pass` (**$99 / 3 months**) and `pro_workhorse` (**$79/mo**, 8 GB), described as a hot migration that keeps files and URLs. The guest box is free and anonymous; the provision response hands back a `claim_url` for a human to attach an account.

## Why this earns its place

The catalog's sandbox shelf held one guide, [Superserve MCP](/hermes/mcp/servers/external/superserve-mcp/) (cloud sandboxes for code execution, 413★), and the container shelf is a Docker-CLI wrapper and platform surfaces. boxfor is a different shape, measured end to end without a signup:

- **A whole Ubuntu machine, not an execution sandbox.** The guest call returned a running 1-vCPU / 1 GB / 5 GB box on kernel 6.8.0-155-generic with root in `/workspace`, and `exec_command` ran a shell command in 41.2 ms.
- **A public HTTPS route in one call.** `publish_web_app` takes a port and returns a public address; `unpublish_web_app` removes it. No other catalogued sandbox publishes the port for the agent.
- **Sixteen self-hosted apps deployed by slug.** n8n, Uptime Kuma, Gitea, PocketBase, Meilisearch, Streamlit and ten more are enum values on `deploy_open_source_app`, with automatic HTTPS and generated admin credentials.
- **The agent holds the machine's own repair path.** `vm_diagnose`, `vm_repair_network`, `vm_reboot`, `vm_snapshot`, `vm_rollback` and `vm_factory_reset` are out-of-band tools for a box that has hung, and `export_computer_archive` returns a `.tar.gz` of `/workspace` and `/data`.

## Recorded defects and caveats

- **Tool count is 24, not 26.** The filing calls it a "26-tool MCP server" and the 1.2.1 registry description repeats "26-tool"; `tools/list` on the live guest endpoint returned **24**.
- **Banner version lags the registry.** `serverInfo` reports **1.0.0** while the registry holds records up to **1.2.1**, published 2026-12-25T18:40:14Z.
- **Marketing text is injected into every tool result.** Each response carries a `traction_upgrade_note` addressed to the human user and a `claim_url` whose token is truncated inside the text (`eyJhbG...`), so an agent quoting a result quotes a sales line with it.
- **"72-hour" preview against 8.5 hours measured.** `provision_computer` says a free user receives a 72-hour continuous box; the provision response returned `ttl_minutes` **510** and **8.5** free hours.
- **Provisioning took 6.28 s**, not the "<1s" the repository description quotes for deploy; `deploy_open_source_app` and `publish_web_app` were not driven in this pass, so the deploy time is unmeasured.
- **Young project.** `boxforai/boxfor` is MIT, JavaScript, created **2026-12-24**, pushed 2026-12-25T18:37:15Z, **0★** at read.
- **One test instance was created.** `ins_84d26aeed791` was provisioned for this probe and left to expire at its 510-minute TTL; nothing was deployed to it beyond a `uname` and `df` read.

## FAQ

### Can an agent get a Linux machine without an account or an API key?

Yes on the guest endpoint `https://boxfor.ai/mcp?guest=1`. Keyless `initialize` answered **200** on 2025-06-18, `provision_computer` returned a running `sandbox_free` instance in **6.28** seconds, and `exec_command` ran on it. The response returns a claim URL if a human later wants to keep it.

### How long does the free machine last and what does keeping it cost?

The provision response measured `ttl_minutes` **510** (8.5 free hours) and the tool description says a 72-hour continuous box for free users. Keeping it is a paid hot migration: `builder_persistent` at $39/mo (4 GB, custom domain), `builder_quarter_pass` at $99 for three months, or `pro_workhorse` at $79/mo (8 GB).

### What can be deployed in one call?

`deploy_open_source_app` accepts one of **16** slugs: pocketbase, gitea, forgejo, memos, meilisearch, filebrowser, dufs, ntfy, gotify, datasette, radicale, marimo, streamlit, victoria-metrics, uptime-kuma or n8n, with an optional public subdomain `<slug>.boxfor.ai`. Any other stack goes through `write_file`, `exec_command`, `start_background_service` and `publish_web_app`.

### Does the server keep session state?

Yes. `initialize` returns an `Mcp-Session-Id` header and the later `get_computer_status`, `provision_computer` and `exec_command` calls carried it; without it a client cannot see the machine it provisioned.

## See also

- [Superserve MCP - Sandbox Infrastructure for AI Agents](/hermes/mcp/servers/external/superserve-mcp/)
- [Docker MCP Server](/hermes/mcp/servers/external/docker-mcp/)
