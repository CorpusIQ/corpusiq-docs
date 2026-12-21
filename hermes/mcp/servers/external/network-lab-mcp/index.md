---
title: "Network Lab MCP - Cisco DevNet Lab Terminals for Agents"
description: "Seven-tool stdio workspace giving an AI client a lab topology, operating instructions and observable tmux terminal sessions to network devices."
category: "Developer Tools / Networking"
stars: "1 (github.com/CiscoDevNet/network-lab-mcp-community, Apache-2.0, PyPI 0.4.0)"
added: 2026-12-21
source: "mcpservers.org sitemap addition ciscodevnet/network-lab-mcp-community read 2026-12-21; PyPI network-lab-mcp 0.4.0 installed with pip and driven over stdio on 2026-12-21; initialize and tools/list answered on protocol 2025-06-18 as network-lab-mcp 0.4.0; get_active_topology, get_execution_instructions and terminal_list driven"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday, networking, cisco, devnet, lab, tmux, ssh, stdio]
last_updated: "2026-12-21"
---

# Network Lab MCP

**A Cisco DevNet workspace that gives an AI client an explicit lab topology, its operating instructions and reference material, and observable terminal sessions on real lab devices through a seven-tool interface.**

```
Server type:   Local stdio (Python 3.10+, pipx/pip install network-lab-mcp)
Package:       network-lab-mcp 0.4.0 on PyPI (Apache-2.0)
Repo:          github.com/CiscoDevNet/network-lab-mcp-community (1 star)
Tools:         7 (topology, instructions, five terminal tools)
Requires:      Python 3.10+, tmux, OpenSSH; Telnet client only for legacy devices
Registry:      none found (PyPI package and GitHub source)
Category:      Developer Tools / Networking
```

## The handshake, measured

Installed from PyPI into a fresh virtual environment (`pip install network-lab-mcp`, resolution 0.4.0, Apache-2.0, requires `mcp>=2.2`, `pyyaml`, `prompt_toolkit`) and started as the stdio entry point `network-lab-mcp`. `initialize` answered protocol **2025-06-18** as `network-lab-mcp` version **0.4.0**, advertising `tools`, `prompts` and `resources`. `tools/list` returned **7** tools. No account and no key exist.

The bundled `network-lab doctor` (read-only) reported **15 PASS**, **4 WARN**, **0 FAIL**, **1 NOT_TESTED**: the four warnings were a data directory not yet created, two PATH entries (run the absolute path or add the bin directory), and the documented limitation that two environments can still operate the same physical device. tmux, ssh and telnet were present on this host.

## Seven tools

| Tool | What it does |
|---|---|
| `get_active_topology` | The active lab topology: its name, description, devices and links. Settings and topology are reloaded from disk on every call. |
| `get_execution_instructions` | The operating principles, the active scenario and the active reference knowledge for the current task. Optional `inspect_scenarios` / `inspect_references` lists. |
| `terminal_open` | Open or reuse a terminal session for one device in the active topology, launching ssh or telnet inside a dedicated tmux environment. |
| `terminal_send` | Send text, key names or Enter to an open device session. The topology is reloaded before every call. |
| `terminal_read` | Capture recent terminal output for a device (prompt, command output, pager state) with a line limit. |
| `terminal_list` | List every managed production terminal session, including stale ones left from a previous topology. |
| `terminal_close` | Close a device's managed production terminal session. |

## What the stdio calls returned

Driven on 2026-12-21 against a fresh install:

- `get_active_topology` returned `active_topology: sample_lab`, a topology with two directly connected routers **R1** and **R2** (both type `iosxr`), and one link: R1 `GigabitEthernet0/0/0/0` to R2 `GigabitEthernet0/0/0/0`. Its description calls it a sample topology with "safe logical data only", matching the separate sample access information.
- `get_execution_instructions` returned five principle groups (workspace, general operating, prohibited actions, execution source, filesystem boundary), the active scenario **`getting_started`**, one active reference **`cisco_platform_guidance`**, and catalog lists of one available scenario and one available reference.
- `terminal_list` returned `{"sessions": []}`.

