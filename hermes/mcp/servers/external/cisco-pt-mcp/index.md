---
title: "cisco-pt-mcp - Control Cisco Packet Tracer With AI"
description: "MIT stdio MCP with 31 tools to build, configure and troubleshoot networks inside a running Cisco Packet Tracer 9.0.1."
category: "Developer Tools"
stars: "41 (github.com/muhammadbalawal/cisco-pt-mcp, MIT, PyPI 0.2.2)"
added: 2026-12-27
source: "chatmcp/mcpso submission #10822 filed 2026-12-27T06:47:40Z; PyPI cisco-pt-mcp 0.2.2 installed into a fresh Python 3.14 virtual environment and started over stdio on 2026-12-27; initialize and tools/list answered on protocol 2025-06-18 as cisco-pt-mcp 1.30.0 with 31 tools; official registry record io.github.muhammadbalawal/cisco-pt-mcp 0.2.2; GitHub repository read the same hour (41 stars, MIT, pushed 2026-12-27)"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, night, cisco, packet-tracer, networking, network-simulation, stdio]
last_updated: "2026-12-27"
---

# cisco-pt-mcp

**Cisco Packet Tracer is the lab most network students and many network teams learn on, and until now an assistant could only tell someone what to click. cisco-pt-mcp puts 31 tools between an MCP client and a running Packet Tracer instance: build a topology in one call, run IOS commands on routers and switches, explain a failed ping hop by hop, and save or open `.pkt` files.**

```
Server type:   Local stdio (Python 3.10+, uvx cisco-pt-mcp) plus a Packet Tracer extension
Package:       cisco-pt-mcp 0.2.2 on PyPI, serverInfo cisco-pt-mcp 1.30.0
Repo:          github.com/muhammadbalawal/cisco-pt-mcp (41 stars, MIT)
Tools:         31
Requires:      Python 3.10+, Packet Tracer 9.0.1 and the cisco-pt-mcp.pts extension
Registry:      io.github.muhammadbalawal/cisco-pt-mcp 0.2.2
Listed via:    chatmcp/mcpso submission #10822
```

## The handshake, measured

Installed from PyPI into a fresh virtual environment (`pip install cisco-pt-mcp`, resolution **0.2.2**, MIT, dependencies `mcp>=1.0.0,<2`, `python-socketio>=5.11.0` and `aiohttp>=3.9.0`) and started as the stdio entry point `cisco-pt-mcp`. `initialize` answered protocol **2025-06-18** as **cisco-pt-mcp** **1.30.0**. `tools/list` returned **31** tools. On startup the server logged `PT bridge listening on http://127.0.0.1:7531`.

A `tools/call` to `listWindows` with no Packet Tracer instance running did not answer within 30 seconds; the bridge waits for the Packet Tracer extension to connect. Tool calls need the application and the extension installed.

## The 31 tools

| Group | Tools | What they do |
|---|---|---|
| Topology | `buildTopology`, `addDevice`, `addLink`, `removeDevice`, `removeLink`, `renameDevice`, `moveDevice`, `setPower` | Build and edit the workspace in one call or one device at a time, from 46 device models |
| Devices | `configurePcIp`, `connectWireless`, `addModule`, `configureIosDevice` | IP settings on PCs, Wi-Fi, interface modules, and IOS CLI commands on routers, switches and ASA firewalls |
| Inspection | `getNetwork`, `getDeviceInfo`, `getWorkspaceImage`, `listWindows` | Snapshot of every device, interface and cable, a screenshot, and the open Packet Tracer windows |
| Simulation | `setSimulationMode`, `getSimulationStatus`, `stepSimulation`, `sendPdu`, `getPduResults` | Run the native Simple PDU mechanism and read accepted and dropped PDUs |
| Troubleshooting | `explainPing`, `runPcCommand`, `getCommandLog`, `runDeviceCode` | Ping with Packet Tracer's own hop-by-hop reasons, PC commands, and code in programmable devices |
| Files and markup | `saveNetwork`, `openNetwork`, `addNote`, `drawZone`, `removeDrawings`, `setInternetAccess` | Save or open `.pkt` files, annotate the canvas, toggle external network access |

## Setup

1. Install the server in the MCP client: `claude mcp add cisco-pt-mcp --scope user -- uvx cisco-pt-mcp`, or add `{"command": "uvx", "args": ["cisco-pt-mcp"]}` to the client config.
2. In Packet Tracer open **Extensions > Scripting > Configure PT Script Modules**, click **Add** and select `extension/cisco-pt-mcp.pts` from the repository, then restart Packet Tracer.
3. Open **Extensions > Packet Tracer MCP** to show the bridge window and start the MCP client; the status pill reads `connected` within a second.

Environment variables: `CISCO_PT_MCP_TOOL_TIMEOUT` (default 60 seconds), `CISCO_PT_MCP_PORT` (default 7531), `CISCO_PT_MCP_LOG_LEVEL`.

## Why this earns its place

The catalog carried [Network Lab MCP - Cisco DevNet Lab Terminals for Agents](/hermes/mcp/servers/external/network-lab-mcp/) for observability over real DevNet lab terminals, but no surface that drives the Packet Tracer simulator itself. For a networking instructor, a student, or a team rehearsing a topology before a change, creating devices, cabling them, configuring IOS and explaining a failed ping in one conversation is the whole point.

## Recorded defects and caveats

- **Packet Tracer is required for tool calls.** The stdio handshake and the 31-tool list work without it; a `tools/call` did not answer within 30 seconds with no instance and no extension connected.
- **Two install steps, both required.** The Python server opens the bridge port (7531); the `.pts` extension in Packet Tracer connects to it. Update both together.
- **One MCP client at a time.** Only one server can hold the bridge port.
- **Security advisory in the README.** Versions older than 0.2.1 let any website open in the browser connect to the bridge; install 0.2.1 or later.
- **Version strings differ.** The PyPI package is 0.2.2 while `serverInfo` reports 1.30.0.
- **Tested against Packet Tracer 9.0.1.** The README says to report other versions as issues.

## FAQ

### Do I need Packet Tracer installed?

Yes. The server is a bridge: Packet Tracer 9.0.1 plus the `cisco-pt-mcp.pts` extension must be running for tool calls to answer.

### Is it free and open source?

Yes. MIT license, public GitHub repository, PyPI package cisco-pt-mcp 0.2.2, and an official MCP Registry record io.github.muhammadbalawal/cisco-pt-mcp.

### How many tools does it expose?

31 tools at serverInfo 1.30.0, covering topology building, device configuration, IOS commands, simulation, troubleshooting and file handling.

### Can an assistant explain why a ping failed?

Yes. `explainPing` pings from one device to another and explains the result hop by hop using Packet Tracer's own reasons.

## Related guides

- [Network Lab MCP - Cisco DevNet Lab Terminals for Agents](/hermes/mcp/servers/external/network-lab-mcp/)
- [TiaLink MCP - Siemens TIA Portal Engineering](/hermes/mcp/servers/external/tialink-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
