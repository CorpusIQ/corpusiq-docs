---
title: "Runner Relay MCP - GitHub Actions Runners for Agents"
description: "Sixteen tools to install, size, pay for and run GitHub Actions runners and on-demand Linux machines that a coding agent orders itself."
category: "Developer Tools / CI-CD"
stars: "0 (github.com/runnerrelay/runner-relay, MIT, registry 1.2.1)"
added: 2026-12-21
source: "chatmcp/mcpso issue #10403 read 2026-12-21; https://runnerrelay.com/mcp answered keyless initialize 200 on 2025-06-18 as runner-relay 1.2.1 with 16 tools; tools/call without a key answered 401 -32001; the start tool answered 200 with an install link and a 24-hour credential; runnerrelay.com/skill.md read (dated 2026-12-14); registry com.runnerrelay/runner-relay 1.2.1"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, midday, ci-cd, github-actions, runners, infrastructure, oauth, apikey]
last_updated: "2026-12-21"
---

# Runner Relay MCP

**A prepaid CI service for coding agents: an agent installs a GitHub App, sets a `runs-on` label, and rents one clean Ubuntu virtual machine per job or an on-demand SSH machine, billed per minute.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://runnerrelay.com/mcp
Auth:          OAuth sign-in, or a Runner Relay key as Authorization: Bearer
Tools:         16 (setup, balance, usage, keys, machines, billing export)
Registry:      com.runnerrelay/runner-relay 1.2.1 (Official MCP Registry)
Repo:          github.com/runnerrelay/runner-relay (MIT, 0 stars)
Docs:          https://runnerrelay.com/skill.md (dated 2026-12-14)
Category:      Developer Tools / CI-CD
```

## The handshake, measured

A keyless `initialize` at `https://runnerrelay.com/mcp` answered **HTTP 200** on protocol **2025-06-18** as `runner-relay` version **1.2.1**, with no session id. `tools/list` returned **16** tools: `start`, `status`, `trial`, `topup`, `usage`, `account_link`, `billing_export_start`, `billing_export_status`, `keys_list`, `keys_create`, `keys_revoke`, `machines_list`, `machines_start`, `machines_stop`, `send_feedback`, `appeal`.

A `tools/call` without a credential answered **HTTP 401** with the JSON-RPC error `-32001` and the message "Authentication required. Sign in with OAuth, or send a Bearer token." The same refusal came from `status`, `usage`, `machines_list` and `keys_list`, so the tool list is discovery-open and execution-gated.

`start` needs no key and answered **HTTP 200**: it returned an `install_url` for the Runner Relay GitHub App (plus a `personal_install_url`, which the vendor guide says not to use yet), a temporary credential expiring **24 hours** later, and a `next_step` telling the caller to give the install link to the person and then poll `status` with the credential. No account was created and no App was installed.

## How the service works, from the vendor guide

- **On-demand runners.** One clean virtual machine per job, destroyed when the job ends. Billed per minute, each job rounded up to the minute, on x86_64 Ubuntu 24.04. Labels and published prices per minute: `runnerrelay-2core` (2 vCPU, 4 GiB, 40 GiB) **$0.0006**, `runnerrelay-4core` (4 vCPU, 8 GiB, 60 GiB) **$0.0012**, `runnerrelay-8core` (8 vCPU, 16 GiB, 80 GiB) **$0.0024**. A `runnerrelay-16core` label at **$0.0048** exists in `status` but is not generally available and only runs for accounts that have topped up. Machine start time is not billed.
- **On-demand machines.** One type, `8core`, with an SSH login using a public key the caller supplies; `max_minutes` defaults to 120 and is capped at 1440. Billing starts when the machine can be logged in to. The trial balance does not cover machines.
- **Concurrency.** Default limit 12, rising to 16 when lifetime top-ups minus refunds reach $50; runners and machines share it. A job over the limit waits with `waiting_reason` `concurrency_limit`.
- **Prepaid balance.** Smallest top-up $10; auto top-up can be switched on by a member; the $5 trial is granted once per GitHub account, Google account, card and installer.
- **Outbound network.** Until the first top-up, runners can reach only DNS and TCP 22, 80 and 443; after that there is no port limit. Mail ports 25, 465 and 587 are blocked for every account.
- **Setup is the GitHub App install.** `start` gives a link; the person installs the App on a GitHub organisation (personal accounts are not supported yet); the first `status` call after that returns the account key once. Workflows then set `runs-on: runnerrelay-4core` (exactly one label).
- **Other surfaces.** The same 16 tools are exposed over HTTPS at `POST https://runnerrelay.com/v1/<tool>` with the key in a bearer header.

## Tools by purpose

| Group | Tools |
|---|---|
| Setup | `start`, `status`, `trial`, `account_link` |
| Money | `topup`, `usage`, `billing_export_start`, `billing_export_status` |
| Keys | `keys_list`, `keys_create`, `keys_revoke` |
| Machines | `machines_list`, `machines_start`, `machines_stop` |
| Support | `send_feedback`, `appeal` |

## The evidence tier

Measured live: the **200** `initialize` on protocol 2025-06-18 as `runner-relay` **1.2.1**, the **16-tool** `tools/list`, the **401** `-32001` refusal on four tools without a credential, and **200** on `start` with an install link and a 24-hour credential. The capability and pricing detail is from the vendor guide at `runnerrelay.com/skill.md` (dated **2026-12-14**), which also states the service is open. Registry `com.runnerrelay/runner-relay` **1.2.1**; repository `runnerrelay/runner-relay` MIT.

## Where it earns its place

The catalog's developer-tool shelf carries [Docker MCP](/hermes/mcp/servers/external/docker-mcp/), [Kubernetes MCP Server](/hermes/mcp/servers/external/kubernetes-mcp-server/) and [GitLab MCP](/hermes/mcp/servers/external/gitlab-mcp/). Runner Relay is the first surface in the tree where an agent **provisions and pays for GitHub Actions compute itself**: a per-minute, prepaid runner and machine catalogue with the install link, the labels, the balance and the job queue all in one tool set.

## Verification

- `initialize` at `https://runnerrelay.com/mcp` answered HTTP 200, protocol 2025-06-18, serverInfo `runner-relay` 1.2.1.
- `tools/list` returned 16 tools.
- `tools/call` for `status`, `usage`, `machines_list` and `keys_list` without a credential answered HTTP 401 JSON-RPC error `-32001`.
- `start` answered HTTP 200 with an `install_url`, a `personal_install_url` and a credential with a 24-hour `expires_at`.
- Vendor guide `https://runnerrelay.com/skill.md` (dated 2026-12-14) read for the pricing, concurrency and network rules.
- Registry `com.runnerrelay/runner-relay` 1.2.1.
- No account was created, no App installed and no credential retained.

## Frequently asked

### Does an agent need a GitHub token or password?

No. The person installs a GitHub App from the link `start` returns; Runner Relay then issues its own key to the agent. The guide states it never asks for passwords or GitHub tokens and never edits a repository.

### What does a runner cost?

Per minute, rounded up per job, from a prepaid balance: $0.0006 for 2 vCPU, $0.0012 for 4 vCPU and $0.0024 for 8 vCPU; machine start time is not billed. There is a one-time $5 trial and the smallest top-up is $10.

### Can it run on a personal GitHub account?

Not yet. The vendor guide states Runner Relay works with GitHub organisations and that personal accounts are not supported; it also says not to use the `personal_install_url`.

### Can an agent start a machine on its own?

The tools allow it (`machines_start` with a spec and an SSH public key, billed per minute), but the vendor guide asks the agent to check with the person before a top-up or an on-demand machine.
