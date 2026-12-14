---
title: "RouterOS Skills - MikroTik Network Administration Setup"
description: "Setup guide for wiresage/routeros-skills: 3.8K combined installs across 35 listings; RouterOS firewall, routing, wireless and VPN skills for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/routeros-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "mikrotik", "routeros", "network administration"]
---

# RouterOS Skills - MikroTik Network Administration Setup

**Source:** [wiresage/routeros-skills](https://www.skills.sh/wiresage/routeros-skills) via skills.sh - 3.8K combined installs across 35 indexed listings; first seen December 2026 (Dec 14, 2026 morning sweep)

**GitHub:** 15 stars, MIT license, `master` branch, last pushed 2026-11-05. Each skill is a folder under `skills/<name>/` holding a `SKILL.md` plus a `references/` folder of documentation, with optional `scripts/` helpers.

**Category:** MikroTik RouterOS network administration

**Quality Tier:** 🟡 Yellow. 20 of 20 sampled skills, 3 scanners each: 59 Pass, 1 Warn, 0 Fail.

wiresage/routeros-skills is a 35-skill reference suite that teaches AI agents how to administer MikroTik RouterOS 7. Each skill pairs short, task-oriented instructions with a references/ folder carrying the official MikroTik documentation as plain Markdown, so an agent can look up the exact command or property instead of guessing.

The suite spans firewall, routing, VPN, wireless, DHCP, DNS, queues, scripting, high availability and hardware, and is designed to pair with the mikrotik-mcp server for live device access. The skills are also written to work without live access, telling an agent which commands to propose and how to verify them.

## Installation

Any agent via the skills CLI (Node 22.20 or newer):

```bash
npx skills add wiresage/routeros-skills
```

Or selected skills:

```bash
npx skills add wiresage/routeros-skills -s routeros-firewall routeros-vpn
```

The CLI reports each install anonymously to skills.sh; set DISABLE_TELEMETRY=1 to turn that off. Skills are plain folders, so you can also copy or symlink them into your agent's skills directory with the repo's installer, for example `scripts/install-skills.sh --target ~/.claude/skills`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| routeros-troubleshooting | 127 | Symptom-to-skill routing, safe evidence collection (supout.rif, triage bundle) and recovery when a router is broken or unreachable. |
| routeros-fundamentals | 123 | Core RouterOS 7 CLI syntax, menu hierarchy, safe mode and the map of the other routeros skills. |
| routeros-firewall | 122 | Writing, ordering, debugging and auditing firewall and NAT rules, connection tracking and hardening recipes. |
| routeros-vpn | 121 | Building and debugging WireGuard, L2TP, SSTP, OpenVPN, PPPoE, EoIP, GRE and ZeroTier tunnels. |
| routeros-diagnostics-monitoring | 120 | Logs, SNMP, Netwatch, ping, traceroute, torch, sniffer, bandwidth test and traffic-flow collection. |
| routeros-routing | 119 | Static routes, routing tables and rules, policy routing, VRF, route filters and multicast. |
| routeros-dns | 114 | Resolver and cache, static entries, forwarders, adlists and DNS over HTTPS. |
| routeros-queues | 113 | Simple queues and queue trees, HTB, PCQ, CAKE and FQ-CoDel for bandwidth limiting and QoS. |
| routeros-dhcp | 113 | DHCP server, client, relay, leases, options and DHCPv6 with prefix delegation. |
| routeros-scripting | 112 | Writing, debugging and reviewing RouterOS scripts plus a dry-run checker for .rsc files. |
| routeros-high-availability | 112 | VRRP, bonding, load balancing and WAN failover for redundant gateways and links. |
| routeros-bridging-switching | 112 | Bridges, VLAN filtering, STP/RSTP/MSTP, hardware offloading, VXLAN and MACsec. |
| routeros-api | 111 | Programmatic access through the REST API and binary API with least-privilege users and queries. |
| routeros-ip-addressing | 109 | IPv4 and IPv6 addresses, pools, ARP, neighbor discovery and router advertisements. |
| routeros-users-aaa | 108 | Admin accounts, groups and policies, SSH keys, RADIUS, PPP secrets and 802.1X. |
| routeros-wireless | 107 | Wi-Fi driver selection, access points, CAPsMAN, W60G links and wireless troubleshooting. |
| routeros-system-utilities | 107 | Clock, NTP, scheduler, services, files, fetch, email, identity and Wake on LAN. |
| routeros-ospf | 107 | OSPFv2 and OSPFv3 instances, areas, interface templates, redistribution and neighbor debugging. |
| routeros-initial-setup | 107 | First-time setup, hardening, backup and configuration management for a RouterOS device. |
| routeros-ethernet | 107 | Ethernet, SFP and wired interfaces: speed, MTU, PoE-out, interface lists and link debugging. |
| routeros-certificates | 107 | Certificate templates, signing, import and export, ACME and Let's Encrypt, SCEP and CRLs. |

The remaining 14 indexed listings range from 81 to 106 installs.

## Why This Matters for Hermes Agents

Router administration is a domain where a wrong command can lock an operator out of a live device, so agents need correct, reference-backed guidance rather than guessed CLI. These skills give an agent both layers: a SKILL.md that says what to do and what to avoid, and a references/ tree holding the official MikroTik manual as plain Markdown it can look up.

The suite is organized by task area, so an agent asked to open a port reaches for routeros-firewall, asked to stand up a site-to-site tunnel reaches for routeros-vpn, and asked to diagnose a slow link reaches for routeros-diagnostics-monitoring. routeros-fundamentals is the intended entry point, teaching CLI conventions and mapping the rest of the skills.

For operators, the paired mikrotik-mcp server is the key unlock: the skills tell an agent what a safe RouterOS setup looks like, and the MCP tools read and apply changes on a real device. Because the skills also work with no live access, an agent can still propose and verify commands without touching production.

## Usage

| You say | What happens |
|---|---|
| "Open port 443 to this server" | routeros-firewall walks through the filter and NAT rules, ordering and connection tracking needed to publish the service safely. |
| "Set up a WireGuard tunnel between two sites" | routeros-vpn covers the WireGuard peers, firewall and routing steps, then how to export client configurations. |
| "Why is the internet slow on this router" | routeros-diagnostics-monitoring runs ping, torch, sniffer and bandwidth test to find where the traffic is stuck. |
| "Add a new VLAN on the bridge" | routeros-bridging-switching covers the bridge VLAN table, PVID, trunk and access ports and inter-VLAN routing. |
| "Create a read-only user for monitoring" | routeros-users-aaa builds a least-privilege account with the right group policies and SSH keys. |
| "Back up the config before I change anything" | routeros-initial-setup exports, backs up and documents safe-mode and undo steps before a live change. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `master` branch (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/wiresage/routeros-skills/master/skills/routeros-firewall/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| routeros-troubleshooting | Pass | Pass | Pass |
| routeros-fundamentals | Pass | Pass | Pass |
| routeros-firewall | Pass | Pass | Pass |
| routeros-vpn | Pass | Pass | Pass |
| routeros-diagnostics-monitoring | Pass | Pass | Pass |
| routeros-routing | Pass | Pass | Pass |
| routeros-dns | Pass | Pass | Warn |
| routeros-queues | Pass | Pass | Pass |
| routeros-dhcp | Pass | Pass | Pass |
| routeros-scripting | Pass | Pass | Pass |
| routeros-high-availability | Pass | Pass | Pass |
| routeros-bridging-switching | Pass | Pass | Pass |
| routeros-api | Pass | Pass | Pass |
| routeros-ip-addressing | Pass | Pass | Pass |
| routeros-users-aaa | Pass | Pass | Pass |
| routeros-wireless | Pass | Pass | Pass |
| routeros-system-utilities | Pass | Pass | Pass |
| routeros-ospf | Pass | Pass | Pass |
| routeros-initial-setup | Pass | Pass | Pass |
| routeros-ethernet | Pass | Pass | Pass |

The sample covers 20 of 35 indexed listings.

## Limitations

- Snapshot data, verified Dec 14, 2026: 3,792 combined installs across 35 indexed listings; 15 GitHub stars; MIT; last pushed 2026-11-05. Counts drift over time.
- The repo's default branch is `master` (not `main`); the raw URLs in this guide use `master`.
- Security verdicts cover only 20 of 35 listings; the other 15 are unverified by this snapshot, and routeros-dns carries one Snyk Warn.
- The references/ folders contain documentation copied from MikroTik, which remains MikroTik's property rather than MIT; see NOTICE.md before redistributing.
- Install counts are flat across the 35 skills (127 down to 81), so no single skill carries strong community signal on its own.

## Related

- [DevOps Skills - Field Guide Library Setup](/hermes/skills/catalog/devops-skills-setup)
- [Linux Systemd Agent Deployment - Setup Guide](/hermes/skills/catalog/linux-systemd-setup)
- [OpenClaw Secure Linux Cloud - Setup Guide](/hermes/skills/catalog/openclaw-secure-linux-cloud-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read routeros-fundamentals first; it teaches the console conventions and maps the other skills.
- Install only the skills you need with -s (for example routeros-firewall routeros-vpn) instead of pulling all 35.
- Pair the skills with mikrotik-mcp when the agent needs live device access; without it, the skills still produce and verify proposed commands.
- Set DISABLE_TELEMETRY=1 if you do not want installs reported to skills.sh.
- Use scripts/install-skills.sh with --link to symlink the folders so a git pull updates installed skills in place.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