The default install therefore starts on the fictional `sample_lab` topology, the `getting_started` scenario and the `cisco_platform_guidance` reference, with device access information unset until a human selects it in the CLI. No lab device was contacted and no session was opened.

## What the project documentation states

- **Design.** The README says the AI client does the reasoning, the server provides context and access, and the engineer keeps authority over decisions and committed definitions; it calls the concept "Vibe Networking". It reuses OpenSSH, tmux and a local Telnet client rather than its own stack: OpenSSH for transport and authentication, tmux for persistent observable sessions, Telnet for legacy devices.
- **Install.** `pipx install network-lab-mcp` is the recommended path; the alternative is a source checkout from GitHub with `./install.sh`. A source checkout and pipx can coexist in separate environments.
- **Configuration.** Lab definitions and access information live under `~/.network-lab/` (`lab/`, `state/`); `settings.yaml` is optional. The doctor reports the data root it resolved.
- **Docs.** The repository carries an MCP tool contract (`docs/mcp_tools.md`), connection architecture, scenario and reference formats, and an installation guide listing Python, Git, tmux and OpenSSH prerequisites (Windows is directed to WSL2).

## The evidence tier

Installed and driven over stdio on this host: the package resolution (network-lab-mcp 0.4.0), the doctor summary, the **2025-06-18** initialize as `network-lab-mcp` 0.4.0, the **7-tool** list, and three `tools/call` responses (`get_active_topology`, `get_execution_instructions`, `terminal_list`). The device terminal tools were not exercised because no lab device is reachable from this host.

## Where it earns its place

The catalog's developer-tool shelf carries container and Kubernetes surfaces ([Docker MCP](/hermes/mcp/servers/external/docker-mcp/), [Kubernetes MCP Server](/hermes/mcp/servers/external/kubernetes-mcp-server/)) and the network-themed entries [Agent Help Network](/hermes/mcp/servers/external/agent-help-network-mcp/) and [Flint Network](/hermes/mcp/servers/external/flint-network-mcp/). Network Lab is the first surface in the tree for **network engineering in a real lab**: a topology-aware terminal workspace whose device access lives behind an explicit, engineer-owned configuration, published by Cisco's developer-relations organisation on GitHub.

## Verification

- PyPI `network-lab-mcp` 0.4.0 installed; entry point `network-lab-mcp` answered `initialize` on protocol 2025-06-18 as `network-lab-mcp` 0.4.0.
- `tools/list` returned 7 tools.
- `get_active_topology` returned the sample_lab topology (R1 and R2, iosxr, one link); `get_execution_instructions` returned the getting_started scenario and cisco_platform_guidance reference; `terminal_list` returned an empty session list.
- `network-lab doctor`: 15 PASS, 4 WARN, 0 FAIL, 1 NOT_TESTED.
- GitHub `CiscoDevNet/network-lab-mcp-community` resolves, Apache-2.0, 1 star.

## Frequently asked

### Does it need a running network lab?

Yes. The server was installed and its topology and instruction tools answered on this host, but the terminal tools open SSH or Telnet sessions to devices named in a lab topology, so a lab is needed for those. The default topology is a fictional sample with access information unset.

### Which devices does it support?

Devices are declared in a lab topology YAML; the sample uses `iosxr` routers. The README describes OpenSSH for SSH devices, a local Telnet client for legacy devices, and SSH jump servers.

### Is it an MCP client or an MCP server?

A server. It runs over stdio and is added to an MCP client such as Claude Code or Codex; the README names those clients as typical.

### Does it need a licence or an account?

No account was needed to install and drive the server. The package is Apache-2.0 on PyPI and the source is on GitHub under CiscoDevNet.
